"""Certificate for the entire two-count spacing diagram.

Standard library only. All endpoints and operations use integers.
Intervals are scaled by P. The check includes the two open endpoints,
intervals near the four crossings and a uniform bound for all h>=10.
Run without -O. --save writes Prism-crossings.csv.
"""
from math import isqrt
from functools import lru_cache
import sys
import csv

P=10**32


def interval(b):
    return b if isinstance(b,I) else I(P*b,P*b)


class I:
    __slots__=("lo","hi")
    def __init__(self,l,r):
        assert type(l) is int and type(r) is int and l<=r
        self.lo,self.hi=l,r

    def __add__(self,b):
        b=interval(b)
        return I(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __sub__(self,b):
        return self+-b

    def __rsub__(self,b):
        return -self+b

    def __mul__(self,b):
        if type(b) is int:
            l,r=self.lo*b,self.hi*b
            return I(min(l,r),max(l,r))
        a,c=self.lo,self.hi
        b,d=b.lo,b.hi
        w=a*b,a*d,c*b,c*d
        return I(min(w)//P,-((-max(w))//P))
    __rmul__=__mul__

    def __truediv__(self,b):
        b=interval(b)
        assert b.lo>0
        return self*I(P*P//b.hi,-((-P*P)//b.lo))

    def __rtruediv__(self,b):
        return interval(b)/self

    def sqrt(self):
        assert self.lo>=0
        lo,hi=isqrt(self.lo*P),isqrt(self.hi*P)
        return I(lo,hi+int(hi*hi!=self.hi*P))

    def fmt(self,k=12):
        a=P//10**k
        def dec(t):
            return ("-" if t<0 else "")+str(abs(t)//10**k)+"."+str(abs(t)%10**k).zfill(k)
        return dec(self.lo//a),dec(-((-self.hi)//a))


def poly(h):
    a,b=[1],[0,1]
    for _ in range(h-1):
        a,b=b,[j-i for i,j in zip(a+[0,0],[0]+[2*c for c in b])]
    assert len(b)==h+1
    return b

T=[None]+[poly(h) for h in range(1,10)]


def cheb_sign(h,l):
    # P^h T_h(l/P). Strict root brackets avoid ambiguous comparisons.
    x,y=1,l
    for _ in range(1,h):x,y=y,2*l*y-P*P*x
    assert y==sum(t*l**j*P**(h-j) for j,t in enumerate(T[h]))
    return y


def roots(h):
    ans=[]
    # All strictly positive roots isolated by sign changes, then bisected.
    for j in range(1,128):
        l,r=P*j//128,P*(j+1)//128
        if cheb_sign(h,l)*cheb_sign(h,r)>=0:continue
        while r-l>1:
            m=(l+r)//2
            if cheb_sign(h,m)==0:
                l=r=m
                break
            if cheb_sign(h,l)*cheb_sign(h,m)<0:r=m
            else:l=m
        assert cheb_sign(h,l)*cheb_sign(h,r)<=0
        ans.append(I(l,r))
    assert len(ans)==h//2
    # The negatives and, for odd h, zero now exhaust the degree.
    return ans[::-1]


C=[None]+[roots(h) for h in range(1,10)]


def cheb(h,x):
    # Polynomial and its derivative via simultaneous Horner evaluation.
    v,w=interval(0),interval(0)
    for a in reversed(T[h]):
        w=w*x+v
        v=v*x+a
    return v,w


def value(h,d):
    # R_h = twice the fraction minus one. The last index bounds the infinite tail.
    if h==10:
        t=1/(1+50*(1-d*d)).sqrt()
        return t,50*d*t*t*t
    assert 1<=h<=9
    v,w=(d,interval(1)) if h%2 else (interval(1),interval(0))
    for j,c in enumerate(C[h]):
        x=c*d
        t=1/(1-x*x).sqrt()
        u,du=cheb(h,x)
        m=interval(2*(-1)**j)/h
        v+=m*u*t/c
        w+=m*t*(du+u*x*t*t)
    return v,w


@lru_cache(maxsize=32768)
def at(h,a):
    return value(h,I(a,a))[0]

def strict_on(i,j,a,b,depth=0):
    """Prove R_i>R_j on [a/P,b/P] intersected with (-1,1)."""
    assert a<b and depth<60
    d=I(a,b)
    l,dl=value(i,d)
    r,dr=value(j,d)
    if l.lo>r.hi:return 1
    der=dl-dr
    # At -1 and 1 the proposed maximizer equals 1, all challengers are <=1.
    if der.lo>0 and (a==-P or at(i,a).lo>at(j,a).hi):return 1
    if der.hi<0 and (b==P or at(i,b).lo>at(j,b).hi):return 1
    m=(a+b)//2
    if (at(i,m)-at(j,m)+der*I(a-m,b-m)).lo>0:return 1
    return strict_on(i,j,a,m,depth+1)+strict_on(i,j,m,b,depth+1)


ORDER=[2,5,3,4,1]
# Guesses only. The program must prove the ordering throughout, even
# outside the guessed brackets. Locate changes to one unit in 10^15.
LEFT=[-75,-70,-18,17]


def locate(i,j,left):
    unit=P//10**15
    lo=left*10**13
    hi=lo+10**13
    while hi-lo>1:
        m=(lo+hi)//2
        if at(i,m*unit).lo>at(j,m*unit).hi:lo=m
        else:
            assert at(i,m*unit).hi<at(j,m*unit).lo
            hi=m
    return lo*unit


def main():
    if not __debug__:raise RuntimeError("Assertions required")
    pieces=0
    a=-P
    rows=[]
    for k,i in enumerate(ORDER):
        b=P if k==4 else locate(i,ORDER[k+1],LEFT[k])
        for j in range(1,11):
            if j!=i:pieces+=strict_on(i,j,a,b)
        if k==4:break
        a=b+P//10**15
        d=I(b,a)
        j=ORDER[k+1]
        assert at(i,b).lo>at(j,b).hi and at(i,a).hi<at(j,a).lo
        vi,di=value(i,d)
        _,dj=value(j,d)
        assert (di-dj).hi<0
        for m in range(1,11):
            if m not in (i,j):pieces+=strict_on(i,m,b,a)
        ratio=(1+d)/(1-d)
        gain=(1+vi)/2
        rows.append([i,j,*d.fmt(15),*ratio.fmt(12),*gain.fmt(10)])
        print(*rows[-1])
    assert b==P
    print("Certified all intervals including",pieces,"strict inequality leaves")
    if "--save" in sys.argv:
        with open("Prism-crossings.csv","w",newline="",encoding="utf8") as f:
            out=csv.writer(f,lineterminator="\n")
            out.writerow("from_gap to_gap d_lo d_hi ratio_lo ratio_hi fraction_lo fraction_hi".split())
            out.writerows(rows)


if __name__=="__main__":main()
