"""An independent test of the low-degree phase effects.
Only Python's standard library. No trigonometric library values are trusted.
Isolate every cosine root by signs of a Chebyshev polynomial, then bound
sines by integer square roots. Compute the high coefficients as upper
diagonals in the charge basis. Use a power bound on the effect and
induced column sums, as alternatives to minors and row sums.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt,cos,pi
import json,argparse
from pathlib import Path

S=10**32
T=10**14

@lru_cache(None)
def roots(q):
    n=(q-1)//2
    assert n>=2 and q==2*n+1
    def value(x):
        # cos(k alpha) as a polynomial of x/S, then the Dirichlet kernel.
        t,u=1,x
        h=S+2*x
        for j in range(2,n+1):
            t,u=u,2*x*u-S*S*t
            h=S*h+2*u
        return h
    c=[S]+[0]*(q-1)
    s=[0]*q
    prev=S
    for k in range(1,n+1):
        # Only the initial proposal uses floating point.
        mid=round(S*cos(2*pi*k/q))
        lo=mid-S//10**9;hi=mid+S//10**9
        assert -S<lo<hi<prev and value(lo)*value(hi)<0
        while hi-lo>1:
            m=(lo+hi)//2
            z=value(m)
            if z==0:lo=hi=m
            elif z*value(lo)<0:hi=m
            else:lo=m
        prev=lo
        c[k]=c[q-k]=lo
        a=isqrt(S*S-max(hi*hi,lo*lo))
        b=isqrt(S*S-min(hi*hi,lo*lo))+1
        if lo<=0<=hi:b=S
        assert b-a<=100
        s[k]=a;s[q-k]=-a
    # n disjoint brackets for n roots, enumerated in decreasing order.
    return c,s

def power_test(values,m,res):
    # Bound ||2W-I|| by repeated squaring. Each X/S approximates the
    # current power entrywise to err/S, always rounded down.
    X=[[0]*m for _ in range(m)]
    it=iter(values)
    for i in range(m):
        for j in range(i,m):
            X[i][j]=X[j][i]=(2*next(it)-(i==j)*T)*(S//T)
    assert next(it,None) is None and 0<2*res<T
    err=0; power=1
    while True:
        v=sum((abs(t)+err)**2 for row in X for t in row)
        if v*T**(2*power)<S*S*(T-2*res)**(2*power):return power
        assert power<1024
        mx=max(abs(t) for row in X for t in row)
        err=(m*(2*mx+err)*err)//S+2
        X=[[sum(a*b for a,b in zip(row,col))//S for row in X] for col in X]
        power*=2

def mat(doc):
    q=doc['q'];n=q//2
    y=doc['yes'];z=doc['no']
    assert set(y).isdisjoint(z)
    assert len(y+z)==len(set(y+z))
    assert set(y+z)<=set(range(q))
    assert {(i-j)%q for i in y+z for j in y+z if (i in y)!=(j in y)}==set(range(1,q))
    cols=[i for i in range(q) if i not in y+z]
    assert doc['d']==n+1
    # H_{ab} = sum_{ij} exp[-2pi i ((a-n)i-(b-n)j)/q] E_{ij}.
    # Read the diagonals a=b+k. Keep both orderings, without assuming
    # any cancellation between their coefficients.
    def component(i,j,k,root):
        return sum(root[((b-n)*j-(b+k-n)*i)%q] for b in range(q-k))
    equations=[]
    for k in range(n+2,q):
        for root in roots(q):
            row=[]
            for i in cols:
                for j in cols:
                    if j<i:continue
                    u=component(i,j,k,root)
                    if i<j:u+=component(j,i,k,root)
                    row.append(u)
            rhs=-sum(component(i,i,k,root) for i in y)
            equations.append((row,rhs))
    return len(cols),equations

def test(doc):
    m,eq=mat(doc)
    x=doc['effect']
    h=len(eq)
    q=doc['q']
    assert len(x)==m*(m+1)//2 and all(type(u)==int for u in x)
    k=power_test(x,m,doc['reserve'])
    R=doc['inverse'];p=doc['columns']
    assert len(p)==len(set(p))==len(R)==h
    assert all(isinstance(i,int) and 0<=i<len(x) for i in p)
    assert all(len(v)==h and all(type(t)==int for t in v) for v in R)
    # Each coordinate of each exponent has uncertainty at most 100/S.
    unit=100*q
    w=Q(sum(abs(sum(a*b for a,b in zip(row,x))-t*T)
             +unit*(2*sum(map(abs,x))+len(doc['yes'])*T) for row,t in eq),S*T)
    r=0;s=0
    for j,col in enumerate(zip(*R)):
        one=sum(map(abs,col))
        s=max(s,Q(one,T))
        dist=sum(abs(sum(row[l]*v for l,v in zip(p,col))-(i==j)*T*S)+2*unit*one
                 for i,(row,t) in enumerate(eq))
        r=max(r,Q(dist,T*S))
    assert 0<=r<1
    # Infinity row norm of the symmetric correction <= l1 of its upper triangle.
    shift=s*w/(1-r)
    assert shift<Q(doc['reserve'],T)
    print(q,'power',k,'column defect',float(r),'change',float(shift))
    return shift

def controls(doc):
    q=doc['q']
    A=doc['yes'];B=doc['no']
    assert q==41 and A==[0,2,4,6,8] and B==[40,30,20,10]
    for omit in A+B:
        sep={min((i-j)%q,(j-i)%q) for i in A if i!=omit for j in B if j!=omit}
        miss=sorted(set(range(1,q//2+1))-sep)
        assert len(miss)==(len(B) if omit in A else len(A))
        # Density (1-cos(2pi tj/q))/q is nonnegative, zero at j=0.
        # Its Fourier transform follows by orthogonality, here rechecked
        # as a formal cyclic phase sum for each required separation.
        for t in miss:
            for k in sep|{0}:
                r=[0]*q
                for j in range(q):
                    r[k*j%q]+=2
                    r[(k+t)*j%q]-=1
                    r[(k-t)*j%q]-=1
                r[0]-=2*q*(k==0)
                assert len(set(r))==1
    print('Nine deletion controls verified.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--file',type=Path,default=Path('coherent.json'))
    docs=json.loads(ap.parse_args().file.read_bytes())
    assert [d['q'] for d in docs]==[5,7,9,11,13,15,17,19,23,29,31,37,41]
    for d in docs:test(d)
    controls(docs[-1])
