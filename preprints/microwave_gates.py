"""No tolerance chosen by an individual temperature. Survival bands uniform
in threshold and simultaneous over 14 runs, conditional on the i.i.d. null.
A band violation diagnoses failure of at least one assumption.
"""
from microwave_order import series,save
import numpy as np
import math
H=6.62607015e-34
KB=1.380649e-23
F=8.81e9
KS=[2,3,4,5,8,10,16,20,32,64,100]

def ratio(N,k):
    return np.log1p(N)/np.log1p(N/k)

def bound(p,k,N):
    if N is None:return p/(k-(k-1)*p)
    return p**ratio(N,k)

def curve(x,delta,cap,k,missing,eps=None):
    # x chronologically independent under the null, rounded with error ≤ delta.
    # Test true survivor P(X_true>t) at t=xi+delta. Its empirical upper bound
    # is P(X_seen>xi). Lower at k*t uses P(X_seen>k*t+delta) with equality
    # (or exact threshold ties) excluded. Sup has a representative at such a t.
    n=len(x)+missing
    if eps is None:eps=math.sqrt(math.log(28/.01)/(2*n))
    y=np.unique(x)
    p=np.minimum(1,(n-np.searchsorted(x,y,side='right'))/n+eps)
    time=y+delta
    q=np.maximum(0,(len(x)-np.searchsorted(x,np.nextafter(k*time+delta,np.inf),side='right'))/n-eps)
    limit=bound(p,k,cap)
    i=np.argmax(q-limit)
    return [q[i]-limit[i],k,time[i],p[i],q[i],limit[i]]

def gate(t,x):
    x=np.sort(x)
    missing=(1000 if t<38 else 5000)-len(x)
    assert missing in range(3)
    N=1/np.expm1(H*F/(KB*t*1e-3))
    out=[]
    for delta in (0.,2e-5,.00025,.001,.003):
        for label,cap in [('thermal',N),('unrestricted',None)]:
            r=max(curve(x,delta,cap,k,missing)for k in KS)
            out.append([t,len(x),missing,N,delta,label,*r])
    return out
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    out=['T_mK n deficit occupation delta_s null gap k threshold_s P_high Q_low max_Q'.split()]
    for t,a,f in series():
        r=gate(t,a[:,2])
        out.extend(r)
        print(t,' '.join('%.5f'%b[6]for b in r),'k/t',r[2][7],round(r[2][8],6),r[3][7],round(r[3][8],6),flush=True)
    save('Microwave-gates.csv',out)
