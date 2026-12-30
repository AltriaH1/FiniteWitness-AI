"""Spatial timing field. Runs only the original first 100,000 shots
when executed as a script. The input hashes are from Macro-*-inputs.csv.
"""
from ma_check import matrix,table,TEST,base,osc,cells,N
import numpy as np
import sys,math
from scipy.optimize import minimize_scalar
# One cycle means one turn. The last three tones are exploratory.
K=(2,3,4,6,8,9)
L=('2','3','4','6','8','9','p','-2p','r','l')
BITS=np.unpackbits(np.arange(128,dtype=np.uint8)[:,None],axis=1,bitorder='little')[:,:7]
TAU=2*np.pi
def row(i,kind):
    sub='new' if i in TEST else 'dev'
    [q]=[r for r in table(f'Macro-{sub}-{kind}.csv')if int(r['level'])==i]
    return q
def raw(i,start,n):
    return matrix(i,row(i,'inputs'),start,n).reshape(n,128,8)

def peaks(v):
    n=len(v)
    y=v-v.mean()
    a=abs(np.fft.rfft(y,4*n))
    r=-2j*np.pi*np.arange(n)/n
    def pick(lo,hi):
        lo=round(lo*n*4);hi=round(hi*n*4)
        j=lo+np.argmax(a[lo:hi+1])
        R=minimize_scalar(lambda x:-abs(y@np.exp(x*r)),bounds=((j-1)/4,(j+1)/4),method='bounded',options={'xatol':2e-7})
        return R.x/n
    f=pick(.239,.245)/3
    p=pick(.3263,.3277)
    r0=pick(.387,.389)
    h=pick(.17,.177)
    return np.array([*(k*(1+f)/2 for k in K),p,-2*p,r0,h])

def field(M):
    """Ignores the temporal labels. The output follows the input permutation."""
    n=len(M)
    X=M.reshape(n,1024)
    hits=(X>0).sum(0)
    assert np.min(hits)>0
    mean=X.sum(0)/hits
    a=np.zeros(n)
    for i in range(0,n,2048):
        v=X[i:i+2048]
        a[i:i+len(v)]=(v-(v>0)*mean).sum(1)
    freq=peaks(a)
    z,h=cells(X,np.stack([osc(f,np.arange(n)) for f in freq])*2/n,mean,hits)
    return np.vstack((hits,mean,z,h)).reshape(-1,128,8),freq

def cache(i):
    cell=base/f'path{i:03}.npy'
    m,f=field(raw(i,0,N))
    v=np.zeros(len(m))
    v[:len(f)]=f
    data=np.c_[v,m.reshape(len(m),1024)]
    if cell.exists():assert np.allclose(np.load(cell,allow_pickle=False),data,rtol=1e-10,atol=1e-10)
    else:
        with cell.open('xb')as fp:np.save(fp,data,allow_pickle=False)
    print(i,'tones',np.round(f[[0,-4,-2,-1]],7),'means ps',np.round(abs(m[2:2+len(f)].mean((1,2))),3),flush=True)
def inputs(i):
    data=np.load(base/f'path{i:03}.npy',allow_pickle=False)
    return data[:,1:].reshape(-1,128,8),data[:len(L),0].real
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    for s in sys.argv[1:]:cache(int(s))
