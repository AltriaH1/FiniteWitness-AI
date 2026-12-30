"""Exact rational audit for "How far can T-optimality fall below
uniform approximation?"  FiniteWitness-AI. Python 3.10+, standard library.

    python check_saddle.py
    python check_saddle.py 6 --matrix

No floating point, downloaded data, optimizer, or root finder. A polynomial
is a tuple of rational coefficients in ascending order. The code checks
identities at the requested orders. See the paper for all-order proofs.
"""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import csv,io,sys

def trim(p):
    a=list(map(Q,p))
    while a and not a[-1]:a.pop()
    return tuple(a)

Z=()
I=(Q(1),)
X=(Q(0),Q(1))

def C(n):return trim([n])

def add(*p):
    o=[0]*max(map(len,p),default=0)
    for row in p:
        for i,x in enumerate(row):o[i]+=x
    return trim(o)

def mul(*p):
    res=I
    for row in p:
        if not row:return Z
        out=[0]*(len(res)+len(row)-1)
        for i,u in enumerate(res):
            if u:
                for j,v in enumerate(row):
                    if v:out[i+j]+=u*v
        res=trim(out)
    return res

def scale(p,n):return trim(x*n for x in p)

def sub(p,q):return add(p,scale(q,-1))

def deriv(p):return trim(i*q for i,q in enumerate(p)if i)

def at(p,x):
    s=Q(0)
    for y in reversed(p):s=s*x+y
    return s

def divide(u,v):
    assert v
    out=[0]*max(0,len(u)-len(v)+1)
    while len(u)>=len(v):
        i=len(u)-len(v)
        out[i]=u[-1]/v[-1]
        u=sub(u,(Q(0),)*i+scale(v,out[i]))
    return trim(out),u

def inverse(u,v):
    a,b=u,v
    h,k=I,Z
    while b:
        q,r=divide(a,b)
        a,b=b,r
        h,k=k,sub(h,mul(k,q))
    assert len(a)==1
    w=divide(scale(h,1/a[0]),v)[1]
    assert divide(mul(u,w),v)[1]==I
    return w

def pad(p,n):
    assert len(p)<=n
    return p+(Q(0),)*(n-len(p))

@lru_cache(None)
def legendre(k):
    if k<2:return (I,X)[k]
    return scale(sub(scale(mul(X,legendre(k-1)),2*k-1),
                     scale(legendre(k-2),k-1)),Q(1,k))

def trace_sums(P,count):
    # Newton sums without the root values.
    m=len(P)-1
    coef=[x/P[-1]for x in reversed(P)]
    S=[Q(m)]
    for k in range(1,count+1):
        a=k*coef[k] if k<=m else 0
        S.append(-a-sum(coef[j]*S[k-j]for j in range(1,min(m,k-1)+1)))
    return S

def summed_squares(matrix,S):
    # Treat row j as the coefficient polynomial of argument^j.
    # Sum squares after substituting the roots of P for that argument.
    r=len(matrix)
    t=[trim(sum(S[j+k]*matrix[k][i]for k in range(r))
            for i in range(len(matrix[0])))for j in range(r)]
    return add(*(mul(p,q)for p,q in zip(matrix,t)))

