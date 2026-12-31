"""Exact graph and uniform examples with one or several responses.
Python 3.10+. No third-party dependencies. Every calculation uses integers.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
from clique_build import Block, prefix, vertex, mask
from clique_states import Weighted
from clique_check import table
from clique_audit import validate

def frequency(V,E):
    """Independence polynomial by splitting a most frequent vertex.
    E is a tuple of masks, V is the vertex mask. No decomposition given.
    """
    while True:
        forced=0
        for e in E:
            if e==0:return [0]*(1+V.bit_count())
            if not e&(e-1):forced|=e
        if forced==0:break
        z=frequency(V^forced,tuple(e for e in E if not e&forced))
        return z+[0]*forced.bit_count()
    n=V.bit_count()
    if not E:return [comb(n,i) for i in range(n+1)]
    f=Counter()
    for e in E:
        while e:
            x=e&-e
            f[x]+=1
            e-=x
    x=max(f,key=f.get)
    absent=frequency(V^x,tuple(e for e in E if not e&x))
    present=frequency(V^x,tuple(e&~x for e in E))
    return [a+b for a,b in zip(absent+[0],[0]+present)]

def binomial(n):
    return [comb(n,j) for j in range(n+1)]

def evaluate(p,a,b=1):
    """Return b^n I(a/b)."""
    return sum(c*a**j*b**(len(p)-1-j) for j,c in enumerate(p))

def responses(p):
    linear=evaluate(p,2)
    recip=evaluate(p,1,2)
    diff=sum(c*j*2**(j-1) for j,c in enumerate(p) if j)
    # Exact value at 2 + sqrt(2), represented as d+e*sqrt(2).
    d=e=0
    for c in reversed(p):d,e=c+2*d+2*e,d+2*e
    return (sum(p),linear,recip,(linear,recip),(linear,diff),(d,e),tuple(p))

def small_graphs(n):
    """Complete enumeration, via truth tables for all pairs of vertices."""
    masks=[]
    for i,j in combinations(range(n),2):
        E=(1<<i)+(1<<j)
        masks.append(sum(1<<s for s in range(1<<n) if s&E!=E))
    sizes=[sum(1<<s for s in range(1<<n) if s.bit_count()==i) for i in range(n+1)]
    h=Counter()
    def visit(k,S):
        if k==len(masks):
            h[tuple((S&R).bit_count() for R in sizes)]+=1
        else:
            visit(k+1,S)
            visit(k+1,S&masks[k])
    visit(0,mask(1<<n))
    assert sum(h.values())==1<<comb(n,2)
    return h

def tiny():
    out=[]
    for n in range(2,8):
        h=small_graphs(n)
        values=[len(set(t)) for t in zip(*(responses(p) for p in h))]
        assert values[-1]==len(h)
        print('n',n,'responses',values,flush=True)
        out.append([n,sum(h.values())]+values)
    table('responses','n labelled at_one at_two at_half two_and_half two_and_slope quadratic full',out)

def shift(p,k):
    """First k Taylor coefficients of p(-1+u)."""
    return [sum(x*comb(i,j)*(-1)**(i-j) for i,x in enumerate(p) if i>=j)
            for j in range(k)]

def remainder(p,Phi,k):
    """Canonical digits in Z[u]/(Phi(-1+u),u^k)."""
    a=shift(p,k)
    h=shift(Phi,len(Phi))
    if h[0]<0:h=[-x for x in h]
    for i in range(k):
        y=a[i]//h[0]
        for j,b in enumerate(h):
            if i+j<k:a[i+j]-=y*b
    assert all(0<=x<h[0] for x in a)
    return tuple(a)

def gadgets(A,seed,ell,L,n=None):
    """Generate all programs with A-1 selector copies per digit."""
    b=Block(seed,ell,L)
    s=(A-1)*(seed+L)+b.p
    m=b.raw+b.p+2 if n is None else n-s
    assert m>=b.raw and m>=b.p+1
    k=b.high
    for choice in product(range(A),repeat=k):
        adj=prefix(m)
        for j in range(seed):
            for c in range(A-1):
                vertex(adj,mask(j+int(c<choice[j])))
        part=Weighted(b,A-1)
        for i,v in enumerate(choice[seed:]):part.add(i//L,i%L,v)
        part.write(adj)
        assert len(adj)==m+s
        validate(adj)
        forbidden=tuple((1<<i)|(1<<j) for i,r in enumerate(adj) for j in range(i) if not r>>j&1)
        yield len(adj),forbidden

def jets(pairs,A,k,rank,out):
    seen={name:(set(),set()) for name,_,_ in CASES[A]}
    count=0
    for n,E in pairs:
        assert all(e.bit_count()==rank and e<1<<n for e in E)
        p=frequency(mask(n),E)
        assert p[0]==1 and len(p)==n+1
        val=responses(p)
        for name,Phi,i in CASES[A]:
            assert abs(evaluate(Phi,-1))==A
            doses,residues=seen[name]
            doses.add(val[i])
            residues.add(remainder(p,Phi,k))
        count+=1
    for name,(doses,residues) in seen.items():
        assert len(doses)==len(residues)==count==A**k
        out.append([rank,n,A,k,name,len(doses),len(residues)])
        print(rank,n,A,k,name,len(doses),flush=True)

def flags(A,z):
    """Suspend a high graph to make J, then add a second flag.
    Low graph G shares the original sites. Use every pair of inputs.
    """
    high=list(gadgets(A,0,0,2))
    d=high[0][0]+z
    low=list(gadgets(A,0,0,z,d))
    c=1<<(d-z)
    f=1<<(d+1)
    def gap(i):
        return i if i<d-z else i+1
    common=tuple(f|c|(1<<gap(i)) for i in range(d))
    for (h,H),(l,G) in product(high,low):
        assert h==d-z and l==d and H and G
        U=tuple(c|e for e in H)
        W=tuple(f|(e&(c-1))|((e&~(c-1))<<1) for e in G)
        yield d+2,U+common+W

CASES={2:[('one',[-1,1],0)],3:[('two',[-2,1],1),('half',[-1,2],2)],
       7:[('quadratic',[2,-4,1],5)],
       9:[('pair',[2,-5,2],3),('slope',[4,-4,1],4)]}

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    out=[]
    for A in (2,3,7,9):
        shape={2:(2,2,2),3:(2,2,1),7:(2,1,1),9:(2,1,1)}[A]
        k=shape[0]+(shape[2]<<shape[1])
        jets(gadgets(A,*shape),A,k,2,out)
        z=2 if A<=3 else 1
        jets(flags(A,z),A,2+z,3,out)
    table('jets','rank n alphabet digits observable vectors residues',out)
    tiny()
    print('OK')

if __name__=='__main__':main()
