"""Independent numerical test of the odd-degree oscillation.
Run from this directory. Requires mpmath (tested with version 1.3.0).
The primary certificate for the conjecture itself uses no external library.
"""
import math, statistics, sys
from pathlib import Path
from functools import lru_cache
from mpmath import mp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from depth_graphs import emit

mp.dps=52
def f(t):
    c=(t+mp.mpf('.5'))*(1-t)/t
    return mp.log(t)+(1-c)*mp.log(1+t)+c*mp.log(1-t)

t=mp.findroot(f,(mp.mpf('.883154'),mp.mpf('.8835')))
z=t-mp.mpf('.5')
c=(t+mp.mpf('.5'))*(1-t)/t
D=mp.log((1+t)/(1-t))
lg=mp.log((1-c)*(1+c+z)**3/(z*(1-c-z)*c*(1+z)))/2

@lru_cache(None)
def fact(n):return mp.loggamma(n+1)

def bc(m,k):return fact(m)-fact(k)-fact(m-k)
def term(a,x):return (x*(x+1)+mp.mpf(1)/6)/(2*a)

def investigate(n):
    b=int(mp.ceil(c*n))
    s=b-c*n
    def quad(h):
        return (term(1-c,-s)-term(z,h)-term(1-c-z,-s-h)
                -term(1+c+z,s+h-2)+term(c,s-1)+term(1+z,h-1))
    constant=quad(0)
    lo,hi=quad(-1),quad(1)
    K=constant-(hi+lo)/2
    v=(hi-lo)/(4*K)
    peak=constant+K*v*v
    target=n*z+v
    distance=target-(2*mp.floor(target/2)+1)
    base=lg-D*s
    opt=base+(peak-K*distance**2)/n
    r=n+2*b
    g=n*(n-b)-n-b+1
    i=(math.isqrt(r*r+8*g)-r)//4
    if g-r*i-2*i*i>0:i+=1
    assert g-r*i-2*i*i<=0<g-r*(i-1)-2*(i-1)**2
    def val(j):return bc(n-b,j)-bc(n+b+j-2,b-1)
    a,j=max((val(j),j) for j in range(i-1,i+2) if j%2)
    assert abs(a)>mp.mpf(2)**(2-b)
    # Since B/A <= 2^(1-b), any increase in the maximum is at most
    # that quantity. In this range C/A lies between .1 and 20.
    assert mp.log(mp.mpf('.1'))<a<mp.log(20)
    q=(peak-n*(a-base))/K
    return n,b,s,j,a,base,opt,q

def verify(row):
    # No quadratic formula. Check the two neighbors of the maximum
    # directly by exact integer cross-products. Unimodality suffices.
    n,b,s,j,a,base,opt,q=row
    C=math.comb(n-b,j)
    A=math.comb(n+b+j-2,b-1)
    for k in [j-2,j+2]:
        assert math.comb(n-b,k)*A<=math.comb(n+b+k-2,b-1)*C
    assert abs(mp.log(mp.mpf(C)/A)-a)<mp.mpf('1e-38')
    if a>0:assert C>A
    else:assert (A-C)*(1<<(b-1))>=A

def discrepancy(rows):
    x=sorted(min(1.,math.sqrt(max(0.,float(v[7])))) for v in rows)
    N=len(x)
    return max(max((i+1)/N-f,f-i/N) for i,f in enumerate(x))

def f15(v):return mp.nstr(v,15)
def main():
    print('mpmath',mp.dps,'digits. Critical phase',f15(lg/D))
    first=[investigate(n) for n in [116,1739,3209]]
    for row in first:
        print('known',row[0],'odd',row[3],'log, bare, corrected',*[f15(a)for a in row[4:7]])
        verify(row)
    rows=[investigate(n)for n in range(10001,26385)]
    checks=rows[::512]+sorted(rows,key=lambda r:abs(r[5]))[:8]
    for row in checks:verify(row)
    print('exact cases',len({r[0]for r in checks}),'of',len(rows))
    worst=max((n*n*abs(a-o),n)for n,b,s,j,a,v,o,q in rows)
    print('max n^2 abs error',worst[1],f15(worst[0]))
    med=[statistics.median(abs(r[4]-r[i])for r in rows) for i in (5,6)]
    print('medians',*[f15(a)for a in med],'improvement',f15(med[0]/med[1]))
    ds=[discrepancy(rows)]+[discrepancy([r for r in rows if int(4*r[2])==i])
                            for i in range(4)]
    print('CDF distances',ds)
    for i in (5,6):
        print('sign misses',i,[r[0]for r in rows if (r[i]>0)!=(r[4]>0)])
    print('tests',worst[0]<30, med[0]>100*med[1],ds[0]<.025,max(ds[1:])<.06)
    head='n budget phase odd log_ratio bare corrected scaled'
    emit('Depth-ripple.csv',head,[[n,b,f15(s),j,f15(a),f15(v),f15(o),f15(q)]
                                  for n,b,s,j,a,v,o,q in first+rows])

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
