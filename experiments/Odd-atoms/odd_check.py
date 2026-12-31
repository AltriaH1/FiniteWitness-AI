"""Pure standard-library audit of all declared decisions on the LUH archive.

Run with a folder containing ccd_image_evaluation_results.csv and
extended_data_figure_5.csv. The checks do not import odd_score.py.
"""
import csv
import hashlib
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
import sys

FILES={'ccd_image_evaluation_results.csv':'5b15e898e87a2a7d69f3e6abbe63afebe07427377d5babe386db035a1a839a76',
       'extended_data_figure_5.csv':'e0260a9f8326110fa37bdf92aa4c0e8c7545bc7b29a5c184399f65fdb756942e'}


def check(base):
    sha=lambda p:hashlib.sha256((base/p).read_bytes()).hexdigest()
    for file,digest in FILES.items():assert sha(file)==digest
    by=defaultdict(list)
    seen=set()
    with (base/'ccd_image_evaluation_results.csv').open(newline='',encoding='utf-8-sig') as inp:
        for row in csv.DictReader(inp):
            key=int(row['img number'])
            assert key not in seen
            seen.add(key)
            plus=int(row['N_+'])
            minus=int(row['N_-'])
            assert min(plus,minus)>=0
            by[int(row['scenario'])].append((key,plus+minus,minus))
    assert len(seen)==26712 and sorted(by)==list(range(1,8))
    assert all(len(a)==3816 for a in by.values())
    for ar in by.values():ar.sort()
    # The archived table gives even totals only. Check both port conventions.
    cited={}
    angles=[]
    with (base/'extended_data_figure_5.csv').open(newline='') as f:
        for row in csv.reader(f):
            if row[0].startswith('theta'):
                angles.append(row[0])
            elif row[0].startswith('N='):
                n=int(row[0][2:])
                for j,a in enumerate(row[1:]):
                    if a:cited[len(angles)+1,n,2*(j-6)]=int(a)
    tab=Counter((s,n,n-2*r)for s in by for _,n,r in by[s])
    ratio=[sum(tab[s,n,e*m]!=v for (s,n,m),v in cited.items()) for e in [1,-1]]
    print('Angles',angles,'populated cells',len(cited),'mismatches under the two labelings',ratio)
    odd=set(range(3,14,2))
    hits=Counter(n for _,n,r in by[2] if abs(2*r-n)==1)
    size=Counter(n for _,n,r in by[2])
    first=F(1)
    second=F(1)
    weights=[]
    weighted=F()
    counts=Counter()
    for i,(_,n,r) in enumerate(by[7]):
        if n not in odd:continue
        k=min(r,n-r)
        c=F(1,1+n//2)
        val=c*(n-2*k)*(-1)**k
        weights.append((n,(i*8)//3816,val,val-c))
        weighted+=F(hits[n],size[n])
        first*=1+(val-c)/4
        if k==0:second*=F(4,3)
        if k==1:second/=2
        counts[k]+=1
    h=len(weights)
    w=sum(z[2]for z in weights)/h
    d=sum(z[3]for z in weights)/h
    delta=w-weighted/h
    print('Eligible',h,'edge',counts[0],'near',counts[1])
    print('W',w,float(w),'D',d,float(d))
    print('Products',float(first),float(second))
    print('No-coupling control',weighted/h,float(weighted/h),'gap',delta,float(delta))
    means=[]
    for group in [[n for n in odd if n<9],[n for n in odd if n>8]]:
        selected=[v for n,b,t,v in weights if n in group]
        means.append(sum(selected)/len(selected))
    for j in range(8):
        selected=[v for n,b,t,v in weights if b!=j]
        means.append(sum(selected)/len(selected))
    print('Small, large and minimum delete-block margin',float(means[0]),float(means[1]),float(min(means[2:])))
    print('Decisions',bool(first>=200 and d>0 and min(means)>0),
          bool(second>=200 and 2*counts[0]>3*counts[1]),abs(delta)<=F(3,20))
    assert ratio==[0,132] and first>=200 and second<200 and abs(delta)>F(3,20)
    # Rebuild both later tests as rational upper and lower bounds. The only
    # irrational number involved is sqrt(19/30), enclosed with integer roots.
    from math import isqrt
    power=10**24
    lo=isqrt(19*power*power//30)
    assert 30*lo**2<19*power**2<30*(lo+1)**2
    for test_id in ('A','B'):
        tally=Counter()
        for _,n,r in by[7]:
            k=min(n-r,r)
            gate=n>=21 if test_id=='A' else n-k>=20
            if gate and k in (1,2,3):tally[k]+=1
        count=tally[2]
        others=tally[1]+tally[3]
        q=[F(1,2)]*2 if test_id=='B' else [F(power,power+2*j) for j in (lo+1,lo)]
        def bound(q1,q2):
            return sum((F(p,100)/q1)**count*(F(100-p,100)/(1-q2))**others
                       for p in (60,72,85))/3
        lower=bound(q[1],q[0])
        upper=bound(q[0],q[1])
        assert lower<=upper<200 and upper-lower<F(1,10**18)
        print('Boundary',test_id,[tally[k] for k in (1,2,3)],float(upper))
    return ratio,first,second,delta


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path('LUH'))
