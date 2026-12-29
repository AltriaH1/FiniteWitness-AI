"""Audit the masked-lunar scores from the archived predictions and error tables.
Python 3.10+, no extraction or network access, no execution of archive code.
For independent kernel and NASA comparisons see preprints/Lunar-guide.md.
"""
import hashlib,math,json,zipfile
from pathlib import Path
from statistics import median,mean
FILE=Path(__file__).resolve().parent/'preprints'/'Lunar-motion.zip'
PIN='3df7d8cce72b47c3b5a8f2a7a3908f09eb762b75dbd89f0ae76fca20798f65a3'
DIR='Lunar-motion/'
def digest(b):return hashlib.sha256(b).hexdigest()
BODIES=['Venus','Jupiter','Mars','Saturn','Mercury']
MASSES=[324858.592,126712764.100,42828.375816,37940584.8418,22031.868551]
def table(records,src):
    hits=[]
    for file,r in sorted(records.items()):
        o=json.loads(src(file))['result']
        if 'error'in o:
            assert not r['completed']and r['score']==0
            hits.append(0)
            continue
        p=o['params'][11:]
        assert len(p)==40 and len(o['t'])==r['events']
        n=0
        for j,k in enumerate(BODIES):
            b=r['group'][k]
            period=o['year']/p[j*8]
            err=period/b['old']-1
            mass=p[j*8+3]*1.e-6*132712440041.279419/MASSES[j]-1.
            assert abs(err-b['relative_period'])<1.e-10 and abs(mass-b['mass'])<1.e-9
            keep=max(b['degrees'][0]/2,b['degrees'][1]/5,b['position'][0]*10,abs(err)*50,abs(mass)*4)<1.
            assert keep==b['passed']
            n+=keep
        assert n==r['score']
        hits.append(n)
    return hits
def main():
    if not __debug__:raise SystemExit('Use Python without -O.')
    assert digest(FILE.read_bytes())==PIN
    with zipfile.ZipFile(FILE)as z:
        def src(n):return z.read(DIR+n)
        def read(n):return json.loads(src(n+'.json'))
        for label in ('results','transfer'):
            for mode,records in read(label).items():
                checks=read(mode)
                assert checks.keys()==records.keys()
                for name,pin in checks.items():assert digest(src(name))==pin
                h=table(records,src)
                print(mode,h,'=>',sum(h),'of',5*len(h),', complete',h.count(5),'of',len(h))
        after=read('posthoc')
        neg=[v for case in after.values()for v in case['negative']]
        print('after grading, replay only',table({k:v['result']for k,v in after.items()},src))
        print('rejected slopes',' '.join('JD %.6f'%v['epoch']for v in neg))
        w=read('window2001')
        d=read('timed2001')
        for side in 'SL':
            for k in ['-1','0','1','2','4']:
                q=[r for r in d if r['side']==side and r['step']==k]
                s=[t for t in w['by_step'][k]['events']if t['side']==side and
                   2451910.5<=t['time']+w['start']<2488434.5 and abs(t['gamma'])<=t['cut']]
                assert len({a['index']for a in q})==len(q)
                assert len(q)==len(s)and all(a['matched']for a in q)
                for t,a in zip(s,q,strict=True):
                    assert t['light']==a['delay']and t['arc']==a['arc']
                med=median(abs(a['error'])for a in q)
                delay=mean(a['error']-a['delay']for a in q)
                print(side,k,len(q),'matched, median |s| %.6f, uncorrected mean %.4f'%(med,delay))
                if k=='4'and side=='L':
                    print('L, distance convention, median |s| %.6f'%median(abs(a['error']-a['arc'])for a in q))
        print('Archive checks passed. These are model comparisons.')
        print('Use orbit_audit.py and catalog_audit.py with external data for stronger checks.')
if __name__=='__main__':main()
