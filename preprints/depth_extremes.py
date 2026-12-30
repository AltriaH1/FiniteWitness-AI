"""Minimum and maximum over complete multipartite quotients with prescribed
largest part n and number h. Standard library, Python >=3.10.
The extremum search does not enumerate parts, degrees or multiplicities.
"""
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from depth_independent import supported
from depth_valley import valley,passes,partite
from depth_graphs import emit


def lower(n,h):
    if n<1 or h<2: raise ValueError((n,h))
    a,b = 1,n+1
    while a+1<b:
        d = (a+b)//2
        if (n-d+1)*(n-d)>=(h-1)*d*(d-1):
            a = d
        else:
            b = d
    return a


def endpoints(n,h,d,z):
    # For d<n, z parts of size n, h-z of size 1.
    def ratio(j):
        return (z*comb(n-d+j-1,j)+(h-z)*comb(d-1,j),(h-1)*comb(d,j))
    return valley(d,ratio,0)


def possible(n,h,d):
    """Witness multiplicity if the target d is attainable, else 0."""
    if d<=(n+1)//2: return h
    J = 2*(d-(n+1)//2)
    if d>n or h*J>d: return 0
    # d>=2J implies J+2<=d and d<n
    u = 2*d*(d-1-(0 if n%2 else J))
    v = J*(J+2)*(2*d-J-1)
    q = u//v
    for z in sorted({min(h,max(1,q)),min(h,max(1,(u+v-1)//v))}):
        if passes(endpoints(n,h,d,z)): return z
    return 0


def upper(n,h):
    """Return maximum depth, and one possible number of large parts."""
    if n<1 or h<2: raise ValueError((n,h))
    a,b,z = (n+1)//2,n+1,h
    while a+1<b:
        d = (a+b)//2
        c = possible(n,h,d)
        if c: a,z = d,c
        else: b = d
    return a,z


def brute():
    # All sizes including non-endpoint choices. Only support counts.
    configs = sizes = levels = 0
    for n in range(1,13):
        for h in range(2,8):
            best,worst = 0,n
            for parts in combinations_with_replacement(range(1,n+1),h-1):
                a = [1]+[comb(n,j)+sum(comb(t,j) for t in parts)
                         for j in range(1,n+1)]
                d = max(i for i in range(1,n+1) if min(supported(a,i))>=0)
                best,worst = max(best,d),min(worst,d)
                sizes += 1
                levels += n
            assert worst==lower(n,h)
            m,z = upper(n,h)
            assert best==m==partite([n]*z+[1]*(h-z))
            assert all(bool(possible(n,h,i))==(i<=best) for i in range(1,n+1))
            configs += 1
    print(configs,'envelopes via',sizes,'multisets,',levels,'support tests')


def mixtures():
    # Direct integer loop over even indices and all multiplicities.
    pairs = tests = 0
    for n in range(1,201):
        half = (n+1)//2
        for h in range(2,51):
            m,z0 = upper(n,h)
            def direct(z,d):
                nonlocal tests
                tests += 1
                if d>n: return False
                return all(z*(comb(n-d+j-1,j) if n>d else 0)
                           +(h-z)*comb(d-1,j)>=(h-1)*comb(d,j)
                           for j in range(2,d+1,2))
            assert direct(z0,m)
            assert not any(direct(z,m+1) for z in range(1,h+1))
            assert m>=half>=lower(n,h)
            pairs += 1
    print(pairs,'envelopes,',tests,'endpoint tests')
    for J in range(2,42,2):
        for t in range(1,5):
            h = t*J
            n = (2*h-1)*J
            d = h*J
            assert possible(n,h,d) and not possible(n,h,d+1)
            assert passes(endpoints(n,h,d,t))
    print('80 sharp upper bound examples')


def tables():
    rows = []
    for n in (127,248,511,1024,2048,4096):
        for h in range(2,101):
            M,z = upper(n,h)
            rows.append((n,h,lower(n,h),M,z))
    emit('Depth-extremes.csv','n h minimum maximum one_large_count',rows)
    print('example n=248 h=16:',lower(248,16),upper(248,16))
    print('for 1, 2, 3, 16 large groups:',
          [partite([248]*i+[1]*(16-i)) for i in (1,2,3,16)])


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    brute()
    mixtures()
    tables()
