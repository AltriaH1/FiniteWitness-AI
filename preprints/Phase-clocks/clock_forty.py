"""Integer verification of an all-cut gap for the 41-point table.
Run with assertions. An LP is optional and only proposes multipliers or
splits when --design is used. The default requires no external library.
"""
from functools import lru_cache
from fractions import Fraction as F
import json,argparse
from pathlib import Path

Q=41
S=10**9

@lru_cache(None)
def structure(a,b):
    import numpy as np
    q=a+b+1
    m=q+1
    I,J=np.indices((a+1,b+1)).reshape(2,-1)
    k=I+J
    J+=a+1
    n=len(k)
    v=m+n
    z=np.arange(m,m+n)
    ijk=np.stack([I,J,z],axis=1)
    rows=np.concatenate([np.repeat(np.arange(4*n),3),4*n+k,4*n+q+k,4*n+np.arange(2*q)])
    cols=np.concatenate([np.tile(ijk.ravel(),4),z,z,np.full(2*q,v)])
    return I,J,k,rows,cols

def dual(a,b,L,U,target):
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    q=a+b+1
    I,J,k,rows,cols=structure(a,b)
    n=len(k)
    m=q+1
    v=m+n
    def mcc(x,y,t):
        return t*np.column_stack((y[J],x[I],np.full(n,-1))).ravel(), t*x[I]*y[J]
    x,y=np.array(L)/S,np.array(U)/S
    data=[mcc(x,x,1),mcc(y,y,1),mcc(x,y,-1),mcc(y,x,-1)]
    V,D=zip(*data)
    A=coo_matrix((np.concatenate((*V,np.ones(n),-np.ones(n),-np.ones(2*q))),(rows,cols)),shape=(4*n+2*q,v+1)).tocsr()
    B=np.concatenate((*D,np.ones(q),-np.ones(q)))
    bounds=np.stack([np.r_[x,x[I]*x[J],0.],np.r_[y,y[I]*y[J],np.inf]],axis=1)
    c=np.zeros(v+1);c[-1]=1
    res=linprog(c,A,B,bounds=bounds,method="highs-ds")
    if not res.success:raise ValueError(res.message)
    w=-res.ineqlin.marginals
    t=w[4*n:4*n+q]-w[4*n+q:]
    # l2 bound on the deviation vector implies bound on each linear score
    value=res.fun/np.linalg.norm(t-t.mean()) if res.fun>0 else 0.
    if value>target+1e-8:
        return w, value
    h=res.x
    err=np.abs(h[I]*h[J]-h[m:v])
    weight=np.bincount(I,err,minlength=m)+np.bincount(J,err,minlength=m)
    use=np.argmax(weight)
    if weight[use]<1.e-10:return None,-1
    return use,value


def bound(a,b,L,U,card,tol):
    """Sum t_k (c_k-1) plus nonpositive planes, in units of 1/S^2.
    Use separate interval minima for all linear and bilinear terms."""
    q=a+b+1
    n=(a+1)*(b+1)
    coeff=[0]*(q+1)
    prod=[0]*n
    t=[0]*q
    c=0
    for ix,w in card:
        assert type(ix)==type(w)==int and 0<=ix<4*n+2*q and w>0
        if ix>=4*n:
            part,k=divmod(ix-4*n,q)
            t[k]+=w if not part else -w
            continue
        side,j=divmod(ix,n)
        r,h=divmod(j,b+1)
        s=h+a+1
        u=[L,U,L,U][side][r]
        v=[L,U,U,L][side][s]
        z=w if side<2 else -w
        # z (v X + u Y - X Y - u v) <= 0 for all admissible X,Y.
        coeff[r]+=z*v
        coeff[s]+=z*u
        prod[j]-=z
        c-=z*u*v
    c-=S*S*sum(t)
    for k,v in enumerate(coeff):c+=v*(L if v>=0 else U)[k]
    for j,v in enumerate(prod):
        r,h=divmod(j,b+1)
        v+=t[r+h]
        A=L if v>=0 else U
        c+=v*A[r]*A[a+1+h]
    # Since sum(c_k-1)=0 subtract the average of t before using Cauchy.
    norm=q*sum(x*x for x in t)-sum(t)**2
    assert c>0 and q*c*c>norm*tol**2*S**2
    return F(q*c*c,norm*S**4) if norm else F(1)

