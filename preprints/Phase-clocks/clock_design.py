"""Enumerate 13-setting tables with the 40 absolute gaps used exactly once.
With --audit also enumerate by a second method. Verify the ordering by
integer sine bounds and reject the strictly better unfiltered designs
when a completion of degree at most 21m is required.
Python 3.12 standard library with coherent.py. No experimental data.
"""
from pathlib import Path
from math import isqrt
from fractions import Fraction as Q
from functools import lru_cache
import argparse,json
from coherent import D,PI,mach,cs
q=41
L=40

def validate(A,B):
    assert A==tuple(sorted(set(A))) and len(A)==5 and A[0]==0
    assert B==tuple(sorted(set(B))) and len(B)==8 and B[-1]==40
    assert sorted(abs(x-y) for x in A for y in B)==list(range(1,41))

def generate():
    # Normalize the unique greatest separation by translation and
    # reflection. The smaller class has minimum 0, the larger maximum 40.
    # Fix their other two endpoints and reconstruct in descending order
    # of unused absolute differences.
    def walk(A,B,S):
        if len(S)==40:
            x,y=tuple(sorted(A)),tuple(sorted(B))
            validate(x,y)
            yield x,y
            return
        z=40
        while z in S:z-=1
        # For the largest unused gap, the opposite endpoint of an
        # unchosen label must be an extreme in the other class.
        for sign in (0,1):
            X,Y=(A,B) if not sign else (B,A)
            if len(X)==(8 if sign else 5):continue
            for k in sorted(set([Y[0]+z,Y[1]-z])):
                if k in X or not X[0]<k<X[1]:continue
                row={abs(k-j) for j in Y}
                if len(row)==len(Y) and 0 not in row and not row&S:
                    X.append(k)
                    yield from walk(A,B,S|row)
                    X.pop()
    for a in range(4,74):
        for b in range(a-L,34):
            S={40,abs(b),abs(a-b),abs(a-40)}
            if len(S)==4 and 0 not in S:
                yield from walk([0,a],[b,L],S)

def alternate():
    # Enumerate the entire smaller class by the five distances to 40.
    # Backtrack on the larger class as an exact cover of 40 bits.
    # Retain signed positions. Neither ordering nor endpoint recursion
    # is used to fill interiors.
    full=(1<<40)-1
    def fill(A,B,left,lo):
        if not left:
            x,y=tuple(sorted(A)),tuple(sorted(B))
            validate(x,y)
            yield x,y
            return
        if len(B)>=8:return
        # Use the LEAST missing distance here.
        k=(left&-left).bit_length()
        used=set()
        for i in A:
            for b in (i-k,i+k):
                if not lo<=b<40 or b in used:continue
                used.add(b)
                M=0
                for a in A:
                    z=abs(a-b)
                    if not z or (M&1<<(z-1)):break
                    M|=1<<(z-1)
                else:
                    if (left&M)==M:
                        yield from fill(A,B+(b,),left^M,lo)
    def choose(A,i,left):
        if len(A)==5:
            lo=max(A)-40
            if lo<=33:yield from fill(A,(40,),left,lo)
            return
        for z in range(i,41-(5-len(A))):
            yield from choose(A+(40-z,),z+1,left^(1<<(z-1)))
            if z<=33:yield from choose(A+(40+z,),z+1,left^(1<<(z-1)))
    yield from choose((0,),1,full^(1<<39))

def profile(A,B):
    if len(set(i%q for i in A))!=len(A):A,B=B,A
    assert len(set(i%q for i in A))==len(A)
    solo=[]
    for j in B:
        n=sum(k%q==j%q for k in B)
        assert 1<=n<=2
        if n==1:solo.append(j)
    def terms(i,K):
        return tuple(sorted(min((i-j)%q,(j-i)%q) for j in K))
    return tuple(sorted([terms(i,solo) for i in A if solo]+[terms(j,A) for j in B]))

