"""Adaptive-trial spread bounds. Floating search, then recheck the selected
integer-count witnesses with exact rational or outward-rounded arithmetic.
"""
from microwave_gates import KS
from microwave_order import np,series,save

LAM=np.array([.0625,.1,.15,.2,.3,.45,.7,1.2])
B=21
T=np.arange(1,1001,dtype=np.int64)
DELTA=(0,20,250,1000,3000,5000,10000)
# upper occupancy, coded as 1/h; 0 for no occupancy restriction.
CAP=(0,1,100)

def power(k,h):
    # Find the largest m<=k with (1+1/(hk))^m <= 1+1/h exactly.
    if not h:return 0
    u=h*k
    return max(i for i in range(1,k+1) if h*(u+1)**i<=(h+1)*u**i)
def spread(p,q,k,m):
    # q <= p, p and q are simultaneous confidence bounds. Monotonicity
    # shows the smallest implied variance occurs at these endpoints.
    if m==1:return np.zeros_like(p)
    if m==0:
        r=k*(p-q)/((k-1)*(1-q))
    else:
        lo=np.zeros_like(p)
        hi=p.copy()
        for _ in range(24):
            x=(lo+hi)/2
            less=(1-x**m)*(1-p)<(1-q)*(1-x)
            lo=np.where(less,x,lo)
            hi=np.where(less,hi,x)
        r=hi
    return np.sqrt(np.maximum(0,(1-p)*(p-r)))

def conf(i,n,lower):
    ll=LAM if lower else -LAM
    vals=np.expm1(i[...,None]*(ll/n)-B/n)/np.expm1(ll)
    return np.maximum(0,vals.max(-1)) if lower else np.minimum(1,vals.min(-1))
def counts(x,d,fac,down):
    # exact multiplicands, tick=1/102400 s, grid time in ms, d in us
    tr=102400*(T*1000*fac+(d if down else -d))
    assert tr.dtype==np.int64 and np.all(np.diff(tr)>0)
    return len(x)-np.searchsorted(x*1000000,tr,side='right')
def pack(a,t):
    x0=102400*a[:,2]
    x=np.sort(np.rint(x0).astype(np.int64))
    assert np.max(np.abs(x0-np.rint(x0)))<1e-6
    cc=1000 if t<38 else 5000
    assert cc-2<=len(x)<=cc
    return x,cc
def search(a,t):
    x,n=pack(a,t)
    for d in DELTA:
        i=counts(x,d,1,False)
        p=np.maximum.reduce([conf(i+j-len(x),j,False)for j in range(len(x),n+1)])
        w={}
        for k in KS:
            j=counts(x,d,k,True)
            q=np.minimum.reduce([conf(j,r,True)for r in range(len(x),n+1)])
            assert (q<=p).all()
            for h in CAP:
                m=power(k,h)
                v=spread(p,q,k,m)
                idx=np.argmax(v)
                if h not in w or v[idx]>w[h][0]:
                    w[h]=(v[idx],int(T[idx]),k,m,int(i[idx]),int(j[idx]),p[idx],q[idx])
        for h in CAP:
            yield [t,len(x),d,h,*w[h]]
def main():
    out=['T_mK n delta_us invcap sigma t_ms k m count_short count_long P_upper Q_lower'.split()]
    for t,a,f in series():
        r=list(search(a,t))
        out+=r
        print(t,' '.join('%d/%s'%(d,','.join('%.4f@%dx%d'%(v[4],v[5],v[6]) for v in r if v[2]==d))for d in [250,3000,10000]),flush=True)
    save('Microwave-memory.csv',out)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    main()
