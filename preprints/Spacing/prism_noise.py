"""Integer verification of the phase-noise threshold.

Run after prism_diagram.py. Only Python 3.10+ standard library.
The group measurement is fixed. No phase can be reoptimized.
"""
import csv
import sys
from prism_diagram import I,interval,P,value,at


def prove(l,r,test,depth=0):
    assert l<r and depth<40
    x=I(l,r)
    if test(x):return 1
    mid=(l+r)//2
    return prove(l,mid,test,depth+1)+prove(mid,r,test,depth+1)


def sign(i,s):
    return lambda x:(value(i,x)[0]*s).lo>0


def slope(i,j,s):
    def f(x):
        a,da=value(i,x)
        b,db=value(j,x)
        return (s*(da*b-db*a)).lo>0
    return f


def compare():
    # J contains the entire noiseless gap-five window.
    J=(-747,-696)
    tests=[(*J,sign(i,1)) for i in (2,3,5)]
    tests+=[(*J,sign(4,-1)),(*J,slope(2,5,-1)),(*J,slope(3,5,1))]
    # R2 decreases on the negative half, by its explicit formula.
    assert sign(2,1)(interval(-600)/1000) and sign(2,-1)(interval(-590)/1000)
    tests+=[(-747,-590,sign(3,1)),(-747,-590,slope(2,3,-1))]
    # On [-.747,0) R3>0 by 16u^2>1+3u for u=1-d^2. It reverses
    # sign near 0 on the right. The denominator is positive.
    t=1-(interval(747)/1000)*(interval(747)/1000)
    assert t.lo>4*P//10 and 16*4**2>100+3*4*10
    tests+=[(-179,175,sign(4,1)),(-179,0,slope(3,4,-1)),(0,175,slope(1,4,1))]
    return sum(prove(a*(P//1000),b*(P//1000),f) for a,b,f in tests)


def power(x,h):
    t=interval(1)
    for _ in range(h):t=t*x
    return t


def root():
    # R2^16 R5^5 = R3^21. Both ratios must be positive here.
    def gap(a):
        return power(at(2,a)/at(5,a),16)-power(at(3,a)/at(5,a),21)
    step=P//10**17
    l,r=-707*10**14,-705*10**14
    assert gap(l*step).lo>0 and gap(r*step).hi<0
    while r-l>1:
        m=(l+r)//2
        if gap(m*step).lo>0:l=m
        else:
            assert gap(m*step).hi<0
            r=m
    d=I(l*step,r*step)
    # Enclose the 21st root by directed evaluation on a coarser grid.
    q=value(2,d)[0]/value(5,d)[0]
    assert q.lo>0 and q.hi<P
    l,r=0,P
    while r-l>1:
        m=(l+r)//2
        if power(I(m,m),21).hi<q.lo:l=m
        else:r=m
    lo=l
    l,r=0,P
    while r-l>1:
        m=(l+r)//2
        if power(I(m,m),21).lo>q.hi:r=m
        else:l=m
    v=I(lo,r)
    other=value(3,d)[0]/value(5,d)[0]
    assert (power(v,16)-other).lo<=0<=(power(v,16)-other).hi
    return d,v


def degrees_scale():
    # Machin's identity and alternating series with next-term bound.
    def atan(v):
        x=1/interval(v)
        s=sum((-1)**j*power(x,2*j+1)/(2*j+1) for j in range(25))
        return s+I(-(power(x,51)/51).hi,0)
    pi=16*atan(5)-4*atan(239)
    assert pi.lo>3*P and pi.hi<4*P
    return 180/pi


def sigma(v):
    # -log(v) = sum (1-v)^i/i, with a geometric tail bound.
    x=1-v
    assert 0<x.lo<=x.hi<P//100
    t=sum(power(x,j)/j for j in range(1,15))
    err=power(x,15)/(15*(1-x))
    return (2*(t+I(0,err.hi))).sqrt()


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    print("Certified sign and ratio tests on",compare(),"leaves")
    d,v=root()
    t=sigma(v)
    rows=[]
    for key,x in [("D",d),("ratio",(1+d)/(1-d)),("visibility",v),
                  ("sigma_rad",t),("sigma_deg",t*degrees_scale())]:
        assert x.hi-x.lo<P//10**12
        row=[key,*x.fmt(12)]
        rows.append(row)
        print(*row)
    if "--save" in sys.argv:
        with open("Prism-critical.csv","w",newline="",encoding="utf8") as f:
            out=csv.writer(f,lineterminator="\n")
            out.writerow(["quantity","lower","upper"])
            out.writerows(rows)


if __name__=="__main__":main()
