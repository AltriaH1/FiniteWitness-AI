"""Recover repeated phase differences. No access to a labelled template."""
import numpy as np
from scipy.optimize import least_squares,linear_sum_assignment
from scipy.spatial import cKDTree
TAU=2*np.pi
def unit(q):return q/np.maximum(abs(q),1.e-15)
def wrap(t):return (t+.5)%1-.5
def complex_mean(v):return unit(v.mean(axis=0))
def SVD(z):
    # Common left singular direction over the different spatial detectors.
    x=z-z.mean(0)
    u,s,h=np.linalg.svd(x,full_matrices=False)
    v=u[:,0]*np.sqrt(len(u))
    X=np.column_stack([2*v.real,2*v.imag,np.ones(len(v))])
    w=np.linalg.lstsq(X,abs(v)**2,rcond=None)[0]
    def loss(t):
        a=abs(v-complex(*t))
        return a-a.mean()
    opt=least_squares(loss,w[:2],bounds=(-3.,3.)if max(abs(w[:2]))<2.9 else (-np.inf,np.inf))
    q=v-complex(*opt.x)
    sig=np.sqrt(1/7*(s[1:]**2).sum())/s[0]/np.sqrt(2)/abs(q).mean()
    return unit(q),sig,np.std(abs(q))/abs(q).mean(),s[0]**2/(s@s)
def torus(z):
    a,b,c,r=zip(*(SVD(v)for v in z))
    return np.stack(a,axis=1),np.array(b),np.array(c),np.array(r)
def chords(a,weights):
    return np.c_[a.real*weights,a.imag*weights]
def interp(q,ix):
    return q[ix[:,1]]*q[ix[:,0]].conjugate()
def pairs(q):
    h=np.column_stack(np.where(~np.eye(len(q),dtype=bool)))
    return interp(q,h),h
MAIN=[1,3,6,7,8,9,10,11,12,13]
def centers(q,noise):
    D,h=pairs(q)
    wt=1/noise
    R=chords(D,wt)
    tree=cKDTree(R)
    counts=tree.query_ball_point(R,6.,return_length=True)
    peaks=[]
    for k in np.argsort(-counts,kind='stable'):
        if counts[k]<max(5,counts.max()*.32)or len(peaks)>=64:break
        x=D[k].copy()
        y=R[k]
        if any(min(np.linalg.norm(u-y),np.linalg.norm(u-chords(x[None,:].conj(),wt)[0]))<7 for u,w in peaks):continue
        for _ in range(7):
            d=tree.query_ball_point(y,6.3)
            if not d:break
            x=complex_mean(D[d]);y=chords(x[None,:],wt)[0]
        if any(min(np.linalg.norm(u-y),np.linalg.norm(u-chords(x[None,:].conj(),wt)[0]))<6 for u,w in peaks):continue
        peaks.append((y,x))
    if not peaks:return np.zeros((0,q.shape[1]),complex),np.zeros((0,2),int)
    E=np.stack([x for _,x in peaks])
    def score(t):
        a=tree.query_ball_point(t,6.)
        b=tree.query_ball_point(t,4.)
        return len(a),len(b)
    density=np.array([score(t)for t,_ in peaks])
    order=np.argsort(-(density[:,0]+density[:,1]),kind='stable')
    return E[order],density[order]
def pattern(t,r):
    b=(np.arange(128)[:,None]>>np.arange(7))&1
    return np.exp(1j*TAU*((b@t)[:,None]*r[None,:]))
def origin(q,r,sc,t):
    # Try 128 origins. Approximate coarse alignment on a torus.
    model=pattern(t,r)
    best=np.inf
    W=1/sc**2
    for y in q:
        offsets=y.copy()
        for _ in range(2):
            C=(np.conjugate(q)*W)@(model*offsets).T
            j=C.real.argmax(1)
            offsets=unit((q*model[j].conj()).mean(0))
        e=(abs(q-model[j]*offsets)**2)@W
        v=np.minimum(e,36.).sum()
        if v<best:
            best=v;start=offsets.copy()
    cost=-((np.conjugate(q)*W)@(model*start).T).real
    return linear_sum_assignment(cost)[1],best
