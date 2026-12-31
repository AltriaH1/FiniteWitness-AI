"""Compute all preregistered Fermi GBM gate scores and leave-one-file tests.
Work with local, original v00 FITS gzips. No network or archive modification.
"""
from pathlib import Path
import csv
import sys
import numpy as np
from fermi_gate import gate,KEEP,TILTS,TARGET,N,P0,predictor,measure,packets,contrast

DATES=(('A','220701','n5'),('B','250701','nb'))
HOURS=tuple(range(0,24,3))


def filename(day,det,h):
    return f'glg_tte_{det}_{day}_{h:02d}z_v00.fit.gz'


def save(tag,header,series):
    with open('Fermi-'+tag+'.csv','w',newline='',encoding='ascii') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split(','))
        w.writerows(series)


def preflight(root):
    paths=[(label,h,root/filename(day,det,h)) for label,day,det in DATES for h in HOURS]
    if not all(path.is_file() for label,h,path in paths):
        raise FileNotFoundError('Need all sixteen fixed input files')
    return paths


def evaluate(root,write=False):
    meta,rows,contrast_rows,bins,verdict=[],[],[],[],[]
    paths=preflight(root)
    theory=np.array([[predictor(h,gate(u))[2] for u in TILTS] for h in KEEP])
    for label,day,det in DATES:
        samples=[]
        for f,hour,path in paths:
            if f!=label:continue
            raw,t,b=packets(path)
            meta.append([label,hour,*raw])
            n=len(t)
            if n:
                a,forecast,hit,th=measure(t,b)
                assert np.array_equal(theory,th)
                s=a.sum(axis=0)
                g=forecast.sum(axis=0)
                q=hit.sum(axis=0)
                for block in range(0,n,1024):
                    v=a[block:block+1024]
                    d=contrast(v)
                    bins.append([label,hour,block,len(v),*d.mean(axis=0)])
                del a,forecast,hit
            else:
                s=np.zeros_like(theory)
                g=s.copy()
                q=np.zeros(len(TILTS))
            print(label,hour,n,(contrast(s)/max(1,n))[[0,-1]],flush=True)
            samples.append((n,s,g,q))
        ns,ss,gg,qq=(np.asarray(x) for x in zip(*samples))
        n=int(ns.sum())
        assert n>0
        tested=n>=150000 and np.count_nonzero(ns>=5000)>=6
        means=ss.sum(axis=0)/n
        signal=contrast(means)
        jack=np.array([contrast((ss.sum(axis=0)-s)/(n-j)) for s,j in zip(ss,ns)])
        direct=bool(signal[0]>0>signal[-1] and jack[:,0].min()>0 and jack[:,-1].max()<0)
        close=bool(abs(signal[0]-.0735876)<=.025 and abs(signal[-1]+.3088091)<=.12)
        narrow=bool(signal[KEEP.index(48)]>0>signal[KEEP.index(50)])
        verdict.append([label,n,int(tested),int(direct),int(close),int(narrow),
                        *signal[[0,-1,KEEP.index(48),KEEP.index(50)]],
                        jack[:,0].min(),jack[:,0].max(),jack[:,-1].min(),jack[:,-1].max()])
        print('RESULT',verdict[-1],flush=True)
        all0=(n,ss.sum(axis=0),gg.sum(axis=0),qq.sum(axis=0))
        for tag,group in zip(list(HOURS)+['all'],samples+[all0]):
            size,s,g,hit=group
            if not size:continue
            for i,h in enumerate(KEEP):
                for j,u in enumerate(TILTS):
                    rows.append([label,tag,size,h,u,gate(u),hit[j]/size,g[i,j]/size,s[i,j]/size,theory[i,j]])
                for j in (1,2,3):
                    v=contrast(s/size,j)[i]
                    ref=contrast(theory,j)[i]
                    contrast_rows.append([label,tag,size,h,TILTS[j+3],v,ref,v-ref])
        for j,leave in enumerate(jack):
            for i,h in enumerate(KEEP):
                contrast_rows.append([label,'omit%02d'%HOURS[j],n-ns[j],h,.8,leave[i],contrast(theory)[i],
                                      leave[i]-contrast(theory)[i]])
    assert len(meta)==len({s[-1] for s in meta})==16
    outcome=np.array([r[2:6] for r in verdict]).all(axis=0)
    print('coverage, direction, agreement, narrow',outcome.tolist())
    if write:
        save('inputs','test,hour,file,events,whole_packets,eligible,tied_times,sha256',meta)
        save('gate','test,hour,eligible,h,u,fraction,actual_frequency,forecast_mean,score,ideal',rows)
        save('contrast','test,hour,eligible,h,offset,contrast,ideal,difference',contrast_rows)
        save('blocks','test,hour,start,packets,'+','.join('h'+str(h) for h in KEEP),bins)
        save('decision','test,eligible,coverage,direction,agreement,narrow,d32,d60,d48,d50,jack32min,jack32max,jack60min,jack60max',verdict)
    return verdict


if __name__=='__main__':
    if not __debug__:raise RuntimeError()
    evaluate(Path(sys.argv[1]),'--save' in sys.argv)
