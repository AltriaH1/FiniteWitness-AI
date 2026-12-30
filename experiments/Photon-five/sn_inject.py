"""A lower bound on detectability of an additive reference pulse.
No synthetic row is counted as an observation. Supports the old 64 and
the new windows. --raw rereads the checksummed compressed prefixes.
"""
import sys
from pathlib import Path
import numpy as np
from sn_five_score import write, table, inputs
from sn_clock import stream,pack

def data(which,save,raw):
    name='Inject-'+which+'-raw.csv.gz'
    if not raw:return table(name)
    old=which=='64'
    if old:seq=stream('64')
    else:
        from sn_five_fetch import blocks
        seq=((j,l,a)for j,l,a,_ in blocks())
    rows=[]
    for j,l,w in seq:
        x=w[:,2680:3961].astype(np.int64)
        dif=x[:,:-80]-x[:,80:]
        center=dif[:,400:801]
        outer=np.maximum(dif[:,:400].max(axis=1),dif[:,801:].max(axis=1))
        med=lambda y:(2*np.median(y,axis=1)).astype(np.int64)
        rows.append(np.column_stack([
            w[:,0],w[:,:500].sum(axis=1,dtype=np.int64),
            w[:,3100:3501].min(axis=1),
            med(w[:,:3000]),med(w[:,:500]),med(w[:,2500:3000]),
            center.min(axis=1),center.max(axis=1),outer,x[:,400:801].min(axis=1)]))
        assert j==len(rows)+3
    a=np.vstack(rows)
    if save:
        pack(name,'code0 pre0sum min3100 med2 med02 med252 dmin dmax outside startmin',a)
    return a

def certify(which,save=False,raw=False):
    # Integer nanovolts with zero-based sample locations.
    b,r,i,hyst,hy=inputs(which)
    y=data(which,save,raw)
    assert y.shape==(len(b),10)
    if which=='64':
        c=table('Clock-64-features.csv.gz')
        assert np.array_equal(y[:,3:6],c[:,[3,6,7]])
        assert np.array_equal(y[:,2],table('Tail-64-extra.csv.gz')[:,4])
    else:
        assert np.array_equal(y[:,[1,2]],table('Five-new-features.csv.gz')[:,[6,5]])
    zero,pre,minimum,med,front,late,low,top,outer,stmin=y.T
    n=np.bincount(i,minlength=len(b))
    central=abs(r[:,3]-3320)<=200
    H=np.zeros(len(b),bool)
    H[i[central]]=True
    donor=(n==1)&H&(abs(front-late)*8633<2800000)
    start=np.zeros(len(b),np.int64)
    start[i[central]]=r[central,5]
    assert np.array_equal(r[central,4],top[i[central]])
    U=8633;OFFSET=184924000
    t0=OFFSET-zero*U
    a0=500*OFFSET-pre*U
    pk=OFFSET-minimum*U
    def slot(signal,scale):
        return np.where(signal>300000000*scale,2,np.where(signal>135000000*scale,3,0))
    key=slot(a0,500)
    key0=slot(t0,1)
    fitted=np.zeros(len(b),np.int64)
    name='Five-'+which+'-candidates.csv'
    import csv
    with open(name,encoding='ascii')as fp:
        for row in csv.DictReader(fp):
            j,l,t=[int(row[k]) for k in ('file','label','row')]
            u=(j-4)*(64 if which=='64'else 128)+t-(8 if which=='64'else 80)
            assert list(b[u])==[j,l,t]
            fitted[u]=int(row['slot'])
    groups=[];tests=[]
    for tag,slt in [('mean500',key),('first',key0),('tail',fitted)]:
        for k in [2,3]:
            for group in ('all','high','early','late',*range(1,11)):
                sel=slt==k
                if group=='high':sel &= b[:,1]>=6
                if group=='early':sel &= b[:,0]<552
                if group=='late':sel &= b[:,0]>=552
                if isinstance(group,int):sel &= b[:,1]==group
                hit=sel&H
                no=sel&~H
                item=[tag,k,group,int(sel.sum()),int(hit.sum()),int((sel&(pk>=250000000)).sum()),
                      int((sel&(fitted==k)).sum()),int((sel&(key==key0)).sum()),
                      int(max(pk[no])) if no.any()else '',
                      int(min(pk[hit])) if hit.any()else '',
                      int(max(top[no])*U) if no.any()else '',
                      int(min(top[hit])*U) if hit.any()else '']
                groups.append(item)
                if group in ('all','high'):print(*item)
    for k in (2,3):
        for label in range(1,11):
            a=np.flatnonzero((key==k)&~H&(b[:,1]==label))
            d=np.flatnonzero(donor&(b[:,1]==label))
            assert len(d)
            if not len(a):continue
            # Summed voltage clipped from above at C>=350 mV. No lower clip.
            # Ambiguity at each difference bounded by 1 mV total.
            assert np.max(np.abs(y))<10**10
            bound=[]
            for gain4 in (1,4):
                # All expressions in units of 1/8 nV.
                inside=U*(8*low[a,None]+2*gain4*top[d])
                clip=8*(350000000-(OFFSET-U*stmin[a,None]))-gain4*U*(med[d]-2*start[d])
                hi=np.maximum(0,U*(8*outer[a,None]+2*gain4*outer[d]))
                worst=np.minimum(inside,clip)-np.maximum(8*46000000,hi+8*2000000)
                bound.append(worst)
            t=np.minimum(*bound)
            tests.append((k,label,len(a),len(d),t.size,int((t>0).sum()),int(t.min())//8,
                          int(bound[0].min())//8,int(bound[1].min())//8))
    for k in (2,3):
        m=np.array([v for v in tests if v[0]==k])
        if len(m):
            print('certificate',k,m[:,2].sum(),'targets',m[:,4].sum(),'pairs',m[:,5].sum(),
                  'certified, worst nV',m[:,6].min(),flush=True)
    write('Inject-'+which+'-summary.csv','method slot group n rise high250 fitted same_key max_no_nV min_hit_nV max_no_dif_nV min_hit_dif_nV',groups,save)
    write('Inject-'+which+'-bound.csv','slot label targets donors pairs certified margin_nV quarter_nV full_nV',tests,save)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    certify(sys.argv[1],'--save'in sys.argv,'--raw'in sys.argv)
