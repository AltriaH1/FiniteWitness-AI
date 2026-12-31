"""Recheck held-out calls by explicit enumeration of label placements.
Python 3.10+. Run from this folder. Uses the public archive JSONs.
"""
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import argparse


def verify(folder,run):
    groups=defaultdict(list)
    confusion=Counter()
    for s in range(3,9):
        k=f'run{run}s{s}.json'
        p=folder/k
        if not p.is_file():
            p=folder/('15103785-'+k)
        for line in json.loads(p.read_bytes())['measurements']:
            if line['shotMetadata']['shotStatus']!='Success':
                continue
            trial=line['shotResult']
            loaded=''.join(map(str,trial['preSequence']))
            final=''.join(map(str,trial['postSequence']))
            vacancy={'0111111111':1,'1111111110':10}.get(loaded)
            if vacancy is None:
                continue
            assert final[vacancy-1]=='0'
            guess={'10':1,'01':10}.get(final[4:6],0)
            confusion[vacancy,guess]+=1
            if guess:
                groups[s,final.count('1')].append((vacancy,guess))
    tail=Counter({0:1})
    for key,g in sorted(groups.items()):
        k=sum(v==1 for v,u in g)
        h=Counter()
        for selected in combinations(range(len(g)),k):
            v=set(selected)
            h[sum((i in v)==(b==1) for i,(_,b) in enumerate(g))]+=1
        plain=Counter()
        for s,c in tail.items():
            for t,b in h.items():
                plain[s+t]+=c*b
        tail=plain
    hits=confusion[1,1]+confusion[10,10]
    answered=sum(len(t)for t in groups.values())
    n=sum(confusion.values())
    print('run',run,'correct, calls, eligible',hits,answered,n)
    print('left end and right end. Left, right, abstain')
    for side in (1,10):
        print(side,*(confusion[side,k] for k in (1,10,0)))
    den=sum(tail.values())
    num=sum(t for j,t in tail.items() if j>=hits)
    print('strata',len(groups),'eligible matchings',den,'extreme',num,
          'tail',Fraction(num,den))
    print('range of possible hits',min(tail),max(tail))
    return n,answered,hits,Fraction(num,den)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    args=ap.parse_args()
    assert verify(args.folder,1)==(75,68,59,Fraction(11213,1190700000000))
    assert verify(args.folder,2)==(50,43,35,Fraction(1,7560))
