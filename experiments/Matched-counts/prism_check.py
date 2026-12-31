"""Check the Sycamore count tests with the Python standard library only.
Without a path, use released joint histograms and per-file tables.
With a path to the three .tar.gz archives also rebuild every file's
counts using integer prefixes of text lines, without NumPy or matrix
products. Only regular measurement streams are read. No file extraction.
"""
from collections import Counter
from math import comb,fsum,isfinite
from fractions import Fraction as F
from pathlib import Path
import csv
import hashlib
import sys
import tarfile
import io
import zipfile

D=Path(__file__).resolve().parent
FILES={
    'dev':('n69_m04_patches3','03cc0a28e0000f27d222b5cce95ae82ad6610beb63a1dceb825b09b2a4ed0ad0'),
    'D':('n69_m12_patches2','451f601469beab672d0a37ae1ba4c8f474a7d581981d3e9decb84a8f8563dcc3'),
    'E':('n69_m30_patches3','bad30cc896043c85cbe89682aaf3815240e1db854b83adb40f9d48f742e9d0a7')}
GROUPS={'O':[(1,29),(3,15),(5,15),(7,5)],'M':[(1,28),(2,6),(4,20),(6,6),(7,4)]}
U=(7,13,111,125,125,111,13,7)
V=(4,28,84,140,140,84,28,4)
NORM=F(comb(64,32),2**64)**2
MAXERR=0.


def table(name):
    f=D/('Prism-'+name+'.csv')
    if f.is_file():b=f.read_bytes()
    else:
        with zipfile.ZipFile(D/'Prism-tables.zip') as z:b=z.read(f.name)
    return list(csv.DictReader(io.StringIO(b.decode('ascii'))))


def checkeq(a,b):
    global MAXERR
    gap=abs(float(a)-float(b))
    assert isfinite(gap) and gap<1e-8,(a,b)
    MAXERR=max(MAXERR,gap)


def recorded(source,key):
    base,sha=FILES[key]
    path=source/(base+'.tar.gz')
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    with tarfile.open(path,'r:gz') as arc:
        for entry in arc:
            if not entry.isfile():continue
            name=entry.name.split('/')[-1]
            if not name.startswith('measurements_') or not name.endswith('.txt'):continue
            assert entry.size==14000000
            o=Counter()
            m=Counter()
            raw=arc.extractfile(entry).read()
            assert not raw.translate(None,b'01\n') and len(raw)==entry.size
            for b in raw.splitlines():
                assert len(b)==69
                z=int(b[:64],2)
                k=z.bit_count()
                # From 7 times the population subtract the weighted prefixes.
                v=7*k-2*((z>>35).bit_count()+(z>>20).bit_count()+(z>>5).bit_count())
                w=7*k-(z>>36).bit_count()-2*((z>>30).bit_count()+(z>>10).bit_count())-(z>>4).bit_count()
                o[k,v]+=1
                m[k,w]+=1
            yield name,hashlib.sha256(raw).hexdigest(),{'O':o,'M':m}


def grouped(groups):
    a={(0,0):1}
    for w,n in groups:
        b=Counter()
        for x in range(n+1):
            for (k,y),v in a.items():
                b[k+x,y+x*w]+=v*comb(n,x)
        a=b
    assert sum(a.values())==2**64
    return a


def predictor(a,d,error):
    # Group the complete joint law of count and reported integer.
    # Average squared errors directly, using rational forecast tables.
    t={32+j:(-1)**(d-j)*comb(d,j) for j in range(d+1)}
    norm=sum(error)
    prior=F(sum(comb(64,k)*v for k,v in t.items()),2**64)
    events=Counter()
    signed=Counter()
    for (k,y),c in a.items():
        for i,h in enumerate(error):
            events[y+i]+=h*c
            signed[y+i]+=h*c*t.get(k,0)
    post={z:F(signed[z],u) for z,u in events.items()}
    expected=sum(events[z]*(p-prior)**2 for z,p in post.items())/(norm*2**64)/NORM
    # Only six or fewer distinct values of the target are needed.
    gains={}
    for y in {y for k,y in a}:
        for v in set(t.values())|{0}:
            mse=sum(c*(post[y+i]-v)**2 for i,c in enumerate(error))/norm
            gains[y,v]=float(((v-prior)**2-mse)/NORM)
    return float(expected),{(k,y):gains[y,t.get(k,0)] for k,y in a}


