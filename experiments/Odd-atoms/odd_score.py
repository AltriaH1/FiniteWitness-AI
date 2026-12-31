"""Frozen scoring rules for odd totals. No experimental records needed."""
from math import comb,cos,sin,sqrt,log,fsum,pi

TOTALS=(3,5,7,9,11,13)


def score(n,r):
    assert n in TOTALS and 0<=r<=n
    return (-1)**r*(n-2*r)*2/(n+1)


def features(n,r):
    w=score(n,r)
    d=w-2/(n+1)
    a=min(r,n-r)
    return (w,d,log(1+d/4),int(a==0),int(a==1),
        log(0.8/0.6) if a==0 else log(0.2/0.4) if a==1 else 0.)


def beam(n,k,theta):
    # Rotation from k particles in the first mode.
    a,b=cos(theta/2),sin(theta/2)
    co=[1.]
    for x,y in [(b,a)]*k+[(a,-b)]*(n-k):
        co=[x*t+y*u for t,u in zip(co+[0],[0]+co)]
    p=[comb(n,k)/comb(n,r)*c*c for r,c in enumerate(co)]
    assert abs(fsum(p)-1)<2e-12
    return p


def mean_score(n,k,theta):
    return fsum(p*score(n,r) for r,p in enumerate(beam(n,k,theta)))


def selftest():
    for n in TOTALS:
        for r in range(n+1):
            assert score(n,r)==score(n,n-r)
            if r<n:
                assert abs((score(n,r)+score(n,r+1))/2-(-1)**r*2/(n+1))<1e-12
            assert abs(mean_score(n,r,pi/2)-int(abs(n-2*r)==1))<5e-12
        assert abs(fsum(score(n,r)*comb(n,r) for r in range(n+1))/(1<<n))<1e-12
        p=beam(n,n//2,pi/2)
        for i in range((n+1)//2):
            assert abs((n-2*i)*p[2*i+1]-(2*i+1)*p[2*i])<1e-12
    print('OK. Singleton bound, rotation identity and adjacent ratios for all planned totals.')


if __name__=='__main__':selftest()
