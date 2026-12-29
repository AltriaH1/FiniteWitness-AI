"""Offline score verifier for Recovering a three-body force law from untimed bearings.

Python 3.10+. Run inside the unpacked archive or from the repository root.
No external modules, commands or network calls. For actual simulations
use reproduce.py separately. Stored solutions are evidence of computations,
not formal proofs of the analytic claims.
"""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
from math import isclose
from zipfile import ZipFile
from itertools import chain
import json,base64,sys

def read_archive(path):
    if path.is_file():
        with ZipFile(path) as z:
            assert len(z.namelist())==len(set(z.namelist()))
            assert all(n.startswith('Untimed-bearings/') and n.count('/')==1 for n in z.namelist())
            data={n.split('/')[1]:z.read(n)for n in z.namelist()}
        sums=data.pop('SHA256SUMS').decode('ascii')
    else:
        sums=(path/'SHA256SUMS').read_text('ascii')
        data={}
    pins={}
    for line in sums.splitlines():
        h,n=line.split('  ')
        if not n or n in ('.','..') or any(c not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-.'for c in n):
            raise ValueError('path in inventory')
        if n in pins:raise ValueError('duplicate')
        pins[n]=h
        if path.is_dir():data[n]=(path/n).read_bytes()
    assert {n:sha256(b).hexdigest()for n,b in data.items()}==pins
    print('Verified file inventory',len(pins))
    return data

def check(data):
    def obj(k):return json.loads(data[k+'.json'])
    def digest(b):return sha256(b).hexdigest()
    m=obj('angle_stamps')
    for label,rec in m['stamps'].items():
        assert digest(rec['manifest'].encode())==rec['digest']
        for row in rec['manifest'].splitlines():
            h,n=row.split('  ')
            assert digest(data[n])==h
    response=base64.b64decode(''.join(m['stamps']['OrbitChallenge']['receipt']),validate=True)
    trial=obj('prospective-scores')
    assert digest(response)==trial['response_sha256']=='48b976167a0333dab9a763f0cb63b651031b1f17e45fdbb8b766c1bc91326013'
    assert int.from_bytes(sha256(response).digest()[:8],'big')==trial['seed']==5240349480330671066
    print('Checked',len(m['stamps']),'manifest bindings and the trial seed. Signature verification is separate.')
    verified=0
    for name,tag,n in [('JetLaw','formal',12),('FourViews','view-formal',12),
                       ('TorqueCone','torque-formal',8),('ShapeSurface','surface-formal',12)]:
        d=obj(tag)
        t=d['modules'][name]
        assert digest(data[name+'.lean'])==t['digest']
        assert len(t['checked'])==n==len(set(d['rejected']))
        assert not any(set(x)-{'Classical.choice','propext','Quot.sound'}for x in t['checked'].values())
        verified+=n
    print('Matched Lean sources with stored reports for',verified,'statements. No Lean process was run.')
    # Check the rational example at the coefficient level.
    r=obj('false-third')
    diff=[]
    for a,b in zip(r['jets'],r['other_jets'],strict=True):
        for v,w in zip(a,b,strict=True):
            assert len(v)==len(w)==5
            assert list(map(Fraction,v[:4]))==list(map(Fraction,w[:4]))
            diff.append(Fraction(w[-1])-Fraction(v[-1]))
    assert diff==list(map(Fraction,r['updates']))
    assert diff[2]==Fraction(145553583886367,47269142156250)
    print('Six exact Taylor series agree through degree three. Quartic gap in component 3',diff[2])
    # Exact coprimality after removing p^14. The determinants are regenerated
    # independently by moment_rank.py and symbolic_rank.py.
    polys=obj('moment-rank')['coefficients_increasing_degree']
    assert [len(p)-1 for p in polys]==[43,37]
    assert all(not any(p[:14])and p[14]for p in polys)
    prime=1009
    assert all(p[-1]%prime for p in polys)
    a,b=([e%prime for e in p[14:]]for p in polys)
    while b:
        while len(a)>=len(b):
            coeff=a[-1]*pow(b[-1],-1,prime)
            for i in range(1,len(b)+1):a[-i]=(a[-i]-coeff*b[-i])%prime
            while a and a[-1]==0:a.pop()
        a,b=b,a
    assert len(a)==1
    print('The two supplied primitive determinants have gcd p^14.')
    for name,n in [('four-view-tests',0),('corrected-tests',16)]:
        for k in ('plain','warped'):
            count=sum(max(row[k]['errors'][j]for j in ('p','h_j','h_k','z'))<1.e-4 for row in obj(name)['results'])
            assert count==n
    a=obj('erasure-scores')['rows']
    count={k:sum(r.get('error',1)<1.e-4 and all(r['discrete'].values())for r in rows)for k,rows in a.items()}
    assert count=={'0':158,'1e-12':32,'1e-10':32,'1e-08':27,'1e-06':2,'0.0001':0}
    print('Axis erasure, passed by perturbation level',count)
    def orbit_score(r):
        if 'result'not in r:return False
        b,y=r['result'],r['truth']
        ok=r['angular']<1.e-4 and r['discrete'] and b['signs']==r['actual_signs']
        for k in ('field','rho','t'):
            v=b[k] if k=='t' else [b[k]]
            w=y[k] if k=='t' else [y[k]]
            e=max(abs(x-z)/(1+abs(z)) for x,z in zip(v,w,strict=True))
            assert isclose(e,r['errors'][k],abs_tol=1.e-14,rel_tol=1.e-10)
            ok=ok and e<.001
        assert r['solved']==ok
        return ok
    initial={'1':obj('orbit-scores'),**obj('long-scores')}
    for name,g,expect in [('short-gap',initial,[48,25,0,0]),('crossings',obj('crossing-scores'),[48,45,42,40])]:
        counts=[sum(map(orbit_score,g[str(k)]['rows']))for k in (1,2,5,10)]
        assert counts==expect
        print(name,counts,'out of 48 each')
    for name,n,d in [('primary',90,96),('circular',21,24)]:
        rows=trial[name]['rows']
        assert len(rows)==d and sum(map(orbit_score,rows))==n
        assert not any(r['result']['res']<3.e-7 and not r['solved']for r in rows if 'result'in r)
        print(name,n,'/',d)
    replays=obj('intermediate-scores')['rows']
    gaps=list(chain.from_iterable(chain.from_iterable([r['relative']for r in replays if 'relative'in r])))
    assert len(replays)==120 and len(gaps)==660 and max(gaps)<1.e-4
    assert [r['i']for r in replays if 'failed'in r and not r['failed'].startswith('prior:')]==[53]
    print('Unseen times on complete integrations',len(gaps),'max relative error',max(gaps))
    for name,entries in obj('order-scores')['data'].items():
        assert len(entries)==64
        assert all(max(r['details'].values())<1.e-4 and all(r['choices'].values())for r in entries)
        good=[r for r in entries if r['p']!=4]
        assert len(good)==60 and all(max(r['extra'][k]for k in ('field','rho'))<1.e-3 for r in good)
        print(name,len(entries),'angular,',len(good),'field and rate')
    direct=obj('hierarchy-test')['details']
    for k,expect in [('control',[0,30,30]),('ephemeris',[0,0,0])]:
        results=[]
        for j in (2,3,4):
            rows=direct[k+'-'+str(j)]
            assert len(rows)==32
            ok=sum(abs(r['p']-3)<.05 and r['bits'] and max(r['mass_error'],r['z_error'])<.25 for r in rows if 'p' in r)
            results.append(ok)
        assert results==expect
        print(k,results,'out of 32 each')
def main():
    if not __debug__:raise RuntimeError('Use Python without -O')
    root=Path(__file__).resolve().parent
    if len(sys.argv)>1:path=Path(sys.argv[1])
    elif (root/'SHA256SUMS').is_file():path=root
    else:path=root/'preprints'/'Untimed-bearings.zip'
    check(read_archive(path))
if __name__=='__main__':main()