def profile(a,b,tol,script):
    assert a+b==Q-1 and a in range(2,Q//2+1,2) and 0<tol<S
    bot=(S-tol)*S;top=(S+tol)*S
    front=[[(i,a+1+k-i) for i in range(max(k-b,0),min(k,a)+1)] for k in range(a+b+1)]
    def shrink(L,U):
        for rep in range(12):
            changed=False
            for row in rows:
                lo=sum(L[i]*L[j] for i,j in row)
                hi=sum(U[i]*U[j] for i,j in row)
                if lo>top or hi<bot:return False
                for i,j in row:
                    ph=top-lo+L[i]*L[j]
                    pl=bot-hi+U[i]*U[j]
                    if ph<0:return False
                    for v,w in ((i,j),(j,i)):
                        # Outward bounds. Real values times S need not
                        # be integers. Round upper up and lower down.
                        if L[w]:
                            high=(ph+L[w]-1)//L[w]
                            assert (high-1)*L[w]<ph<=high*L[w]
                            if high<U[v]:
                                U[v]=high
                                if U[v]<L[v]:return False
                                changed=True
                        if pl>0:
                            if U[v]*U[w]<pl:return False
                            low=pl//U[w]
                            assert low*U[w]<=pl<(low+1)*U[w]
                            if low>L[v]:
                                L[v]=low
                                changed=True
            if not changed:break
        return True
    order=[0,a+b,a,b]+sum(([i,a+b-i] for i in range(1,(a+b)//2+1)),[])
    rows=[front[k] for k in dict.fromkeys(order)]
    L=[S]+[0]*a+[S-tol]+[0]*b
    U=[S]+[(top+S-tol-1)//(S-tol)]*a+[S+tol]*(1+b)
    assert U[1]*(S-tol)>=top
    U[a]=S
    stack=[(L,U,0)]
    proof=[]
    source=None if script is None else iter(script)
    rejected=0
    sharp=F(1)
    while stack:
        L,U,d=stack.pop()
        assert d<200
        if not shrink(L,U):
            rejected+=1
            continue
        elif source is not None:tag=next(source)
        else:
            import numpy as np
            k=next((i for i in range(1,a) if L[i]<S//2<U[i]),None)
            if k is not None and d<2:tag=[k,S//2]
            else:
                k,result=dual(a,b,L,U,tol/S)
                assert result>=0
                if isinstance(k,np.ndarray):
                    for scale in (10**5,10**7,10**10):
                        v=[[i,round(scale*float(w))] for i,w in enumerate(k) if round(scale*float(w))>0]
                        try:bound(a,b,L,U,v,tol)
                        except AssertionError:continue
                        tag=v
                        break
                    else:raise AssertionError('failed rounding')
                else:
                    k=int(k)
                    mid=S//2 if L[k]+S//5<S//2<U[k]-S//5 else (L[k]+U[k])//2
                    tag=[k,mid]
        assert type(tag)==list and tag
        proof.append(tag)
        if type(tag[0])==int:
            k,mid=tag
            assert 0<=k<Q+1 and type(mid)==int and L[k]<mid<U[k]
            high=U.copy();high[k]=mid
            low=L.copy();low[k]=mid
            stack.extend(((low,U,d+1),(L,high,d+1)))
        else:
            sharp=min(sharp,bound(a,b,L,U,tag,tol))
    assert source is None or next(source,'end')=='end'
    return proof,rejected,sharp

def process(doc):
    tol=doc['tolerance']
    assert type(tol)==int and tol==39000000
    if not __debug__:raise RuntimeError('Assertions required')
    H=F(tol**2,Q*S*S)
    assert H<F(1,Q**2-1)
    # For 9 orbit states, H <= 4(1+2 sqrt(H))*sum(error).
    assert 4*H<F(18,1000)**2 and H>36*F(1018,1000)*F(1,10**6)
    assert set(doc)=={'tolerance'}|{str(a) for a in range(2,21,2)}
    n=0;nd=0;count=0
    for a in range(2,21,2):
        tags=doc[str(a)]
        assert type(tags)==list
        proof,r,h=profile(a,40-a,tol,tags)
        assert tags==proof and h>Q*H
        n+=len(tags)+r
        nd+=r
        count+=sum(type(t[0])==list for t in tags)
    print('nodes, pruned, linear leaves',n,nd,count)
    assert (n+10)==2*(nd+count)
    print('H strictly larger than',H,float(H))
    return n,nd,count

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--file',type=Path,default=Path('clock_forty.json'))
    p.add_argument('--design',action='store_true')
    z=p.parse_args()
    if z.design:
        tol=39000000
        doc={'tolerance':tol}
        for a in range(2,21,2):
            tags,r,h=profile(a,40-a,tol,None)
            print(a,len(tags),r,float(h),flush=True)
            doc[str(a)]=tags
        process(doc)
        b=(json.dumps(doc,separators=(',',':'))+'\n').encode()
        print('bytes',len(b))
        z.file.write_bytes(b)
    process(json.loads(z.file.read_bytes()))
