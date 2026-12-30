"""Click and mark dispersion in multiplexed coherent-state measurements.
Use the published likelihoods with uniform prior, normalizing over n. Z denotes its conditional-mean statistic.
U denotes its sum of tabular conditional variances. The dispersion of Z
across shots is a different quantity from U.
"""
from ma_sparse import *
def table():
    a=Archive()
    g=a.file('lookUpTable_flat.npy')
    assert g.shape==(1024,500,15)
    assert np.max(abs(g.sum(axis=1)-1))<1e-10 and g.min()>0
    # Stored columns are normalized over time. Condition on the observed tag.
    g=g/g.sum(axis=2,keepdims=True)
    k=np.arange(1,16)
    mass=g.sum(-1);mu=g@k;var=g@(k*k)-mu**2
    print('table nonfinite',np.count_nonzero(~np.isfinite(mass)),'norm err',np.nanmax(abs(mass-1)),flush=True)
    assert np.nanmin(g)>-1e-12
    return mass,mu,var
def perlevel(i,limit=100000,store=False):
    t0=time.monotonic()
    mass,mu,var=table()
    o,n=bycell(i,limit)
    assert n==limit
    obs=o>0
    assert np.max(abs(mass[obs]-1))<1e-6 and np.isfinite(mu[obs]).all()
    hits=o.sum(1)
    h=hits/n
    avg=o@np.arange(500)/np.maximum(1,hits)
    varT=(o@(np.arange(500)**2))/n-h*avg**2
    ez=(o[obs]*mu[obs]).sum()/n
    sz=(o[obs]*var[obs]).sum()/n
    binmean=np.where(obs,o*mu,0).sum(1)/n
    vz=(o[obs]*(mu[obs]**2)).sum()/n-binmean@binmean
    d=3
    ind=np.arange(500)
    shift=(mu[:,np.maximum(1,ind-d)]-mu[:,np.minimum(499,ind+d)])/(2*d)
    print('shift nonfinite',np.sum(~np.isfinite(shift[obs])),flush=True)
    assert np.isfinite(shift[obs]).all()
    # For each detector stream compute 5 row statistics in spatial order.
    w=np.empty((n,5,8))
    for a,idx,j,t in stream(i,limit,block=2048):
        r=np.repeat(np.arange(len(idx)-1,dtype=np.int32),np.diff(idx))
        m=len(idx)-1
        k=8*r+(j%8)
        def agg(x):return np.bincount(k,weights=x,minlength=m*8).reshape(m,8)
        w[a:a+m]=np.stack([agg(x)for x in (None,t-avg[j],mu[j,t],var[j,t],shift[j,t])],axis=1)
    assert abs(w[:,2].sum()/n-ez)<1e-7 and abs(w[:,3].sum()/n-sz)<1e-7 and np.max(abs(w[:,1].mean(0)))<1e-8
    if store:
        f=root/f'stat{i:03}-{limit}.npy'
        if f.exists():assert np.array_equal(np.load(f,allow_pickle=False),w)
        else:
            with f.open('xb')as fp:np.save(fp,w,allow_pickle=False)
    click=np.sum(h*(1-h))
    base=np.array([click,varT.sum(),vz])
    print(i,'nonzero',o.sum(),'mean hits',h.sum(),'Z',ez,'U',sz,'time',time.monotonic()-t0,flush=True)
    print('implied efficiency, LUT var/mean dB',ez/Archive().file('mpn.npy')[i],10*np.log10(sz/ez))
    print('sum marginal variances H T Z',base,'minus derivative',w[:,4].sum(1).mean())
    for step in (0,1,2,4,16,64,512):
        n=len(w)//2
        u=w if step==0 else (w[:len(w)-step]-w[step:])/np.sqrt(2)
        x=u.sum(2)
        c=np.cov(x.T,ddof=0)
        zm=np.cov(u[:,2].T,ddof=0)
        tm=np.cov(u[:,1].T,ddof=0)
        H=w[:,0].mean(0)
        beta=w[:,4].mean(0)
        K=tm[:4,4:].sum()/(H[:4].sum()*H[4:].sum())
        pred=K*(beta.sum()**2)
        print('lag',step,'HH TT ZZ',np.round(np.diag(c)[:3],2),'crossTT',round(K,3),'cross ZZ',round(zm[:4,4:].sum(),1),'extra / predicted',round(c[2,2]-vz,1),round(pred,1),'corr TZ',round(c[1,2]/np.sqrt(c[1,1]*c[2,2]),4),flush=True)
        if step==0:
            print('Fano',c[2,2]/ez,'ratio V/indep, V/U',c[2,2]/vz,c[2,2]/sz,flush=True)
            print('per-detector sensitivity',np.round(beta,3))
            print('ZZ',np.round(zm,1))
    return w
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    for a in sys.argv[1:]:
        if a.isdigit():perlevel(int(a),store='--save'in sys.argv)
