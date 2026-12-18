"""Offline smoke test for published numbers using only the Python standard library."""
from pathlib import Path
from statistics import median, correlation
from math import cos,sin,pi
import csv
if not __debug__:raise RuntimeError('Run without -O')
P=Path(__file__).resolve().parent
def read(name):
    with (P/name).open(encoding='utf8') as file:return list(csv.DictReader(file))
def explained(t,y,f):
    # Fit intercept and two sinusoidal columns by centering, then solve 2 by 2.
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    def center(x):
        mean=sum(x)/len(x)
        return [v-mean for v in x]
    a,b=[center([fn(2*pi*f*(ti-t[0])) for ti in t]) for fn in [cos,sin]]
    r=center(y);aa,ab,bb,ar,br=dot(a,a),dot(a,b),dot(b,b),dot(a,r),dot(b,r)
    return (bb*ar**2-2*ab*ar*br+aa*br**2)/((aa*bb-ab**2)*dot(r,r))
def run():
    d=read('neighbor_series.csv')
    assert len(set(a['cadence'] for a in d))==len(d)==2283
    t,x,y,z=([float(r[k]) for r in d] for k in ['time_bkjd','mixed','projected','neighbor'])
    a,b=correlation(x,z),correlation(y,z)
    assert abs(a-.01339134)<2e-7 and abs(b-.59478923)<2e-7
    print('K2 paired exposures',len(y),'correlations',round(a,4),round(b,4))
    print('Power on this common subset only',*[round(explained(t,v,1.409),5) for v in [x,y,z]])
    null=read('null_all.csv')
    assert len(null)==56
    q=[r for r in null if float(r['q'])>1]
    assert len(q)==14
    chk=sorted([r for r in q if r['epic']!='204229583' and all(abs(float(r['after'])-a)>.03 for a in [float(r['first']),float(r['second']),.51])],key=lambda r:-float(r['power']))
    assert [r['epic'] for r in chk[:2]]==['203036995','203760219']
    print('Two follow-ups',[(r['epic'],round(float(r['after']),5)) for r in chk[:2]])
    allv=read('frame_votes.csv')
    v={r['source_id']:r for r in allv}
    assert len(v)==len(allv)==139 and sum(int(r['n']) for r in allv)==4365
    for field in ['usco','pleiades','praesepe','orion']:
        rows=[r for r in allv if r['field']==field]
        counts=[sum(float(r[k])>0 for r in rows) for k in ['raw','masked','contrast']]
        print(field,len(rows),'local frame preferences, raw / masked / contrast',counts)
        if field=='orion':assert counts==[39,65,69]
    h=read('dr16_check.csv')
    assert len(h)==len(set(r['source_id'] for r in h))==34
    assert all(float(r['rv'])==float(v[r['source_id']]['rv']) for r in h)
    delta=[[abs(float(r['HRV'])-float(r[k])) for r in h] for k in ['rv','center']]
    assert max(delta[1])<50<min(delta[0])
    assert sum(int(r['id_check']) for r in h)==26 and sum(int(r['strict']) for r in h)==2
    print('APOGEE',len(h),'median absolute differences (km/s), catalog / local',*[round(median(x),3) for x in delta])
if __name__=='__main__':run()
