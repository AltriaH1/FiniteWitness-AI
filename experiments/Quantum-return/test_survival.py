"""Independent LP / all-triples / exact synthetic / spectral checks.
Requires NumPy and SciPy in addition to survival.py. No experimental data.
"""
import itertools
import math
import json
import numpy as np
from scipy.optimize import linprog
import survival as sv


def lp(t,l,u,s,p,k):
    # Optimize adjusted log gain, one free variable per time, with one
    # nonnegative radius variable. No envelopes or triple enumeration.
    n = len(t)
    eye = np.eye(n)
    slopes = np.diff(eye,axis=0)/np.diff(t)[:,None]
    d = -np.diff(slopes,axis=0)
    offset = k*t**2/2-p*np.log(np.cos(s*t))
    A = np.column_stack((np.vstack((d,eye,-eye)),np.r_[np.zeros(n-2),-np.ones(2*n)]))
    b = np.r_[np.zeros(n-2),u+offset,-l-offset]
    ok = np.isfinite(b)
    z = linprog(np.r_[np.zeros(n),1],A_ub=A[ok],b_ub=b[ok],
                bounds=[(None,None)]*n+[(0,None)],method='highs',
                options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    assert z.success
    return z.fun


def run(seed=902013):
    rng = np.random.default_rng(seed)
    errs = []
    ev = []
    for i in range(900):
        n = int(rng.integers(3,16))
        t = np.cumsum(rng.uniform(.02,2,n))
        sigma = rng.uniform(.01,1.54)/t[-1]
        p = int(rng.integers(1,3))
        k = rng.uniform(0,1)
        y = rng.normal(0,2,n)
        l = y-rng.uniform(0,1,n)
        u = y+rng.uniform(0,1,n)
        if i%4==0:
            l[rng.integers(n)] = -np.inf
        ans,w,h = sv.bounds(t,l,u,sigma,p,k)
        err=abs(lp(t,l,u,sigma,p,k)-ans)
        errs.append(err)
        assert err < 1e-8
        test = np.array(h)+p*np.log(np.cos(t*sigma))
        assert np.max(np.r_[test-u,l-test])<=ans+2e-11
        assert np.diff(np.diff(np.array(h)+k*t*t/2)/np.diff(t)).min()>=-1e-10
        if w:
            d=sv.penalty(t,sigma,p,k)
            assert abs(sv.excess(t,l+d,u+d,*w)-2*ans)<1e-10
        tol = rng.random()/10
        k = k/t[-1]**2
        f = sv.floor(t,np.exp(y),tol,p,k)
        g,_= sv.by_triples(t,np.exp(y),tol,p,k)
        ev.append(abs(f['hi']-g)*t[-1])
        assert ev[-1]<2e-8
    exact = []
    for _ in range(1000):
        t = np.cumsum(rng.uniform(.02,.9,int(rng.integers(3,30))))
        p = int(rng.integers(1,3))
        s = rng.uniform(.25,1.5)/t[-1]
        a,b = rng.uniform(-7,7,size=2)
        y = np.cos(s*t)**p*np.exp(a+b*t/t[-1])
        e = abs(sv.floor(t,y,power=p)['hi']/s-1)
        exact.append(e)
        assert e < 1e-8
    # Gaussian confound. With kappa=1 the inferred lower limit must vanish.
    t = np.linspace(.1,1.4,14)
    y = np.exp(-.5*t*t)
    gaussian = [sv.floor(t,y,kappa=k)['hi'] for k in (0.,1.)]
    assert gaussian[0]>.8 and gaussian[1]==0
    # Individual random finite spectra. Standardize within each row.
    tested = 0
    min_slack = [1.,1.,1.,1.]
    for i in range(40):
        rows,n = 1000,int(rng.integers(2,19))
        x = rng.standard_t(2.4,size=(rows,n))
        w = rng.dirichlet(np.ones(n),size=rows)
        x = x-(w*x).sum(1)[:,None]
        x /= np.sqrt((w*x*x).sum(1)[:,None])
        d = (w*(np.abs(x)-1)**2).sum(1)
        z = rng.uniform(.09,1.54,rows)
        a = z*rng.uniform(0,.88,rows)
        b = a+(z-a)*rng.uniform(.15,.85,rows)
        beta = (b-a)/(z-a)
        def f(t):return (w*np.exp(1j*x*t[:,None])).sum(1)
        fa,fb,fz = f(a),f(b),f(z)
        sharp = np.abs(fz)-np.cos(z)-d*(1-np.cos(z)-z*np.sin(z)/2)
        p = w*np.exp(1j*x*z[:,None])
        diff2 = (p*x).sum(1)**2-fz*(p*x*x).sum(1)
        tensor = 1-np.abs(diff2)
        def logc(t):return np.log(np.cos(t))
        def J(t):return t**2/2+t*np.sin(t)/2+2*(np.cos(t)-1)
        limit = logc(b)-(1-beta)*logc(a)-beta*logc(z)
        dev = np.log(fb)-(1-beta)*np.log(fa)-beta*np.log(fz)
        # |t|<pi/2 and real part positive after centering.
        complex_slack=limit-np.abs(dev)
        deficit=limit-dev.real-2*d*((1-beta)*J(a)+beta*J(z)-J(b))
        min_slack=[float(min(v,w.min())) for v,w in zip(min_slack,(sharp,tensor,complex_slack,deficit))]
        tested+=rows
    assert min(min_slack)>-1e-11
    # General test for the sharp tangent inequality, including larger arguments.
    a = rng.uniform(.001,np.pi/2,200000)
    x = np.exp(rng.uniform(-7,7,len(a)))
    sharp = np.cos(a*x)-np.cos(a)+.5*a*np.sin(a)*(x**2-1)-(1-np.cos(a)-.5*a*np.sin(a))*(x-1)**2
    assert np.min(sharp/(1+x*x))>=-2e-15
    # Multicomponent survival under distinct attenuations and positive backgrounds.
    nmixtures = 500
    for i in range(nmixtures):
        p = int(rng.integers(1,3))
        t = np.linspace(.03,1.49,21)
        y = rng.random()*np.exp(-t)
        for j in range(4):
            w = rng.dirichlet(np.ones(5))
            x = rng.normal(size=5)
            x = (x-w@x)
            x = x*rng.uniform(.1,1.)/np.sqrt(w@(x*x))
            y += np.abs(np.exp(1j*t[:,None]*x)@w)**p*np.exp(rng.uniform(-3,2)*t)
        assert sv.radius(t,y,1,p)[0]<1e-11
    return dict(seed=seed,lp_cases=len(errs),max_abs_lp_gap=max(errs),triples_cases=len(ev),
        max_abs_scale_gap_times_duration=max(ev),recovery_cases=len(exact),
        max_relative_error=max(exact),gaussian_apparent_and_corrected=gaussian,
        spectra=tested,min_slacks_MT_tensor_complex_stability=min_slack,
        tangent_cases=len(a),mixtures=nmixtures)


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
