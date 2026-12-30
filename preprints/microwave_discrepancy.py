"""Best uniform discrepancy from any exponential. No bandwidth estimate
enters the data reduction. Exact certification follows separately.
"""
import numpy as np
from microwave_order import series,save
from microwave_memory import pack
DELTAS=[0,20,250,1000,3000,5000,10000,20000,40000]
def best(x,n,d):
    # Work with the archival ticks. Missing positions are arbitrary.
    short=x/102400+d/1.e6
    long=x/102400-d/1.e6
    vis=len(x)
    j=np.arange(vis)
    a=1-(j+1)/n
    b=(vis-j)/n
    def crossing(e):
        h=a+e
        l=b-e
        with np.errstate(all='ignore'):
            r=np.where((short==0)&(h<1),np.inf,np.where(h<1,-np.log(h)/short,0))
            u=np.where((long>0)&(l>0),-np.log(l)/long,np.inf)
        i=np.argmax(r)
        m=np.argmin(u)
        return r[i],u[m],i,m
    lo=0.;hi=1.
    for _ in range(31):
        mid=(lo+hi)/2
        r,u,i,m=crossing(mid)
        if r>u:lo=mid
        else:hi=mid
    v=int(lo*10000)
    if v<1:return None
    r,u,i,m=crossing(v/10000)
    if np.isinf(u):return None
    if np.isinf(r):r=u*1.01
    rate=int(round(1.e9*(r+u)/2))
    if not u<rate/1.e9<r:return None
    return [v,int(i)+1,int(m)+1,rate]
def main():
    rows=['T_mK n_observed n_model delta_us err_1e4 early_index late_index rate_1e9'.split()]
    for t,a,f in series():
        x,n=pack(a,t)
        R=[]
        for d in DELTAS:
            vals=[]
            for h in range(len(x),n+1):
                v=best(x,h,d)
                if v is not None:
                    rows.append([t,len(x),h,d,*v])
                    vals.append(v[0])
                else:vals.append(0)
            R.append(min(vals))
        print(t,*R,'B.003',round(2*(R[4]/10000)**2-10/len(x),7),flush=True)
    save('Microwave-discrepancy.csv',rows)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    main()
