"""Seven binary delays in the complex field left by the pulse train."""
from ma_check import *
from scipy.optimize import least_squares
BITS=(np.arange(128)[:,None]>>np.arange(7))&1
TAU=2*np.pi
def cell(i):
 a=np.load(base/f'audit{i:03}.npy',allow_pickle=False).reshape(12,128,8)
 return a[0].real,a[1].real,a[2:7],a[7:]

def std(V):
 return np.sqrt(np.mean(abs(V)**2))
def center(V):
 return V-V.mean(axis=0,keepdims=True)
def normr(a):return np.remainder(a+.5,1)-.5
def step(z):
 u=np.linalg.svd(center(z),full_matrices=False)[0][:,0]
 u=u/np.maximum(1e-20,abs(u))
 L=[]
 for i in range(7):
    w=u[BITS[:,i]==1]/u[BITS[:,i]==0]
    L.append(w.mean())
 return np.array(L)
def phfit(z,k=1):
 st=step(z)
 p=np.angle(st)/TAU
 def loss(x):
    r=fit(z,1,x)[2]
    return np.r_[r.real.ravel(),r.imag.ravel()]
 ls=least_squares(loss,p,ftol=1e-11,xtol=1e-11)
 return normr(ls.x),np.abs(st),ls.cost
def fit(z,k,x,G=None,wt=None):
 if G is None:G=BITS
 y=center(z)
 e=center(np.exp(1j*TAU*k*(G@x))[:,None] if wt is None else np.exp(1j*TAU*k*(G@x))[:,None]*wt)
 a=(e.conj()*y).sum(0)/(abs(e)**2).sum(0)
 r=y-e*a
 return z.mean(0)-((np.exp(1j*TAU*k*(G@x))[:,None] if wt is None else np.exp(1j*TAU*k*(G@x))[:,None]*wt)*a).mean(0),a,r
def gain(Z,k,x):return 1-(std(fit(Z,k,x)[2])/std(center(Z)))**2
def mixed(i,report=True):
 n,t,z,h=cell(i)
 # Unrestricted fit for each of the five harmonics
 f,c,s=zip(*(phfit(v) for v in z))
 p=np.array(f); C=np.array(c)
 def fmt(a,j=5):return np.array2string(np.asarray(a),precision=j,floatmode='fixed',suppress_small=True)
 if report:
    print('level',i,'mean time',round(t.mean(),3),'fraction explained, separate fits',fmt([gain(v,1,x)for v,x in zip(z,p)]))
    print('unconstrained',fmt(p))
    print('diff 6-2x3',fmt(normr(p[3]-2*p[1])))
 # Resolve phase wraps of 3 by harmonic 2
 pp=(p[1][None,:]+np.arange(3)[:,None])/3
 pick=np.argmin(abs(normr(pp*2-p[0])),axis=0)
 x=normr(pp[pick,np.arange(7)])
 def loss(x):
    r=np.stack([fit(v,k,x)[2]for v,k in zip(z,K)])
    return np.r_[r.real.ravel(),r.imag.ravel()]
 u=least_squares(loss,x,ftol=1e-11,xtol=1e-11)
 w=normr(u.x)
 phis=[fit(v,k,w)for v,k in zip(z,K)]
 offset,A,r=map(np.array,zip(*phis))
 a=A*np.exp(-1j*np.angle(offset.mean(1)))[:,None]
 if report:
    print('common',fmt(w),'conditional ns mod 16',fmt(16*w))
    print('joint gains',fmt([gain(v,k,w)for v,k in zip(z,K)]))
    print('amp',fmt(abs(a),3))
    print('angle',fmt(np.angle(a)/TAU,3))
 return w,a,offset
