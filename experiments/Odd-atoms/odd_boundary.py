"""Locked foreground score. This file does not read the CCD archive."""
from math import sqrt,fsum,erfc

QA=1/(1+2*sqrt(2*19/(3*20)))
QB=.5


def test(z,q):
    # z is the 1,2,3 histogram, not a list of individual shots.
    a,b,c=z
    total=a+b+c
    frac=b/total if total else None
    ev=fsum((p/q)**b*((1-p)/(1-q))**(a+c) for p in (.60,.72,.85))/3
    return frac,ev


def selftest():
    for i,limit in [(1,.057),(3,.176)]:
        sd=sqrt(.2**2+.19**2*i)
        t=.5-(.02+.04*i)
        assert .5*erfc(t/(sqrt(2)*sd))<limit
    assert .829*.472>3/8
    assert test((0,0,0),QA)==(None,1.)
    print('Null bounds checked',QA,QB)


if __name__=='__main__':selftest()
