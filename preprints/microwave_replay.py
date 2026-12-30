"""Independent causal score replay and additional diagnostics.
A row's clock, its duration and the inferred latency are all delivered to
the primary predictor only after it has made that row's prediction.
"""
from microwave_forecast import fit,phase,score,F,D,HOLD
from microwave_order import np,series,save
from math import log,sin,cos,atan2,pi,fsum
from statistics import median
from collections import deque
from scipy.stats import rankdata

class Replay:
    def __init__(self,wall,wait,f,d,width=480):
        assert len(wait)==len(wall)==d+1
        self.f=f
        self.c=wall[-1]
        self.stop=median(wait[1:])
        g=[b-a-x for a,b,x in zip(wall,wall[1:],wait[1:])]
        self.base=fsum(g)/d
        self.buf=deque(maxlen=width)
        self.z=0j
        for a,t in zip(wall,g):self.push(a,t)
    def push(self,c,g):
        w=2*pi*self.f*c
        v=(g-self.base)*complex(cos(w),sin(w))
        if len(self.buf)==self.buf.maxlen:self.z-=self.buf[0]
        self.buf.append(v)
        self.z+=v
    def predict(self):
        return cos(2*pi*self.f*self.c-atan2(self.z.imag,self.z.real)-.50)
    def update(self,wall,wait):
        self.push(self.c,wall-self.c-wait)
        self.c=wall

def ll(z,y):
    q=.5+.05*z
    p=y.mean()
    return float(np.where(y,np.log(q/p),np.log((1-q)/(1-p))).sum())
def markov(z,y):
    # Compare with the best stationary two-state Markov model on the
    # test suffix. Challenger can use the previous binary response.
    v=np.zeros(2); n=np.zeros(2)
    s=0.
    for i in range(1,len(y)):
        h=int(y[i-1])
        p=(v[h]+10)/(n[h]+20)
        odds=p/(1-p)*np.exp(.20*z[i])
        r=odds/(1+odds)
        s+=log(r if y[i]else 1-r)
        v[h]+=y[i]
        n[h]+=1
    return s-sum(b*log(b/m)+(m-b)*log(1-b/m)for b,m in zip(v,n)if 0<b<m)

def one(t,a):
    d=min(D,len(a)//2)
    c=a[:-1,5]
    x=a[1:,2]
    g=a[1:,5]-c-x
    f,power=fit(c[:d],g[:d])
    u=Replay(a[:d+1,5].tolist(),a[:d+1,2].tolist(),f,d)
    zz=[];yy=[]
    for i in range(d+1,len(a)):
        zz.append(u.predict())
        # Only here do we read the next switch.
        yy.append(a[i,2]>u.stop)
        u.update(a[i,5],a[i,2])
    z=np.array(zz)
    y=np.array(yy)
    ref=phase(c,g,f,d)(480)
    assert np.max(abs(z-ref))<1e-8
    for cut in (d,d+101,(d+len(c))//2,len(c)-1):
        # Change the current and all later lifetimes, and all end clocks.
        altered=a.copy()
        altered[cut+1:,2]=.333
        altered[cut+1:,5]=a[cut,5]+np.arange(1,len(a)-cut)*.667
        left=altered[:-1,5]
        gg=altered[1:,5]-left-altered[1:,2]
        b,_=fit(left[:d],gg[:d])
        new=phase(left,gg,b,d)(480)
        assert np.allclose(z[:cut-d+1],new[:cut-d+1],atol=1e-8,rtol=0)
    refscore=score(a,d)
    assert abs(ll(z,y)-refscore[-2])<1e-7
    scores=[ll(phase(c,g,fix,d)(480),y)for fix in
            [F,100.,102.,102.3,102.5,102.8,104.,120.]]
    high=z>.5;low=z<-.5
    mh=high.sum()
    ml=low.sum()
    R=rankdata(x[d:])
    cc=lambda v:np.corrcoef(z,v)[0,1]
    return [t,f,len(y),mh,y[high].sum(),ml,y[low].sum(),ll(z,y),markov(z,y),*scores,
        cc(g[d:]),cc(R),cc(rankdata(a[d:-1,2])),cc(a[d+1:,3]),cc(a[d+1:,4]),
        g[d:][high].mean(),g[d:][low].mean(),x[d:][high].mean(),x[d:][low].mean()]
def main():
    rows=['T_mK Hz suffix_n high_n high_long low_n low_long primary markov exact_F H100 H102 H102_3 H102_5 H102_8 H104 H120 corr_gap corr_rank corr_prerank corr_current corr_voltage gap_high gap_low wait_high wait_low'.split()]
    for t,a,f in series():
        rows.append(one(t,a))
    vv=np.array([row for row in rows[1:]if row[0]in HOLD])
    assert len(vv)==5 and int(vv[:,2].sum())==18992
    print('direct replay and altered suffix tests passed')
    for v in vv:print(*v[:9])
    print('sum',vv[:,2:17].sum(axis=0).round(6))
    save('Microwave-replay.csv',rows)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    main()
