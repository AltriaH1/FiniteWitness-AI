from ma_wrap import *
from ma_rule import trained
from ma_check import matrix,osc
from ma_fit import fit,phfit
from scipy.optimize import minimize_scalar,least_squares

def series(M):
    h=(M!=0).sum(axis=0)
    mu=M.sum(axis=0)/h
    y=(M-(M>0)*mu)
    return y,h
def frequency(x,low,high):
    n=len(x)
    a=np.arange(n)
    b=4
    bins=np.arange(round(n*b*low),round(n*b*high)+1)
    peak=bins[abs(np.fft.rfft(x,n*b)[bins]).argmax()]
    g=lambda t:-abs(osc(t/n,a)@x)
    return minimize_scalar(g,bounds=((peak-1.)/b,(peak+1.)/b),method='bounded',options={'xatol':2e-8}).x/n

def data(i=124):
    y,h=series(raw(i,0,100000)[:,:,:4])
    n=len(y)
    x=y.sum((1,2))
    f=frequency(x,.239,.245)/3
    # phase pickup at 2g is stronger in channel 4
    g=(1-frequency(y[:,:,3].sum(1),.37925,.3805))/2
    v=frequency(y[:,:,0].sum(1),.201,.204)
    w=[k*(1+f)/2 for k in K]+[s*g for s in (1,2,3,4,-5,6)]+[v,v*2]
    other=[.3137,.26660,.36669,.30642,.06618,.136]
    for nu in other:
        w.append(frequency(y[:,:,0].sum(1),nu-.00025,nu+.00025))
    A=np.stack([osc(t,np.arange(n))for t in w])
    z=(A@(y.reshape(n,-1)*2/n)).reshape(len(w),128,4)/(h/n)
    return z,np.array(w)
def cache(name='first124'):
    p=base/(name+'.npz')
    if not p.exists():
        z,f=data()
        with p.open('xb')as fp:np.savez(fp,z=z,f=f)
    t=np.load(p,allow_pickle=False)
    return t['z'],t['f']
def center(z):return z-z.mean(1,keepdims=True)
def project(z,x,k):
    v=center(np.exp(1j*TAU*k[:,None,None]*(BITS@x)[None,:,None]))
    y=center(z)
    a=(v.conj()*y).sum(1)/np.maximum(1e-16,(abs(v)**2).sum(1))
    return a,y-v*a[:,None,:]
def harmonic(z):
    p=np.stack([phfit(t)[0]for t in z])
    X=(p[1][None,:]+np.arange(3)[:,None])/3
    C=sum(normr(k*X-p[l])**2 for l,k in [(0,2),(2,4)])
    x=normr(X[C.argmin(0),np.arange(7)])
    def fun(w):
        r=project(z[:6],w,np.array(K))[-1]
        return np.r_[r.real.ravel(),r.imag.ravel()]
    u=normr(least_squares(fun,x).x)
    return p,u
def check():
    z,f=cache()
    print('tones',f)
    p,u=harmonic(z)
    ref=(1568+f[0])/2
    zz=grid(u,ref)
    print('harmonic',u,ref,len(zz))
    def search(nu,codes):
        a,b=aliases(zz,ref,nu,codes)
        j=np.argsort(a)
        for s in j[:2]:print('choice',s,round(a[s]**.5,4),b[s],round(62.5*(b[s]+nu)/ref,6),np.round(zz[s]*16,2))
    for j in range(6,len(f)):
        a,c,r=fit(z[j],1,p[j])
        print('mode',j,round(f[j],8),'gains',np.round(abs(c),3),'expl',round(1-(abs(r)**2).sum()/(abs(center(z[j:j+1]))**2).sum(),3),'p',np.round(p[j],3))
        search(f[j],[(1,p[j])])
    print('comb 1..4')
    search(f[6],[(k,p[k+5])for k in (1,2,3,4)])
if __name__=='__main__':check()
