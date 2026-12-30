"""Independent dense audit and optional cell-wise diagnostic amplitudes.
No imports from the transfer reduction. Uses the checked numeric NPZ files.
Python >=3.10, numpy. Use one BLAS thread. Memory below 1 GB.
"""
from pathlib import Path
import csv,hashlib,math,sys,zipfile,io
import numpy as np

base=Path('Macro-19678966')
K=np.array([2,3,4,6,8])
TEST=(5,10,20,30,40,50,60,70,80,90,100,110,120)
N=100000
def table(name):
    with Path(name).open(encoding='ascii') as f:return list(csv.DictReader(f))

def matrix(i,meta,start=0,n=N):
    a=base/f'level{i:03}.npz'
    assert str(a.stat().st_size)==meta['npz_size']
    h=hashlib.sha256()
    with a.open('rb')as f:
        while (b:=f.read(1024*1024)):h.update(b)
    assert h.hexdigest()==meta['sha256']
    with zipfile.ZipFile(a) as z:
        def entire(k):return np.load(io.BytesIO(z.read(k+'.npy')),allow_pickle=False)
        assert entire('format')==b'csr'
        nrow,ncol=map(int,entire('shape'))
        assert nrow>=start+n and ncol==1024
        ptr=entire('indptr').astype(np.int64)
        assert ptr.shape==(nrow+1,) and ptr[0]==0
        with z.open('data.npy') as dt,z.open('indices.npy') as col:
            for f in (dt,col):
                assert np.lib.format.read_magic(f)==(1,0)
                shape,F,d=np.lib.format.read_array_header_1_0(f)
                assert shape==(ptr[-1],) and not F and d==np.dtype('<i4')
                if start:f.seek(f.tell()+int(ptr[start])*4)
            vals=np.zeros((n,1024),dtype=np.uint16)
            for lo in range(0,n,2048):
                hi=min(n,lo+2048)
                rows=ptr[start+lo:start+hi+1]
                size=int(rows[-1]-rows[0])
                t=np.frombuffer(dt.read(4*size),'<i4')
                j=np.frombuffer(col.read(4*size),'<i4')
                assert t.size==j.size==size and np.all((t>=1)&(t<=499)) and np.all((j>=0)&(j<1024))
                w=np.diff(rows)
                assert np.all((w>=0)&(w<=1024))
                block=vals[lo:hi]
                block[np.repeat(np.arange(hi-lo),w),j]=t
                assert np.count_nonzero(block)==size
    return vals

def means():
    L=np.load(base/'lookUpTable_flat.npy',allow_pickle=False)
    assert L.shape==(1024,500,15)
    m=np.zeros((1024,500));den=m.copy()
    for i in range(1,16):
        den+=L[:,:,i-1]
        m+=L[:,:,i-1]*i
    m/=den
    h=np.arange(500)
    d=(m[:,np.clip(h-3,1,499)]-m[:,np.clip(h+3,1,499)])/6
    m[:,0]=0;d[:,0]=0
    return m,d

def direct(y,m,d):
    # Work with missing values explicitly encoded as zero.
    n=len(y)
    R=np.zeros((n,4,2))
    idx=np.arange(1024)
    hits=(y>0).sum(0)
    avg=y.sum(0)/np.maximum(1,hits)
    assert (hits>0).all()
    for a in range(0,n,2000):
        t=y[a:a+2000]
        k=t!=0
        for l,v in enumerate((k,(t-avg)*k,m[idx,t],d[idx,t])):
            R[a:a+len(t),l]=v.reshape(len(t),128,2,4).sum((1,3))
    R[:,1,:]/=R[:,0,:].mean(0)
    return hits,avg,R

def osc(v,t):return np.exp(-2j*np.pi*np.remainder(v*t,1.))
def central(t):
    # Positive FFT peak followed by Newton iteration on squared modulus.
    t=t-t.mean()
    x=(np.arange(N)-(N-1)*.5)/N
    f=23900+np.argmax(abs(np.fft.fft(t)[23900:24501]))
    # Start Newton near the peak, not at a potentially convex shoulder.
    w=max(f+np.arange(-8,9)/8,key=lambda u:abs(osc(u,x)@t))
    for _ in range(7):
        c=osc(w,x)*t
        b=-2j*np.pi*x
        y=c.sum()
        d=(b*c).sum();dd=(b*b*c).sum()
        ddq=(dd*y.conjugate()).real+abs(d)**2
        assert ddq<0
        step=-(d*y.conjugate()).real/ddq
        w+=np.clip(step,-.5,.5)
        if abs(step)<1e-9:break
    assert abs(w-f)<=1
    return w/(3*N)

