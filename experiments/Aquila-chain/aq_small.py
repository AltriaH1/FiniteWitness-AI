"""Enumerate small cases for the hidden separator test. Standard library."""
import itertools
from math import comb, factorial
from fractions import Fraction as F
from functools import lru_cache
from aq_rare import fisher, overlap, convolve, minority


@lru_cache(None)
def direct(a,b,c,d):
    # Independently select the column-1 positions and look at row 0.
    n=a+b+c+d
    events=sum(sum(i<a+b for i in ones)>=b
               for ones in itertools.combinations(range(n),b+d))
    return F(events,comb(n,b+d))


def check_worst():
    cells=deletions=0
    for x in itertools.product(range(12),repeat=4):
        if sum(x)>11:
            continue
        a,b,c,d=x
        assert direct(*x)==fisher(*x)
        maximum=[F(0)]*(1+sum(x))
        for k in itertools.product(*(range(i+1) for i in x)):
            left=tuple(i-j for i,j in zip(x,k))
            maximum[sum(k)]=max(maximum[sum(k)],direct(*left))
            deletions+=1
        v=[fisher(a,min(b,c)-j,max(b,c),d) if j<min(b,c) else F(1)
           for j in range(1+sum(x))]
        assert v==maximum and v==sorted(v)
        for alpha in [F(1,100),F(1,3),F(1,2)]:
            assert minority(x,alpha)==next(i for i,y in enumerate(v) if y>alpha)
        cells+=1
    print('tables',cells,'deletions including zero',deletions)


@lru_cache(None)
def perms(n,l,r):
    # Count all permutations of right event labels against l marked left slots.
    hist=[0]*(1+min(l,r))
    for seq in itertools.permutations(range(n)):
        hist[sum(i<r for i in seq[:l])]+=1
    return [F(k,factorial(n)) for k in hist]


def dominates(large,small):
    return all(sum(large[i:])>=sum(small[i:]) for i in range(len(small)+1))


def check_overlap():
    cases=0
    for a in range(8):
        for b in range(a,8):
            for u,v,w,x in itertools.product(range(a+1),range(a+1),range(b+1),range(b+1)):
                actual=convolve(perms(a,u,v),perms(b,w,x))
                upper=overlap(a,u+w,v+x)
                assert dominates(upper,actual)
                if a:
                    assert dominates(overlap(a-1,u+w,v+x),upper)
                cases+=1
    print('hidden class and margin configurations',cases)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_worst()
    check_overlap()
