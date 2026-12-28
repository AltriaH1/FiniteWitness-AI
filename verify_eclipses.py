"""Independent, standard-library eclipse audit. The inputs can be inside the public ZIPs.

Match by NASA lunation number, not nearest-neighbour time.
Check all primary and transfer cycles. This checks the *scores* independently.
The companion scripts reconstruct the forecasts from the occultation inputs.
Use with assertions enabled, Python 3.10 or later.
"""
from pathlib import Path
from datetime import datetime,timedelta
import hashlib,csv,json,io,math,zipfile,sys
HERE=Path(__file__).resolve().parent
if (HERE/'preprints'/'StarsToEclipses-predictions.zip').exists():HERE=HERE/'preprints'
P='StarsToEclipses-predictions'
R='StarsToEclipses-results'
ORIGIN=datetime(2000,1,1,12)
BANDS=[(1950,1985),(1806,1949),(1623,1805),(2023,2060)]

def get(name,archive=R):
    z=HERE/(archive+'.zip')
    if z.exists():
        with zipfile.ZipFile(z)as f:return f.read(archive+'/'+name)
    return (HERE/name).read_bytes()
def table(b):
    return list(csv.DictReader(io.StringIO(b.decode('ascii'))))
def quantile(v,q):
    a=sorted(map(abs,v))
    i,j=divmod(q*(len(v)-1),100)
    return a[i]+(a[min(i+1,len(a)-1)]-a[i])*j/100
def dec(d):
    return (datetime.fromisoformat(d)-ORIGIN).total_seconds()
def near(a,b):assert abs(a-b)<2.e-7,(a,b)

def verify(ref,fore):
    scores=json.loads(get('eclipse-scores.json'))
    calls={int(r['cycle']):r for r in fore}
    assert len(calls)==len(fore)==9919
    for i,r in calls.items():
        assert int(r['core'])==int(float(r['impact'])<=1)
        assert int(r['simple_core'])==int(float(r['simple_impact'])<=1)
        assert int(r['any'])==int(float(r['impact'])<=float(r['cutoff']))
        assert r['kind']=='SL'[i%2] and abs(float(r['day_from_J2000'])*86400-dec(r['ut_guess']))<1.001
    assert [r for r in fore if int(r['any'])]==table(get('eclipse-calls.csv',P))
    seen=[]
    for lo,hi in BANDS:
        for part in ('S','L','both'):
            local={k for k,r in calls.items() if lo<=int(r['ut_guess'][:4])<=hi and part in (r['kind'],'both')}
            actual={}
            for x in ref:
                k=2*(int(x['lunation'])+1)+(x['kind']=='L')
                if not lo<=int(x['ut'][:4])<=hi or part not in (x['kind'],'both'):continue
                assert k in local and k not in actual
                actual[k]=x
            dt=[(float(calls[k]['day_from_J2000'])*86400-dec(x['ut']))/60 for k,x in actual.items()]
            assert max(map(abs,dt))<36*60
            target=scores[str(lo)+part]
            assert target['matched_catalogue']==target['any']['n']==len(dt)
            for alg,truth in (('any',set(actual)),('core',{k for k in actual if abs(int(actual[k]['gamma'].replace('.','')))<=10000}),
                               ('simple_core',{k for k in actual if abs(float(actual[k]['gamma']))<=1})):
                positives={k for k in local if int(calls[k][alg])}
                a,b,h=len(truth),len(positives),len(positives&truth)
                for key,val in dict(n=a,calls=b,hits=h,misses=a-h,false_calls=b-h,recall=h/a,precision=h/b,F1=2*h/(a+b)).items():
                    near(target[alg][key],val)
                if part=='both'and alg=='any':
                    print(lo,hi,len(local),'cycles',h,'of',b,'calls',a-h,'missed',round(quantile(dt,50),3),'min')
                    seen+=list(local)
            for tag,v in [('time_minutes',dt),('uniform_minutes',[(float(calls[k]['uniform_day'])*86400-dec(x['ut']))/60 for k,x in actual.items()]),
                          ('impact',[float(calls[k]['impact'])-abs(float(x['gamma']))for k,x in actual.items()]),
                          ('simple_impact',[float(calls[k]['simple_impact'])-abs(float(x['gamma']))for k,x in actual.items()])]:
                for q,b in zip((50,90,100),target[tag]):near(quantile(v,q),b)
    assert sorted(seen)==sorted(calls)
    p=scores['1950both']
    assert p['core']['F1']>=.85 and p['matched_catalogue']>=.98*p['any']['n']
    assert p['time_minutes'][0]<=60 and p['time_minutes'][1]<=150 and p['impact'][0]<=.2
    print('A passed. All counts and error quantiles agree under lunation-number matching.')

def check():
    b=get('syzygies.csv',P)
    assert hashlib.sha256(b).hexdigest()=='0b61e4fe51a855bab92e9718aa235c207e230e526600a99271097936266fc7d5'
    label=get('benchmark.csv')
    assert hashlib.sha256(label).hexdigest()=='45d996587aa30d34f7d81ce9c678caf74f14d6ffa8e7a3298fde5bee98233110'
    verify(table(label),table(b))
    b=json.loads(get('test-passages.json'))
    assert b['stars']>=500 and b['full']['first'][0]<=min(45,.6*b['anomaly']['first'][0]) and b['full']['first'][1]<=110
    r=json.loads(get('test-scan.json'))
    assert abs(r['period']-27.32166)<.001 and abs(r['first']-27.55458)<.01 and abs(r['second']-31.81210)<.03 and abs(r['year']-365.24)<2
    c=json.loads(get('test-physics.json'))
    y=c['years']['years']
    z=y['beat']
    assert all(abs(y[k]/z-1)<=.05 for k in ('apsis','node','ratio'))
    assert y['variation']/z>=1.08 and abs(c['from_visibility']['years']['variation']-z)<abs(y['variation']-z)
    print('B and C thresholds passed on the released summaries. Use the source-data scripts to regenerate them.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    check()
