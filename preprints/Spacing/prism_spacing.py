"""Two-point clean ambiguity at finite sizes with and without dephasing.

Uses NumPy. The two clean counts have conditional weight 1/2 each.
Require h<=n. An equal conditional split can always be arranged by
thinning one class. A deterministic central pair with n-h even has this
property under a fair prior. Dephasing refers to the quantum experiment.
"""
from fractions import Fraction
from math import comb,pi,sqrt,sin
import sys
import csv
import numpy as np
from prism_bins import spin
from prism_diagram import value,I,P

CASES=[(1,10,2),(4,25,5),(1,3,3),(1,1,4),(2,1,1)]


def average(n,g,h,steps=1024):
    d=(g-n)/(g+n)
    t=(np.arange(steps)+.5)*(pi/steps)
    k=sqrt(1-d*d)
    x=k*np.cos(t)
    z=d+1j*k*np.sin(t)
    return .5+float(np.mean((z**h).real/((1+x)**h+(1-x)**h)))


def exact(n,g,h):
    # Form the fair and signed polynomials by repeated multiplication.
    den,num=[1],[1]
    for j in range(n+g):
        t=-1 if j<n else 1
        num=[x+t*y for x,y in zip(num+[0],[0]+num)]
        den=[x+y for x,y in zip(den+[0],[0]+den)]
    a,b=num+[0]*h,[0]*h+num
    v=[x+y for x,y in zip(den+[0]*h,[0]*h+den)]
    s=Fraction(comb(n+g,n),1<<(n+g+1))
    actual=s*sum(Fraction((x+y)**2,z) for x,y,z in zip(a,b,v))
    erased=s*sum(Fraction(x*x+y*y,z) for x,y,z in zip(a,b,v))
    assert 0<=actual<=1 and 0<=erased<=1
    if h==1:assert actual==Fraction(g+1,n+g+1)
    if n==g and h%2:assert actual==erased
    return float(actual),float(erased)


def pairs(n,g,upto):
    N=n+g
    assert upto<=n
    # degree n of N, not the complementary degree
    v=spin(g,n)
    r=np.arange(N,dtype=float)
    dif=np.log(N-r)-np.log(r+1)
    delta=0.
    out=[]
    for h in range(1,upto+1):
        # log p(r)/p(r-h) on h,...,N
        if h==1:delta=dif
        else:delta=delta[1:]+dif[:1-h]
        q=np.exp(-abs(delta))
        # common scale max(p(r),p(r-h)) leaves no large exponentials
        x=v[h:]*np.where(delta>=0,1.,np.sqrt(q))
        y=v[:-h]*np.where(delta<=0,1.,np.sqrt(q))
        edge=float(v[:h]@v[:h]+v[-h:]@v[-h:])
        diag=(edge+float(np.sum((x*x+y*y)/(1+q))))/2
        cross=float(x@(y/(1+q)))
        actual=diag+cross
        if N<=200:
            a,b=exact(n,g,h)
            assert abs(a-actual)<4e-12 and abs(b-diag)<4e-12
        if h==1:assert abs(actual-(g+1)/(N+1))<4e-12
        if n==g:
            assert abs(cross)<1e-14 if h%2 else cross*(-1)**(h//2)>0
        out.append((actual,diag,cross))
    return out


def check_angles():
    # Compare two algebraic evaluations with direct angular sums.
    for j in range(-98,99,2):
        d=I(j*P//100,j*P//100)
        for h in range(1,10):
            z=value(h,d)[0]
            l=average(100-j,100+j,h)
            assert abs((z.lo+z.hi)/(2*P)-(2*l-1))<6e-13
    assert abs(average(1,1,4)+sin(pi/8)-1)<1e-14
    print("Checked 891 spacings against the root formula")

def compute(full):
    check_angles()
    rows=[]
    nints=0
    for g0,n0,winner in CASES:
        peak=[]
        for t in [2,4,8,16,64,256,1024]+([4096,16384] if full else []):
            n,g=n0*t,g0*t
            upto=min(n,16)
            tab=pairs(n,g,upto)
            if n+g<=200:nints+=upto
            best=1+max(range(upto),key=lambda j:tab[j][0])
            peak.append(best)
            for h,(a,b,z) in enumerate(tab,1):
                f=average(n,g,h)
                assert abs(average(n,g,h,2048)-f)<1e-13
                assert abs(f-.5)<=.5+1e-14
                rows.append([n,g,h,a,b,z,f,a-f,best])
        a,b,z=tab[winner-1]
        print("ratio %d/%d, maxima from 1 to min(n,16):"%(g0,n0),peak)
        print("  at n",n,"g",g,"gap",winner,"%.10f, predicted %.10f, dephased %.10f"%(
              a,average(n,g,winner),b))
        assert max(range(1,17),key=lambda j:average(n,g,j))==winner
        if full:assert best==winner
    print("Checked",nints,"finite pairs as exact fractions,",len(rows),"in total")
    return rows


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Assertions required")
    table=compute("--full" in sys.argv)
    if "--save" in sys.argv:
        with open("Prism-spacing.csv","w",newline="",encoding="utf8") as f:
            wr=csv.writer(f,lineterminator="\n")
            wr.writerow("n g gap fraction diagonal cross limit error winner_to_16".split())
            wr.writerows(table)
