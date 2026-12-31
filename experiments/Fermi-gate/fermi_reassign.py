"""Descriptive checks added after seeing the first two test results.
Exact within-packet reassignment of pulse-height ranks at fixed K, plus a
simple dead-time illustration. This does not change the original decisions.
"""
from math import comb
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.special import betainc
from fermi_gate import packets,predictor,gate,prob,KEEP,TARGET,N,P0
from fermi_report import save,filename,DATES,HOURS


def random_marks(h,u):
    """Mean score if the h visible positions are a uniform subset of all 64."""
    g,pi,ideal=predictor(h,gate(u))
    scores=[]
    for k in range(N+1):
        weights=np.array([comb(k,j)*comb(N-k,h-j) for j in range(h+1)])/comb(N,h)
        assert abs(weights.sum()-1)<1e-12
        hit=int(k==TARGET)
        scores.append(weights@((hit-pi)**2-(hit-g)**2)/P0**2)
    prior=[prob(N,k,gate(u)) for k in range(N+1)]
    assert abs(prior@np.array(scores)-ideal)<1e-12
    return np.array(scores),ideal


def constant_delay(spans,q,delay=2.6):
    """K distribution for 65 iid exponential gaps plus a common delay.
    Condition on the span. In the model the jth interior timestamp is
    j*delay + free_span*order_statistic_j of 64 independent uniforms.
    Spans are in microseconds. This ignores the overflow exception, timing
    quantization, pile-up, event-rate variation and mark-specific effects.
    """
    assert np.min(spans)>(N+1)*delay
    unique,n=np.unique(spans,return_counts=True)
    j=np.arange(1,N+1)
    tail=np.zeros(N)
    for i in range(0,len(unique),4096):
        v=unique[i:i+4096,None]
        thresholds=np.clip((q*v-delay*j)/(v-delay*(N+1)),0.,1.)
        tail+=n[i:i+4096]@betainc(j,N+1-j,thresholds)
    mass=-np.diff(np.r_[len(spans),tail,0.])/len(spans)
    assert mass.min()>=-1e-12
    return mass


def score_contrast(x):
    return (x[0]+x[2])/2-x[1]


def main(root,write=False):
    with open('Fermi-contrast.csv',encoding='ascii') as f:
        actual={(r['test'],r['hour'],int(r['h'])):float(r['contrast'])
                for r in csv.DictReader(f) if float(r['offset'])==.8}
    rows=[]
    hist=[]
    us=(-.8,0.,.8)
    ref=np.array([[random_marks(h,u)[1] for h in KEEP] for u in us])
    values=np.array([[random_marks(h,u)[0] for h in KEEP] for u in us])
    for label,day,det in DATES:
        day_f=[]
        for hh in HOURS:
            f=root/filename(day,det,hh)
            raw,t,b=packets(f)
            clock=t[:,1:65]-t[:,0,None]
            span=t[:,-1]-t[:,0]
            masses=[]
            illustrative=[]
            for u in us:
                q=gate(u)
                k=(clock<q*span[:,None]).sum(axis=1)
                masses.append(np.bincount(k,minlength=N+1))
                illustrative.append(constant_delay(span,q)*len(t))
                hist.extend((label,hh,u,j,int(n),val) for j,(n,val) in
                       enumerate(zip(masses[-1],illustrative[-1])))
            day_f.append((len(t),np.array(masses),np.array(illustrative)))
        overall=tuple(sum(row[i] for row in day_f) for i in range(3))
        for hh,(size,obs,dead) in zip([*map(str,HOURS),'all'],[*day_f,overall]):
            def avg(vec):
                return score_contrast((values*vec[:,None,:]).sum(axis=-1)/size)
            perm=avg(obs)
            approx=avg(dead)
            for j,h in enumerate(KEEP):
                value=actual[label,hh,h]
                target=score_contrast(ref)[j]
                rows.append([label,hh,h,size,value,perm[j],target,value-perm[j],
                             perm[j]-target,approx[j]-target])
                if hh=='all' and h in (32,48,50,60):
                    print(label,h,'actual, uniform marks, ideal, mark gap, timing gap, delay example',
                          *['%.5f'%x for x in rows[-1][4:]],flush=True)
    if write:
        save('reassignment','test,hour,h,eligible,observed,reassigned,ideal,mark_gap,timing_gap,delay_example',rows)
        save('counts','test,hour,u,k,packets,delay_example',hist)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    main(Path(sys.argv[1]),'--save' in sys.argv)
