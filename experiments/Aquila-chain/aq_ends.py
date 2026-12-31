"""Read two central sites to guess a missing endpoint. Python 3.10+.
Same 16 files as aq_rare.py. The primary rule reads only a two-bit feature.
Evaluation conditions on file and the total dark count. Additional Brier
comparisons use fully loaded records from the same run.
"""
from collections import Counter,defaultdict
import argparse
import csv
from fractions import Fraction as F
from math import comb
import io
import json
from pathlib import Path
from aq_rare import read,convolve


def side(data):
    # Dark on 6 indicates a missing left end. Dark on 5 indicates a missing right end.
    return data[5]-data[4]


def distribution(n,left,callleft):
    den=comb(n,left)
    out=[F(0)]*(n+1)
    for k in range(max(0,left+callleft-n),min(left,callleft)+1):
        correct=k+n-callleft-left+k
        out[correct]=F(comb(callleft,k)*comb(n-callleft,left-k),den)
    assert sum(out)==1
    return out


def trial(folder,run):
    for j in range(3,9):
        full=[v for _,v in read(folder,run,j)]
        name=f'run{run}s{j}.json'
        p=folder/name
        if not p.is_file():
            p=folder/('15103785-'+name)
        data=json.loads(p.read_bytes())['measurements']
        for obs in data:
            if obs['shotMetadata']['shotStatus']!='Success':
                continue
            row=obs['shotResult']
            pre=row['preSequence']
            if sum(pre)!=9 or pre[0]==pre[9]:
                continue
            dark=[pre[i]-row['postSequence'][i] for i in range(10)]
            assert len(pre)==10 and min(dark)>=0 and max(dark)<=1
            target=pre[9]-pre[0]
            assert abs(target)==1
            yield j,target,side(dark),sum(dark),dark,full


def brier(target,obs,full):
    # Orient every profile from the missing endpoint inwards.
    row=obs[::target]
    z=[v[::target] for v in full]
    means=[]
    for k in (0,1):
        group=[v for v in z if v[0]==k]
        norm=max(1,len(group))
        means.append([F(sum(v[d] for v in group),norm) for d in range(10)])
    b,dark=means
    gap=b[1]-dark[1]
    scale=(F(14,15)-dark[1])/gap if gap>F(1,20) else F(1)
    ray=[min(F(1),max(F(0),d+scale*(a-d)))for a,d in zip(b,dark)]
    flat=[F(1,2)]*10
    train=[F(i,75) for i in (0,70,2,62,9,59,6,66,3,64)]
    return [sum((row[k]-p[k])**2 for k in range(2,10))/8
            for p in (b,ray,flat,train)]


def score(folder,run,save=False):
    raw=Counter()
    strata=defaultdict(Counter)
    losses=[F(0)]*4
    for j,target,call,num,obs,full in trial(folder,run):
        raw[j,target,call]+=1
        if call:
            strata[j,num][target,call]+=1
        losses=[u+v for u,v in zip(losses,brier(target,obs,full))]
    table=io.StringIO()
    writer=csv.writer(table,lineterminator='\n')
    writer.writerow('run setting missing correct abstain wrong'.split())
    for j in range(3,9):
        for a,end in [(1,1),(-1,10)]:
            writer.writerow((run,j,end,raw[j,a,a],raw[j,a,0],raw[j,a,-a]))
    print(table.getvalue(),end='')
    p=Path(f'Aquila-ends{run}.csv')
    out=table.getvalue().encode('ascii')
    if p.exists():
        assert p.read_bytes()==out
    elif save:
        with p.open('xb') as f:
            f.write(out)
    tot=sum(raw.values())
    called=sum(y for (j,t,c),y in raw.items() if c)
    correct=sum(y for (j,t,c),y in raw.items() if t==c)
    dist=[F(1)]
    for g in strata.values():
        n=sum(g.values())
        left=g[1,1]+g[1,-1]
        c=g[1,1]+g[-1,1]
        dist=convolve(dist,distribution(n,left,c))
    assert len(dist)==called+1
    tail=sum(dist[correct:],F(0))
    print('total, called, correct',tot,called,correct)
    print('stratified upper tail',tail,float(tail))
    print('targets met',tot>0 and 10*called>=7*tot and 4*correct>=3*called and tail<=F(1,100))
    print('profile errors, bright ray half training',*[round(float(x/max(1,tot)),7) for x in losses])


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser=argparse.ArgumentParser()
    parser.add_argument('folder',type=Path)
    parser.add_argument('--run',type=int,choices=(1,2),required=True)
    parser.add_argument('--save',action='store_true')
    args=parser.parse_args()
    score(args.folder,args.run,args.save)
