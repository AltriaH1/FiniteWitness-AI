"""Predict next dwell using the earlier clock only. 47 mK defines the
candidate line and the direction of rotation. Model freeze precedes the
first phase analysis of 40, 43, 50, 52 and 58. Marginal summaries and rank
autocorrelations are NOT hidden. This is an internal cross-run challenge.
"""
from microwave_order import np,series,save
from scipy.optimize import minimize_scalar
from scipy.special import xlogy,logsumexp
F=102.39863
HOLD=(40,43,50,52,58)
D=1200
def fit(c,g):
    # Scan only *overhead* residuals on the prefix.
    p=g-g.mean()
    def cost(f):return -abs(np.exp(2j*np.pi*f*c)@p)**2/(p@p)
    fs=F+np.arange(-80,81)*.0001
    f=min(fs,key=cost)
    opt=minimize_scalar(cost,bounds=(f-.0001,f+.0001),method='bounded',options={'xatol':1e-11})
    return opt.x,-opt.fun

def phase(c,g,f,d):
    # g[j] is known at the END of trial j. Use it only for i>j.
    z=np.exp(2j*np.pi*f*c)
    ph=z*(g-g[:d].mean())
    total=np.r_[0j,np.cumsum(ph)]
    stop=np.arange(d,len(c))
    def feature(width,rotation=.50):
        start=np.maximum(0,stop-width)
        past=total[stop]-total[start]
        return (z[stop]*np.exp(-1j*(np.angle(past)+rotation))).real
    return feature

def log_ratio(y,q):
    y=y.astype(float)
    p=y.mean()
    return (xlogy(y,q)+xlogy(1-y,1-q)).sum()-len(y)*(xlogy(p,p)+xlogy(1-p,1-p))

def score(a,d=D):
    c=a[:-1,5] # preceding clock
    x=a[1:,2]
    g=a[1:,5]-c-x
    f,power=fit(c[:d],g[:d])
    b=np.median(x[:d])
    y=x[d:]>b
    probes=[phase(c,g,v,d) for v in (f,F)]
    z=probes[0](480)
    # Primary: log score for a fixed-direction sinusoid versus fitted iid.
    ll=log_ratio(y,.5+.05*z)
    # Secondary mixture: the arithmetic mean of likelihood ratios,
    # including off-direction bets for transfer to other temperatures.
    options=[log_ratio(y,.5+amp*func(width,rot))for func in probes
        for width in (160,480,1440)for rot in (.5,-.5,1.5,.5+np.pi)for amp in (.025,.05,.10)]
    mix=logsumexp(options)-np.log(len(options))
    return [f,power,b,len(y),y.mean(),y[z>.5].mean(),y[z<-.5].mean(),np.corrcoef(z,y)[0,1],ll,mix]

def main():
    out=['T_mK forecast Hz prefix_power median_s n_test frac_long high_phase low_phase corr logLR logMix'.split()]
    for t,a,rate in series():
        r=score(a,min(D,len(a)//2))
        out.append([t,'challenge'if t in HOLD else ('training'if t==47 else 'other'),*r])
        print(t,' '.join('%.7g'%v for v in r),flush=True)
    for k in [-2,-1]:
        print('challenge total',sum(r[k]for r in out[1:]if r[0]in HOLD))
    save('Microwave-forecast.csv',out)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    main()
