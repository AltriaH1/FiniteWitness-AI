"""Exact verification of a low-degree response with specified clock readings.
An approximate right inverse is checked by its residual. A Neumann-series
correction enforces the exact equations inside the positive reserve.
The verification has no numerical library dependencies.
"""
from math import factorial
from fractions import Fraction as F
from functools import lru_cache
import json,argparse
from pathlib import Path

D=10**18
T=10**14
PI=F(3141592653589793238462643383279,10**30)
def mach():
    def v(x,n):
        return sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(n))
    assert PI<16*v(5,26)-4*v(239,9)<16*v(5,27)-4*v(239,8)<PI+F(1,10**30)

@lru_cache(None)
def cs(q,k):
    # Cosine of pi*k/(2q), as a signed integer with unit 1/D.
    a=abs((k+2*q)%(4*q)-2*q)
    if a>q:return -cs(q,2*q-a)
    x=PI*a/(2*q)
    c=sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(17))
    z=round(c*D)
    assert abs(F(z,D)-c)+x**34/factorial(34)+F(1,10**30)<F(1,D)
    return z

def definite(Y):
    # Check positive leading minors by fraction-free elimination.
    z=1
    for i in range(len(Y)):
        h=Y[i][i]
        assert h>0
        for j in range(i+1,len(Y)):
            for k in range(i+1,len(Y)):
                v=Y[j][k]*h-Y[j][i]*Y[i][k]
                assert v%z==0
                Y[j][k]=v//z
        z=h

def system(q,d,yes,no):
    n=q//2
    assert type(q)==type(d)==int and q==2*n+1 and n<d<q-1
    assert min(len(yes),len(no))>=1
    assert all(type(j)==int and 0<=j<q for j in yes+no)
    assert len(set(yes+no))==len(yes+no)
    assert {(h*(u-v))%q for u in yes for v in no for h in (1,-1)}==set(range(1,q))
    labels=sorted(set(range(q))-set(yes)-set(no))
    m=len(labels)
    pairs=[(i,j) for i in labels for j in labels if j>=i]
    A=[];b=[]
    for k in range(d+1,q):
        for func in (lambda z:cs(q,4*z),lambda z:cs(q,q+4*z)):
            # Each component of every entry of A has error <=2q/D.
            # The right side component has error <=q*|yes|/D.
            A.append([(1+(i!=j))*sum(func(a*i+(k-a)*j) for a in range(k-n,n+1))
                      for i,j in pairs])
            b.append(-(q-k)*sum(func(k*i) for i in yes))
    return m,A,b

def verify(doc):
    if not __debug__:raise RuntimeError('Assertions required')
    mach()
    q,d,yes,no=[doc[s] for s in ('q','d','yes','no')]
    m,A,b=system(q,d,yes,no)
    x=doc['effect']
    cols=doc['columns']
    R=doc['inverse']
    h=len(A);w=len(A[0])
    assert len(x)==w and len(cols)==len(set(cols))==len(R)==h
    assert all(type(j)==int and 0<=j<w for j in cols)
    assert all(len(y)==h for y in R) and all(type(v)==int for y in R+[x] for v in y)
    reserve=doc['reserve']
    assert type(reserve)==int and reserve>0
    M=[[0]*m for _ in range(m)]
    it=iter(x)
    for i in range(m):
        for j in range(i,m):M[i][j]=M[j][i]=next(it)
    definite([[M[i][j]-reserve*(i==j) for j in range(m)] for i in range(m)])
    definite([[(T-reserve)*(i==j)-M[i][j] for j in range(m)] for i in range(m)])
    # E1 bounds ||I-A R||_infty where R has zero rows off 'cols'.
    exact=max(sum(abs((i==j)*D*T-sum(row[c]*R[l][j] for l,c in enumerate(cols)))
              for j in range(h)) for i,row in enumerate(A))
    e1=F(exact+2*q*sum(abs(v) for row in R for v in row),D*T)
    exact=max(abs(y*T-sum(a*u for a,u in zip(row,x))) for y,row in zip(b,A))
    e2=F(exact+q*len(yes)*T+2*q*sum(map(abs,x)),D*T)
    scale=F(max(sum(map(abs,row)) for row in R),T)
    assert 0<=e1<1
    shift=m*scale*e2/(1-e1)
    assert shift<F(reserve,T)
    return dict(q=q,degree_at_most=d,free=m,reserve=float(F(reserve,T)),
            inverse_residual=float(e1),response_residual=float(e2),shift=float(shift))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--file',type=Path,default=Path('coherent.json'))
    a=p.parse_args()
    for row in json.loads(a.file.read_bytes()):print(verify(row))
