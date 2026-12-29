"""Regrade both N-body trials and check the eight movie files using standard Python 3.11+.
The archive is read as data. No module from inside the ZIP is executed.
For a fresh calculation follow preprints/Orbital-guide.md.
"""
import zipfile,re,base64
from pathlib import Path
from math import fsum,sqrt,isfinite
import json,sys,hashlib
from collections import Counter,defaultdict
def dot(a,b):
    return fsum(x*y for x,y in zip(a,b,strict=True))
def trans(A):
    return list(zip(*A,strict=True))
def mul(A,B):
    return [[dot(row,col) for col in trans(B)]for row in A]
def flat(A):
    return [x for r in A for x in r]
def minus(A,B):
    return [[x-y for x,y in zip(a,b,strict=True)]for a,b in zip(A,B,strict=True)]
def ss(A):
    return dot(flat(A),flat(A))
def pos(M):
    (a,b,c),(u,d,e),(v,w,g)=M
    assert max(abs(b-u),abs(c-v),abs(e-w))<=1e-9*max(abs(x)for x in flat(M))
    return a>0 and a*d>b*b and a*d*g+2*b*c*e>a*e*e+d*c*c+g*b*b
def shape(M):
    s=sum(M[i][i]for i in range(3))/3
    assert s>0
    def matrix(a):return [[a*s*int(i==j)for j in range(3)]for i in range(3)]
    return pos(minus(M,matrix(.97))) and pos(minus(matrix(1.03),M))
def decide_first(y,out):
    goal='changed'if y['offset'] else 'common'
    d=out['result']if out else {}
    if 'failure'in y or 'reason'in d:
        return (goal,'unknown',False,False,False)
    assert y['digest']==out['digest']
    p=d['p']
    f=d['f']
    assert len(f)==y['n']and len(d['rate'])==len(y['rate'])==127
    valid=abs(fsum(f)-1)<1e-10 and all(isfinite(x) and x>0 for x in f)
    ok_f=all(.97*g<x<1.03*g for x,g in zip(f,y['f'],strict=True))
    ok_s=max(abs(x)for x in flat(minus(d['shift'],y['b'])))<.03
    G=y['g'][0]
    assert len(y['g'])==y['n']-1
    ok_g=all(ss(minus(G,mul(h,trans(b))))<.0009*ss(G)
             for h,b in zip(y['g'],d['B'],strict=True))
    a,b=d['rate'],y['rate']
    ok_t=all(.97*u*fsum(a)<v*fsum(b)<1.03*u*fsum(a)for u,v in zip(b,a,strict=True))
    cal=valid and ok_f and ok_s and ok_g and ok_t
    assert pos(d['H'])==d['positive']
    say='unknown'
    if d['error']>=.003:say='changed'
    elif pos(d['H'])and p>0:say='common'
    assert say==d['label']
    hit=say==goal and cal
    if hit and goal=='common':
        hit=abs(p-y['base'])<.005 and shape(mul(mul(G,d['H']),trans(G)))
    return (goal,say,hit,goal==say,cal)

