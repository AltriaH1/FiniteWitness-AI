"""Independent finite checks via support sizes, using only integer arithmetic.
Run after depth_certificate.py --save or with the distributed table.
No import of the coefficient test or generation of Taylor exponents.
"""
import csv
from math import comb
from pathlib import Path

def supported(a,d):
    # After stage i the polynomial is sum_{j<=i} a_j X^j (1-X)^(i-j).
    # Larger j are not needed. In degree >d the omitted terms are nonnegative.
    p=[a[0]]
    for i in range(1,d+1):
        p=[p[0]]+[u-v for u,v in zip(p[1:],p)]+[a[i]-p[-1]]
    return p

def partitions(n,cap):
    if n==0:yield ()
    for m in range(1,min(n,cap)+1):
        for tail in partitions(n-m,m):yield (m,)+tail

def hitall(sizes):
    a=[1]
    for n in sizes:
        b=[0]*(len(a)+n)
        for k in range(1,n+1):
            v=comb(n,k)
            for j,u in enumerate(a):
                b[j+k]+=u*v
        a=b
    return a

def products():
    checked=0
    for N in range(1,21):
        for sizes in partitions(N,N):
            a=hitall(sizes)
            d=(N+len(sizes))//2
            assert min(supported(a,d))>=0
            assert d==N or min(supported(a,d+1))<0
            checked+=1
    print(checked,'disjoint partitions through 20 variables')

def diagonal():
    tab=Path(__file__).with_name('Depth-finite.csv')
    count=0
    with tab.open(encoding='ascii',newline='') as src:
        for i,row in enumerate(csv.DictReader(src),start=2):
            r={k:int(v) for k,v in row.items()}
            n=r['n']
            assert n==i
            N=2*i-1
            # A forbidden support must contain every compulsory variable
            # and at least one ordinary variable. Count the rest.
            a=[comb(N,j)-(comb(n,j-n+1) if j>=n else 0) for j in range(N+1)]
            bud=(183*n+999)//1000
            assert r['ceil_cn']==bud
            state=[]
            for j,tag in enumerate(['below','middle','above']):
                d=N-bud+1-j
                p=supported(a,d)
                state.append(min(p)>=0)
                # Also check the most negative odd coefficient where applicable.
                if d>=n and d<N:
                    v,k=min((p[u],u-n+1) for u in range(n,d+1,2))
                    assert (v,k)==(r[tag],r['k'+str(j)])
                elif d==N:
                    assert p[n]==r[tag]==-n
                count+=len(p)
            assert state[2] and not state[0]
            assert r['budget']==bud+(not state[1])==N-r['depth']
    assert i==199
    print(i-1,'diagonal rows with',count,'support-transform coefficients')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    diagonal()
    products()
