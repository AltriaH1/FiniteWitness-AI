"""Finite switch and the phase-noise crossover. NumPy for the large sizes.

The very small finite example was selected in an exploratory grid scan,
not sampled from an experiment. No phase settings were fitted to data.
"""
from fractions import Fraction as F
from math import comb,log,pi,sin,sqrt
import csv
import sys
from prism_spacing import pairs

def pieces(n,g):
    N=n+g
    p=[comb(N,i)for i in range(N+1)]
    a=[sum((-1)**j*comb(n,j)*comb(g,r-j) for j in range(max(0,r-g),min(n,r)+1))for r in range(N+1)]
    for h in range(1,n+1):
        d=x=F()
        for i in range(N+1+h):
            u,i0=(p[i],a[i]) if i<=N else (0,0)
            v,i1=(p[i-h],a[i-h]) if i>=h else (0,0)
            d+=F(i0*i0+i1*i1,u+v)
            x+=F(2*i0*i1,u+v)
        yield d*F(p[n],2**(N+1)),x*F(p[n],2**(N+1))


def write(stem,keys,rows):
    if "--save" in sys.argv:
        with open("Prism-"+stem+".csv","w",encoding="utf8",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(keys.split())
            w.writerows(rows)


def recurrence():
    tab=list(pieces(5,9))
    ref=pairs(5,9,5)
    d,x=zip(*tab)
    assert d[0]==F(8,15) and x[0]==F(2,15)
    assert all(abs(float(d[i])-r)<1e-14 and abs(float(x[i])-s)<1e-14
               for i,(_,r,s) in enumerate(ref))
    assert x[1]<0 and x[2]<0 and max(d[1:3])<d[4]
    assert x[4]>x[3]>0 and d[4]-d[3]>x[3]/4
    # For 0 <= q <= 1, q^16*(1-q^9) <= q^9*(1-q^9) <= 1/4.
    diff=lambda q:d[4]-d[0]+x[4]*q**25-x[0]*q
    assert diff(0)>0 and diff(F(4,5))<0 and diff(1)>0
    for l,r in [(F(0),F(4,5)),(F(4,5),F(1))]:
        for _ in range(60):
            m=(l+r)/2
            if diff(l)*diff(m)<0:r=m
            else:l=m
        assert diff(l)*diff(r)<0
        print("Switch at q=%.13f sigma=%.9f degrees"%(float(l),sqrt(-2*log(float(l)))*180/pi))
    write("fourteen","gap diagonal cross full",[[i+1,d[i],x[i],d[i]+x[i]]for i in range(5)])


def crossover():
    d=lambda h:.5/sin(pi/(2*h))
    b=.5-sin(pi/8)
    rows=[]
    for n in [32,64,128,256,512,1024,2048,4096,16384,65536]:
        N=2*n
        theory=pairs(n,n,16)
        for h,(_,a,z) in enumerate(theory,1):
            actual=N*(a-.5)
            if n==65536:
                assert abs(actual/d(h)-1)<.002
                if h in (1,2,4,8,16):print("gap",h,"observed scaled",actual,"predicted",d(h))
        for H in [5,8,12,16]:
            critical=(d(H)-d(4))/b
            for factor in [.8,1.2]:
                q=(factor*critical/N)**(1/16)
                assert q<=1
                values=[a+z*q**(h*h) for h,(_,a,z) in enumerate(theory[:H],1)]
                best=max(range(H),key=values.__getitem__)+1
                expected=4 if factor>1 else H
                if n==65536:assert best==expected
                rows.append([N,H,critical,factor,q,best,expected,values[3],values[-1],
                             N*(theory[H-1][1]-.5),d(H)])
    write("floor","N H M_star factor q best expected gain4 gainH driftH limitH",rows)
    print("Finite exceptions",sum(a[5]!=a[6] for a in rows),"of",len(rows))


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    recurrence()
    crossover()