def audit_first(root):
    def read(name):return json.loads((root/(name+'.json')).read_bytes())
    z=read('challenge_keys')
    h=z['cases']
    q=read('predictions')
    g=read('challenge_grade')
    assert len(h)==264 and h.keys()==g['scores'].keys()
    assert q.keys()=={k for k,y in h.items()if 'failure'not in y}
    assert len({d['digest']for d in q.values()})==len(q)
    assert z['receipt']=='95da55eb43af45c84bcd647de36b2eb278c49408f10ac4095d41e371771cd319'
    counts=defaultdict(Counter)
    hits=defaultdict(Counter)
    paired=defaultdict(list)
    for k,y in h.items():
        v=decide_first(y,q.get(k))
        assert v==tuple(g['scores'][k][w]for w in ('goal','said','hit','correct','cal'))
        j=y['index']
        assert 0<=j<44 and y['n']==(7 if j>=40 else 4+j%2)
        assert y['group']==('primary'if j<32 else 'three'if j<40 else 'seven')
        assert y['mode']in ('main','clean','high') and y['offset']in (0.,.2)
        if 32<=j<40:assert y['base']==3
        else:assert 1.15<=y['base']<=2.30
        paired[j].append(y)
        for cat in [y['group']]+(['four'if j%2==0 else 'five']if j<32 else []):
            t=cat+'-'+y['mode']
            u=counts[t]
            u[v[0]]+=int(v[2])
            u['cal']+=int(v[4])
            u['correct']+=int(v[3])
            u['abstain']+=int(v[1]=='unknown')
            hits[t][j]+=int(v[2])
    assert len(paired)==44
    for p in paired.values():
        assert len(p)==len({(e['offset'],e['mode']) for e in p})==6
        for a in ('seed','base','pair','b','f','g','rate'):
            assert len({str(e[a]) for e in p if a in e})<=1
    assert counts.keys()==g['counts'].keys()
    for t,u in sorted(counts.items()):
        u['both']=sum(i==2 for i in hits[t].values())
        u['pairs']=len(hits[t])
        assert dict(u)==g['counts'][t]
        print(t,u['common'],u['changed'],u['both'],'of',u['pairs'])
    r=counts['primary-main']
    assert (min(r['common'],r['changed'])>=26 and r['both']>=22)==g['target']==True
    print('Independent grade checks passed. Stored outputs only.')

def decide(y,out):
    goal='other'if y['double']else'one'if y['offset']else'common'
    if not out or 'reason'in out['result']:
        return (goal,'unknown',False,False,False,False)
    d=out['result']
    assert out['digest']==y['digest']
    f=d['f']
    assert len(f)==y['n']and len(d['rate'])==len(y['rate'])==127
    valid=abs(fsum(f)-1)<1e-10 and all(isfinite(x) and x>0 for x in f)
    ok_f=all(.97*g<x<1.03*g for x,g in zip(f,y['f'],strict=True))
    ok_s=max(abs(x)for x in flat(minus(d['shift'],y['b'])))<.03
    G=y['g'][0]
    assert len(y['g'])==y['n']-1
    ok_g=all(ss(minus(G,mul(h,trans(b))))<.0009*ss(G)
             for h,b in zip(y['g'],d['B'],strict=True))
    a,b=d['rate'],y['rate']
    ok_t=all(.97*u*fsum(a)<v*fsum(b)<1.03*u*fsum(a)for u,v in zip(b,a,strict=True))
    cal=valid and ok_f and ok_s and ok_g and ok_t
    b=d['best']
    a=d['base_error']
    if a<.003 and d['base_p']>0:
        say='common'
    elif b and b['error']<.003 and 5*b['error']<a and abs(b['p']-b['q'])>.035 and b['c']*(b['q']-b['p'])>0:
        say='one'
    else:say='other'
    assert say==d['label']
    exact=goal==say
    loc=exact and goal=='one'and b['edge']==y['pair']
    hit=exact and cal
    if hit and say in ('one','common'):
        A=b['H']if loc else d['base_H']
        p=b['p']if loc else d['base_p']
        if say=='one':
            hit=loc and abs(b['q']-y['base']-y['offset'])<.03
        hit=hit and pos(A) and shape(mul(mul(G,A),trans(G))) and abs(p-y['base'])<.01
    return (goal,say,hit,exact,cal,loc)
