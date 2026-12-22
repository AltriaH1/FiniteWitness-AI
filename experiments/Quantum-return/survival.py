"""Sharp finite tests for log-convexly attenuated survival amplitudes.

Python >=3.10. Frequencies are angular. Use power=2 for probabilities,
power=1 for overlap moduli. Error radii are deterministic log distances.
A negative lower log endpoint can be -inf. No external libraries required.
Public numerical companion by FiniteWitness-AI.
"""
import itertools
import math


def grid(t):
    t = tuple(float(x) for x in t)
    if len(t) < 3 or not all(math.isfinite(x) and x >= 0 for x in t):
        raise ValueError("Need at least three finite nonnegative times")
    if not all(x < y for x,y in zip(t, t[1:])):
        raise ValueError("Strictly increasing times required")
    return t


def logs(y):
    if not all(math.isfinite(x) and x > 0 for x in y):
        raise ValueError("Observations must be positive and finite")
    return tuple(math.log(x) for x in y)


def penalty(t, s, power=1., kappa=0.):
    """If (log g)'' >= -kappa, add kappa*t*t/2, then remove reference cosine."""
    if not (0 <= s and 0 < power < math.inf and 0 <= kappa < math.inf):
        raise ValueError("Invalid scale, power or gain curvature")
    if s*t[-1] >= math.pi/2:
        raise ValueError("Window reaches first possible zero")
    return tuple(-power*math.log(math.cos(s*x))+0.5*kappa*x*x for x in t)


def hull(t, upper):
    """Return indices of the lower hull of a finite array on an ordered grid."""
    if len(t) != len(upper) or not all(math.isfinite(a) for a in upper):
        raise ValueError("Need one finite upper endpoint per time")
    h = []
    for k, x in enumerate(t):
        while len(h) >= 2:
            i,j = h[-2:]
            if (upper[j]-upper[i])*(x-t[j]) < (upper[k]-upper[j])*(t[j]-t[i]):
                break
            h.pop()
        h.append(k)
    return h


def above(t, lower, upper):
    """Max positive lower-endpoint excess over the upper-endpoint convex minorant.
    A triple certifies infeasibility when excess > 0. The returned minorant is
    a feasible fit on success. t must already have passed grid().
    """
    if len(t) != len(lower) or len(t) != len(upper) or not all(a <= b for a,b in zip(lower,upper)):
        raise ValueError("Invalid bands")
    h = hull(t,upper)
    fit = list(upper)
    gap, witness = 0., None
    for i,k in zip(h,h[1:]):
        for j in range(i+1,k):
            b = (t[j]-t[i])/(t[k]-t[i])
            fit[j] = upper[i]+b*(upper[k]-upper[i])
            q = lower[j]-fit[j]
            if q > gap:
                gap, witness = q, (i,j,k)
    return gap, witness, fit


def bounds(t, l, u, s, power=1., kappa=0.):
    """Minimum additional symmetric log radius for log bands [l,u] at scale s.
    Return the radius, active triple if any, and log gain values for one fit.
    Use exp(gain)*cos(s*t)**power to obtain the fitted observations.
    """
    t = grid(t)
    if len(l) != len(t) or len(u) != len(t):
        raise ValueError("Length mismatch")
    adj = penalty(t,s,power,kappa)
    gap, w, fit = above(t,[a+d for a,d in zip(l,adj)],[b+d for b,d in zip(u,adj)])
    r = 0.5*gap
    return r,w,[a+r-0.5*kappa*x*x for x,a in zip(t,fit)]


def radius(t,y,s,power=1.,kappa=0.):
    """Minimum multiplicative error, expressed in natural log units."""
    a = logs(y)
    return bounds(t,a,a,s,power,kappa)


def floor_bands(t,l,u,power=1.,kappa=0.):
    """Strongest triple bound even if some times pass the first possible zero.

    The forbidden test is monotone because each triple stops rejecting when
    its own time horizon is reached. A feasible horizon containing all points
    yields exact finite compatibility. Otherwise interpret as a lower bound.
    A floating-point search, not interval arithmetic. Returns a bracketing
    scale pair, a triple witnessing rejection, and a short-window flag.
    """
    t = grid(t)
    n = len(t)
    if not (len(l)==len(u)==n):
        raise ValueError("Length mismatch")
    # Validate all points even if some are later dropped.
    a,b = 0., math.pi/(2*t[2])
    r,w,_ = bounds(t,l,u,0.,power,kappa)
    # Only for rounding at zero. Report the zero radius test separately if needed.
    if r <= 4e-15:
        return dict(lo=0.,hi=0.,witness=None,subcritical=True)
    for _ in range(65):
        s = (a+b)*0.5
        if not a < s < b:
            break
        m=n
        while m>=3 and t[m-1]*s >= math.pi/2:
            m-=1
        if m>=3:
            r,v,_ = bounds(t[:m],l[:m],u[:m],s,power,kappa)
            if r>4e-15:
                a,w=s,v
                continue
        b=s
    return dict(lo=a,hi=b,witness=w,subcritical=b*t[-1] < math.pi/2)


def floor(t,y,err=0.,power=1.,kappa=0.):
    """One deterministic worst-case log error radius for all samples."""
    a = logs(y)
    return floor_bands(t,[x-err for x in a],[x+err for x in a],power,kappa)


def excess(t, l, u, i,j,k):
    return l[j]-((t[k]-t[j])*u[i]+(t[j]-t[i])*u[k])/(t[k]-t[i])


def by_triples(t,y,err=0.,power=1.,kappa=0.):
    """Independent (slow) search. Invert every individual chord separately."""
    t = grid(t)
    a = logs(y)
    if len(a)!=len(t) or err<0 or kappa<0 or power<=0:
        raise ValueError("Invalid inputs")
    s,w=0.,None
    for i,j,k in itertools.combinations(range(len(t)),3):
        g = excess(t,a,a,i,j,k)-2*err-kappa*(t[j]-t[i])*(t[k]-t[j])/2
        if g <= 8e-15:
            continue
        left,right=0.,math.pi/(2*t[k])
        weight=(t[k]-t[j])/(t[k]-t[i])
        for _ in range(60):
            trial=(left+right)/2
            if trial*t[k] >= math.pi/2:
                right=trial
                continue
            logs_at = [math.log(math.cos(trial*t[v])) for v in (i,j,k)]
            lim = power*(logs_at[1]-weight*logs_at[0]-(1-weight)*logs_at[2])
            if lim<g:
                left=trial
            else:
                right=trial
        if left>s:
            s,w=left,(i,j,k)
    return s,w
