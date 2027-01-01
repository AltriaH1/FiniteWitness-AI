"""Discrete checks of the angular limits. Requires Python and NumPy.

'cell' always conditions on one retained, central clean-count cell. It does
not condition on a value of the output. For n small, the program independently
expands all coefficient counts as integers and checks both amplitudes and
retained fractions. For large n a scaled spin recurrence avoids large tables.
"""
from math import comb, fsum, sqrt, log, erf
from fractions import Fraction as F
import csv
import sys
import numpy as np
from prism_angles import average, widths, cells


def coefficients(n,g):
    N=n+g
    a=[1,n-g]
    for r in range(1,N):
        x,y=divmod((n-g)*a[-1]-(N+1-r)*a[-2],r+1)
        assert not y
        a.append(x)
    t=[1]
    for r in range(N):
        t.append(t[-1]*(N-r)//(r+1))
    return t,a


def integer_state(n,g):
    t,a=coefficients(n,g)
    c=t[g]
    shift=n+g
    return np.asarray([(-1. if y<0 else 1.)*sqrt((y*y*c)/(x<<shift)) for x,y in zip(t,a)])


def spin(n,g):
    """Solve from the left boundary towards the centre. Renormalize in blocks."""
    N=n+g
    half=N//2
    u=np.zeros(N+1)
    scale=np.zeros(half+1)
    prev,cur,ex=0.,1.,0.
    prev_a=0.
    for i in range(half+1):
        if abs(cur)>2.**302 or abs(prev)>2.**302:
            prev*=2.**-256
            cur*=2.**-256
            ex+=256*log(2)
        u[i]=cur
        scale[i]=ex
        a=sqrt((i+1)*(N-i))
        prev,cur=cur,((n-g)*cur-prev_a*prev)/a
        prev_a=a
    u[:half+1]*=np.exp(scale-scale[-1])
    norm=np.max(np.abs(u))
    assert norm>0 and np.isfinite(norm)
    u/=norm
    u[N-half:]=(-1)**g*u[half::-1].copy()
    u/=np.linalg.norm(u)
    r=np.arange(N+1,dtype=float)
    assert abs((((r-N/2)**2)@(u*u))/(n*g/2+N/4)-1)<2e-9
    if N<=4500:
        q=integer_state(n,g)
        assert np.max(np.abs(u-q))<1e-11
    return u


def central_prior(n,w):
    """Actual binomial clean weights within one cell of spacing 2."""
    i=n//2-w+1
    assert i>=0
    ans=[1.]
    for j in range(w-1):
        k=i+2*j
        ans.append(ans[-1]*(n-k)*(n-k-1)/((k+1)*(k+2)))
    return np.asarray(ans)/fsum(ans)


def integer_cell(n,g,w):
    t,a=coefficients(n,g)
    p=[comb(n,n//2-w+1+2*j) for j in range(w)]
    f=[0]*(len(t)+2*(w-1))
    c=f.copy()
    for j,v in enumerate(p):
        for i,(y,x) in enumerate(zip(t,a)):
            f[2*j+i]+=y*v
            c[2*j+i]+=x*v
    den=sum(p)<<(n+g)
    if n+g<=96:
        return float(sum(F(r*r*t[g],s*den) for r,s in zip(c,f)))
    return fsum((r*r*t[g])/(s*den) for r,s in zip(c,f))


def cell(u,n,g,w):
    """Square-over-linear score after weighting one actual clean cell.
    For a given total offset r from the left end of the cell, the possible
    noise counts are r-2j. Cancel the largest binomial factor in that row.
    """
    N=n+g
    p=central_prior(n,w)
    # Omit only totals whose whole set of states has negligible squared mass.
    active=np.flatnonzero(abs(u)>1e-36)
    a=max(0,active[0]-2*w)
    b=min(N+1,active[-1]+1+2*w)
    r=np.arange(a,b-1,dtype=float)
    logq=np.empty(b-a)
    logq[0]=0
    logq[1:]=np.cumsum(np.log((N-r)/(r+1)))
    size=b-a+2*(w-1)
    offset=np.arange(a,a+size)
    closest=np.minimum(offset,np.maximum(offset-2*(w-1),N//2))
    # It is fine for this reference index to have the other parity.
    peak=logq[np.clip(closest-a,0,b-a-1)]
    top=np.zeros(size)
    bottom=top.copy()
    for j,t in enumerate(p):
        dest=slice(2*j,2*j+b-a)
        v=np.exp(.5*(logq-peak[dest]))
        top[dest]+=t*u[a:b]*v
        bottom[dest]+=t*v*v
    assert np.min(bottom)>0
    ans=float(top@(top/bottom))
    assert -1e-12<=ans<=1+1e-12
    if N<=768:
        val=integer_cell(n,g,w)
        assert abs(ans-val)<3e-12,(n,g,w,ans,val)
    return ans


def discrete(full):
    out=[]
    for t in [16,64,256,1024]+([4096,16384] if full else []):
        for a,b in [(1,1),(4,1),(1,4),(16,1),(1,16),(2,1),(1,2)]:
            n=t*a
            g=t*b
            u=spin(n,g)
            for w in [1,2,3,4,5,8,16]:
                if 2*w-1>n:continue
                actual=cell(u,n,g,w)
                val=average(cells,g/n,w)
                if w==2:
                    k=2*sqrt(n*g)/(n+g)
                    assert abs(val-(1-k*k/sqrt(1+k*k)))<1e-13
                out.append(['sites',n,g,w,g/n,actual,val,actual-val])
                if a==b==1 and w==2:
                    print('n=g=%d, sites=2: %.12g, gap %+.3g'%(n,actual,actual-val))
    for m in [2,4,8,12]+([16,24,32] if full else []):
        # g=m^2 and n=m^4, so h=4w/m.
        g=m*m
        n=g*g
        u=spin(n,g)
        for w in sorted(set([1]+[round(m*h/4) for h in [.5,1,1.5,2,3,4,6,8,12]])):
            if not w:continue
            h=4*w/m
            actual=cell(u,n,g,w)
            val=average(widths,h)
            out.append(['width',n,g,w,h,actual,val,actual-val])
            if h==2 or m==32:
                print('n=%d g=%d h=%.3g: %.10g, gap %+.3g'%(n,g,h,actual,actual-val))
    return out

def continuous(full):
    from prism_rate import Grid
    rows=[]
    for s in [4,8,16,24]+([32] if full else []):
        g=s*s
        grid=Grid(g,multiple=2*s,width=3)
        for h in [.5,1,1.5,2,3,4,6,8,12]:
            m=round(6*s/h)
            assert m*h==6*s
            val=erf(3/sqrt(2))*average(widths,h)
            score=grid.quantized(m)
            rows.append(['Gaussian',0,g,m,h,score,val,score-val])
        print('g=%d Gaussian max gap %.7g'%(g,max(abs(a[-1]) for a in rows[-9:])))
    return rows


def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    full='--full' in sys.argv
    terms=discrete(full)
    terms.extend(continuous(full))
    if '--save' in sys.argv:
        with open('Prism-bins.csv','w',newline='',encoding='utf8') as out:
            wr=csv.writer(out,lineterminator='\n')
            wr.writerow('regime n g sites_or_bins scale evaluated predicted gap'.split())
            wr.writerows(terms)
    print('OK',len(terms),'comparisons, not tests against experimental data.')


if __name__=='__main__':main()
