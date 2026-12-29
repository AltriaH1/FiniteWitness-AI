"""Verify a published one-bit gravity record. Standard library only.
Reads data in the archive without executing any archived program.
Use the companion guide for the continuous bounds and Lean checks.
"""
from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,zipfile
HERE=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def unpack():
    path=HERE/'preprints'/'North-gravity.zip'
    assert sha(path.read_bytes())=='5d26468aeafb4eb4b01308e0120e00be180587393ae571a71171da168c5cf7c5'
    files={}
    with zipfile.ZipFile(path) as z:
        stem='North-gravity/'
        def read(n):return z.read(stem+n)
        pairs=[l.split('  ')for l in read('SHA256SUMS').decode('ascii').splitlines()]
        assert len(set(z.namelist()))==len(z.namelist())==len(pairs)+1
        assert len(set(n for _,n in pairs))==len(pairs)
        for h,n in pairs:
            files[n]=read(n)
            assert sha(files[n])==h
    v={}
    for s in ['lean_reports.json']:v.update(json.loads(files[s])['reports'])
    assert len(v)==6 and sum(len(t['accepted'])for t in v.values())==21
    assert sum(len(t.get('rejected',[]))for t in v.values())==16
    for name,t in v.items():assert sha(files[name+'.lean'])==t['sha256']
    for n in [*(s+'.lean'for s in v),'North-gravity.md','North-gravity.pdf','North-lab.html']:
        b=(path.parent/n).read_bytes()
        if not n.endswith('.pdf'):b=b.replace(b'\r\n',b'\n')
        assert b==files[n],n
    print('Verified archive, all member digests, six Lean source hashes and report counts.')
    return files

HITS=[[1539,1,3],
      [58855,2,2],
      [28239,4,3],
      [1196,8,2],
      [1587,9,2],
      [1575,15,2],
      [1803,31,2],
      [2163,38,2],
      [1127,77,2],
      [720339,132,2],
      [1429,158,2],
      [7019,324,2],
      [7931,744,2],
      [11856,952,2],
      [1042,1184,2],
      [1543,2400,2],
      [4492,4992,2],
      [1061,9088,2],
      [2623,17408,2],
      [4577,17920,2],
      [3610,41984,2],
      [422698,57856,2],
      [62160,380928,2],
      [2583,393216,2]]
REQUIRED=(Q('46030725292789/154618822656000'),Q('43198756842211/145106141184000'))

def read(tests):
    # One positive pair and the alternating labels have ruled out
    # [0,10^-9). Apply all mixed and equally spaced positive triples.
    part=[(Q(1,10**9),Q(1,2))]
    for _,d,k in tests:
        q=(1 if k==2 else 3)*d*d
        e=Q(211 if k==2 else 317,1000)
        out=[]
        for a,b in part:
            for j in range((a*q)//1,(b*q)//1+2):
                lo=max(a,(j-e)/q)
                hi=min(b,(j+e)/q)
                if lo<=hi:out.append((lo,hi))
        part=out
    return part

def recover(files):
    x=bytes.fromhex(files['north_stream_0.hex'].decode('ascii'))
    assert len(x)==125000
    y=int.from_bytes(x,'little')
    assert y.bit_count()==102845
    z=json.loads(files['north_census.json'])
    assert z['start']==1000 and z['stop_exclusive']==1001000
    assert z['one_to_two']==112933 and z['two_to_four']==y.bit_count()
    triples=[]
    for d,row in enumerate(z['lags'],1):
        two=y & (y>>d)
        three=two & (y>>(2*d))
        assert d==row['lag'] and two.bit_count()==row['pairs']
        assert three.bit_count()==row['triples']
        triples.append(three.bit_count())
    assert triples==[0,62,0,0,0,0,0,4657,2112,0]
    print('1000000 decisions. Triples at gaps 1 through 10:',*triples)
    hit={1277,1278,1281,1287}
    for i,d,k in HITS:hit.update([i,i+d,i+k*d])
    assert len(hit)==72 and all((y>>(i-1000))&1 for i in hit)
    assert not any((y>>(i-1000))&1 for i in [1279,1283])
    parts=read(HITS)
    assert parts==[REQUIRED]
    a,b=parts[0]
    assert b-a<Q(4,10**13)
    print('74 labels verified. Conditional endpoints:',a,b,'width',float(b-a))
    print('See NorthObserved.readout for the exact inference and its hypotheses.')

def physical(files):
    w=json.loads(files['north_resolution.json'])
    c=json.loads(files['north_bend.json'])
    q=w['1752']
    assert q['N']==916443
    R,T=[Q(q[k][0])for k in ['pull_only','tide_only']]
    assert Q(5856,10)<T/R<Q(5857,10)
    for name,rows in c.items():
        u=Q(name.split('-b-')[0])
        assert len(rows)==3
        v=w[name]
        for i,t in enumerate(rows,1):
            assert t['index']==i
            a,b=map(Q,t['fraction'])
            assert 0<a<=b
            # Compare directly with 5 sqrt(3)/2 by squaring.
            assert (b+25/u)**2<Q(75,4)<(a+40/u)**2
            p,s=map(Q,t['excess'])
            l,r=[Q(v['N'])*Q(y)for y in v['pull_only']]
            f=Q(i*(4-i),16)
            assert p>0 and p*u*u<=b*r*r*f and s*u*u>=a*l*l*f
    print('27 chord comparisons. U=1752. Separate relative tolerances',float(R),float(T))

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    data=unpack()
    recover(data)
    physical(data)
    print('These are exact-model checks. See North-guide.md for the full reproduction.')