def audit(root):
    def read(n):return json.loads((root/('edge_'+n+'.json')).read_bytes())
    key=read('keys')
    assert key['receipt']=='434faab2b6dc04d9defa175194cb5d4177f84a326f3cd706f2849a766c70d3e5'
    h=key['cases']
    q=read('answers')
    g=read('scores')
    assert len(h)==184 and h.keys()==g['scores'].keys()
    assert set(q)=={k for k,y in h.items() if 'failure'not in y}
    assert len({d['digest']for d in q.values()})==len(q)
    scores=defaultdict(Counter)
    pairs=defaultdict(Counter)
    together=defaultdict(list)
    for k,y in h.items():
        v=decide(y,q.get(k))
        assert v==tuple(g['scores'][k][w]for w in ('goal','said','hit','correct','cal','loc'))
        j=y['index']
        assert j in range(92)
        category=next(gp for last,gp in ((48,'primary'),(60,'three'),(72,'seven'),(80,'two'),(92,'double')) if j<last)
        assert y['group']==category
        assert y['n']==(7 if category=='seven'else 4+j%3)
        assert y['double']==(category=='double' and y['offset']!=0)
        if y['offset']:
            assert .09<=abs(y['offset'])<=.25
            assert (y['offset']<0)==(j%6>=3)
        if category=='two'and y['offset']:assert abs(y['base']+y['offset']-2)<1e-14
        if category=='three':assert y['base']==3.
        if category=='primary':assert 1.2<=y['base']<=2.3
        together[j].append(y)
        for s in [category]+(['n'+str(y['n']),'plus' if j%6<3 else 'minus']if category=='primary'else []):
            u=scores[s]
            u['base'if v[0]=='common'else'altered']+=v[2]
            u['cal']+=v[4]
            u['labels']+=v[3]
            u['localized']+=v[5]
            u['unknown']+=v[1]=='unknown'
            u['falseone']+=v[1]=='one' and v[0]!='one'
            pairs[s][j]+=v[2]
    assert len(together)==92
    for p in together.values():
        assert len(p)==2 and sum(y['offset']==0 for y in p)==1
        for a in ('seed','base','pair','other','b','f','g','rate'):
            assert len({str(e[a])for e in p if a in e})<=1
    assert scores.keys()==g['counts'].keys()
    for t,u in sorted(scores.items()):
        u['both']=sum(i==2 for i in pairs[t].values())
        u['pairs']=len(pairs[t])
        assert dict(u)==g['counts'][t]
        print(t,u['base'],u['altered'],u['both'],'of',u['pairs'])
    r=scores['primary']
    assert (r['base']>=40 and r['altered']>=36 and r['both']>=32 and r['falseone']<=2)==g['passed']==True
    print('Every stored case and group checked. No simulator invoked.')

def check():
    if not __debug__:raise SystemExit('Do not use -O.')
    prefix='Orbital-calibration/'
    path=Path(__file__).resolve().parent/'preprints'/'Orbital-calibration.zip'
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='96861528acb3742f6b12812d289a90632dc3aa82a02cea67d313ee9cfb0005a7'
    with zipfile.ZipFile(path)as z:
        assert len(z.namelist())==len(set(z.namelist()))==95
        members=set(z.namelist())
        P=zipfile.Path(z,prefix)
        def read(f):return json.loads((P/f).read_bytes())
        files=set()
        for a in (P/'SHA256SUMS').read_text(encoding='ascii').splitlines():
            h,f=a.split('  ')
            assert f not in files and re.fullmatch('[a-zA-Z0-9_.-]+',f)
            assert hashlib.sha256((P/f).read_bytes()).hexdigest()==h
            files.add(f)
        assert members=={prefix+f for f in files|{'SHA256SUMS'}}
        print(len(files),'archive files match.')
        receipts=read('orbit_stamps.json')['stamps']
        for s,f in [('MoviePowerPlan','challenge_keys.json'),('HiddenEdgePlan','edge_keys.json')]:
            b=base64.b64decode(''.join(receipts[s]['receipt']),validate=True)
            assert hashlib.sha256(b).hexdigest()==read(f)['receipt']
        print('The draws match the stored response digests. Use verify_orbits.py --stamps for signatures.')
        audit_first(P)
        audit(P)
        import struct
        s=read('edge_keys.json')['cases']
        ix=[]
        for f in [P/n for n in sorted(files) if n.startswith('film-') and n.endswith('.csv')]:
            k='case'+f.stem[5:]
            n=s[k]['n']
            pack=struct.Struct('<'+'d'*((n-1)*3)).pack
            digest=hashlib.sha256()
            with f.open(encoding='ascii')as q:
                head=q.readline().strip().split(',')
                assert head==[f'track{j}_{a}'for j in range(1,n)for a in 'xyz']
                frames=0
                for a in q:
                    digest.update(pack(*map(float,a.strip().split(','))))
                    frames+=1
            assert frames==8193 and s[k]['digest']==digest.hexdigest()
            ix.append(s[k]['index'])
        assert sorted(ix)==[0,0,1,1,2,2,5,5]
        print('All eight CSV movies match the submitted position hashes.')
if __name__=='__main__':check()
