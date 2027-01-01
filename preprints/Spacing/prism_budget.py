"""Measured information in explicit tags on an ideal finite counter.

This is a deterministic calculation, not sampled or laboratory data.
The numerator uses scaled Krawtchouk amplitudes. For small blocks a
separate integer count calculation including all totals checks the result.
"""
from math import comb,sqrt,log,cos,pi,acos,fsum,floor,exp,lgamma
from fractions import Fraction as F
import csv
import sys
import numpy as np
from prism_bins import spin,coefficients


def logbin(n,x):
    return lgamma(n+1)-lgamma(x+1)-lgamma(n-x+1)-n*log(2)


def baseline(n,g):
    # n bits in each main block and g additional fair bits.
    return exp(logbin(n+g,n)-logbin(n+n+g,n)-n*log(2))


def raw_check(n,g,tab):
    row=[comb(n,k) for k in range(n+1)]
    # The hidden parity is on n errors. Swap g and n in coefficients().
    counts,contrast=coefficients(g,n)
    N=n+g
    dim=(1<<(N+n))
    ans=[]
    p=[*tab]
    rest=[1-sum(t.get(k,0.) for t in p) for k in range(n+1)]
    assert min(rest)>-1e-13
    p.append(dict(enumerate(rest)))
    for line in p:
        f=[0.]*(N+n+1)
        c=f.copy()
        for k,v in line.items():
            for i in range(N+1):
                f[i+k]+=row[k]*v*counts[i]
                c[i+k]+=row[k]*v*contrast[i]
        ans.append(fsum(c[i]**2/v for i,v in enumerate(f) if v>0)*comb(N,n)/dim)
    return ans


class Counter:
    def __init__(self,n,g):
        self.n=n
        self.g=g
        N=n+g
        self.N=N
        self.u=spin(g,n)
        self.clean=np.asarray([exp(logbin(n,k)) for k in range(n+1)])
        # Stable adjacent ratios for binomials. Anchor the centre by a log-gamma expression.
        def grid(L):
            r=np.arange(L,dtype=float)
            a=np.r_[0.,np.cumsum(np.log((L-r)/(r+1)))]
            return a-a[L//2]+logbin(L,L//2)
        self.logR=grid(N)
        self.logZ=grid(n+N)
        self.base=baseline(n,g)
        self.no=sqrt(self.base)*spin(N,n)

    def tag(self,tab,include_last=True):
        n=self.n
        g=self.g
        N=n+g
        den=np.ones(n+N+1)
        num=self.no.copy()
        scores=[]
        for mapping in tab:
            # Choose a common near-peak scale for this observation and message.
            active=sorted((k,v*self.clean[k]) for k,v in mapping.items() if v>0)
            if not active:
                scores.append(0.)
                continue
            lo=active[0][0]
            hi=active[-1][0]
            size=N+hi-lo+1
            t=np.arange(lo,lo+size)
            peak=self.logR[np.maximum(t-hi,np.minimum(t-lo,N//2))]
            top=np.zeros(size)
            bot=np.zeros(size)
            for k,pk in active:
                z=slice(k-lo,k-lo+N+1)
                v=np.exp(.5*(self.logR-peak[z]))
                top[z]+=pk*v*self.u
                bot[z]+=pk*v*v
            # If a reported output has zero mass, ignore its contribution.
            mask=bot>0
            scores.append(float(top[mask]@(top[mask]/bot[mask])))
            if include_last:
                scale=np.exp(.5*(peak-self.logZ[lo:hi+N+1]))
                num[lo:hi+N+1]-=scale*top
                den[lo:hi+N+1]-=scale**2*bot
        if include_last:
            assert np.min(den)>-1e-7
            mask=den>1e-8
            # For the selective channels evaluated below the fallback is well populated.
            # Check tiny denominators against a direct positive sum for small cases.
            if not np.all(mask) and n+N>90:
                assert np.max(np.abs(num[~mask]))<1e-12
            scores.append(float(num[mask]@(num[mask]/den[mask])))
        if 2*n+g<=90:
            direct=raw_check(n,g,tab)
            assert max(abs(a-b) for a,b in zip(scores,direct))<1e-9
        score=fsum(scores)
        assert 0<=score<1+2e-7
        return score


def focus(n,g,m,p):
    # Exact nonasymptotic design from the lower bound, with common phase.
    d=min(n,g)
    ang=acos((n+g-2*d)/(n+g))
    h=max(1,floor(sqrt(n)/m))
    out=[]
    for i in range(m):
        b=n//2-i*h
        a=max(b-h+1,0)
        out.append({k:(1+((-1)**k if n>=g else 1)*cos(ang*(b-k)+p*pi/2))/2
                    for k in range(a,b+1)})
    return out


def bins(n,g,step):
    # Right and left of a three sigma window, retain only fallback.
    end=min(n,int(n/2+1.5*sqrt(n)))
    start=n-end
    mod=2 if n>=g else 1
    maps=[]
    for base in range(start,end+1,step):
        for rem in range(mod):
            vals={k:1 for k in range(base,min(base+step,end+1)) if k%mod==rem}
            if vals:maps.append(vals)
    return maps

def run(full):
    for n in (8,12,16):
        for g in (1,3,n,2*n,3*n):
            c=Counter(n,g)
            for p in range(4):
                c.tag(focus(n,g,1,p))
            c.tag(bins(n,g,3),False)
            assert abs(float(F(comb(n+g,n),comb(n+n+g,n)))-c.base)<1e-12
    print('Direct small-count checks complete')
    table=[]
    ns=[16,64,256,1024]+([4096] if full else [])
    for n in ns:
        cases={1,n//4,n}
        if n<=256:cases.update([n*4,n*16])
        if n==64:cases.update([2,4,8,32,128,512,2048,4096,8192,16384,32768])
        for g in sorted(cases):
            L=n*sqrt(g)/(n+g)
            c=Counter(n,g)
            step=1+int(.4*sqrt((max(n,g)+1)/min(n,g)))
            b=bins(n,g,step)
            recovered=c.tag(b,False)
            for m in sorted({1,2,max(1,int(L/4)),max(1,int(L/2))}):
                if m>n//2:continue
                values=[c.tag(focus(n,g,m,j))for j in range(4)]
                v=min(1.,(m+1)/L)
                scale=v*(1-log(v))
                table.append([n,g,L,m+1,c.base,fsum(values)/4,max(values),scale,
                              step,len(b)+1,recovered])
                if m==1 and (g==n or n==64):
                    print('n=%d g=%d L=%.4g untagged=%.6g selective=%.6g bins=%d retained=%.5f'%(
                          n,g,L,c.base,max(values),len(b)+1,recovered))
    return table


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    values=run('--full' in sys.argv)
    if '--save' in sys.argv:
        with open('Prism-budget.csv','w',newline='',encoding='utf8') as out:
            writer=csv.writer(out,lineterminator='\n')
            writer.writerow('n g L symbols untagged four_phase_mean four_phase_max scale bin_width bin_symbols retained_bin_contribution'.split())
            writer.writerows(values)
    print(len(values),'finite designs checked. Values below double precision may display as zero.')
