"""Exploratory timing modes of within-bin variances.
No archive outputs from after the first 100,000 shots are read.
"""
from ma_field import *
from ma_decode import feature, freqpar
from ma_rule import trained

def reduced(M,f):
    l=len(f)
    fields=[]
    for side in range(2):
        m=M[side*50000:(side+1)*50000].reshape(50000,-1)
        count=(m!=0).sum(0); mu=m.sum(0)/count
        F=np.stack([osc(u,np.arange(side*50000,(side+1)*50000)) for u in f])
        H=np.zeros((3,len(f),1024),complex)
        var=np.zeros(1024)
        for j in range(0,len(m),2500):
            x=m[j:j+2500]; y=F[:,j:j+len(x)]
            v=x!=0; t=(x-mu)*v
            z=t*t;var+=z.sum(0)
            for k,a in enumerate([v,t,z]):H[k]+=y@a
        var/=count
        H*=2/count
        H[2]=(H[2]/var-H[0])/2
        info=np.stack([count,mu,var])
        fields.append(np.vstack([info,H.reshape(-1,1024)]))
    return np.stack(fields).reshape(2,-1,128,8)
def train(i):
    _,f=inputs(i)
    name=base/f'width{i:03}.npy'
    if name.exists():d=np.load(name,allow_pickle=False)
    else:
        M=raw(i,0,100000)
        d=reduced(M,f)
        with name.open('xb')as q:np.save(q,d,allow_pickle=False)
    return d,f
def regress(d,f,T):
    # spectra shape (2,3,10,128,8)
    V=feature(T[0],f)[None,:,:,:]
    w=d[:,0:1].real
    M=d[:,3:].reshape(2,3,len(f),128,8)
    FV=V-(V*w).sum(2,keepdims=True)/w.sum(2,keepdims=True)
    K=(w*abs(FV)**2).sum(2)
    a=((FV.conj()*w)[:,None]*M).sum(3)/K[:,None]
    # All cross-products of opposite halves. Angle can drift in time.
    C,F1,F2=a.transpose(1,0,2,3)
    k=np.minimum(K[0],K[1])
    v=(F1[0]*F1[1].conj()).real
    p=(F1[0].conj()*F2[1]+F1[1].conj()*F2[0])/2
    y=np.mean(F1.conj()*F2,0)
    return np.array([(z*k).sum(1)for z in [v,p,y,np.mean(abs(F1)**2,axis=0)]])
def report(ll):
    T=trained()
    expected=np.zeros(10)
    D=[]
    for i in ll:
        d,f=train(i)
        v=regress(d,f,T)
        w=freqpar(f)[1]*TAU/16000
        D.append(v)
        expected+=v[0].real*w
        sel=[1,3,6,7,8]
        print(i,'1/norm var',round(np.median(d[:,2].real),1),'cross slope',np.round(v[1].imag[sel]/v[0].real[sel]*1e3,3),
              'gain/expected',round(np.sum(v[1].imag[sel]*w[sel])/np.sum(v[0].real[sel]*w[sel]**2),3),flush=True)
    a,b,y,n=np.sum(D,axis=0)
    print('k',L)
    for name,m in [('S1',a.real),('S0',n.real),('pred',expected),('im cross',b.imag),('im same',y.imag),('re cross',b.real),('measured x1000',b.imag/a.real*1e3),('pred x1000',w*1e3),('ratio',b.imag/expected)]:
        print(name,np.round(m,4))
if __name__=='__main__':report([int(v)for v in sys.argv[1:]])
