"""Distance geometry on the square lattice from pair logits."""
import numpy as np
from scipy.special import expit
from scipy.sparse.csgraph import shortest_path
from scipy.optimize import linear_sum_assignment
from tw_pairs import square


def fields(logits,n):
    king,axis,one,two,four,short=[square(logits[k],n) for k in
                               ('king','axis','one','two','four','short')]
    # Axis and diagonal both predict exclusion. Distinguish the distance.
    # Only blend conditional odds near the two possible distances.
    alt=(one-two)
    u=.67*axis+.33*alt
    v=.77*king+.23*np.logaddexp(one,two)
    score1=v-np.logaddexp(0,-u)
    score2=v-np.logaddexp(0,u)
    for x in (score1,score2,v,short,four):
        np.fill_diagonal(x,-100.)
    return v,u,score1,score2,four,short


def distances(pos):
    return np.sqrt(np.maximum(0,((pos[:,None,:]-pos[None,:,:])**2).sum(2)))


def initial(F,side,offset=0):
    v,u,o,d,w,t=F
    n=len(v)
    diag=expit(-u)
    ideal=1+(np.sqrt(2)-1)*diag
    A=expit(1.75*(v-1.65))
    B=expit(1.5*(t-1.75))*expit(1-v)
    q=(A+.38*B)@(A+.38*B)
    H=v+1.55*np.log(.12+q)
    reliable=H>2.8+offset
    cost=ideal*(1+.12*np.logaddexp(0,3-H))
    strong=(t>2.4+offset)&(q>.44)&~reliable
    cost=np.where(strong,(2.08+.20*expit(-w)),cost)
    # A minimum number of low-confidence links to complete the component
    from scipy.sparse.csgraph import minimum_spanning_tree
    score=np.maximum(H,t-1.+np.log(.08+q))
    tree=minimum_spanning_tree(np.exp(-score*.25)).toarray()>0
    cost=np.where(reliable|strong,cost,np.where(tree|tree.T,np.where(H>t-1.,ideal,2.15),np.inf))
    np.fill_diagonal(cost,0.)
    D=shortest_path(cost,directed=False,method='FW')
    # Double centering.
    g=-.5*D**2
    g+=g.mean()-g.mean(0)[None,:]-g.mean(1)[:,None]
    w,e=np.linalg.eigh(g)
    p=e[:,-2:]*np.sqrt(np.maximum(0,w[-2:]))
    p-=p.mean(0)
    p*=np.sqrt((side**2-1)/6/np.mean((p*p).sum(1)))
    return p,D


def elastic(F,p,D,side,steps=18):
    v,u,a,b,f,t=F
    n=len(p)
    # Strong short-distance constraints plus a weak global scaffold.
    shape=1+(np.sqrt(2)-1)*expit(-1.25*u)
    conf=expit(1.60*(v-1.9))
    near=expit(2.0*(t-2.45))*expit(-v-1)
    g=D/np.sqrt(np.mean(D**2))*np.sqrt((side**2-1)/3)
    g=np.minimum(g,np.sqrt(2)*(side-1))
    weak=.0015/(1+(g/6.)**2)
    weight=conf+.19*near+weak
    target=(conf*shape+.19*near*(2.+.236*expit(-f))+weak*g)/weight
    np.fill_diagonal(weight,0)
    for turn in range(steps):
        dist=distances(p)
        # Robust majorization. Reject gross outliers and prevent collapse.
        tau=1.5*.83**turn+.22
        r=weight/np.sqrt(1+((dist-target)/tau)**2)
        rep=(dist<.98)&(dist>0)
        W=r+.6*rep
        B=(r*target+.6*rep)/np.maximum(1e-7,dist)
        L=np.diag(W.sum(1))-W
        q=B.sum(1)[:,None]*p-B@p
        p=np.linalg.solve(L+1./n,q)
    return p


def orient(F,p):
    v,u=F[:2]
    d=(p[:,None,:]-p[None,:,:])
    q=d[:,:,0]+1j*d[:,:,1]
    r=abs(q)
    orient=np.sum((q/np.maximum(1e-9,r))**4*np.tanh(u*.65)*expit(v-1)*np.exp(-((r-1.2)/.72)**2))
    return np.angle(orient)/4


def rotate(p,theta):
    c,s=np.cos(theta),np.sin(theta)
    return p@np.array([[c,-s],[s,c]])


def cells(side):
    return np.indices((side,side)).reshape((2,-1)).T


def hungarian(p,side):
    g=cells(side)
    delta=(g[None,:,:]-(p+(side-1)/2)[:,None,:])
    _,k=linear_sum_assignment((delta*delta).sum(2))
    return g[k]


def snap(F,p,side,steps=8):
    # Integrate estimates of nearest-neighbour displacements.
    v,u=F[:2]
    base=p-p.mean(0)
    n=len(p)
    for t in range(steps):
        x=p[:,None,:]-p[None,:,:]
        # signs and orientation of an axis and a diagonal displacement
        r=np.abs(x)
        s=np.sign(x)
        choose=r[:,:,0]>=r[:,:,1]
        axis=s*np.stack((choose,~choose),axis=2)
        a=np.min(r,axis=2)
        mix=expit(u+5*(.5-a))
        B=mix[:,:,None]*axis+(1-mix)[:,:,None]*s
        err=((x-B)**2).sum(2)
        w=expit(v-.7)/(1+err/(.40*(.72**t)+.04))
        np.fill_diagonal(w,0)
        rhs=(w[:,:,None]*B).sum(1)
        anchor=.036*.71**t+.002
        p=np.linalg.solve(np.diag(w.sum(1)+anchor)-w,rhs+anchor*base)
        p-=p.mean(0)
    return p

def scores(F,alpha=1.8,beta=.60,b2=1.):
    v,u,o,d,f,t=F
    w1=o+alpha
    w2=d+alpha
    w4=beta*(f+2.55)-.28*np.maximum(v,0)
    w5=beta*(t+1.25-.32*np.maximum(0,f+1))-.28*np.maximum(v,0)
    scores=np.stack([w1,w2,w4,w5])*np.array([1,b2,1,1])[:,None,None]
    for a in scores:np.fill_diagonal(a,0)
    return scores
