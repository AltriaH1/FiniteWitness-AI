"""Rank hidden grid cells using only the remaining sensors and their positions."""
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from tw_pairs import unit


def query(d,kind,phase):
    a=np.indices((d,d)).reshape((2,-1)).T
    if kind=='half':
        ok=a.sum(1)%2==phase
    elif kind=='quarter':
        ok=(a[:,0]%2==phase//2)&(a[:,1]%2==phase%2)
    else:
        raise ValueError(kind)
    return a[ok]


def project(x,c,target,d):
    keep=~np.isin(c[:,0]*d+c[:,1],target[:,0]*d+target[:,1])
    order=np.argsort((c[keep,0]*d+c[keep,1]))
    return x[keep][order].copy(),c[keep][order].copy()


def references(c,target,d):
    return np.isin(target[:,0]*d+target[:,1],c[:,0]*d+c[:,1])


def near_features(x,c,target,d):
    assert len(x)==len(c) and not references(c,target,d).any()
    y=x.astype(float)
    p=y.mean(1)
    n,T=y.shape
    J=y@y.T/T
    C=J-np.outer(p,p)
    R=unit(C)
    P=-unit(np.linalg.inv(R+.04*np.eye(n)))
    U=-unit(np.linalg.inv(R+.5*np.eye(n)))
    a=y-p[:,None]
    M=(a*a.sum(0))@a.T/T
    D=((c[:,None]-c)**2).sum(2)
    degree=((D>0)&(D<3)).sum(1)
    r4=((D>=4)&(D<=5))
    b=(D>0)&(D<3)
    cc=(D>=8)&(D<=10)
    margin=np.minimum(c,d-1-c).min(1)
    edges=np.sort(np.minimum(target,d-1-target),axis=1)
    G=[edges[:,0],edges[:,1]]
    A=[]
    B=[]
    # Reduce signed positions to D4-invariant statistics.
    def agg(store,valid,values,what='sum min max'):
        for z in values:
            if 'sum' in what:
                store.append(np.where(valid,z,0).sum(1))
            if 'min' in what:
                store.append(np.where(valid.any(1),np.where(valid,z,np.inf).min(1),0))
            if 'max' in what:
                store.append(np.where(valid.any(1),np.where(valid,z,-np.inf).max(1),0))
    pc=b@p
    pd=r4@p
    pg=np.minimum(.97,np.maximum(.03,p))
    cell=np.full((d+6,d+6),-1,dtype=int)
    cell[c[:,0]+3,c[:,1]+3]=np.arange(len(c))
    by={}
    checker=len(target)>d*d//3
    for radius in (1,2,4,5,8,9,10,13):
        shifts=np.array([(i,j)for i in range(-3,4)for j in range(-3,4)
                         if i*i+j*j==radius])
        nearby=target[:,None,:]+shifts[None,:,:]+3
        ix=cell[nearby[:,:,0],nearby[:,:,1]]
        if (radius%2==0 if checker else radius%4==0):
            continue
        by[radius]=(shifts,ix)
        v=ix>=0
        G.append(v.sum(1))
        if radius<=5:
            agg(G,v,[vec[ix] for vec in (degree,r4.sum(1),margin)])
            agg(A,v,[vec[ix] for vec in (p,p**2,np.log(pg/(1-pg)),pc,pd,p+pc,p/(.1+pd))])
            agg(B,v,[vec[ix] for vec in ((R*r4).sum(1),(P*r4).sum(1),
                 (P*b).sum(1),(R*b).sum(1),(abs(P)*cc).sum(1))])
        else:
            agg(A,v,[p[ix]])
    # Is a pair of opposed visible neighbours more often jointly quiet?
    short=[v for r,v in by.items() if r<=2]
    shifts=np.concatenate([v[0]for v in short])
    ix=np.column_stack([v[1]for v in short])
    u,w=np.triu_indices(len(shifts),1)
    ds=((shifts[u]-shifts[w])**2).sum(1)
    for val in np.unique(ds):
        j,k=ix[:,u[ds==val]],ix[:,w[ds==val]]
        v=(j>=0)&(k>=0)
        G.append(v.sum(1))
        agg(G,v,[degree[j]+degree[k]])
        agg(A,v,[p[j]*p[k],p[j]+p[k],abs(p[j]-p[k])])
        off=np.maximum(0.,1-p[j]-p[k]+J[j,k])
        odds=np.log((J[j,k]+.001)*(off+.001)/((p[j]-J[j,k]+.001)*(p[k]-J[j,k]+.001)))
        agg(B,v,[a[j,k]for a in (J,C,R,P,U,M)]+[odds,off,J[j,k]/(.0004+p[j]*p[k]),abs(P[j,k])])
    # Joint quietness of the inner ring, with and without independence.
    for idx in ([ix] if len(short)==1 else [ix,short[0][1],short[1][1]]):
        valid=idx>=0
        marg=np.where(valid,p[idx],0.)
        empty=np.prod(1.-marg,axis=1)
        counts=np.zeros((len(target),T),dtype=np.int16)
        for j in range(idx.shape[1]):
            counts+=x[idx[:,j]]*valid[:,j,None]
        sing=(counts==1).mean(1)
        prob=(counts==0).mean(1)
        m=counts.mean(1)
        va=((counts-m[:,None])**2).mean(1)
        ind=(marg*(1-marg)).sum(1)
        A.extend([empty,ind])
        B.extend([sing,prob,va,prob-empty,va-ind,(prob+.0001)/(empty+.0001)])
    out=tuple(np.column_stack(z).astype(np.float32) for z in (G,A,B))
    assert all(np.isfinite(z).all()for z in out)
    return out


def data_matrix(blocks,version):
    return np.column_stack(blocks[:version+1])


def classifier(seed=313):
    return HistGradientBoostingClassifier(max_iter=130,learning_rate=.082,l2_regularization=2.0,
          max_leaf_nodes=13,min_samples_leaf=28,random_state=seed,early_stopping=False)
