"""Oscillator-only forecasts and interval checks for the new K values.

This calculation deliberately never opens Spin-infer.csv. It needs
spin_prices.py, spin_trial.py, spin_enclose.py and spin_refine.py.
Requires NumPy and SciPy for the proposals, only integers and rational
arithmetic for the actual interval test. Run with assertions enabled.
"""
from spin_prices import coefficients,Transform,save_csv
from spin_trial import estimate
from spin_refine import refine, rat
from fractions import Fraction as F
from scipy.optimize import brentq
import numpy as np
import sys
import math


def generate(K,m,M):
    """Solve the oscillator scalar test, including a leading tail estimate.
    The truncation and tail approximation are for choosing intervals only.
    """
    b,c,bk,ck = coefficients(K,M)
    rt = math.sqrt(K)
    a = bk[:m+1]/b[:m+1]
    alpha = 1-ck/(c*rt)
    H = Transform(np.ones(m+1),np.ones(M))
    def score(beta):
        return (1+math.sqrt(beta*rt)/K)/2
    def objective(beta):
        w = 1/(rt*beta-1)
        gamma = a[1:]/(beta-a[1:])-w
        v = alpha/(1+w*alpha)
        x = estimate(K,m,M,score(beta))
        X = np.r_[1.,-x]
        t = H.tr(X)
        val = (x*x/(gamma*b[1:m+1])).sum()+(v*2/math.pi*c*t*t).sum()
        val += (1-1/K)*X.sum()**2/(12*(math.pi*M)**1.5)
        return val-(1-beta)/(1+w*(1-beta))
    beta = brentq(objective,.8,.999999,xtol=5e-15)
    p = score(beta)
    return p,estimate(K,m,M,p)


def certify(K):
    m,M=8192,32768
    p,x=generate(K,m,M)
    mid=round(p*10**14)
    def digits(i):
        return '0.'+str(i).zfill(14)
    lo,hi=digits(mid-12),digits(mid+12)
    v=[rat(F(round(float(z)*10**21),10**21)).mid() for z in x]
    print(K,'proposal',format(p,'.14f'),flush=True)
    res=refine(K,m,M,lo,hi,v)
    print('certified',K,lo,hi,flush=True)
    return res


if __name__=='__main__':
    if not __debug__:
        sys.exit('assertions needed')
    rows=[certify(k) for k in (9,11,31)]
    if '--save' in sys.argv:
        save_csv('Spin-new-intervals.csv',
                 'K m M lower upper primal_lower chi_lower remote_lower gap_lower '
                 'dual_upper chi_upper remote_upper gap_upper',rows)
