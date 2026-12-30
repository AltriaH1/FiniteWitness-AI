"""Independent assignment audit. Uses only public transfer tables and
the numeric NPZ files, without any saved puzzle arrays or fitting code.
Read the first 160,000 entries via SciPy's sparse reader and keep the
last 60,000. A second implementation computes signal fields, costs and
integer assignment potentials. Reordering is restored only after scoring.
"""
import os,io,sys,math,csv,hashlib
from pathlib import Path
from scipy.sparse import load_npz
from scipy.spatial.distance import cdist
import numpy as np

BASE=Path('Macro-19678966')
TEST=(5,10,20,30,40,50,60,70,80,90,100,110,120)
NN=60000
LOCK={'Path-keys.csv':'12f579794cb5ca2d749037d5d4ff8e59113d347216344fe6e6414e5405aeab45',
      'Path-guess128.csv':'3a10a225b49a9d45ef20441e796adda7fcc903f0b55705e3d23ef51c5abfae5d',
      'Path-guess1024.csv':'c806a402bce1c601dff1c1838ff2706ea34ca76fc588d7b8dc5ae98399e4ff68',
      'Path-folds.csv':'7d217c0a90aa974f70ad2337d1675874e0801c76fd4df2eedae5cc71deac3131'}
def check(path,h):
    a=hashlib.sha256()
    with open(path,'rb')as f:
        for s in iter(lambda:f.read(2**20),b''):a.update(s)
    assert a.hexdigest()==h

def read(name,i=None):
    with open(name+'.csv',encoding='ascii',newline='')as fh:
        return [r for r in csv.DictReader(fh)if i is None or int(r['level'])==i]
def get(i):
    [s]=read('Macro-new-inputs',i)
    file=BASE/f'level{i:03}.npz'
    check(file,s['sha256'])
    A=load_npz(file)
    assert A.format=='csr' and A.shape[1]==1024 and A.has_canonical_format and A.shape[0]>=160000
    M=A[100000:160000].toarray()
    del A
    assert M.min()>=0 and M.max()<=499
    return M.astype(np.int16)
def field(y,i):
    f=np.array([float(b['frequency'])for b in read('Path-modes',i)])
    count=np.count_nonzero(y,axis=0)
    mu=y.sum(0)/count
    Z=np.zeros((len(f),1024),complex)
    q=np.empty(NN)
    for a in range(0,NN,1500):
        M=y[a:a+1500]
        V=np.where(M>0,M-mu,0)
        q[a:a+1500]=V.sum(1)
        phase=np.multiply.outer(f%1,np.arange(a,a+1500))*(-2*np.pi)
        Z+=np.cos(phase)@V+1j*(np.sin(phase)@V)
    # Verify all peak choices on the specified grid and refinement interval.
    sp=abs(np.fft.fft(q,4*NN))**2
    for l,r,j in [(.239,.245,3*(f[0]-1)),(.3263,.3277,f[6]),(.387,.389,f[8]),(.17,.177,f[9])]:
        a,b=round(l*4*NN),round(r*4*NN)
        k=np.argmax(sp[a:b+1])+a
        assert abs(j*NN-k/4)<.25002
        t=np.arange(NN)*(-2j*math.pi)
        def g(s):return abs(q@np.exp(s*t))
        assert max(g(j+1e-3/NN),g(j-1e-3/NN))<g(j)
    assert max(abs(f[0]*k/2-f[j])for j,k in enumerate((2,3,4,6,8,9)))<2e-10
    assert abs(f[7]+2*f[6])<1e-10
    return f,Z.reshape(10,128,8)*2/count.reshape(1,128,8),mu.reshape(128,8)

