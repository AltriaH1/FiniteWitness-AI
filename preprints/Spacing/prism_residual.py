"""Verify large-spin local solutions with integer arithmetic only.

Standard library. No linear solve, arbitrary precision float or external
data. Each entry in Prism-local.json specifies w by exact decimal strings.
Output endpoints are rounded OUTWARD and include the full residual.
The certificate covers the pair coefficients, not any numerical fit.
"""
import csv
import json
from math import isqrt
from pathlib import Path
import sys
from fractions import Fraction as F


def scaled(strings):
    digits=[]
    for s in strings:
        a,b=s.split("E")
        assert len(a)<300 and abs(int(b))<4000
        a,b=int(a),int(b)
        digits.append((a,b))
    e=max(0,-min(b for a,b in digits))
    return 10**e,[a*10**(b+e) for a,b in digits]


def operate(N,x,diag,s,t):
    # Column action on a vector, including rows outside its supplied support.
    y={}
    for j,v in x.items():
        if not v:continue
        y[j]=y.get(j,0)+diag(j)*v
        if j>0:y[j-1]=y.get(j-1,0)+s*(N-j+1)*v
        if j<N:y[j+1]=y.get(j+1,0)+t*(j+1)*v
    return y


def apply(N,h,w,s):
    for i in range(1,h+1):
        w=operate(N,w,lambda j:N+2*i-h-s*h,-s,-s)
    return w


def residual(N,n,r,T,prec):
    # Weighted sum of squares. Recurse from either edge so as not to
    # evaluate a binomial coefficient with N digits.
    def tail(side):
        k=0
        den=1
        m=n if side>0 else N-n
        last=max([0]+[(j-n)*side for j in r])
        for i in range(last,0,-1):
            k=(k+den*r.get(n+i*side,0)**2)*(N-m-i+1)
            den*=m+i
        return k,den
    a,b=tail(1)
    c,d=tail(-1)
    top=a*d+b*c+r.get(n,0)**2*b*d
    bot=b*d*T*T
    if top==0:return 0
    return isqrt((top*10**(2*prec))//bot)+1


def verify(record):
    N,n,h,L,data,places=record
    assert 1<=h<=n<N and 0<=L<=n<L+len(data)<=N+1
    assert 10<=places<=200
    T,x=scaled(data)
    w={i+L:v for i,v in enumerate(x)}
    u=apply(N,h,w,1)
    v=apply(N,h,w,-1)
    r={j:u.get(j,0)+v.get(j,0) for j in set(u)|set(v)}
    r[n]=r.get(n,0)-T
    B=residual(N,n,r,T,places)
    z=w
    for _ in range(h):
        z=operate(N,z,lambda j:N-2*j,-1,1)
    D=v.get(n,0)
    C=z.get(n,0)
    # Round to the grid 10^-places, using the residual as a bound on both.
    A=10**places
    dl=D*A//T-B
    dh=-((-D*A)//T)+B
    cl=C*A//T-(B+1)//2
    ch=-((-C*A)//T)+(B+1)//2
    return dl,dh,cl,ch,B


def tiny(N,n,h):
    # Unrelated polynomial calculation of both coefficients.
    p=[1]
    a=[1]
    for i in range(N):
        p=[x+y for x,y in zip(p+[0],[0]+p)]
        a=[x+(-1 if i<n else 1)*y for x,y in zip(a+[0],[0]+a)]
    d=z=F()
    for l,r,x,y in zip(p+[0]*h,[0]*h+p,a+[0]*h,[0]*h+a):
        d+=F(x*x+y*y,l+r)
        z+=F(2*x*y,l+r)
    return d*p[n]/(2<<N),z*p[n]/(2<<N)


def main():
    path=Path("Prism-local.json")
    data=json.loads(path.read_text("ascii"))
    seen=set()
    table=[]
    for row in data:
        N,n,h,L,w,d=row
        key=N,n,h
        assert key not in seen
        seen.add(key)
        l,r,a,b,B=verify(row)
        assert B<=1 and max(r-l,b-a)<=3
        if N<200:
            p,q=tiny(N,n,h)
            assert l<=p*10**d<=r and a<=q*10**d<=b
        table.append([N,n,N-n,h,len(w),d,l,r,a,b,B])
    print("Checked",len(data),"integer certificates. Maximum sites",max(r[4] for r in table))
    print("Largest N",max(r[0]for r in table),"and decimal places",max(r[5]for r in table))
    if "--save" in sys.argv:
        with open("Prism-enclosures.csv","w",newline="",encoding="utf8") as f:
            out=csv.writer(f,lineterminator="\n")
            out.writerow("N n g h sites places D_low D_high C_low C_high residual_bound".split())
            out.writerows(table)
    return table


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
