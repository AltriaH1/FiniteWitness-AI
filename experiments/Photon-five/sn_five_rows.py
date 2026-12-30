"""Extract only after a complete Five-prefixes.csv exists.
All stored indices and raw-code bin sums are integers. No score is printed
until an entire input range has been read. Option '64' is an extraction
replay against the previous, now development, tables.
"""
import numpy as np
from scipy.signal import find_peaks
import sys
from pathlib import Path
from sn_earlier import start, pack, stream
from sn_five_score import table

def extract(which,save):
    old=which=='64'
    if old:
        seq=stream('64')
    else:
        from sn_five_fetch import blocks
        seq=((a,b,c)for a,b,c,_ in blocks())
    traces=[];rises=[];hyst=[];base=[];test=[]
    m,a=(64,8) if old else (128,80)
    threshold=(45000000+8632)//8633
    c0=(184924000-100000000)//8633
    c1=(184924000-200000000)//8633
    for j,l,w in seq:
        assert j==4+len(base) and w.shape==(m,30000) and w.dtype.str=='<i4'
        t=np.array([start(j,i) for i in range(a,a+m)])
        s=w[np.arange(m)[:,None],t[:,None]+np.arange(3000)]
        base.append(w[:,:3000].reshape(m,30,100).sum(axis=2,dtype=np.int64))
        test.append(s.reshape(m,30,100).sum(axis=2,dtype=np.int64))
        for i,y in enumerate(w,start=a):
            v=y.astype(np.int64)
            g=v[:-80]-v[80:]
            idx=find_peaks(g,height=threshold,distance=400)[0]
            for u in idx:rises.append((j,l,i,u+40,g[u],v[u],v[u+80]))
            floor=0
            for u in np.flatnonzero((v[:-1]>c1)&(v[1:]<=c1))+1:
                if np.any(v[floor:u]>c0):
                    hyst.append((j,l,i,u))
                    floor=u+1
            traces.append((j,l,i,t[i-a],int(v[:3000].sum()),v[3100:3501].min(),
                 int(v[:500].sum()),int(v[2500:3000].sum()),int(v[-1000:].sum())))
        if j%100==99:print('verified through block',j,flush=True)
    assert len(traces)==m*1096 and j==1099
    p=np.vstack(base)
    q=np.vstack(test)
    if old:
        compare={'Clock-64-rises':rises,'Tail-64-hyst':hyst,'Tail-64-base':p,'Tail-64-test':q}
        for name,x in compare.items():
            assert np.array_equal(np.asarray(x),table(name+'.csv.gz')),name
        ft=table('Tail-64-extra.csv.gz')
        assert np.array_equal(np.asarray(traces)[:,[0,1,2,3,4,5,8]],ft[:,[0,1,2,3,6,4,7]])
        print('entire development extraction matched')
        return
    if save:
        head=' '.join('bin'+str(i)for i in range(30))
        for name,labels,d in [
              ('rises','block label pulse i80 spread code0 code80',rises),
              ('hyst','block label pulse up200',hyst),
              ('features','block label pulse start pre min3100_3501 pre0500 pre2500 post_tail',traces),
              ('base',head,p),('test',head,q)]:
            pack('Five-new-'+name+'.csv.gz',labels,d)
    print('extracted',len(traces),'rows')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1] in ('64','new')
    extract(sys.argv[1],'--save'in sys.argv)
