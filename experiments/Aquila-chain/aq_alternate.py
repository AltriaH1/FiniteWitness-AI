"""Alternative arithmetic for the ten-site test. Standard library only.
Uses factorial ratios and explicit subset pair counts. No imports from the scoring code.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import csv
import json
from math import factorial,prod
from pathlib import Path


@lru_cache(None)
def fact(n):
    return factorial(n)


def pvalue(a,b,c,d):
    # Sum the exact probabilities for concordance <= the observed value.
    # Ratio of successive probabilities between adjacent possible tables.
    M=fact(a+b)*fact(c+d)*fact(a+c)*fact(b+d)
    mass=F(M,fact(a+b+c+d)*fact(a)*fact(b)*fact(c)*fact(d))
    tail=mass
    while min(a,d)>0:
        mass*=F(a*d,(b+1)*(c+1))
        tail+=mass
        a,b,c,d=a-1,b+1,c+1,d-1
    return tail


def cuts(a,b,c,d,m):
    # No use of the extreme imbalance identity for the actual comparison.
    # If m=0 no deletions are warranted. A cut of size m witnesses the crossing.
    if m:
        top=max(pvalue(a,b-k,c-m+1+k,d) for k in range(m))
        assert top<=F(1,10**9)
    bot=max(pvalue(a,b-k,c-m+k,d) for k in range(m+1))
    assert bot>F(1,10**9)


def partners(m,u,v):
    # Match u labelled draws to the population, with k of v special objects.
    if max(u,v)>m:
        return {min(u,v):F(1)}
    out={}
    for k in range(max(0,u+v-m),min(u,v)+1):
        labels=fact(u)//fact(k)//fact(u-k)
        inject=labels*fact(v)//fact(v-k)*fact(m-v)//fact(m-v-u+k)
        out[k]=F(inject*fact(m-u),fact(m))
    assert sum(out.values())==1
    return out


def verify(run,folder,tables):
    records=[]
    hits=0
    N=0
    shots=[]
    with (tables/f'Aquila-run{run}.csv').open() as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==8
    for j,row in enumerate(rows,1):
        name=f'run{run}s{j}.json'
        p=folder/name
        if not p.exists():
            p=folder/('15103785-'+name)
        records0=json.loads(p.read_bytes())['measurements']
        bright=[]
        for number,r in enumerate(records0,1):
            t=r['shotResult']
            if r['shotMetadata']['shotStatus']=='Success' and sum(t['preSequence'])==10:
                s=''.join(map(str,t['postSequence']))
                bright.append(s)
                if s=='1'*10:
                    shots.append((j,number))
        counts=Counter(x[4:6] for x in bright)
        a,b,c,d=map(counts.__getitem__,('11','10','01','00'))
        l=sum(s.startswith('11111')for s in bright)
        r=sum(s.endswith('11111')for s in bright)
        h=bright.count('1111111111')
        m=int(row['lower'])
        assert m<=min(b,c)
        cuts(a,b,c,d,m)
        use=int(j not in (1,5))
        assert [run,j,use,len(bright),a,b,c,d,m,l,r,h]==list(map(int,row.values()))
        if use:
            N+=len(bright)
            hits+=h
            records.append(partners(m,l,r))
    tail=sum(prod(t[k] for t,k in zip(records,ks)) for ks in product(*records)
             if sum(ks)>=hits)
    print('run',run,'n',N,'events',hits,'all indices',shots)
    print('exact alternate',min(F(1),tail+F(6,10**9)))
    return min(F(1),tail+F(6,10**9))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    pa=argparse.ArgumentParser()
    pa.add_argument('folder',type=Path)
    pa.add_argument('--run',type=int,choices=(1,2),required=True)
    pa.add_argument('--tables',type=Path,default=Path('.'))
    a=pa.parse_args()
    verify(a.run,a.folder,a.tables)
