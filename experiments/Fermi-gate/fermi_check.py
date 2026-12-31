"""Check the released tables and all predeclared tests without network or
scientific packages. Use only the Python standard library. For an independent
re-reading of the spacecraft records see fermi_reread and fermi_parity_reread.
"""
from pathlib import Path
from collections import defaultdict
import csv
import hashlib
import io
import json
import math
import zipfile

HOURS=tuple(range(0,24,3))
H=(32,40,48,50,52,54,56,60)
GATES=(-1.2,-.8,-.4,0.,.4,.8,1.2)
P0=math.comb(64,32)/2**64
ROOT=Path(__file__).resolve().parent


def rows(tag):
    name='Fermi-'+tag+'.csv'
    if (ROOT/name).is_file():
        b=(ROOT/name).read_bytes()
    else:
        with zipfile.ZipFile(ROOT/'Fermi-tables.zip') as z:b=z.read(name)
    return list(csv.DictReader(io.StringIO(b.decode('ascii'))))


def near(a,b,eps=1.e-9):
    if abs(float(a)-float(b))>eps or not math.isfinite(float(a)-float(b)):
        raise ValueError((a,b))


def distribution(h,u,d):
    # Model masses and a table of conditional expected gains, by class
    # and visible count. Classes are hit, even miss, odd miss.
    q=1/(1+math.exp(-u/4))
    def mass(n,i):
        return math.comb(n,i)*q**i*(1-q)**(n-i)
    p=mass(64,32)
    ideal=0.
    losses={}
    for y in range(h+1):
        for sign in (1,-1):
            def prob(k):return (1+d*sign*(-1)**k)/2
            weights=[mass(64-h,i)*prob(i+y) for i in range(65-h)]
            post=(weights[32-y] if 0<=32-y<len(weights) else 0.)/sum(weights)
            ideal+=mass(h,y)*sum(weights)*(post-p)**2/P0**2
            for i in range(3):
                t=int(i==0)
                gain=((t-p)**2-(t-post)**2)*prob((0,0,1)[i])/P0**2
                losses[i,y]=losses.get((i,y),0.)+gain
    return losses,ideal


def coverage(sizes):
    assert set(sizes)==set(HOURS) and len(sizes)==8
    return sum(sizes.values())>=150000 and sum(n>=5000 for n in sizes.values())>=6


def reduce(values,sizes,remove=-1):
    return math.fsum(v*sizes[i] for i,v in values.items() if i!=remove)/sum(
        n for i,n in sizes.items() if i!=remove)


def pair():
    files=rows('inputs')
    ref=rows('decision')
    spectra=rows('gate')
    controls=rows('contrast')
    blocks=rows('blocks')
    model={(h,u):distribution(h,u,0)[1] for h in H for u in GATES}
    points=[]
    for tag in ('A','B'):
        n={int(r['hour']):int(r['eligible']) for r in files if r['test']==tag}
        s,=[r for r in ref if r['test']==tag]
        assert int(s['eligible'])==sum(n.values())
        assert coverage(n) and s['coverage']=='1'
        tab={}
        for r in spectra:
            if r['test']!=tag:continue
            h,u=int(r['h']),float(r['u'])
            tab[h,u,r['hour']]=float(r['score'])
            near(model[h,u],r['ideal'])
        assert len(tab)==8*7*9
        for h in H:
            for u in GATES:
                v=reduce({i:tab[h,u,str(i)] for i in HOURS},n)
                near(v,tab[h,u,'all'])
        contrasts={}
        for r in controls:
            if r['test']!=tag:continue
            h,x,t=int(r['h']),float(r['offset']),r['hour']
            def contrast(i):
                return (tab[h,-x,i]+tab[h,x,i])/2-tab[h,0.,i]
            if t.startswith('omit'):
                v=reduce({i:contrast(str(i)) for i in HOURS},n,int(t[-2:]))
            else:v=contrast(t)
            near(v,r['contrast'])
            near((model[h,x]+model[h,-x])/2-model[h,0.],r['ideal'])
            if x==.8:contrasts[h,t]=v
        for i in HOURS:
            group=[r for r in blocks if r['test']==tag and r['hour']==str(i)]
            assert sum(int(r['packets']) for r in group)==n[i]
            for h in H:
                near(sum(int(r['packets'])*float(r['h'+str(h)]) for r in group)/n[i],
                     contrasts[h,str(i)])
        for h in H:
            value=contrasts[h,'all']
            jack=[contrasts[h,'omit%02d'%i] for i in HOURS]
            points.append([0,tag,h,value,min(jack),max(jack),model[h,.8]-model[h,0.]])
            if h in (32,60,48,50):near(value,s['d'+str(h)])
            if h in (32,60):
                assert all(y*(1 if h==32 else -1)>0 for y in jack+[value])
                near(min(jack),s['jack%dmin'%h])
                near(max(jack),s['jack%dmax'%h])
        assert contrasts[48,'all']>0>contrasts[50,'all']
        assert abs(contrasts[32,'all']-.0735876)<=.025
        assert abs(contrasts[60,'all']+.3088091)<=.12
        assert s['direction']==s['agreement']==s['narrow']=='1'
        print(tag,sum(n.values()),'coverage, main directions, tolerances and narrow test passed')
    return points


