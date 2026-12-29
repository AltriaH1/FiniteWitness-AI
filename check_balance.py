"""Regrade the dusty plasma plans and compare all brackets without executing archive code.
For full recomputation from the original tracks follow preprints/Momentum-guide.md.
"""
from pathlib import Path
import re,zipfile,json,sys,hashlib,csv,base64,math,io
from fractions import Fraction
def sha(b):return hashlib.sha256(b).hexdigest()
def box(h):
    # Enumerate the sixfold box by doubling the set of subset sums.
    s=[0.]
    for v in h:s+=[a+v for a in s]
    t=math.fsum(h)
    return min((t+5*w)/(len(h)+5*j.bit_count())for j,w in enumerate(s))
def protocols(d,u):
    s=d['cases']
    a=s['core']
    def lo(k):
        r=box(s[k]['h'])
        assert abs(r-s[k]['floor6'])<1.e-8
        return r
    control=max(map(abs,a['shifts']+[a['rotated']]))
    assert len(a['shifts'])==24 and len(a['parts'])==4
    flags=[lo('core')>0,a['corr']>.15,sorted(a['parts'])[1]>0,a['corr']>control]
    flags.extend(lo(k)>0 for k in ['xv','even','odd'])
    assert d['grade']=={'flags':flags,'hit':all(flags)}
    scores=u['primary']['scores']
    assert len(scores)==14
    val={k:min(min(v['test'])for v in y['rows'])for k,y in scores.items()}
    crit=val.pop('0')
    assert crit==u['primary']['floor']and max(val.values())==u['primary']['control']
    return all(flags),crit>max(.10,*val.values())
def check():
    if not __debug__:raise SystemExit('Please enable assertions.')
    path=Path(__file__).resolve().parent/'preprints'/'Momentum-balance.zip'
    assert sha(path.read_bytes())=='b2e9dcf6458fa97817041e568dc8b1e6b812eef7bc6f8a582f5c5a3050d3cc84'
    with zipfile.ZipFile(path)as z:
        assert len(z.namelist())==len(set(z.namelist()))
        prefix='Momentum-balance/'
        def b(f):return z.read(prefix+f)
        def read(f):return json.loads(b(f+'.json'))
        names=set()
        for line in b('SHA256SUMS').decode('ascii').splitlines():
            h,f=line.split('  ')
            assert f not in names and re.fullmatch('[a-zA-Z0-9_.-]+',f)
            assert sha(b(f))==h
            names.add(f)
        assert set(z.namelist())=={prefix+f for f in names|{'SHA256SUMS'}}
        print(len(names),'files match the pinned archive.')
        sig=read('balance_stamps')['stamps']
        assert len(sig)==15
        for label,item in sig.items():
            assert sha(item['manifest'].encode())==item['digest']
            for row in item['manifest'].splitlines():
                h,f=row.split('  ')
                assert sha(b(f))==h
        for label,k in [('DustControls','stress'),('DustControls','drift'),('OneDirection','directions')]:
            assert sha(base64.b64decode(''.join(sig[label]['receipt']),validate=True))==read(k)['seed']
        print('Matched the 15 manifests and both seed digests. See the guide to check signatures.')
        table={int(r['particles']):r for r in csv.DictReader(io.StringIO(b('bounds.csv').decode('ascii')))}
        first=second=0
        for i,n in enumerate([15,10,13,18,9]):
            def data(k):return read(k+str(i))
            d,u,v,r,p=[data(k)for k in ('dust','free','interval','rank','repair')]
            passed=protocols(d,u)
            first+=int(i!=0 and passed[0])
            second+=int(i in (2,3)and passed[1])
            row=table[n]
            assert row['plan1_hit']==str(passed[0])and row['plan2_hit']==str(passed[1])
            assert v['lower']['track_sha256']==u['digest']==r['track']==p['source']==d['sha256']
            assert v['upper']['candidate_sha256']==sha(b('upper'+str(i)+'.txt'))
            assert p['candidate']==sha(b('repair'+str(i)+'.txt'))
            assert r['candidate']==sha(b('rank'+str(i)+'.txt'))
            for j,k in enumerate(['no','one']):
                triple=[Fraction(row[k+'_input_'+f+'_um'])for f in ['test_lo','test_hi','model_hi']]
                a,c,t=triple
                assert 0<a<=c<t and (c-a)/a<Fraction(11,100000)
                if j==0:
                    assert a==1000*Fraction(str(v['lower']['cases']['500']['distance']))
                    assert c==1000*Fraction(str(v['upper']['upper']))
                else:
                    assert a==Fraction(1000*r['lower_units'],r['scale'])
                    assert c==Fraction(1000*r['upper_units'],r['scale'])
                f=p['cases'][j]
                assert t==Fraction(1000*f['upper_units'],f['scale'])
            print(n,'grains. One-direction necessary and constructive bounds in micrometres',float(a),float(t))
        assert (first,second)==(2,2)
        print('First plan 2/4 holdouts. Second plan 2/2. Holdout sets overlap.')
        rows=read('directions')['rows']
        assert len(rows)==24 and all(r['line']['degrees']<.01 for r in rows)
        assert all((r[t]['small']>r[t]['budget'])==(t=='plane')for r in rows for t in ['base','line','plane'])
        assert sum(min(q['bounded']for q in v['common'])>0 for v in read('drift')['rows'])==1
        print('24 matched directional controls. One positive on 12 separate reciprocal torque controls.')
if __name__=='__main__':check()
