"""Two timing patterns. All new measurements are on the first 100,000
rows of each of the nine levels in Width-protocol.md.
"""
import numpy as np
from ma_field import TAU,L,K,base,raw,field,osc,BITS
from ma_first import frequency
from ma_width_test import DEV,NEW,Archive,read,matrix,export,sys
from ma_rule import assign,trained,arrays,index,centered,freqpar,control
from ma_width import reduced
from pathlib import Path
N=100000
LINES=(*L,'g','2g','3g','4g')
def load_matrix(i):
    if i not in NEW:return raw(i,0,N)
    t,h=read(Archive(),i)
    m=dict(npz_size=str(t.stat().st_size),sha256=h)
    return matrix(i,m).reshape(N,128,8)
def gline(M):
    m=M[:,:,3]
    a=m.sum(0)/np.count_nonzero(m,axis=0)
    s=(m-a*(m!=0)).sum(1)
    return (1-frequency(s,.37925,.38050))/2
def rates(f):
    B,R=freqpar(f[:10])
    return B,np.r_[R,(1265+f[10])/B*np.arange(1,5)]
def modes(M):
    H,F=field(M)
    g=gline(M)
    freq=np.r_[F,np.arange(1,5)*g]
    n,t=H[:2].real
    v=M.reshape(N,-1)
    Z=np.zeros((4,1024),complex)
    b=np.stack([osc(u,np.arange(N))for u in freq[-4:]])
    for j in range(0,N,2000):
        m=v[j:j+2000]
        q=m-(m>0)*t.reshape(1,-1)
        s=b[:,j:j+len(m)]
        Z+=s.real@q+1j*(s.imag@q)
    z=np.concatenate([H[2:12],Z.reshape(4,128,8)*2/n])
    return z,freq,t,n
def fetch(i,need_width=False):
    p=base/f'both{i:03}.npz'
    if not p.exists():
        m=load_matrix(i)
        z,f,t,n=modes(m)
        with p.open('xb')as fp:np.savez(fp,z=z,f=f,t=t,n=n)
    else:
        c=np.load(p,allow_pickle=False)
        z,f,t,n=[c[k]for k in ('z','f','t','n')]
    d=None
    if need_width:
        p=base/f'halves{i:03}.npy'
        if not p.exists():
            m=m if 'm'in locals()else load_matrix(i)
            u=reduced(m,f[[1,3,6,7,8,10,11,12,13]])
            with p.open('xb')as fp:np.save(fp,u,allow_pickle=False)
        d=np.load(p,allow_pickle=False)
    return z,f,t,n,d
def shape(f,w):
    return index(rates(f)[1][:,None,None]*(BITS@w)[None,:,None])
def fit(f,z,w):
    E=centered(shape(f,w))
    y=centered(z)
    a=(E.conj()*y).sum(1)/(abs(E)**2).sum(1)
    return a,E*a[:,None,:]
def powers(X):
    return np.stack([(abs(q)**2).sum((1,2))for q in np.split(X,2,axis=2)],axis=1)
def widths(f,d,w):
    # Restrict 2g to the first group, r to the second.
    ix=[1,3,6,7,8,10,11,12,13]
    E=shape(f,w)[None,ix,:,:]
    wt=d[:,0:1].real
    a=E-(E*wt).sum(2,keepdims=True)/wt.sum(2,keepdims=True)
    norm=(abs(a)**2*wt).sum(2)
    M=d[:,3:].reshape(2,3,9,128,8)
    v=(M*(a.conj()*wt)[:,None]).sum(3)/norm[:,None]
    F=v[:,1]
    D=v[:,2]
    S=np.minimum(*norm)
    u=S*(F[0].conj()*F[1]).real
    p=.5*S*(F[0].conj()*D[1]+F[1].conj()*D[0]).imag
    om=rates(f)[1][ix,None]*TAU/16000
    def agg(x):return np.stack([q.sum(1)for q in np.split(x,2,axis=1)],axis=1)
    return np.stack([agg(x)for x in (u,p,u*om**2,p*om)],axis=2)
