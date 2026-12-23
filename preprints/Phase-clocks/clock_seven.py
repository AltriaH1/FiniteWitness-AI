"""Lower bound on 7*sum_j p_j^2-1 over every product across a 2|4 cut.

The numerical designer (--design) is optional and untrusted. For each
triangle of three-charge populations a, interpolate an affine test vector
v from the signed integer coordinates at its corners. All checks on b
are linear. A=2*v.(a*b)-|v|^2 is a lower bound on |a*b|^2. For each of
the five point masses b, A is quadratic in a. The six degree-two Bernstein
coefficients give a lower bound on the entire triangle. Reflection reduces
the test to a0<=a2. The other cuts have a negative-root proof in the text.
"""
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
import json,argparse
U=10**10
TARGET=Q(98312,10**7)
BASE=((0,2,0),(0,0,2),(1,0,1))

def cells(T):
    a,b,c=T
    def mid(x,y):return tuple(u+v for u,v in zip(x,y))
    ab,bc,ca=mid(a,b),mid(b,c),mid(c,a)
    return ((mid(a,a),ab,ca),(ab,mid(b,b),bc),(ca,bc,mid(c,c)),(ab,bc,ca))

def bound(T,V):
    # Common denominator n*U^2. Each mixed coefficient is
    # v_i.(a_k*b)+v_k.(a_i*b)-v_i.v_k.
    n=sum(T[0])
    assert all(sum(t)==n and min(t)>=0 for t in T)
    best=None
    for j,x in enumerate(V):
        for k,y in enumerate(V[:j+1]):
            val=sum(u*v for u,v in zip(x,y))*n
            p=min(sum(x[l+m]*T[k][m]+y[l+m]*T[j][m] for m in range(3))*U-val for l in range(5))
            best=p if best is None else min(best,p)
    return Q(7*best,n*U*U)-1

def trial():
    A=[4059207,1881586,4059207]
    B=[3199186,1800814,0,1800814,3199186]
    p=[sum(A[i]*B[k-i] for i in range(3) if 0<=k-i<5) for k in range(7)]
    return Q(7*sum(x*x for x in p),sum(p)**2)-1

def verify(doc):
    if not __debug__:raise RuntimeError('Run with assertions')
    vec=doc['vectors']
    assert all(len(row)==7 and all(type(x)==int for x in row) for row in vec)
    tree=iter(doc['tree'])
    scores=[]
    def descend(T,k):
        tag=next(tree)
        if tag==[]:
            assert k<24
            for child in cells(T):descend(child,k+1)
        else:
            assert len(tag)==3 and all(type(i)==int and 0<=i<len(vec) for i in tag)
            scores.append(bound(T,[vec[j] for j in tag]))
    descend(BASE,0)
    assert next(tree,'done')=='done'
    lower=min(scores)
    upper=trial()
    assert TARGET<=lower<=upper<Q(98313,10**7)
    print('vertices, leaves',len(vec),len(scores))
    print('H enclosure',float(lower),float(upper))
    print('probability radius lower bound',float(lower/24))
    return lower,upper

def design():
    import numpy as np
    from scipy.optimize import nnls
    vec=[];tree=[]
    @lru_cache(None)
    def vertex(a):
        A=np.array([np.convolve([float(u) for u in a],x) for x in np.eye(5)]).T
        u,_=nnls(A,np.ones(7))
        # Closest point in the projected simplex: a cone projection
        # is enough as each column has the same sum.
        y=A@(u/u.sum())
        vec.append(np.rint(U*y).astype('int64').tolist())
        return len(vec)-1
    def search(T,k):
        indices=[vertex(tuple(Q(t,sum(a)) for t in a)) for a in T]
        score=bound(T,[vec[j] for j in indices])
        if score>=TARGET:tree.append(indices)
        else:
            assert k<24,(k,T,float(score))
            tree.append([])
            for C in cells(T):search(C,k+1)
    search(BASE,0)
    return dict(vectors=vec,tree=tree)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--file',type=Path,default=Path('clock_seven.json'))
    p.add_argument('--design',action='store_true')
    z=p.parse_args()
    if z.design:
        doc=design()
        verify(doc)
        z.file.write_bytes((json.dumps(doc,separators=(',',':'))+'\n').encode())
    verify(json.loads(z.file.read_bytes()))
