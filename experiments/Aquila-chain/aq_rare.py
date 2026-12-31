"""A finite test of a one-bit separator in an observed chain.

Use Python 3.10+ with assertions enabled. Standard library only.
Data from https://doi.org/10.5281/zenodo.15103785 (CC BY 4.0).
No network access. See Aquila-test.md for the evaluation plan.
"""
import argparse
import csv
from fractions import Fraction as F
import hashlib
import io
import json
from math import comb
from pathlib import Path

DELTA = F(1, 10**9)
PRIMARY = (2,3,4,6,7,8)
PINS = {
    "run1s1.json": "2dfd0939880d54726879b1b57574c5e5a78c858e83bc8d21faf4262c8302854d",
    "run1s2.json": "bafcd1c65eb3f26c48794d242a7a3c413ca2ee3adc9e7363667631788c84c820",
    "run1s3.json": "1889f4f29fdb240aaa38307d7f5704eaa015edff8ab7b115b74eb643c7b11269",
    "run1s4.json": "38b58e88ef63e46e43fc1a640a49bd67bacce59c5f4727d2db9ba9bfd30cfca3",
    "run1s5.json": "bb69d53252a2be2f7e224eb303cf912bae92530a13d5d30817c9a67c29af2cb3",
    "run1s6.json": "3801b5df514e39c28fa4f28761e6b1d0e7642f34c48351acb532bf68af31b6b9",
    "run1s7.json": "8769c3b8967a3b2844cda5fb549ade9209d800cdb698c5f822ed44f6645d5d15",
    "run1s8.json": "bff89c3dc115b080346e4c7acc14754a4eaf969a69f672839f4dfd61dab37518",
    "run2s1.json": "d524425d0d8cff6a1abaa33ef840b97312de5e956d21ddee4c7dde345c9f13ca",
    "run2s2.json": "36ee4fae605ef6e5929c84a5a17563af59a0af5eb5ba1f46e9d6606a01c4471e",
    "run2s3.json": "2b34ddd9c06dae81c7f2c3d609388b430aeee7d582c5cc74e237e368e3dbd477",
    "run2s4.json": "932d5e0f3e149877bb92202cdf56477c0ccfe4a3176ef842b332efea018c4d7d",
    "run2s5.json": "2a6c7783acd44270f5461c1959891eeeb99d8bd58c3276116fadbea0e4ee0487",
    "run2s6.json": "8e49c7ef52cd9c3f8efd84fd73f28665738cb1f0d55e95f090ab86efa00c8370",
    "run2s7.json": "760e6e1961663bfa50e7cf51817e5f2a9e449e3e1770b664c00382dbab9baee1",
    "run2s8.json": "4090e26f11107b3ba4ff33fdaf31185398ad705cba6df247bec0e53026cd2ef8"
}


def read(folder,run,j):
    name = f'run{run}s{j}.json'
    path = folder/name
    if not path.is_file():
        path = folder/('15103785-'+name)
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PINS[name]:
        raise ValueError(name+' archive digest mismatch')
    record = json.loads(raw)
    sites = record['additionalMetadata']['action']['setup']['ahs_register']['sites']
    assert len(sites)==10 and len(record['measurements'])==1000
    assert all(sites[i][0]<sites[i+1][0] for i in range(9))
    assert all(t[1]==0 for t in sites)
    out = []
    for idx,m in enumerate(record['measurements']):
        if m['shotMetadata']['shotStatus']!='Success':
            continue
        a=m['shotResult']
        if a['preSequence']!=[1]*10:
            continue
        post=a['postSequence']
        assert len(post)==10 and all(x in (0,1) for x in post)
        out.append((idx,tuple(1-x for x in post)))
    return out


def fisher(a,b,c,d):
    """One-sided Fisher tail for an excess of discordant pairs."""
    n=a+b+c+d
    return F(sum(comb(a+b,i)*comb(c+d,a+c-i) for i in range(a+1)),
             comb(n,a+c))


