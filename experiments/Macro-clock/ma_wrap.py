from ma_fit import phfit,normr
from ma_field import *
from ma_decode import feature,fitfield,getf
from scipy.optimize import least_squares

def get_phases(i):
    m,f=inputs(i)
    z,_=getf(m)
    q=np.stack([phfit(t)[0]for t in z])
    X=(q[1][None,:]+np.arange(3)[:,None])/3
    def cost(x):return sum(normr(k*x-q[l])**2 for l,k in [(0,2),(2,4)])
    pw=np.argmin(cost(X),axis=0)
    x=normr(X[pw,np.arange(7)])
    def err(x):
        r=fitfield(m,f,x)[-1][:6]
        return np.r_[r.real.ravel(),r.imag.ravel()]
    x=normr(least_squares(err,x).x)
    return x,q,f
def grid(v,ref,L=80,H=120,end=(0,256)):
    z=np.zeros((1,0))
    for frac in v:
        t=z.sum(1)
        a=np.ceil(t+L/16.-frac)
        ix=np.arange(1+int(np.ceil((H-L)/16)))
        vals=a[:,None]+frac+ix
        k,h=np.where(vals-t[:,None]<=H/16)
        z=np.c_[z[k],vals[k,h]]
    last=16*(ref-z.sum(1))
    return z[(last>end[0])&(last<end[1])]
def aliases(z,ref,nu,codes,T=6400):
    scores=[];best=[]
    n=np.arange(-T,T+1)
    choices=np.unique(z,axis=0)
    assert len(choices)==len(z)
    # Fill distances for each row by small lookups
    vals=[]
    for j in range(7):
        u,k=np.unique(z[:,j],return_inverse=True)
        m=((n[:,None]+nu)/ref)*u
        G=sum(normr(scale*m-p[j])**2 for scale,p in codes)/7
        vals.append((G.T.copy(),k))
    for i in range(0,len(z),144):
        cost=sum(G[k[i:i+144]]for G,k in vals)
        j=cost.argmin(1)
        scores.extend(cost[np.arange(len(j)),j]);best.extend(n[j])
    return np.array(scores),np.array(best)
def scan(i=124,L=80,H=120,T=6400,verbose=True):
    w,p,f=get_phases(i)
    ref=(1568+f[0])/2
    z=grid(w,ref,L,H)
    tests=[(f[6],[(1,p[6]),(-2,p[7])]),(f[8],[(1,p[8])]),(f[9],[(1,p[9])])]
    d,s=map(np.array,zip(*(aliases(z,ref,q,c,T)for q,c in tests)))
    obj=d.sum(0)
    ix=np.argsort(obj)
    if verbose:
        print('base',np.round(w,5),'options',len(z))
        for k in ix[:6]:print(k,round(obj[k]**.5,5),np.round(d[:,k]**.5,4),s[:,k],np.round(z[k]*16,2))
    return z[ix],obj[ix],s[:,ix].T
if __name__=='__main__':
    W,E,F=scan()
    assert len(W)==40 and np.array_equal(F[0],[2092,-2531,10])
    locked=np.loadtxt('Path-times.csv',delimiter=',',skiprows=1)[:,3]
    assert np.max(abs(16*W[0]-locked))<0.1
    print('runner-up/best',np.sqrt(E[1]/E[0]))
