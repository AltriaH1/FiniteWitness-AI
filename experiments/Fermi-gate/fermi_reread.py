"""Re-read the exact GTI, time-tag and pulse-height columns used for the gate.
An alternate computation of all 56 scores per recording with NumPy, Python
integer binomials and a small FITS reader for these particular files only.
No astronomy package, primary scorer or selection code is imported.
"""
import csv
import gzip
import hashlib
from math import comb,exp,fsum
from pathlib import Path
import sys
import numpy as np

SIZES=(32,40,48,50,52,54,56,60)
POINTS=(-1.2,-.8,-.4,0.,.4,.8,1.2)


def readfile(file):
    def headers(stream):
        d={}
        while True:
            x=stream.read(2880)
            if not x:return d
            assert len(x)==2880
            for i in range(0,2880,80):
                part=x[i:i+80].decode('ascii')
                key=part[:8].strip()
                if key=='END':return d
                if part[8:10]=='= ':
                    d[key]=part[10:].split('/')[0].strip().strip("'").strip()
    with gzip.open(file,'rb') as z:
        while True:
            d=headers(z)
            if not d:break
            if d.get('SIMPLE')=='T':
                assert d['NAXIS']=='0'
                continue
            assert d['XTENSION']=='BINTABLE' and d['PCOUNT']=='0'
            n=int(d['NAXIS2'])
            size=int(d['NAXIS1'])*n
            buf=z.read((size+2879)//2880*2880)
            assert len(buf)>=size
            if d['EXTNAME']=='EVENTS':
                assert d['TTYPE1']=='TIME' and d['TTYPE2']=='PHA' and d['NAXIS1']=='10'
                assert 'TSCAL1' not in d and 'TSCAL2' not in d and 'TZERO2' not in d
                ev=np.frombuffer(buf,dtype=[('T','>f8'),('E','>i2')],count=n)
                clock=(ev['T']+float(d['TZERO1']))*1e6
                energy=ev['E'].astype(np.int32)
            if d['EXTNAME']=='GTI':
                assert d['NAXIS1']=='16' and d['TTYPE1']=='START' and d['TTYPE2']=='STOP'
                gti=np.frombuffer(buf,dtype='>f8',count=2*n).reshape(-1,2).astype(float)
                for i in range(2):
                    gti[:,i]+=float(d.get('TZERO'+str(1+i),'0'))
                gti=np.rint(gti*1e6).astype(np.int64)
    samples=len(clock)
    cutoff=66*(samples//66)
    times=np.rint(clock[:cutoff]).astype(np.int64).reshape(-1,66)
    y=energy[:cutoff].reshape(-1,66)
    dt=times[:,65]-times[:,0]
    valid=(dt>=1)&(dt<=500000)&(times[:,1:]>=times[:,:-1]).all(axis=1)
    valid&=np.logical_or.reduce([(times[:,0]>=a)&(times[:,65]<=b) for a,b in gti])
    return samples,times[valid],y[valid,1:65]


def sorted_statistics(t,y,points=POINTS,sizes=SIZES,with_parity=False):
    # Sort once by decreasing energy. Locate ties at every possible rank.
    l=len(y)
    ix=np.argsort(-y,axis=1,kind='stable')
    en=np.take_along_axis(y,ix,axis=1)
    delay=np.take_along_axis(t[:,1:65]-t[:,0,None],ix,axis=1)
    span=t[:,65]-t[:,0]
    change=en[:,1:]!=en[:,:-1]
    starts=np.maximum.accumulate(np.column_stack((np.zeros(l,dtype=int),
                                               change*np.arange(1,64))),axis=1)
    ends=np.minimum.accumulate(np.column_stack((np.where(change,np.arange(1,64),64),
                                              np.full(l,64)))[:,::-1],axis=1)[:,::-1]
    row=np.arange(l)
    for u in points:
        tau=1/(1+exp(-u/4))
        count=np.zeros((l,65),dtype=np.int32)
        np.cumsum(delay<tau*span[:,None],axis=1,out=count[:,1:])
        hit=count[:,64]==32
        if with_parity:
            hit=np.where(hit,0,1+(count[:,64]&1))
        for h in sizes:
            first=starts[:,h-1]
            last=ends[:,h-1]
            earlier=count[row,first]
            n_early=count[row,last]-earlier
            # Sufficient counts for all valid resolutions of the last channel.
            key=((((hit.astype('int64')*65+earlier)*65+n_early)*65+
                   (h-first))*65+(last-first))
            values,num=np.unique(key,return_counts=True)
            yield u,h,values.tolist(),num.tolist()


def audit_one(t,y):
    out={}
    den=(comb(64,32)/2**64)**2
    for u,h,values,counts in sorted_statistics(t,y):
        odds=exp(u/4)
        prior=comb(64,32)*odds**32/(1+odds)**64
        choices=64-h
        model=[comb(choices,32-i)*odds**(32-i)/(1+odds)**choices
               if 0<=32-i<=choices else 0 for i in range(h+1)]
        terms=[]
        for key,n in zip(values,counts):
            v,g=divmod(key,65)
            v,b=divmod(v,65)
            v,e=divmod(v,65)
            mark,k=divmod(v,65)
            # Condition on b fixed slots. Assign all e early flags to g slots.
            scale=comb(g,e)
            total=0
            for j in range(max(0,e-(g-b)),min(e,b)+1):
                ways=comb(b,j)*comb(g-b,e-j)
                gain=(mark-prior)**2-(mark-model[k+j])**2
                terms.append((n*ways/scale)*gain)
                total+=ways
            assert total==scale
        out[h,u]=fsum(terms)/(len(t)*den)
    return out


def check(root):
    with open('Fermi-inputs.csv',encoding='ascii') as f:
        files=list(csv.DictReader(f))
    with open('Fermi-gate.csv',encoding='ascii') as f:
        ref={(r['test'],int(r['hour']),int(r['h']),float(r['u'])):float(r['score'])
             for r in csv.DictReader(f) if r['hour']!='all'}
    total=0
    agg={}
    for item in files:
        file=root/item['file']
        label=item['test']
        hour=int(item['hour'])
        assert label in ('A','B') and hour in range(0,24,3)
        expected='n5_220701' if label=='A' else 'nb_250701'
        assert file.name=='glg_tte_'+expected+'_%02dz_v00.fit.gz'%hour
        assert hashlib.sha256(file.read_bytes()).hexdigest()==item['sha256']
        samples,t,e=readfile(file)
        assert samples==int(item['events']) and len(t)==int(item['eligible'])
        scores=audit_one(t,e)
        delta=max(abs(val-ref.pop((label,hour,h,u))) for (h,u),val in scores.items())
        assert delta<1e-9
        total+=len(t)
        agg[label,hour]=(len(t),[(scores[h,-.8]+scores[h,.8])/2-scores[h,0] for h in SIZES])
        print(file.name,len(t),'max abs',format(delta,'.2g'),flush=True)
    assert not ref and len(agg)==16
    with open('Fermi-decision.csv',encoding='ascii') as f:
        for expected in csv.DictReader(f):
            label=expected['test']
            def combined(skip=-1):
                kept=[(count,np.array(r)) for (d,h),(count,r) in agg.items() if d==label and h!=skip]
                return sum(n*r for n,r in kept)/sum(n for n,r in kept)
            estimate=combined()
            for i,h in enumerate(SIZES):
                if h in (32,48,50,60):assert abs(estimate[i]-float(expected['d'+str(h)]))<1e-9
            tests=([estimate]+[combined(i) for i in range(0,24,3)])
            assert (all(x[0]>0>x[-1] for x in tests))==bool(int(expected['direction']))
            assert (estimate[2]>0>estimate[3])==bool(int(expected['narrow']))
            assert (abs(estimate[0]-.0735876)<=.025 and abs(estimate[-1]+.3088091)<=.12)==bool(int(expected['agreement']))
    print('verified',total,'packets and',len(agg)*len(SIZES)*len(POINTS),'score cells')


if __name__=='__main__':
    if not __debug__:raise RuntimeError()
    check(Path(sys.argv[1]))
