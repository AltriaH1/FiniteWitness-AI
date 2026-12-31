"""Process the measurement text files only in Morvan et al. (2024),
doi:10.5281/zenodo.11663206. No network, no extraction of executable files.
Run from this directory and pass a local directory with the original archives.
The two gains are retrospective functions of the same 64 measured bits.
"""
import csv
from pathlib import Path,PurePosixPath
import sys
import hashlib
import tarfile
import numpy as np
from prism_counter import CODE,MAX,N,ORDERS,BLUR,model

ARCHIVES={
 'dev':('n69_m04_patches3','65f064ccc07c2f21d54980b1db76420f'),
 'D':('n69_m12_patches2','d8bd6342fc3eb22758c86804a32de170'),
 'E':('n69_m30_patches3','51b4f8b86740a2e1fa3e995c4a86df3c')
}
POWER=np.array([((np.arange(MAX+1)-92.)/14)**j for j in range(1,6)])


def data(root,label):
    base,digest=ARCHIVES[label]
    path=root/(base+'.tar.gz')
    assert path.stat().st_size<60000000
    raw=path.read_bytes()
    assert hashlib.md5(raw).hexdigest()==digest
    print(label,path.name,len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
    del raw
    weights=np.array([v for v in CODE.values()],dtype=np.uint8)
    seen=set()
    with tarfile.open(path,mode='r|gz') as archive:
        for obj in archive:
            p=PurePosixPath(obj.name)
            if not (obj.isfile() and p.name.startswith('measurements_') and p.name.endswith('.txt')):continue
            assert p.name not in seen and p.name.startswith('measurements_'+base[:7]+'_')
            assert p.parent.as_posix()==base and 0<obj.size<=70000000
            seen.add(p.name)
            raw=archive.extractfile(obj).read()
            assert len(raw)==obj.size
            # Original text order. First 64 columns. No shuffling, fitting or cut.
            t=np.frombuffer(raw,dtype='uint8').reshape(-1,70)
            assert (t[:,69]==10).all() and t[:,:69].min()>=48 and t[:,:69].max()<=49
            z=t[:,:N]-48
            k=z.sum(axis=1,dtype='int64')
            y=z@weights.T
            tables=[]
            for j in range(2):
                v=y[:,j]
                assert int(v.max())<=MAX
                if j==0:assert np.array_equal((v&1),(k&1))
                ix=k*(MAX+1)+v
                tables.append(np.bincount(ix,minlength=(N+1)*(MAX+1)).reshape(N+1,MAX+1))
            yield p.name,hashlib.sha256(raw).hexdigest(),len(z),np.stack(tables)


def save(label,suffix,head,records):
    with open('Prism-'+label+'-'+suffix+'.csv','w',encoding='ascii',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(head.split(','))
        writer.writerows(records)


def score(arrays,kernels):
    return np.array([[[np.sum(table*kernels[code,d,b][0]) for b in BLUR] for d in ORDERS]
                     for table,code in zip(arrays,CODE)])


def collect(root,label,write=False):
    kernels=model()
    batches=[]
    moments=[]
    stats=[]
    hist=np.zeros((2,N+1,MAX+1),dtype='int64')
    for name,digest,n,a in data(root,label):
        assert np.array_equal(a[0].sum(axis=1),a[1].sum(axis=1))
        g=score(a,kernels)
        batches.append((name,digest,n,g))
        hist+=a
        for tag,arr in zip(CODE,a):
            moments.append((name,tag,n,*(POWER@arr.sum(axis=0)/n)))
    total=sum(row[2] for row in batches)
    overall=sum(row[3] for row in batches)
    assert total==hist[0].sum()==hist[1].sum()
    assert np.max(abs(overall-score(hist,kernels)))<total*1e-10
    point=overall/total
    leave=np.array([(overall-g)/(total-n) for name,sha,n,g in batches])
    print('blocks, shots',len(batches),total,flush=True)
    for tag,arr in zip(CODE,hist):
        m=POWER@arr.sum(axis=0)/total
        moments.append(('all',tag,total,*m))
        print(tag,'standardized moments',m,flush=True)
    for name,digest,n,g in [*batches,('all','',total,overall)]:
        for code,est in zip(CODE,g/n):
            for d in ORDERS:
                for b in BLUR:
                    stats.append([name,digest,n,code,d,b,est[d,b],kernels[code,d,b][1]])
    for d in ORDERS:
        for b in range(min(3,d+1)):
            o,m=point[:,d,b]
            u,v=leave[:,:,d,b].T
            rat=u/v
            print('d,b',d,b,'O M ratio omissions',*['%.7g'%x for x in [o,m,o/m,rat.min(),rat.max()]],flush=True)
    if write:
        save(label,'scores','member,member_sha256,shots,code,order,blur,score,ideal',stats)
        save(label,'moments','member,code,shots,m1,m2,m3,m4,m5',moments)
        save(label,'joint','code,k,y,shots',[(tag,k,y,t[k,y]) for tag,t in zip(CODE,hist)
               for k,y in zip(*np.nonzero(t))])
    return batches,point,leave


if __name__=='__main__':
    if not __debug__:raise RuntimeError('keep assertions enabled')
    collect(Path(sys.argv[1]),sys.argv[2],'--save' in sys.argv)
