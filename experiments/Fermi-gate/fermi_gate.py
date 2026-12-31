"""Physical time tags, energy-filtered counts and a specified time gate.
Python 3.10+, NumPy and Astropy. No network code. See the protocol for
the distinction between hardware events and the retrospective statistic.
"""
from pathlib import Path
from math import exp,comb,sqrt
import hashlib
import csv
import sys
import numpy as np

N=64
TARGET=N//2
KEEP=(32,40,48,50,52,54,56,60)
TILTS=(-1.2,-.8,-.4,0.,.4,.8,1.2)
P0=comb(N,TARGET)/2**N
C=np.array([[comb(n,j) for j in range(N+1)] for n in range(N+1)],float)


def gate(u):
    return 1/(1+exp(-2*u/sqrt(N)))


def prob(n,j,q):
    if j<0 or j>n:return 0.
    return comb(n,j)*q**j*(1-q)**(n-j)


def predictor(h,q):
    baseline=prob(N,TARGET,q)
    outcomes=np.array([prob(N-h,TARGET-j,q) for j in range(h+1)])
    ph=np.array([prob(h,j,q) for j in range(h+1)])
    target=ph@((outcomes-baseline)**2)/P0**2
    assert abs(ph@outcomes-baseline)<1e-12
    return outcomes,baseline,target


def packets(path):
    from astropy.io import fits
    with fits.open(path,memmap=False) as f:
        assert all(t.verify_checksum()==1 and t.verify_datasum()==1 for t in f)
        ev=f['EVENTS']
        assert ev.header['DETNAM']=='NAI_'+str(int(path.name.split('_')[2][1:],16)).zfill(2)
        stamp=np.rint(ev.data['TIME']*1e6).astype('int64')
        bins=np.array(ev.data['PHA'],dtype=np.int16)
        gti=f['GTI'].data
        starts=np.rint(gti['START']*1e6).astype('int64')
        ends=np.rint(gti['STOP']*1e6).astype('int64')
    assert stamp.shape==bins.shape and bins.min()>=0 and bins.max()<128
    size=N+2
    n=len(stamp)//size
    t=stamp[:n*size].reshape(n,size)
    b=bins[:n*size].reshape(n,size)
    good=np.zeros(n,dtype=bool)
    for x,y in zip(starts,ends):
        good|=(t[:,0]>=x)&(t[:,-1]<=y)
    duration=t[:,-1]-t[:,0]
    good&=(duration>0)&(duration<=500000)&(np.diff(t)>=0).all(axis=1)
    raw=(path.name,len(stamp),n,int(good.sum()),int((np.diff(stamp)==0).sum()),hashlib.sha256(path.read_bytes()).hexdigest())
    return raw,t[good],b[good,1:-1]


def expectation(g,e,b,above,out):
    """Average predictions and squared predictions over all ties at the cutoff.
    g equal-channel events, e early among them, b retained from that group.
    above counts early events with an energy channel strictly above the cutoff.
    """
    deterministic=(e==g)|(e==0)|(b==g)
    y=above+np.minimum(e,b)
    mean=out[np.clip(y,0,len(out)-1)].copy()
    mean2=mean*mean
    ix=np.flatnonzero(~deterministic)
    if len(ix):
        z=np.zeros(len(ix))
        a,d,l,h=(v[ix] for v in (g,e,b,above))
        mean[ix]=0
        mean2[ix]=0
        for j in range(int(np.minimum(d,l).max())+1):
            good=(j<=d)&(j<=l)&(l-j<=a-d)
            w=C[d[good],j]*C[(a-d)[good],l[good]-j]/C[a[good],l[good]]
            values=out[h[good]+j]
            z[good]+=w
            mean[ix[good]]+=w*values
            mean2[ix[good]]+=w*values**2
        assert abs(z-1).max()<2e-12
    return mean,mean2


def measure(t,bins,hs=KEEP,us=TILTS):
    x=t[:,1:-1]-t[:,0,None]
    span=t[:,-1]-t[:,0]
    order=np.sort(bins,axis=1)
    shape=(len(t),len(hs),len(us))
    gain=np.empty(shape)
    means=np.empty(shape)
    mu=np.empty((len(t),len(us)))
    theory=np.empty((len(hs),len(us)))
    early=[x<span[:,None]*gate(u) for u in us]
    hits=[a.sum(axis=1)==TARGET for a in early]
    for r,h in enumerate(hs):
        cut=order[:,N-h,None]
        gt=bins>cut
        eq=bins==cut
        g=eq.sum(axis=1)
        b=h-gt.sum(axis=1)
        assert np.all((b>=1)&(b<=g))
        for c,(u,flag,goal) in enumerate(zip(us,early,hits)):
            out,p,th=predictor(h,gate(u))
            above=(gt&flag).sum(axis=1)
            e=(eq&flag).sum(axis=1)
            q,q2=expectation(g,e,b,above,out)
            # Improvement in squared prediction loss versus the fixed baseline.
            gain[:,r,c]=(2*goal*(q-p)-q2+p*p)/P0**2
            means[:,r,c]=q
            mu[:,c]=goal
            theory[r,c]=th
    return gain,means,mu,theory


def contrast(a,j=2):
    i=a.shape[-1]//2
    return (a[...,i+j]+a[...,i-j])/2-a[...,i]


def inspect(path):
    raw,t,b=packets(path)
    print(*raw,flush=True)
    if len(t)==0:return
    gain,means,hits,theory=measure(t,b)
    g=contrast(gain)
    print('hits',hits.mean(axis=0).round(5))
    for i,h in enumerate(KEEP):
        print(h,'central %.4f ideal %.4f contrast %.4f ideal %.4f iid se %.4f'%
              (gain[:,i,3].mean(),theory[i,3],g[:,i].mean(),contrast(theory)[i],g[:,i].std(ddof=1)/sqrt(len(t))))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Keep assertions enabled')
    for name in sys.argv[1:]:inspect(Path(name))