def extra():
    info=rows('parity-files')
    n={int(r['hour']):int(r['eligible']) for r in info}
    decision,=rows('parity-decision')
    assert coverage(n) and int(decision['eligible'])==sum(n.values())
    tab=rows('parity-scores')
    out=rows('parity-leave')
    cond=defaultdict(list)
    for s in rows('parity-hist'):
        cond[int(s['hour']),int(s['h']),float(s['u'])].append(
              (int(s['class']),int(s['y']),float(s['count'])))
    points=[]
    for index,d in enumerate((0.,1/3,.6,1.)):
        for h,eps in ((4,.025),(32,.025),(60,.12)):
            theory=0.
            per={}
            for u,x in [(-.8,'minus'),(0.,'center'),(.8,'plus')]:
                loss,target=distribution(h,u,d)
                w=-1. if u==0. else .5
                theory+=w*target
                for i in HOURS:
                    bins=cond[i,h,u]
                    near(math.fsum(k for a,b,k in bins)/n[i],1.)
                    per[i,x]=math.fsum(loss[a,b]*k for a,b,k in bins)/n[i]
            here=[v for v in tab if float(v['delta'])==d and int(v['h'])==h]
            assert len(here)==9
            values={i:(per[i,'minus']+per[i,'plus'])/2-per[i,'center'] for i in HOURS}
            full=reduce(values,n)
            for v in here:
                for t in ('minus','center','plus'):
                    x=v['hour']
                    pred=per[int(x),t] if x!='all' else reduce({j:per[j,t] for j in HOURS},n)
                    near(pred,v[t])
                near(full if x=='all' else values[int(x)],v['contrast'])
                near(theory,v['ideal'])
            jack={i:reduce(values,n,i) for i in HOURS}
            saved={int(v['omitted']):v['contrast'] for v in out
                   if float(v['delta'])==d and int(v['h'])==h}
            for i,j in jack.items():near(j,saved[i])
            assert all(x*theory>0 for x in [full,*jack.values()])
            if index==1:near(full,theory,eps)
            points.append([index,'C',h,full,min(jack.values()),max(jack.values()),theory])
    assert decision['coverage']==decision['directions']==decision['quantitative']=='1'
    print('C',sum(n.values()),'all 12 signs, 96 omissions and three tolerances passed')
    return points


def main():
    points=pair()+extra()
    page=(ROOT/'Fermi-lab.html').read_text(encoding='utf-8')
    lab=json.loads(page.split('const samples=')[1].split(';')[0])
    assert len(lab)==len(points)==28
    for x,y in zip(lab,points):
        assert x[:3]==y[:3]
        for v,w in zip(x[3:],y[3:]):near(v,w)
    files=rows('inputs')+rows('parity-files')
    assert len({r['sha256'] for r in files})==len(files)==24
    assert sum(int(r['events']) for r in files)==80090241
    assert sum(int(r['eligible']) for r in files)==1213472
    print('Checked 28 lab entries and all decision tables. This run uses derived data only.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('keep assertions enabled')
    main()
