"""Permutation equivariant pair summaries from binary observations."""
import numpy as np


def unit(a):
    sd=np.sqrt(np.maximum(np.diag(a),1e-12))
    return a/sd[:,None]/sd[None,:]


def step(x):
    a=x.astype(float)
    n,T=a.shape
    p=a.mean(1)
    f=a-p[:,None]
    joint=a@a.T/T
    cov=f@f.T/T
    sd=np.maximum(np.sqrt(p*(1-p)),.001)
    z=f/sd[:,None]
    R=unit(cov)
    inv=-unit(np.linalg.inv(R+.04*np.eye(n)))
    np.fill_diagonal(inv,0)
    np.fill_diagonal(R,0)
    low=np.minimum.outer(p,p);high=np.maximum.outer(p,p)
    gap=high-low
    m=low+high
    det=gap**2-4*cov
    root=(m-np.sqrt(np.maximum(0.,det)))/2
    pt=np.triu_indices(n,1)
    A=[]
    def push(*vals):
        for v in vals:
            A.append(v[pt].astype('f'))
    def both(vec):
        push(np.minimum.outer(vec,vec),np.maximum.outer(vec,vec))
    def context(M):
        for a in [M,abs(M)]:
            b=a@a.T
            push(b,unit(b))
        h=np.maximum(M,0)
        g=np.maximum(-M,0)
        u=h@g.T
        push(h@h.T,g@g.T,np.minimum(u,u.T),np.maximum(u,u.T))
    push(R,inv,cov,joint,m,gap,low,high,root,det,
         joint/(low+.001),joint/(high+.001),joint/(low*high+.0001),
         joint*(1-m+joint)/((low-joint)*(high-joint)+1e-5))
    # Correlation after regularized regression on all other sites.
    W=(R+np.eye(n))
    for reg in [.45,2.]:
        H=-unit(np.linalg.inv(W+reg*np.eye(n)))
        np.fill_diagonal(H,0)
        push(H)
    for u in [R,inv]:
        context(u)
        both(np.sqrt((u*u).sum(1)))
        for y in [u,-u,abs(u)]:
            order=np.argsort(np.argsort(-y,axis=1),axis=1)
            push(np.minimum(order,order.T),np.maximum(order,order.T))
            both(y.max(1))
            both(np.partition(y,-5,axis=1)[:,-5])
        both((u@p))
    g=np.maximum(-inv,0)**2
    g/=np.maximum(g.sum(1)[:,None],1e-8)
    context(g)
    s=z.sum(0)
    count=a.sum(0)
    for h in [s,count]:
        h=(h-h.mean())/max(.001,h.std())
        push((z*h)@z.T/T,(z*h*h)@z.T/T)
        both(z@h/T)
    np.fill_diagonal(root,2)
    for k in [0,2,5]:
        t=np.partition(root,k,axis=1)[:,k]
        both(t)
        push(root-np.minimum.outer(t,t),root-np.maximum.outer(t,t))
    for b0 in [.01,.02,.03]:
        push((joint-b0*(m-b0))/np.maximum((low-b0)*(high-b0),.001))
    return np.column_stack(A)


def labels(c):
    i,j=np.triu_indices(len(c),1)
    return ((c[i]-c[j])**2).sum(1)


def square(v,n):
    r=np.zeros((n,n),dtype=float)
    i,j=np.triu_indices(n,1)
    r[i,j]=v
    r[j,i]=v
    return r
