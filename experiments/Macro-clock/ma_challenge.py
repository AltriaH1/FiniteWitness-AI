"""Make unlabelled timing problems from public data. No stage times,
clock aliases, templates, exact arrival histogram or labels are inputs
to the solver. Each problem is shuffled before estimating any spectra.
"""
from pathlib import Path
import zipfile,random,hashlib,sys,csv,io
import numpy as np
from scipy.optimize import minimize_scalar
from ma_levels import Archive,read
from ma_check import matrix
NEW=tuple(range(35,116,10))
DEV=(124,120,110,100,90,80,70,60,50,40,30)
N=100000

def extract(M):
    assert M.shape==(N,128,8) and M.dtype==np.uint16
    flat=M.reshape(N,1024)
    hits=np.count_nonzero(flat,axis=0)
    assert hits.min()>0
    mu=flat.sum(0)/hits
    a=np.empty(N)
    b=np.empty(N)
    for i in range(0,N,2000):
        y=flat[i:i+2000]
        q=y-(y!=0)*mu
        a[i:i+2000]=q.sum(1)
        b[i:i+2000]=q[:,3::8].sum(1)
    s=np.arange(N)
    def peak(x,lo,hi):
        k=np.arange(round(lo*4*N),round(hi*4*N)+1)
        j=k[abs(np.fft.rfft(x,4*N)[k]).argmax()]
        def neg(v):return -abs(x@np.exp(-2j*np.pi*(v/N)*s))
        return minimize_scalar(neg,bounds=((j-1)/4,(j+1)/4),method='bounded',options={'xatol':2.e-8}).x/N
    a=a-a.mean()
    u=peak(a,.239,.245)/3
    p=peak(a,.3263,.3277)
    r=peak(a,.387,.389)
    h=peak(a,.17,.177)
    g=(1-peak(b,.37925,.3805))/2
    f=np.r_[(1+u)*np.array([2,3,4,6,8,9])/2,p,-2*p,r,h,g*np.arange(1,5)]
    X=np.exp(-2j*np.pi*np.remainder(f[:,None]*s,1.))
    Z=np.zeros((len(f),1024),complex)
    for i in range(0,N,2000):
        y=flat[i:i+2000]
        q=y-(y!=0)*mu
        U=X[:,i:i+len(q)]
        Z+=U.real@q+1j*(U.imag@q)
    return np.ascontiguousarray(np.c_[f,Z*2/hits],dtype='<c16')
def write(p,b):
    if p.exists():assert p.read_bytes()==b,(p,'different bytes')
    else:
        with p.open('xb')as fp:fp.write(b)
def hidelabels(dev):
    lev=DEV if dev else NEW
    name='Try'if dev else 'Time'
    p=Path(name+'-answers.csv')
    if p.exists():
        labels=np.loadtxt(p,delimiter=',',skiprows=1,dtype=int)
        keys={i:labels[labels[:,0]==i,2].tolist() for i in lev}
    else:
        draw=random.SystemRandom()
        keys={i:draw.sample(range(128),128)for i in lev}
    assert all(sorted(k)==list(range(128))for k in keys.values())
    v='level,observed,truth\n'+''.join(f'{i},{j},{k}\n'for i in lev for j,k in enumerate(keys[i]))
    write(p,v.encode())
    meta=['file,sha256']
    sha=lambda b:hashlib.sha256(b).hexdigest()
    meta.append(p.name+','+sha(p.read_bytes()))
    mem=io.BytesIO()
    with zipfile.ZipFile(mem,'w')as out:
        for i in lev:
            path,h=read(Archive(),i)
            Y=matrix(i,dict(sha256=h,npz_size=str(path.stat().st_size)))
            M=np.ascontiguousarray(Y.reshape(N,128,8)[:,keys[i],:])
            del Y
            A=extract(M)
            del M
            buf=io.BytesIO()
            np.save(buf,A,allow_pickle=False)
            b=buf.getvalue()
            item=f'spectrum-{i:03}.npy'
            info=zipfile.ZipInfo(item)
            info.compress_type=zipfile.ZIP_STORED
            info.create_system=3
            info.external_attr=0o100644<<16
            out.writestr(info,b)
            meta.append(path.name+','+h)
            meta.append(item+','+sha(b))
            print('sealed spectrum',i,sha(b),flush=True)
    q=Path(name+'-puzzles.zip')
    write(q,mem.getvalue())
    meta.append(q.name+','+sha(mem.getvalue()))
    write(Path(name+'-sealed.csv'),('\n'.join(meta)+'\n').encode())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    if len(sys.argv)!=2 or sys.argv[1]not in ('dev','test'):raise SystemExit('choose dev or test')
    hidelabels(sys.argv[1]=='dev')
