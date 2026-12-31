"""Exploratory forward model for the recorded odd totals.

Model ingredients and constants are from Quensen et al., Nat. Phys. (2026),
Methods, doi:10.1038/s41567-026-03302-7. This is an approximate sensitivity
exercise, not their code or a refit. No detection correction of the scores.
"""
from functools import lru_cache
from math import comb,fsum,erfc,sqrt,exp
from collections import Counter
from pathlib import Path
import csv
import sys
from odd_score import score,TOTALS

# a, removal probability, Gaussian intercept and slope, in plus/minus order
ARMS=[(.0551,.00042,.168,.164),(.0218,.011,.1466,.107)]


def bin_p(n,k,p):
    return comb(n,k)*p**k*(1-p)**(n-k)


def gauss(i,k,s):
    x=(k-i-.5)/(sqrt(2)*s)
    y=(k-i+.5)/(sqrt(2)*s)
    if k==0:return .5*erfc(-y)
    return .5*(erfc(x)-erfc(y)) if x>=0 else .5*(erfc(-y)-erfc(-x))


@lru_cache(None)
def detector(i,arm,model):
    """Probabilities for 0 through 13, keeping the overflow out of the modelled cells."""
    a,loss,s0,s1=ARMS[arm]
    if 'add' not in model:a=0.
    if 'remove' not in model:loss=0.
    if 'soft' in model:s1=[.149,.104][arm]
    if 'wide' in model:s1=[.179,.110][arm]
    calibration=sqrt(1.052)-1 if 'offset' in model else 0.
    # Poisson after loss by independent thinning. Surviving source plus additions.
    x=a*(1-loss)
    pois=[exp(-x)]
    for j in range(1,10):pois.append(pois[-1]*x/j)
    arrivals=Counter()
    for j in range(i+1):
        p=bin_p(i,j,1-loss)
        if p:
            for k,y in enumerate(pois):
                if y:arrivals[j+k]+=p*y
    shifted=Counter()
    for j,v in arrivals.items():
        for k in range(j+1):
            p=bin_p(j,k,calibration)
            if p:shifted[j+(-k if arm==0 else k)]+=v*p
    if 'blur' not in model:return tuple(shifted[k] for k in range(14))
    return tuple(fsum(v*gauss(j,k,sqrt(s0*s0+s1*s1*j))for j,v in shifted.items())
                 for k in range(14))


def source(base,limit):
    # No scenario 7 data are used for this prior. Divide each odd total equally
    # between its two neighboring pair numbers.
    m=Counter()
    target=Counter()
    orig=base/'ccd_image_evaluation_results.csv'
    with (orig if orig.is_file() else Path('Odd-rows.csv')).open(newline='') as f:
        for r in csv.DictReader(f):
            n=(int(r['N_+'])+int(r['N_-']) if 'N_+' in r else int(r['plus'])+int(r['minus']))
            s=int(r['scenario'])
            if 2<=s<=6:
                m[n//2]+=.5
                m[(n+1)//2]+=.5
            if s==7 and n in TOTALS:target[n]+=1
    return [m[j] for j in range(limit+1)],target


def fore(weights,model):
    out=Counter()
    for j,p in enumerate(weights):
        for r in range(0,2*j+1,2):
            # Twin-number source rotated by exactly pi/2.
            z=p*comb(r,r//2)*comb(2*j-r,j-r//2)/(1<<(2*j))
            a=detector(r,0,model)
            b=detector(2*j-r,1,model)
            for n in TOTALS:
                for k in range(n+1):
                    out[n,k]+=z*a[k]*b[n-k]
    return out

def main(base,save=False):
    rows=[]
    common=('add','remove','offset','blur')
    for model in [common,common+('soft',),common+('wide',),('add',),('remove',),('offset',),('blur',),
                  ('add','remove'),('add','remove','blur'),('add','remove','offset'),common+('short',),
                  common+('long',),common+('flat',)]:
        limit=12 if 'short' in model else 28 if 'long' in model else 20
        weights,target=source(base,limit)
        if 'flat' in model:weights=[1.]*(limit+1)
        data=fore(weights,model)
        estimate=0.
        parity=0.
        for n in TOTALS:
            mass=fsum(data[n,i] for i in range(n+1))
            mu=fsum(data[n,i]*score(n,i) for i in range(n+1))/mass
            estimate+=mu*target[n]/sum(target.values())
            raw=fsum(data[n,i]*(-1)**i for i in range(n+1))/mass
            parity+=raw*target[n]/sum(target.values())
            rows.append(['+'.join(model),n,mu,mass,raw])
        rows.append(['+'.join(model),'pool',estimate,'',parity])
        print('%42s %.7f'%('+'.join(model),estimate))
    if save:
        with open('Odd-sensitivity.csv','w',encoding='utf8',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(['channel','total','predicted_W','relative_mass','plus_parity'])
            w.writerows(rows)


if __name__=='__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path('LUH'),'--save' in sys.argv)
