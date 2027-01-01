"""Angular predictions for the two scales of the clean-count bins.

Only Python's standard library is needed. A second form of the integral checks
the computation. The output gives the fraction per retained clean-bin mass.
"""
import cmath
import csv
from math import pi, sin, cos, sqrt, sinh, cosh, fsum, erf, isclose
import sys


def widths(t,h):
    u=complex(cos(t),sin(t))
    a=h*u.real
    b=h*u.imag
    v=h*u/2
    return abs(cmath.sinh(v)/v)**2*a/sinh(a),2*(cosh(a)-cos(b))*a/(h*h*sinh(a))


def cells(t,c,w):
    a=cmath.exp(1j*t)*sqrt(c)
    z=((1+a)/(1-a))**2
    if abs(z)>1:z=1/z
    y=sum(z**k for k in range(w))
    denom=w*fsum(abs(z)**(2*k) for k in range(w))
    r=abs(z)**2
    # Independent geometric formulas, avoiding the removable singularities.
    second=abs((1-z**w)/(1-z))**2*(1-r)/(1-r**w)/w
    return abs(y)**2/denom,second


def average(fn,*params):
    def mid(size,q):
        return fsum(fn(pi*(j+.5)/size,*params)[q] for j in range(size))/size
    a=mid(1024,0)
    b=mid(3072,1)
    assert isclose(a,b,rel_tol=1e-11,abs_tol=2e-12),(a,b)
    return a


def main():
    coverage=erf(3/sqrt(2))
    data=[]
    for h in [.5,1,1.5,2,3,4,6,8,12]:
        a=average(widths,h)
        print('width',h,'fraction %.12f    retained %.12f'%(a,coverage*a))
        data.append(['width',h,'',a,coverage*a])
    for c in [1/16,1/4,1/2,1,2,4,16]:
        ans=[]
        for w in [1,2,3,4,5,8,16]:
            a=average(cells,c,w)
            ans.append(round(a,7))
            data.append(['same_parity_sites',c,w,a,coverage*a])
            assert abs(a-average(cells,1/c,w))<1e-12
        print('ratio',c,ans)
    if '--save' in sys.argv:
        with open('Prism-angles.csv','w',newline='',encoding='utf8') as out:
            wr=csv.writer(out,lineterminator='\n')
            wr.writerow('regime scale sites fraction clipped_three'.split())
            wr.writerows(data)


if __name__=='__main__':main()