def audit(m):
    # P need not be monic. Legendre normalization makes c=1/(m(m-1)).
    G=deriv(legendre(m-1))
    P=mul(sub(mul(X,X),I),G)
    assert deriv(P)==scale(legendre(m-1),m*(m-1))
    assert at(P,-1)==at(P,1)==0
    U=inverse(deriv(P),P)
    assert len(P)==m+1 and len(U)<=m
    # K(x,t) = [U(x)P(t) - P(x)U(t)] / (t-x).
    v=pad(U,m+1)
    K=[[Q(0)]*m for _ in range(m)]
    for i in range(m):
        for j in range(i+1,m+1):
            a=v[i]*P[j]-P[i]*v[j]
            for h in range(j-i):
                K[i+h][j-1-h]+=a
    assert all(K[i][j]==K[j][i]for i in range(m)for j in range(m))
    for i in range(m+1):
        for j in range(m+1):
            a=K[i][j-1] if i<m and j else 0
            b=K[i-1][j] if i and j<m else 0
            assert a-b==v[i]*P[j]-P[i]*v[j]
    c=Q(1,m*(m-1))
    b=2*c
    h=add(C(2),X)
    H=mul(h,G)
    R=[sub(pad(tuple(K[i]),m+1),scale(P,b*H[i]))for i in range(m)]
    R=[pad(p,m+1)for p in R]
    S=trace_sums(P,2*m)
    assert sum(a*z for a,z in zip(H,S))!=0
    # Three independent substitutions. No interpolation at approximate nodes.
    diag=add(*((Q(0),)*i+p for i,p in enumerate(R)))
    upper=summed_squares(list(zip(*R)),S)
    lower=summed_squares(R,S)
    B=mul(sub(I,mul(X,X)),G,G)
    N=at(H,-1)**2+at(H,1)**2
    assert upper==sub(I,scale(B,c))
    assert diag==add(I,mul(sub(scale(h,b),C(c)),B))
    assert lower==add(I,mul(sub(scale(h,2*b),C(c)),B),scale(mul(P,P),N*b*b))
    assert all(divide(sub(p,I),P)[1]==Z for p in (upper,diag,lower))
    assert any(r[-1]for r in R) and any(R[-1])
    raw=''.join(','.join(map(str,r))+'\n' for r in R).encode('ascii')
    return raw,sha256(raw).hexdigest()

def small():
    t=X
    u=mul(t,t)
    q=mul(sub(I,u),sub(I,u))
    b=sub(I,scale(u,Q(1,3)))
    w=scale(t,Q(1,48))
    def direct(x,w):
        return add(b,scale(t,2*x/3),mul(w,q))
    r=direct(Q(-1,32),w)
    assert scale(r,48)==mul(sub(t,C(2)),trim([-24,-12,2,2,1]))
    assert at(r,2)==0 and at(deriv(r),0)==0
    def loss(v,p):
        l=direct(Q(-1),v)
        h=direct(Q(1),v)
        return add(scale(mul(l,l),p),scale(mul(h,h),1-p))
    def balanced(v):
        expr=add(C(Q(8,9)),mul(q,add(C(Q(1,9)),scale(mul(v,b),2),mul(v,v,q))))
        assert loss(v,Q(1,2))==expr
        assert at(expr,1)==at(expr,-1)==Q(8,9)
    balanced(w)
    for a in (Q(1,10),Q(1,2),Q(9,10),Q(99,100),Q(999,1000)):
        v=add(scale(u,4),scale(t,2*a/3))
        balanced(v)
        g=loss(v,(1+a)/2)
        assert g[0]==1 and g[1]==0 and g[2]==Q(22,3)+Q(4,9)*(1-a*a)
        assert at(g,1)==(1-a)*Q(8,9)
        assert at(g,-1)>at(g,1)
    print('Exact score and loss identities passed. The inequalities are in the proof.')

def main():
    if not __debug__:raise RuntimeError('Use Python without -O')
    small()
    n=next((int(x)for x in sys.argv[1:]if x.isdigit()),None)
    orders=[n]if n is not None else range(2,25)
    records=[['m','degree_x','degree_t','V','M','matrix_sha256']]
    for m in orders:
        if not 2<=m<=128:raise ValueError('Choose 2 through 128')
        raw,key=audit(m)
        records.append([m,m-1,m,str(Q(1,m)),1,key])
        print(f'm={m:2} V=1/{m} M=1   '+key[:12])
        if '--matrix'in sys.argv and n is not None:
            print('Rows by increasing power of x. Columns by increasing power of t.')
            print(raw.decode('ascii'),end='')
    if n is None:
        buf=io.StringIO()
        csv.writer(buf,lineterminator='\n').writerows(records)
        b=buf.getvalue().encode('ascii')
        p=Path('Saddle-orders.csv')
        if p.exists():
            assert p.read_bytes().replace(b'\r\n',b'\n')==b
            print('Matched',p)
        elif '--save'in sys.argv:
            with p.open('xb')as f:f.write(b)
        print('CSV SHA-256',sha256(b).hexdigest())

if __name__=='__main__':main()