def expect(f,z,t,individual):
    times=np.array([float(b['turns'])for b in read('Path-times')])
    lens=np.array([sum(times[j] for j in range(7)if (i>>j)&1)for i in range(128)])
    coef=read('Path-coeffs')
    def col(k):return np.array([float(b[k])for b in coef]).reshape(10,8)
    gains=col('gain_re')+1j*col('gain_im')
    ref=(col('common_re')+1j*col('common_im'))[:,0]
    turns=(1568+f[0])/2
    ratios=np.r_[2,3,4,6,8,9,(f[6]+2092)/turns,(f[7]-4184)/turns,(f[8]-2531)/turns,(f[9]+10)/turns]
    phase=np.angle(z.mean((1,2)))-np.angle(ref)
    dt=t.mean(0)-col('center_ps')[0]
    if individual:dt=dt.mean()
    V=gains[:,None,:]*np.exp(1j*(phase[:,None,None]+
       2*np.pi*ratios[:,None,None]*(lens[None,:,None]+dt/16000)))
    axis=(1,2) if individual else (1,)
    return [w-w.mean(axis=axis,keepdims=True)for w in (V,z)]

def dists(y,x):
    def re(v):return np.c_[v.real,v.imag]
    return cdist(re(y),re(x),metric='sqeuclidean')

def potential(C,assigned):
    # Row j has been assigned column j after the row relabeling.
    n=len(C)
    assert np.array_equal(np.sort(assigned),np.arange(n))
    D=C[np.argsort(assigned)]
    assert D.max()<10000 and np.all(D>=0)
    scale=10**9
    a=np.rint(D*scale).astype(np.int64)
    a-=a.diagonal().copy()[:,None]
    # h[j]-h[i] <= cost(i,j)-cost(i,i)-2 off diagonal.
    a-=2
    np.fill_diagonal(a,0)
    h=np.zeros(n,dtype=np.int64)
    for it in range(n):
        g=(a+h[:,None]).min(0)
        if np.array_equal(g,h):break
        h=g
    else:raise ArithmeticError('no separating potential')
    assert np.all(a+h[:,None]>=h[None,:])
    D=D-D.diagonal()[:,None]+(h[:,None]-h[None,:])/scale
    np.fill_diagonal(D,np.inf)
    assert D.min()>5e-10
    return it,float(D.min())
def audit(i,M):
    f,z,t=field(M,i)
    keys=read('Path-keys',i)
    r=read('Path-recovery',i)[0]
    out=[]
    for n in (128,1024):
        k=np.array([int(u['true'])for u in keys if int(u['size'])==n])
        assert np.array_equal(np.sort(k),np.arange(n))
        q=read('Path-guess'+str(n),i)
        assert np.array_equal([int(u['observed'])for u in q],np.arange(n))
        E,Y=expect(f,z,t,n==1024)
        def flat(a):
            if n==1024:return a.reshape(len(a),1024).T
            return np.moveaxis(a,1,0).reshape(n,-1)
        X,V=flat(E),flat(Y)[k]
        c=dists(V,X)
        j=c.argmin(1)
        assert np.array_equal(j,[int(u['nearest'])for u in q])
        assert sum(j==k)==int(r['near'+str(n)])
        pairs=[('assigned','match'+str(n),c)]
        if n==128:
            rand=np.random.default_rng(81300+i)
            zz=V*np.exp(2j*math.pi*rand.random(V.shape))
            pairs.append(('phase_random','phase_control',dists(zz,X)))
            pairs.append(('first_six','harmonics_only',dists(V[:,:48],X[:,:48])))
        for name,col,D in pairs:
            b=np.array([int(u[name])for u in q])
            assert sum(b==k)==int(r[col])
            its,margin=potential(D,b)
            out.append([i,n,col,int(sum(b==k)),its,'%.6g'%margin])
    print(i,*(row[3]for row in out),max(t[4]for t in out),flush=True)
    return out
def main():
    if not __debug__:raise RuntimeError('enable assertions')
    for path,dig in LOCK.items():check(path,dig)
    todo=[int(s)for s in sys.argv if s.isdigit()]or TEST
    v=[]
    for i in todo:v.extend(audit(i,get(i)))
    data=io.StringIO()
    w=csv.writer(data,lineterminator='\n')
    w.writerow('level cells test correct iterations min_slack'.split())
    w.writerows(v)
    if tuple(todo)==TEST:
        assert len(v)==52 and sum(row[3] for row in v if row[0]>=80 and row[2]=='match128')==628
        print('all 52 bijections certified on recomputed costs')
        p=Path('Path-duals.csv')
        if '--save'in sys.argv and not p.exists():
            with p.open('xb')as fp:fp.write(data.getvalue().encode('ascii'))
if __name__=='__main__':main()