@lru_cache(None)
def norm(t):
    # sin^2(pi k/q)=(1-cos(2 pi k/q))/2. Use 10^18 units.
    v=sum(D-cs(q,4*k) for k in t)
    x=isqrt((v-len(t))*D//2)
    y=isqrt((v+len(t))*D//2)+1
    assert 0<x and 2*x*x<=(v-len(t))*D and 2*y*y>(v+len(t))*D
    return x,y

def bounds(profile):
    a,b=map(sum,zip(*(norm(t) for t in profile)))
    return (PI*D/(2*b))**2,((PI+Q(1,10**30))*D/(2*a))**2

def candidates(audit=False):
    mach()
    designs=list(generate())
    assert len(designs)==len(set(designs))==735
    if audit:
        verify=set(alternate())
        assert set(designs)==verify
    out=[]
    for A,B in designs:
        sig=profile(A,B)
        x,y=bounds(sig)
        out.append((x,y,sig,A,B))
    out.sort(reverse=True)
    for i in (0,19):
        u=out[i]
        end=i+8
        assert all(w[2]==u[2] for w in out[i:end])
        assert u[0]>max(y[1] for y in out[end:])
        if i:assert min(y[0] for y in out[:i])>u[1]
        print('position',i+1,'to',end,'K squared',float(u[0]),float(u[1]))
    assert out[19][2]==profile((0,2,4,6,8),(-31,-21,-11,-1,10,20,30,40))
    return out

def dual(item):
    # A signed probability g in [-1,1] has real trigonometric
    # coefficients bounded in magnitude by 2. Every deterministic
    # grid value has derivative zero. Compare a combination of these
    # constraints to a combination of values at auxiliary grid points.
    A,B,z,v=item
    assert all(type(i)==int and 0<=i<41 for i in A+B)
    assert not set(A)&set(B)
    n=len(A+B)
    assert len(z)==2*n and all(type(i)==int for i in z)
    assert all(type(i)==type(w)==int and 0<=i<328 for i,w in v)
    diff=(sum(z[:len(A)])-sum(z[len(A):n])-sum(abs(w) for i,w in v))
    obs=list(zip([8*j for j in A+B],z[:n]))+[(i,-w) for i,w in v]
    der=list(zip([8*j for j in A+B],z[n:]))
    total=21*D*abs(sum(w for i,w in obs))
    for k in range(1,22):
        for mode in (0,1):
            # cos(x) and sin(x)=cos(x-pi/2). Differentiate via
            # an additional shift of pi/2. Derivatives scaled by 1/21.
            parts=[(4*k*i-mode*328,21*w) for i,w in obs]
            parts+=[(4*k*i+(1-mode)*328,k*w) for i,w in der]
            value=sum(w*cs(328,h) for h,w in parts)
            total+=abs(value)+sum(abs(w) for h,w in parts)
    assert 21*D*diff>2*total
    return Q(21*D*diff-2*total,21*D*10**9)

def prove(audit=False):
    u=candidates(audit)
    cards=json.loads(Path('clock_forbid.json').read_bytes())
    margin=min(dual(x) for x in cards)
    eliminated=set()
    for i,(_,_,_,A,B) in enumerate(u):
        T={v%41 for v in B}
        if any(set(y)<=set(A) and set(z)<=T for y,z,*_ in cards):eliminated.add(i)
    assert set(range(19))<=eliminated
    assert margin>Q(17,1000)
    assert Q(17685393,10**9)<u[0][0]<u[0][1]<Q(17685394,10**9)
    assert Q(16831110,10**9)<u[19][0]<u[19][1]<Q(16831111,10**9)
    left=set()
    for i in set(range(19,27))-eliminated:
        A,B=u[i][-2:]
        assert A==(0,2,4,6,8)
        X=tuple(j for j in B if j>=0)
        assert tuple(j-41 for j in X)+X==B
        left.add(X)
    assert left=={(10,20,30,40),(10,19,20,40),(10,19,29,40),(10,29,30,40)}
    print('tables',len(u),'obstructions',len(cards),'minimum margin',float(margin))
    print('stronger cases ruled out',19,'surviving tied cases',8-len(eliminated&set(range(19,27))))
    return u,eliminated
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--audit',action='store_true')
    prove(p.parse_args().audit)