def reference():
    z,f,t,n,d=fetch(124)
    w=trained()[0]
    a,E=fit(f,z,w)
    return w,a,z.mean((1,2)),t.mean(0)
def align(z,f,means,T):
    w,a,u,T0=T
    B,r=rates(f)
    angle=z.mean((1,2))/u
    adjust=index(r[:,None]*(means-T0)[None,:]/16000.)
    H=a*adjust*(angle/abs(angle))[:,None]
    return centered(shape(f,w)*H[:,None,:]),centered(z)
def ranks(i,z,f,t,T):
    X,Y=align(z,f,t.mean(0),T)
    def correct(a):return int((a==np.arange(128)).sum())
    score=[correct(b)for b in assign(arrays(X),arrays(Y))]
    for ix in (np.arange(10),np.r_[0:6,10:14]):
        score.append(correct(assign(arrays(X[ix]),arrays(Y[ix]))[1]))
    score.append(correct(control(i,arrays(X),arrays(Y))))
    return score
def run(levels,tag,store):
    summary=[];details=[];wide=[]
    T=reference()
    for i in levels:
        z,f,t,n,d=fetch(i,True)
        g=f[10]
        r=f[8]
        beat=2*g+r-1
        B,om=rates(f)
        rate=62500000/B
        a,X=fit(f,z,T[0])
        P=powers(centered(z))
        Q=powers(X)
        b=widths(f,d,T[0])
        for j,m in enumerate(LINES):details.append([i,m,f[j],om[j]*62.5,*P[j],*Q[j]])
        for j,k in enumerate([1,3,6,7,8,10,11,12,13]):
            for h in (0,1):wide.append([i,LINES[k],h+1,*b[j,h]])
        s=ranks(i,z,f,t,T)
        print(i,'2g',round(2*g,7),'r',round(r,7),'beat',round(beat,8),round(beat*rate,2),s,flush=True)
        summary.append([i,rate,2*g,r,beat,beat*rate,*s])
    v=np.array(summary)
    u=v[:,4]
    sd=v[:,2:5].std(0)
    ok=np.all((.0078<=u)&(u<=.0086)) and .0081<=u.mean()<=.00835 and sd[2]<min(sd[:2])
    print('beat',u.mean(),'sd',sd,'rate difference Hz',v[:,5].mean(),'decision',bool(ok))
    cl=[]
    for key,h in [('2g',0),('r',1)]:
        s=np.sum([np.array(r[4:]).reshape(2,2)for r in details if r[1]==key],0)
        g=s[:,h]/s[:,1-h]
        x,y,a,b=np.sum([np.array(r[3:])for r in wide if r[1]==key and r[2]==h+1],0)
        print(key,'power ratios',g,'width slope',y/x,'R',b/a,'X',a)
        cl.append([g[0]>=5,g[1]>=5,x>0 and (1-2*h)*y>0])
    print('other decisions',np.array(cl).all(axis=0),'matches',v[:,7].astype(int),'all',int(v[:,7].sum()))
    export('Twin-'+tag+'.csv','level shot_rate two_g r beat beat_Hz nearest match old with_g phase_control',summary,store)
    export('Twin-'+tag+'-power.csv','level mode frequency signed_MHz power_A power_B projection_A projection_B',details,store)
    export('Twin-'+tag+'-width.csv','level mode group gain_power gain_cross den num',wide,store)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    if sys.argv[1]=='prep':
        for s in sys.argv[2:]:
            i=int(s)
            assert i in (*DEV,124)
            z,f,t,n,_=fetch(i,False)
            print(i,'two_g',2*f[10],'beat',2*f[10]+f[8]-1,flush=True)
    else:run({'test':NEW,'dev':DEV}[sys.argv[1]],sys.argv[1],'--save'in sys.argv)