def models():
    assert all(sum(x*i**j for i,x in enumerate(U))==sum(x*i**j for i,x in enumerate(V)) for j in range(6))
    assert all(sum(t[::2])==sum(t[1::2])==256 for t in (U,V))
    for q in range(6):
        x,y=[sum(n*w**q for w,n in a) for a in GROUPS.values()]
        assert x==y
    o,m=map(grouped,GROUPS.values())
    pairs={}
    for name,e in [('weights',(1,)),('weights_plus_one',(1,1))]:
        pairs[name]=[('O',*predictor(o,1,e)),('M',*predictor(m,1,e))]
    for d in range(5):pairs['noise_d'+str(d)]=[('O',*predictor(o,d,e)) for e in (U,V)]
    return pairs


def average(hists,item):
    code,_,gain=item
    return fsum(gain[p]*cnt for p,cnt in hists[code].items())/sum(hists[code].values())


def audit(key,both,source):
    allrows=table(key+'-comparisons')
    per={(r['member'],r['contrast']):r for r in allrows}
    assert len(per)==len(allrows)==140
    summary={r['contrast']:r for r in table(key+'-results')}
    names=sorted({member for member,name in per})
    assert len(names)==20 and set(summary)==set(both)
    obs={'O':Counter(),'M':Counter()}
    for row in table(key+'-joint'):
        obs[row['code']][int(row['k']),int(row['y'])]+=int(row['shots'])
    assert all(sum(t.values())==4000000 for t in obs.values())
    empirical={r['code']:r for r in table(key+'-moments') if r['member']=='all'}
    for code,u in obs.items():
        for i in range(1,6):
            v=F(sum(n*(y-92)**i for (k,y),n in u.items()),14**i*4000000)
            checkeq(v,empirical[code]['m'+str(i)])
    if source is not None:
        ref={'O':Counter(),'M':Counter()}
        files=[]
        for file,h,counts in recorded(source,key):
            files.append(file)
            for c in ref:ref[c].update(counts[c])
            for label,pair in both.items():
                line=per[file,label]
                assert line['member_sha256']==h
                for item,col in zip(pair,('left','right')):
                    checkeq(average(counts,item),line[col])
            if len(files)%5==0:print(key,len(files),'files checked',flush=True)
        assert sorted(files)==names and ref==obs
    for label,pair in both.items():
        out=summary[label]
        assert int(out['shots'])==4000000 and int(out['members'])==20 and out['coverage']=='1'
        values=[]
        for item,col in zip(pair,('left','right')):
            vals=[]
            for n in names:
                line=per[n,label]
                assert int(line['shots'])==200000
                checkeq(item[1],line['model_'+col])
                vals.append(float(line[col]))
            checkeq(average(obs,item),out[col])
            checkeq(fsum(vals)/20,out[col])
            values.append([fsum(vals)/20]+[fsum(vals[:i]+vals[i+1:])/19 for i in range(20)])
        pred=pair[0][1]/pair[1][1]
        checkeq(pred,out['prediction'])
        ratios=[a/b for a,b in zip(*values)]
        for val,field in zip((ratios[0],min(ratios[1:]),max(ratios[1:])),('ratio','omit_min','omit_max')):
            checkeq(val,out[field])
        positive=min(map(min,values))>0
        if label in ('weights','weights_plus_one','noise_d3'):
            a,b,tol={'weights':(30,1e20,5),'weights_plus_one':(.85,1.4,.05),'noise_d3':(4,1e20,2)}[label]
            main=positive and all(a<x<b for x in ratios)
            assert main==bool(int(out['main']))
        elif label=='noise_d4':
            tol=pred/4
            assert out['main']==''
        else:
            assert out['main']==out['numerical']==''
            continue
        assert (values[1][0]>0 and abs(ratios[0]-pred)<=tol)==bool(int(out['numerical']))
        print(key,label,'%.7f'%ratios[0],'primary',out['main'] or 'n/a','numerical',out['numerical'],flush=True)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('keep assertions enabled')
    m=models()
    for key in FILES:audit(key,m,None if len(sys.argv)==1 else Path(sys.argv[1]))
    print('Largest absolute discrepancy, including ratios',MAXERR)
    if len(sys.argv)==1:print('Checked tables only. Pass the original archive directory for raw record checks.')
    else:print('All measured records checked, 12,000,000 rows in 60 files including development.')
