"""From probability enclosures to certified visibility crossings.

Run prism_residual.py --save before this check. No external packages.
The last linearized predictions and errors use higher precision Decimal
arithmetic. The root brackets themselves use integers.
"""
import csv
from math import comb
from decimal import Decimal as Q,localcontext
from collections import defaultdict
import sys


def isolate(a,b,h,places):
    # F(v) = D_h-D_5 + C_h v^(h*h) - C_5 v^25. Every input
    # interval uses the same factor 10^places, irrelevant for the sign.
    l,r,x,y=a
    L,R,X,Y=b
    k=h*h
    assert min(x,X)>0 and h in (2,3)
    assert k*y*100**(25-k)<25*X*97**(25-k)
    unit=10**(places-3)
    def sign(v):
        s,t,u=unit**25,v**k*unit**(25-k),v**25
        if (l-R)*s+x*t-Y*u>0:return 1
        if (r-L)*s+y*t-X*u<0:return -1
        return 0
    i=unit*97//100
    j=unit
    assert sign(i)==1 and sign(j)==-1
    while j-i>2:
        mid=(i+j)//2
        c=sign(mid)
        if c==0:
            i,j=mid-1,mid+1
            break
        if c>0:i=mid
        else:j=mid
    assert sign(i)==1 and sign(j)==-1 and j-i<=2
    return i,j,unit


def time_range(i,j,unit):
    # -log(v) for v in [i/unit,j/unit]. Directed fixed-point Taylor
    # arithmetic. The series tail is bounded by x^(m+1)/(1-x).
    scale=unit*10**7
    def ln(v):
        x=(unit-v)*(scale//unit)
        a=b=x
        l=r=0
        for k in range(1,80):
            l+=a//k
            r+=(b+k-1)//k
            a=(a*x)//scale
            b=(b*x+scale-1)//scale
        return l,r+2*b
    return ln(j)[0],ln(i)[1],scale


def R(h,d):
    # Radicals for the positive roots of T_h, h=2,3,5.
    c={2:[Q(2).sqrt()/2],3:[Q(3).sqrt()/2],
       5:[(10+t*2*Q(5).sqrt()).sqrt()/4 for t in (1,-1)]}[h]
    a,b=Q(1),d
    val,der=(b,Q(1)) if h%2 else (a,Q(0))
    for s,u in enumerate(c):
        x=d*u
        t,v=Q(1),x
        dt,dv=Q(0),Q(1)
        for _ in range(1,h):
            t,v,dt,dv=v,2*x*v-t,dv,2*v+2*x*dv-dt
        k=Q(2*(-1)**s)/h/(1-x*x).sqrt()
        val+=k*v/u
        der+=k*(dv+v*x/(1-x*x))
    return val,der


def triple():
    l,r=Q("-.706"),Q("-.705")
    for _ in range(272):
        d=(l+r)/2
        a,b,c=(R(h,d)[0] for h in (2,3,5))
        if a**16*c**5>b**21:l=d
        else:r=d
    t=-(a/c).ln()/21
    assert abs(t+(b/c).ln()/16)<Q("1e-75")
    return d,t


def rows(path):
    with open(path,encoding="utf8",newline="") as f:return list(csv.DictReader(f))

def drift(h,d):
    # Partial fractions of (1-y)^(h-1)/B_h(y)^2 in y=(1-d^2)cos^2.
    K=1-d*d
    roots={2:[Q(1)],3:[Q(1)/3],
           5:[1+v*2*Q(5).sqrt()/5 for v in (-1,1)]}[h]
    u=Q(1)/(h*h) if h%2 else Q(0)
    for t in roots:
        assert abs(sum(Q(comb(h,2*i))*(-t)**i for i in range(h//2+1)))<Q("1e-84")
        bp=Q(comb(h,2))-(2*t*comb(h,4))
        second=2*comb(h,4)
        a=(1+t)**(h-1)/bp**2
        b=a*((1-h)/(1+t)-second/bp)
        z=(t*(t+K)).sqrt()
        u+=a*(2*t+K)/(2*z**3)+b/z
    return u*h*h/2


def grad(h,d,t):
    s=Q(-h*h)
    x,y=R(h,d)
    z=(t*s).exp()/2
    return z*x,z*y,z*x*s,drift(h,d)


def check():
    tab=rows("Prism-enclosures.csv")
    idx=defaultdict(dict)
    for r in tab:
        N,n,h,p=[int(r[z]) for z in ("N","n","h","places")]
        if N<200:continue
        idx[N,n,p][h]=[int(r[z])for z in ("D_low","D_high","C_low","C_high")]
    ref={(int(r["N"]),int(r["n"]),int(r["competitor"])):Q(r["actual_t"])
         for r in rows("Prism-drift.csv")}
    d0,t0=triple()
    print("Reference d,t",str(d0)[:31],str(t0)[:31])
    gr={i:grad(i,d0,t0)for i in (2,3,5)}
    out=[]
    for (N,n,p),gaps in sorted(idx.items()):
        g=N-n
        assert g in (int(N*(1+d0)/2),int(N*(1+d0)/2)+1)
        for h in [2,3]:
            i,j,unit=isolate(gaps[h],gaps[5],h,p)
            l,u,S=time_range(i,j,unit)
            assert 0<u-l<4*(S//unit)
            time=Q(l+u)/(2*S)
            if N<=262144:assert abs(ref[N,n,h]-time)<Q("1e-12")
            w,x,y,k=(a-b for a,b in zip(gr[h],gr[5]))
            assert abs(w)<Q("1e-75")
            raw=t0-x*(Q(g-n)/N-d0)/y
            fit=t0-(x*(Q(g-n)/(N+1)-d0)+k/(N+1))/y
            scaled=(time-fit)*(N+1)**2
            out.append([N,n,g,h,i,j,unit,l,u,S,time-raw,time-fit,scaled])
    assert len(out)==20
    for N in sorted(set(a[0] for a in out)):
        a=[r for r in out if r[0]==N]
        print("N",N,"four pairs, largest errors",
              *(format(max(abs(t[j])for t in a),".8g")for j in (-3,-2,-1)))
    return out


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    with localcontext() as ctx:
        ctx.prec=94
        out=check()
    if "--save" in sys.argv:
        with open("Prism-high.csv","w",newline="",encoding="utf8") as f:
            z=csv.writer(f,lineterminator="\n")
            z.writerow("N n g h v_lo v_hi v_scale t_lo t_hi t_scale naive_error shifted_error scaled".split())
            z.writerows(out)
