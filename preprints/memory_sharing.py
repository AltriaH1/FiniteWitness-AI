"""Separate integer replay and calibration sensitivity, standard library 3.10+.

The identical original Fig. 5a archive must be present. Get it first with
python memory_voltage.py --fetch. Reads field names rather than positions.
No fitted parameters or assumptions on where missing records would lie.
"""
from pathlib import Path
from decimal import Decimal as D, getcontext
from itertools import groupby
from fractions import Fraction as F
from math import floor
import hashlib,csv,io,sys,zipfile

getcontext().prec=80
DEN=10**12
B=138048369962
S=386094517479036807499947
N=62000
V=10**22                         # integer units in one microvolt
eps=V//10**6
path=Path('requests_local/microwave/41467_2025_56040_MOESM2_ESM.zip')

def raw():
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='b0c26bc72da6fea5ef713489ec50467acd95fc02c399757bd2872cb24a0dc46c'
    runs={}
    counts=[0]*4
    with zipfile.ZipFile(path) as f:
        for k in f.namelist():
            if not (k.startswith('fig5a/lifetimes ') and k.endswith('.txt')):continue
            name=k.split('aux')[1].split('mV')[0]
            nominal=int(k.split('CC')[1].split()[0])
            rows=csv.DictReader(io.StringIO(f.read(k).decode('ascii')),delimiter='\t')
            kept=[]
            for row in rows:
                t=D(row['Lifetime [s]'])*102400
                val=(D(row['Switch Voltage [mV]'])*1000-200)*V
                assert val==int(val) and t>=0 and abs(t-round(t))<D('.000001')
                nominal-=1
                if t==0:
                    counts[1]+=1
                    counts[3]+=val>25*V
                elif t<D('5.5'):counts[2]+=1
                else:kept.append(int(val))
            assert 0<=nominal<=2
            counts[0]+=nominal
            assert name not in runs
            runs[name]=kept
    assert counts==[13,786,323,9] and len(runs)==14
    assert sum(map(len,runs.values()))==60878
    return runs

def direct(runs):
    points=[z for v in runs.values() for z in v]
    results=[]
    for a,g in [(95,151),(98,145)]:
        tally=[0]*3
        for z in points:
            tally[0 if z<a*V//10+eps else 1 if z<g*V//10-eps else 2]+=1
        results.append(tally)
    assert results==[[35135,20184,5559],[36292,17236,7350]]
    hist=[0]*48
    for z in points:
        assert 0<=z<24*V
        hist[2*z//V]+=1
    assert hist==[int(r[1])for r in list(csv.reader(Path('Memory-hist.csv').read_text().splitlines()))[1:]]
    # An independent, high-precision numerical check on one-pole bounds.
    for E,H,expect in [(6,'.25',(33054,21235)),(9,'.25',(33690,19660)),(6,'.5',(33996,19532))]:
        k=lambda d,p:1-(-d/D(p)).exp()
        left=(200*k(D('8.55'),200)+E*k(D('8.55'),150)+D(H))*V+eps
        right=((150-E)*k(D('16.5'),150)-D(H))*V-eps
        a=sum(z<left for z in points)
        assert (a,sum(z<right for z in points)-a)==expect
    print('separate input replay',results,'histogram and pole cases OK')

def minimum(v,width,anchor):
    # A retained row gets at least B if z<15+l-eps, and one whole
    # point if it also clears 9.3+l+width+eps. l in [-.5,.5-width].
    # Optional compatibility condition l<=min(v)+eps follows from crossing.
    lo=-V//2
    hi=V//2-width
    if anchor:hi=min(hi,min(v)+eps)
    assert lo<=hi
    lower=93*V//10+width+eps
    upper=15*V-eps
    assert lower<upper
    changes=[]
    for z in v:
        changes.append((z-upper,DEN))
        changes.append((z-lower,B-DEN))
    # Both comparisons are strict. A jump at r occurs just to its right.
    x=sum(d for r,d in changes if r<lo)
    least=x
    for _,group in groupby(sorted((r,d)for r,d in changes if lo<=r<hi),key=lambda p:p[0]):
        x+=sum(d for _,d in group)
        least=min(x,least)
    assert 0<=least<=DEN*len(v)
    return least

def dec(q):
    k=floor(q*10**9)
    return f'{k//10**9}.{k%10**9:09d}'

def analyze(runs):
    rows=[]
    for size in [5000,1000,250,100,50,25,10]:
        blocks=[v[j:j+size] for v in runs.values()for j in range(0,len(v),size)]
        for spread in [0,5,10,20,25,30,50,100]:
            for use in (False,True):
                score=sum(minimum(v,V*spread//100,use)for v in blocks)
                mean=F(score,N*DEN)
                excess=max(0,mean-F(S,DEN**2))
                power=2*N*excess**2
                rows.append([size,len(blocks),spread,int(use),score,dec(mean),dec(power),int(power>21)])
                if spread in [0,10,100] and size in [5000,250,100]:print(*rows[-1])
                if spread==100:assert score==36292*B+17236*DEN
    return rows

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    a=raw()
    direct(a)
    rows=analyze(a)
    if '--save' in sys.argv:
        s=io.StringIO()
        w=csv.writer(s,lineterminator='\n')
        w.writerow('max_group_size groups range_hundredth_uV use_minimum score_times_1e12 mean_lower hoeffding_exponent_lower above_21'.split())
        w.writerows(rows)
        Path('Memory-sharing.csv').write_bytes(s.getvalue().encode('ascii'))
