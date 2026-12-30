"""Development and follow-up of the waveform after two visible responses.
No interpolation. Each row gives two local center indices, pretrigger
levels, and 100-sample sums with cutouts aligned to the second rise.
The counterfactual uses the median of the five nearest clean central
singletons of the same file. Use the same first-event alignment.
"""
import sys
import numpy as np
from sn_clock import pack, stream
from sn_five_score import inputs,table
U=.008633
N=128
WIDTH=100
PRE=12
OFF=np.arange(-PRE*WIDTH,N*WIDTH)
ND=5
def ids(r):
    return np.array(r,dtype=np.int64)

def make(which,save=False):
    b,r,i,y,j=inputs(which)
    old=which=='64'
    if old:seq=stream('64')
    else:
        from sn_five_fetch import blocks
        seq=((a,b,c)for a,b,c,_ in blocks())
    k0=(abs(r[:,3]-3320)<=200)
    k=((r[:,3]-3334)*19+16000)//32000
    k1=(k>=2)&(k<=8)&(abs((r[:,3]-3334)*19-32000*k)<=19*24)
    n=np.bincount(i,minlength=len(b))
    arr=np.zeros((len(b),5),dtype=np.int64)
    arr[i[k0],:2]=r[k0,3:5]
    arr[i[k1],2:4]=r[k1,3:5]
    arr[i[k1],4]=k[k1]
    m,a=(64,8) if old else (128,80)
    rec=[];don=[];raw=[]
    for file,label,W in seq:
        t=slice((file-4)*m,(file-3)*m)
        h,d,h2,d2,k=arr[t].T
        base=W[:,:3000].astype(np.int64)
        flat=(abs(np.median(base[:,:500],axis=1)-np.median(base[:,2500:],axis=1))*8633<1400000)
        ok=flat&(h>=3290)&(h<=3368)
        donor=np.flatnonzero(ok&(n[t]==1))
        pairs=np.flatnonzero(ok&(n[t]==2)&(h2>0))
        if len(donor)<ND:continue
        for row in pairs:
            age=h2[row]-h[row]
            delta=d[donor]-d[row]
            weight=delta*delta+10000*(h[donor]-h[row])**2
            order=np.argsort(weight,kind='stable')
            idx=donor[order[:ND]]
            allrows=np.r_[row,idx]
            q=h[allrows]+age
            assert q.min()+OFF[0]>=0 and q.max()+OFF[-1]<30000
            v=W[allrows[:,None],q[:,None]+OFF[None,:]].astype(np.int64)
            block=v.reshape(ND+1,-1,WIDTH).sum(axis=2)
            pre=base[allrows].sum(axis=1)
            med=2*np.median(base[allrows],axis=1).astype(float)
            assert np.all(med==med.astype(np.int64))
            rec.append([file,label,row+a,k[row],h[row],d[row],h2[row],d2[row],*list(idx+a)])
            don.extend([[file,row+a,l+a,h[l],d[l],pre[t],int(med[t])]for t,l in enumerate(allrows)])
            raw.extend(block)
        if file%240==239:print(file,len(rec),flush=True)
    print('Extracted pairs',len(rec),flush=True)
    if save:
        pack('Reset-'+which+'-pairs.csv.gz','block label row slot h1 d1 h2 d2 '+' '.join('donor'+str(t+1)for t in range(ND)),rec)
        pack('Reset-'+which+'-meta.csv.gz','block row template h1 d1 pre med2',don)
        pack('Reset-'+which+'-bins.csv.gz',' '.join('b'+str(t)for t in range(N+PRE)),raw)
def data(which,baseline='med'):
    a=table('Reset-'+which+'-pairs.csv.gz')
    b=table('Reset-'+which+'-meta.csv.gz').reshape(len(a),ND+1,-1)
    c=table('Reset-'+which+'-bins.csv.gz').reshape(len(a),ND+1,-1)
    assert np.all(b[:,:,0]==a[:,0,None])and np.all(b[:,:,1]==a[:,2,None])
    assert np.array_equal(b[:,1:,2],a[:,8:])
    assert np.array_equal(b[:,0,2],a[:,2])
    assert np.array_equal(b[:,0,3:5],a[:,4:6])
    assert c.shape[2]==N+PRE
    base=b[:,:,6]/2 if baseline=='med'else b[:,:,5]/3000
    v=(base[:,:,None]-c/WIDTH)*U
    obs=v[:,0]
    ref=np.median(v[:,1:],axis=1)
    return a,b,obs,ref
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    if '--raw'in sys.argv:make(sys.argv[1],'--save'in sys.argv)
    a,b,v,r=data(sys.argv[1])
    print('delays',np.bincount(a[:,3]),'maximum aligned baseline difference',np.max(abs(v[:,:12]-r[:,:12])))