def evaluate(R):
    slopes=R[:,3,:].mean(0)
    H,T,Z=R[:,:3,:].transpose(1,2,0)
    f=central(T[0])
    freq=np.remainder(.5*K*(1+f)+.5,1)-.5
    def waves(v):
        return np.stack([osc(s,np.arange(N)) for s in v])*(2./N)
    tags=waves(freq)
    vv=np.stack([T[0],T[1],Z[1],H[1],Z[0]])
    spec=tags@(vv-vv.mean(1,keepdims=True)).T
    g,h,z,c,r=spec.T
    pred=-slopes[1]*g
    norm=lambda x:math.sqrt(sum(abs(z)**2 for z in x))
    low=min(abs(t)for t in (g[3],g[4],h[3],h[4]))
    err=norm(g-h)/norm(g)
    ez=norm(z-pred)/norm(pred)
    ec=norm(c-pred)/norm(pred)
    leak=norm(waves(freq+13/N)@(Z[1]-Z[1].mean()))/norm(pred)
    adj=lambda u:np.mean(np.prod(np.diff(u,axis=1),axis=0))*.5
    ht,hz,hh=map(adj,(T,Z,H))
    ratio=hz/(slopes.prod()*5.9)
    rev=norm(r+slopes[0]*h)/(norm(h)*slopes[0])
    ok=bool(low>=.22 and err<=.4 and 4.7<ht<7.1)
    hi=bool(ez<=.25 and .75<ratio<1.25 and ec>.65 and leak<.3)
    v=[*slopes,low,err,ez,ec,leak,ht,hz,hh,ratio,rev]
    keys='betaA betaB minAmp errT errZ errH leakage crossTT crossZZ crossHH crossRatio errReverse'.split()
    return f,tags,np.stack([g,h,pred,z,c],1),dict(zip(keys,v)),(ok,hi)
def cells(M,tags,avg,hits):
    # Each conditional timing amplitude is weighted by recorded events.
    z=np.zeros((len(tags),1024),complex)
    n=z.copy()
    for a in range(0,len(M),2048):
        v=M[a:a+2048]
        w=tags[:,a:a+len(v)]
        z+=w@v
        n+=w@(v>0)
    return (z-n*avg)/(hits/len(M)), n

def check(i,m,d,save=False):
    l='new' if i in TEST else 'dev'
    pre='Macro-'+l+'-'
    def rows(k):return [r for r in table(pre+k+'.csv') if int(r['level'])==i]
    [ref]=rows('stats')
    [meta]=rows('inputs')
    y=matrix(i,meta)
    hits,avg,R=direct(y,m,d)
    f,tags,sp,diagnostics,ok=evaluate(R)
    diff=max(abs(z-float(ref[key]))/(1+abs(float(ref[key])))for key,z in diagnostics.items())
    assert abs(f-float(ref['f']))*N*3<1e-5
    assert ok==(bool(int(ref['clock'])),bool(int(ref['count'])))
    wt=rows('tones')
    assert [int(q['k'])for q in wt]==K.tolist()
    refvals=np.array([[complex(float(r[key+'real']),float(r[key+'imag'])) for key in ('aT','bT','bZ','bH')]for r in wt])
    dd=np.max(abs((sp[:,[0,1,3,4]]-refvals)/(1+abs(refvals))))
    print(i,'grid error %.2g metrics %.2g tones %.2g'%(abs(f-float(ref['f']))*N*3,diff,dd),*ok,flush=True)
    assert diff<5e-5 and dd<5e-5
    if save:
        c,h=cells(y,tags,avg,hits)
        for group in [0,1]:
            col=np.arange(1024)%8//4==group
            assert np.max(abs(np.average(c[:,col],axis=1,weights=hits[col])-sp[:,group]))<1e-9
        fpath=base/f'audit{i:03}.npy'
        arr=np.vstack((hits,avg,c,h))
        if fpath.exists():assert np.allclose(np.load(fpath,allow_pickle=False),arr,rtol=1e-10,atol=1e-10)
        else:
            with fpath.open('xb')as fp:np.save(fp,arr,allow_pickle=False)
    return ok
def main():
    if not __debug__:raise RuntimeError('enable assertions')
    m,d=means()
    L=[int(s) for s in sys.argv[1:] if s.isdigit()]
    levels=tuple(L)if L else TEST
    v=np.array([check(i,m,d,'--cells'in sys.argv) for i in levels])
    if levels==TEST:
        assert v[:,0].sum()==13 and v[6:,1].sum()==7
        print('13 timing and 7 high-intensity count tests confirmed')
if __name__=='__main__':main()
