"""Independent checks for the partition distance law.
Check admissible sizes and integer Jacobian determinants by enumeration.
Then test explicit phase measurements for the scaled family.
Python 3.12. The exact combinatorial checks need only the standard library.
"""
from math import prod,pi
from fractions import Fraction as F
from itertools import product
import argparse

def det(A):
    # Integer elimination by the Bareiss identity. Work on a copy.
    A=[list(y) for y in A]
    old=1
    for i in range(len(A)):
        w=next(r for r in range(i,len(A)) if A[r][i])
        A[w],A[i]=A[i],A[w]
        new=A[i][i]
        for j in range(i+1,len(A)):
            for k in range(i+1,len(A)):
                num=A[j][k]*new-A[i][k]*A[j][i]
                assert num%old==0
                A[j][k]=num//old
        old=new
    return abs(old)

def splits(q):
    # Complete enumeration of integer digit tilings. The next
    # missing sum must itself be an exponent in an individual factor.
    def go(lists,seen):
        if len(seen)==q:
            yield lists
            return
        v=min(set(range(q))-seen)
        for i in range(len(lists)+1):
            A=lists if i<len(lists) else lists+((0,),)
            if prod(len(u)+(j==i) for j,u in enumerate(A))>q:continue
            C=[sum(h)+v for h in product(*(u for j,u in enumerate(A) if j!=i))]
            if max(C)<q and not seen.intersection(C):
                B=A[:i]+(A[i]+(v,),)+A[i+1:]
                yield from go(B,seen.union(C))
    yield from go((),set([0]))

def groups(q,w=1,previous=-1,top=-1):
    # Consolidate adjacent digits assigned to the same block.
    if q==1:
        yield ()
        return
    for r in range(2,q+1):
        if q%r:continue
        for tag in range(top+2):
            if tag==previous:continue
            for rest in groups(q//r,r*w,tag,max(top,tag)):
                yield ((tag,r,w),)+rest

def by_digits(assignment):
    n=1+max(k for k,r,h in assignment)
    out=[(0,)]*n
    for i,r,w in assignment:
        out[i]=tuple(sorted(a+w*b for a in out[i] for b in range(r)))
    return tuple(out)

def jacobian(A,path,q):
    # Column j means the coefficient of z^j in a block perturbation
    # with zero constant term. Undo normalization by multiplying
    # by the cardinalities of the other blocks.
    matrix=[];denom=1
    for h,S in enumerate(A):
        V=[sum(v) for v in product(*(u for j,u in enumerate(A) if j!=h))]
        assert len(V)==len(set(V)) and len(V)*len(S)==q
        for j in range(1,max(S)+1):
            matrix.append([int(i-j in V) for i in range(1,q)])
            denom*=len(V)
    assert len(matrix)==q-1
    actual=F(det(matrix),denom)
    expected=F(1)
    for i,(c,r,w) in enumerate(path):
        for e,s,g in path[i+1:]:
            if e!=c:expected/=r**(g*(s-1))
    assert actual==expected
    return actual

def partitions(n):
    def seq(n,lo):
        if n==0:
            yield ()
        for k in range(lo,n+1):
            for v in seq(n-k,k):
                yield (k,)+v
    return seq(n,1)

def distance(n,allowed,m):
    d=min(sum(abs(x-m*y) for x,y in zip(n,(0,)*(len(n)-len(v))+v))
          for v in allowed if len(v)<=len(n))
    assert d%2==0
    return d//2

def exact():
    total=0;tested=0;J=0
    for q in range(2,49):
        laws=set(splits(q))
        paths={by_digits(path):path for path in groups(q)}
        assert set(paths)==laws
        total+=len(laws)
        for A in laws:
            if q<=28 or q in [36,40,41,48]:
                jacobian(A,paths[A],q)
                J+=1
        allowed={tuple(sorted(max(u) for u in A)) for A in laws}
        D=min(max(z) for z in allowed)
        for m in range(1,22//(q-1)+1):
            by_max={}
            for n in partitions(m*(q-1)):
                tested+=1
                d=distance(n,allowed,m)
                h=max(0,m*D-max(n))
                assert h<=d
                by_max[max(n)]=min(d,by_max.get(max(n),10**8))
            best=q*m
            for b in range(1,m*(q-1)+1):
                best=min(best,by_max[b])
                h=max(0,m*D-b)
                if h<m/2:assert best==h
                if h==0:assert best==0
    print('Distinct factorizations, determinants, partitions',total,J,tested)

def scaling():
    import numpy as np
    q=41
    A=[0,2,4,6,8]
    B=[40,30,20,10,-1,-11,-21,-31]
    assert sorted(abs(x-y) for x in A for y in B)==list(range(1,q))
    T=np.array(A+B)
    ideal=np.array([1]*len(A)+[0]*len(B))
    L=np.arange(q)
    F=np.exp(-2j*pi*np.outer(L,L)/q)/np.sqrt(q)
    effect=F[:,A]@F[:,A].conj().T
    for m in (2,3,4,5,10,100,200,500,1000):
        psi=np.exp(-2j*pi*np.outer(m*L,T)/(q*m))/np.sqrt(q)
        v=np.diag(psi.conj().T@effect@psi).real
        assert max(abs(v-ideal))<3.e-13
        psi[-1]*=np.exp(2j*pi*(T-(max(T)+min(T))/2)/(q*m))
        # The altered last phase implements charge 40m-1 with a
        # constant offset in the initial state.
        proj=effect@psi-ideal*psi
        err=max(np.sum(abs(proj)**2,axis=0))
        assert err*m*m<=5*pi**2*71**2/q**4<.08804
        print('scale',m,'m^2 times maximum product error',err*m*m)
    for m in [2,5,20,100,1000]:
        s=.5*np.sin(pi/m)
        exact=s*s/(2*(1+np.sqrt(1-s*s)))
        assert exact>0
        if m==1000:assert abs(m*m*exact-pi**2/16)<3.e-6

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--phase',action='store_true')
    z=ap.parse_args()
    exact()
    if z.phase:scaling()
