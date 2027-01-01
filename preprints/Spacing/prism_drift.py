"""Test the half-step expansion of pair probabilities and finite crossings.

A continuous triple point is used only to make predictions on the discrete
lattice of allowed occupation numbers. Requires Python 3.10+ and NumPy.
"""
from math import comb,exp,log,pi,sqrt,floor
import csv
import sys
import numpy as np

from prism_diagram import value,I,P
from prism_spacing import pairs,average

D0=-.705994941124035
T0=-log(.9918001781844595)


def coefficient(h,d,steps=512):
    y=(1-d*d)*np.cos(pi*(np.arange(steps)+.5)/steps)**2
    denom=sum(comb(h,2*i)*y**i for i in range(h//2+1))
    return float(.5*h*h*np.mean((1-y)**(h-1)/denom**2))


def jet(h):
    z=round(D0*P)
    (a,b)=value(h,I(z,z))
    val=a.lo/(2*P)
    der=b.lo/(2*P)
    assert abs(average(1-D0,1+D0,h)-.5-val)<1e-13
    e=exp(-h*h*T0)
    return np.array([e*val,e*der,-h*h*e*val,coefficient(h,D0)])


def crossing(tab,h):
    d1,b1=tab[h-1][1:]
    d2,b2=tab[4][1:]
    def diff(t):
        return d1-d2+b1*exp(-t*h*h)-b2*exp(-25*t)
    l,r=0.,.04
    assert diff(l)<0<diff(r)
    assert 25*b2*exp(-r*(25-h*h))>h*h*b1>0
    for _ in range(62):
        m=(l+r)/2
        if diff(m)>0:r=m
        else:l=m
    return (l+r)/2


def shifts():
    A=np.array([jet(i)-jet(5) for i in [2,3]])
    assert max(abs(A[:,0]))<1e-14
    J=A[:,1:3]
    b=np.linalg.solve(J,-A[:,3])
    print("Jacobian determinant %.12g"%np.linalg.det(J))
    print("Shift d, D, t: %.12g %.12g %.12g"%(b[0],b[0]+D0,b[1]))
    print("Shift sigma radians %.12g"%(b[1]/sqrt(2*T0)))
    rows=[]
    for N in [512,1024,2048,4096,8192,16384,32768,65536,131072,262144]:
        g0=floor(N*(1+D0)/2)
        for g in [g0,g0+1]:
            n=N-g
            eps=1/(N+1)
            D=(g-n)/N
            d=(g-n)*eps
            tab=pairs(n,g,5)
            for i,(h,row) in enumerate(zip([2,3],A)):
                _,x,y,k=row
                actual=crossing(tab,h)
                naive=T0-x*(D-D0)/y
                corrected=T0-(x*(d-D0)+eps*k)/y
                assert abs((corrected-naive)/eps-(b[1]+x*(D+b[0])/y))<1e-9
                e=actual-naive
                r=actual-corrected
                rows.append([N,n,g,h,D,d,actual,naive,corrected,e,r,r/eps**2])
        print("N",N,"max t errors %.7g %.7g, scaled %.6g"%(
            max(abs(v[-3])for v in rows[-4:]),max(abs(v[-2])for v in rows[-4:]),
            max(abs(v[-1])for v in rows[-4:])))
    return rows

def constants():
    rows=[]
    for t in [32,64,128,256,512,1024,2048,4096]:
        for v,u in [(1,5),(1,2),(1,1),(2,1),(5,1)]:
            g,n=t*v,t*u
            L=n+g+1
            d=(g-n)/L
            for h,(_,a,z) in enumerate(pairs(n,g,9),1):
                c=coefficient(h,d)
                assert abs(c-coefficient(h,d,steps=1024))<1e-12
                approx=average(n+.5,g+.5,h)-.5
                dd=a-.5-c/L
                dz=z-approx
                first=average(n,g,h)-.5
                rows.append([n,g,h,a,z,a-.5-c/L,z-first,dz,L**3*dd,L**2*dz])
    for t in [32,256,4096]:
        subset=[r for r in rows if min(r[:2])==t]
        print("scale",t,"largest scaled diagonal and cross errors %.8g %.8g"%(
            max(abs(r[-2])for r in subset),max(abs(r[-1])for r in subset)))
    return rows


def save(title,keys,rows):
    if "--save" in sys.argv:
        with open("Prism-"+title+".csv","w",newline="",encoding="utf8") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(keys.split())
            w.writerows(rows)


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    save("drift","N n g competitor D d actual_t unshifted corrected residual0 residual1 scaled",shifts())
    save("parity","n g h diagonal cross err_diag err_old err_adjusted scaled_diag scaled_cross",constants())