def minority(table,delta=DELTA):
    """Simultaneous lower confidence bound on the realized smaller class."""
    a,b,c,d = table
    if b>c:
        b,c=c,b
    lo,hi=-1,b
    while hi-lo>1:
        u=(lo+hi)//2
        if fisher(a,b-u,c,d)>delta:
            hi=u
        else:
            lo=u
    return hi


def overlap(n,l,r):
    """Distribution dominating overlaps given a lower bound n on both sizes."""
    if max(l,r)>n:
        return [F(0)]*min(l,r)+[F(1)]
    den=comb(n,l)
    return [F(comb(r,k)*comb(n-r,l-k),den) for k in range(min(l,r)+1)]


def convolve(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    assert sum(c)==1
    return c


def one(data,shift=0):
    """One row per file or prespecified consecutive block."""
    table=[0]*4
    l=r=h=0
    for k,(_,x) in enumerate(data):
        y=data[(k+shift)%len(data)][1]
        table[2*x[4]+y[5]]+=1
        a=not any(x[:5])
        b=not any(y[5:])
        l+=a
        r+=b
        h+=a and b
    m=minority(table)
    return (len(data),*table,m,l,r,h)


def combine(rows):
    dist=[F(1)]
    seen=0
    for row in rows:
        m,l,r,h=row[-4:]
        dist=convolve(dist,overlap(m,l,r))
        seen+=h
    tail=sum(dist[seen:],F(0))
    p=min(F(1),tail+len(rows)*DELTA)
    expect=sum(i*q for i,q in enumerate(dist))
    return seen,expect,tail,p


def pieces(data,blocks=1):
    assert 1000%blocks==0
    return [[t for t in data if blocks*t[0]//1000==b] for b in range(blocks)]


def tag(name,rows):
    seen,exp,tail,p=combine(rows)
    print(f'{name:<17} hits {seen:2}  bound mean {float(exp):.7g}  '
          f'tail {float(tail):.8g}  corrected {float(p):.8g}')
    return p


def main():
    pa=argparse.ArgumentParser(description=__doc__)
    pa.add_argument('folder',type=Path)
    pa.add_argument('--run',type=int,choices=(1,2),required=True)
    pa.add_argument('--save',action='store_true')
    args=pa.parse_args()
    if not __debug__:
        raise RuntimeError('Enable assertions')
    files={j:read(args.folder,args.run,j) for j in range(1,9)}
    rows={j:one(v) for j,v in files.items()}
    buf=io.StringIO()
    w=csv.writer(buf,lineterminator='\n')
    w.writerow('run setting primary n n00 n01 n10 n11 lower left right joint'.split())
    for j,row in rows.items():
        w.writerow([args.run,j,int(j in PRIMARY),*row])
    print(buf.getvalue(),end='')
    b=buf.getvalue().encode('ascii')
    out=Path(f'Aquila-run{args.run}.csv')
    if out.is_file():
        assert out.read_bytes()==b
    elif args.save:
        with out.open('xb') as fp:
            fp.write(b)
    primary=[rows[j] for j in PRIMARY]
    p=tag('primary',primary)
    print('exact bound',p)
    print('run 1 is exploratory' if args.run==1 else
          ('pass at 0.01' if p<=F(1,100) else 'no rejection at 0.01'))
    for blocks in (2,5):
        tag(f'{blocks} blocks',[one(x) for j in PRIMARY for x in pieces(files[j],blocks)])
    for j in PRIMARY:
        tag(f'drop {j}',[rows[i] for i in PRIMARY if i!=j])
    for shift in (1,-1,37):
        print('offset',shift,'hits',sum(one(files[j],shift)[-1] for j in PRIMARY))
    for j in files:
        v=[k+1 for k,z in files[j] if not any(z)]
        if v:
            print('all bright',j,'one-based shot indices',v)


if __name__=='__main__':
    main()