def reassign(z,t,r,ids,rounds=6):
    # complex slopes and offsets from the current ordering
    y=z-z.mean(1,keepdims=True)
    bits=((np.arange(128)[:,None]>>np.arange(7))&1)
    def model(w,A):
        t=np.exp(1j*TAU*((A@w)[:,None]*r[None,:])).T
        v=t-t.mean(1,keepdims=True)
        return v[:,:,None]
    def coefs(M,a):
        return (M.conj()*a).sum(1,keepdims=True)/np.maximum(1e-12,(abs(M)**2).sum(1,keepdims=True))
    def err(w):
        M=model(w,bits[ids])
        b=M*coefs(M,y)-y
        return np.r_[b.real.flatten(),b.imag.flatten()]
    def flatten(V):return V.transpose(1,0,2).reshape(128,-1)
    yy=flatten(y)
    history=[]
    for it in range(rounds):
        for _ in range(5):
            M=model(t,bits)
            A=coefs(M[:,ids,:],y)
            xx=flatten(M*A)
            new=linear_sum_assignment(-(yy@xx.conj().T).real)[1]
            if np.array_equal(ids,new):break
            ids=new
        before=t
        t=least_squares(err,t,ftol=1e-9,xtol=5e-11,max_nfev=12).x
        history.append((ids.copy(),t.copy(),np.mean(err(t)**2)))
        if max(abs(t-before))<1e-6:break
    return ids,t,history
def ang(v):return np.angle(v)/TAU
def estimates(z,h):
    # h directed correspondence
    x=z[:,h[:,0]];y=z[:,h[:,1]]
    x-=x.mean(1,keepdims=True);y-=y.mean(1,keepdims=True)
    v=(x.conj()*y).sum((1,2))
    norm=(abs(x)**2+abs(y)**2).sum((1,2))
    return ang(v),2*abs(v)/norm
def meanphase(Q,ix,u,w):
    a=Q[:,ix]
    k=np.array(u)
    y=a[:,0].copy()
    W=k*np.array(w)
    for _ in range(4):
        y+=wrap(a-y[:,None]*k)@W/(k@W)
    return wrap(y)

def edgefit(z,q,s,E):
    D,h=pairs(q)
    rows=[]
    for v in E[:7]:
        d=np.linalg.norm((D-v)/s,axis=1)
        # use 5.75 neighborhood
        u=d<5.75
        if sum(u)<12:u[d.argsort()[:12]]=True
        a,_=estimates(z,h[u]);rows.append(a)
    return np.array(rows)
def derived(y):
    x=meanphase(y,[1,3],[1,2],[1,.4])
    g=meanphase(y,[10,11,12,13],[1,2,3,4],[1,6,.45,.6])
    p=meanphase(y,[6,7],[1,-2],[1,1])
    return x,g,p
def decode_common(z):
    assert z.shape==(14,128,8) and np.all(np.isfinite(z))
    q,s,c,power=torus(z[MAIN])
    med=float(np.median(power))
    info=dict(median=med)
    if med<.40:return None,info
    s=np.maximum(.022,(s+c)/2)
    E,n=centers(q,s)
    if len(E)<7:return None,info
    info['support']=int(n[:7,0].min())
    info['next']=int(n[7,0])if len(n)>7 else 0
    if info['support']<42:return None,info
    return (q,s,E[:7]),info
def finish(z,raw,rates,core,info):
    q,s,_=core
    p,loss=origin(q,rates[MAIN],s,raw)
    j,t,history=reassign(z,raw,rates,p)
    info.update(origin=float(loss/128),before=p,labels=j,times=t,initial=raw,loss=history[-1][2])
    return info
def free(z,f,clock_max=1023,gate=.0060,cap=.085):
    """Infer scale as a fraction of an observed shot. nu values are
    sampled cycles per shot. No time in nanoseconds enters this function.
    """
    from ma_sweep import sweep
    assert f.shape==(14,) and np.all(np.isfinite(f))
    core,info=decode_common(z)
    if core is None:return info
    Q=edgefit(z,*core)
    c,g,p=derived(Q)
    a,C=sweep((c,g,p,Q[:,8],Q[:,9]),f,0,clock_max+1,
              tol=gate,bound=cap,N=6400,top=3)
    info.update(candidates=C[:,6].sum(),branches=C.sum(0))
    if len(a)==0:return info
    u=a[0]
    ib,ng,np0,nr,nh=u[1:6].astype(int)
    B=ib+f[0]/2
    R=np.r_[np.array([2,3,4,6,8,9])*B,(np0+f[6]),-2*(np0+f[6]),nr+f[8],nh+f[9],(ng+f[10])*np.arange(1,5)]
    info.update(aliases=u[1:6].astype(int),B=B,score=np.sqrt(u[0]),
                later=np.sqrt(a[1,0])if len(a)>1 else cap)
    # Use turns of the inferred base for numerical scale in least squares.
    finish(z,u[13:20]*B,R/B,core,info)
    for k in ('times','initial'):info[k]=info[k]/B
    info['accept']=bool(info['score']<.055 and info['origin']<19.0 and info['support']>=42)
    return info
