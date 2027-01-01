"""Upper bounds for sparse and unrestricted states at scaled angle 43/20.
All positivity tests use integers. See Spin-three.md for the matrix proof.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm
from functools import lru_cache
from itertools import combinations
from spin_three import add, mul, val, B

def rise(a,j,i):
    # Move one step j -> i while the other index stays at a.
    return [i-j,-(i-j)*max(i,j)**2] if abs(i-a)<abs(j-a) else [i-j]

def step(p):
    out={}
    for (i,j),v in p.items():
        for e in (-1,1):
            for k,z in [((i+e,j),rise(j,i,i+e)),((i,j+e),rise(i,j,j+e))]:
                out[k]=add(out.get(k,[]),mul(v,z))
    return out

def series(x,d):
    # Write entries as polynomial times the product of links between sites.
    assert d>=2 and d%2==0
    p={(-1,0):[-2],(0,-1):[-2]}
    t={(i,i):[1 if i>=0 else -1] for i in range(-d,d)}
    for r in range(2,d+1):
        p=step(p)
        if r%2==0:
            for k,w in p.items():
                assert w==p[k[1],k[0]]
                t[k]=add(t.get(k,[]),w,2*(x/2)**r/factorial(r))
    for i,j in t:
        assert (i-j)%2==0 and -d<=i<d and -d<=j<d
    error=2*(2*x)**(d+2)/factorial(d+2)
    return t,error

@lru_cache(None)
def gauge(i,j):
    v=[1]
    for r in range(min(i,j,-1)+1,max(i,j,-1)+1):
        v=mul(v,[1,-r*r])
    return v

def unitbox(p):
    dd=lcm(*(v.denominator for row in p for v in row))
    return [[int(v*dd) for v in row]for row in p]

def positive(a):
    # Fraction-free leading principal minors by symmetric elimination.
    prev=1
    n=len(a)
    for k in range(n):
        x=a[k][k]
        if x<=0:return False
        for i in range(k+1,n):
            for j in range(k+1,i+1):
                t,r=divmod(x*a[i][j]-a[i][k]*a[j][k],prev)
                assert r==0
                a[i][j]=a[j][i]=t
        prev=x
    return True

def bounds(t,err,L,d,coherent,tail=False):
    # L=d and tail=True denotes all L>=d including the bilateral limit.
    assert L<=d and (not tail or L==d)
    x=F(1,L*L)
    tests=0
    for parity in (0,1):
        sites=list(range(-L+parity,L,2))
        q=[[mul(gauge(i,j),t.get((i,j),[0])) for j in sites] for i in sites]
        h=max(len(v)for row in q for v in row)-1
        def points(p):
            return B(p+[0]*(h+1-len(p)),x) if tail else [val(p,x)]
        norms=[points(gauge(i,i)) for i in sites]
        m=[[points(p) for p in row]for row in q]
        n=len(norms[0])
        for s in range(n):
            diag=[v[s]for v in norms]
            assert min(diag)>0
            for size,cap in enumerate(coherent,1):
                thresh=6*cap-3-err
                A=unitbox([[(thresh*diag[i] if i==j else 0)-p[s] for j,p in enumerate(row)]for i,row in enumerate(m)])
                if size==1:
                    ok=all(A[i][i]>0 for i in range(L))
                elif size==2:
                    ok=all(A[i][i]>0 for i in range(L)) and all(A[i][i]*A[j][j]>A[i][j]**2 for i,j in combinations(range(L),2))
                else:ok=positive(A)
                assert ok,(L,parity,s,h,size,cap)
                tests+=1
    return tests

def run():
    x=F(43,20)
    d=20
    t,e=series(x,d)
    print('truncated nonzero slots',len(t),'error in score below',float(e/6))
    count=0
    for l in range(2,d+1):
        a=(693,750,750) if l==2 else (674,735,747) if l==3 else (668,731,745)
        seq=[F(v,1000) for v in a]
        count+=bounds(t,e,l,d,seq,tail=l==d)
    print(count,'exact tests for support one, two and unrestricted')
    print('PASS all L >= 2')

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions.")
    run()
