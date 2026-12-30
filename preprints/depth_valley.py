"""Exact Hilbert depths via two convexity tests. Python >=3.10, standard library.
Public functions: partite(parts) and compulsory(n,m) return depths.
Run this file to cross-check against support transforms and full scans.
"""
from collections import Counter
from functools import cache
from math import comb


def valley(last, ratio, first):
    """Leftmost minimum of a positive-denominator ratio, stride two."""
    hi = (last-first)//2
    if hi < 0:
        return None
    ratio = cache(ratio)
    lo = 0
    while lo < hi:
        mid = (lo+hi)//2
        j = first+2*mid
        a,b = ratio(j)
        c,d = ratio(j+2)
        if a*d <= c*b:
            hi = mid
        else:
            lo = mid+1
    j = first+2*lo
    return j, *ratio(j)


def graph_test(parts,d):
    """Return leftmost minimum index, numerator, denominator (pass iff num>=den)."""
    groups = Counter(parts).items()
    def ratio(j):
        num = sum(w*(comb(s-d+j-1,j) if s>d else comb(d-s,j)) for s,w in groups)
        return num, (len(parts)-1)*comb(d,j)
    return valley(d,ratio,0)


def budget_test(n,m,b):
    """Same, or None on a vacuous pass. Requires 2<=b<=n."""
    def ratio(k):
        return comb(b+m+k-1,b-1)-comb(b+k-1,b-1), comb(n-b,k)
    return valley(n-b,ratio,1)


def passes(row):
    return row is None or row[1] >= row[2]


def partite(parts):
    """Quotient by the edge ideal of a complete multipartite graph."""
    parts = tuple(parts)
    if len(parts)<2 or min(parts)<1: raise ValueError(parts)
    lo,hi = 1,max(parts)+1
    while lo+1<hi:
        mid = (lo+hi)//2
        if passes(graph_test(parts,mid)):
            lo = mid
        else:
            hi = mid
    return lo


def compulsory(n,m):
    """Quotient forbidding all m compulsory and any of n ordinary variables."""
    if n<2 or m<1: raise ValueError((n,m))
    lo,hi = 1,n
    while lo+1<hi:
        mid = (lo+hi)//2
        if passes(budget_test(n,m,mid)):
            hi = mid
        else:
            lo = mid
    return n+m-hi


def equal(n,h):
    """Specialization: h equal parts of size n, one inequality per test."""
    if n<1 or h<2: raise ValueError((n,h))
    if n==1: return 1
    k = n//2
    lo,hi = (n+1)//2,n
    while lo+1<hi:
        d = (lo+hi)//2
        q = d-k
        j = q-q%2 if n%2 else q+q%2
        if (h-1)*comb(d,j) <= h*comb(n-d+j-1,j):
            lo = d
        else:
            hi = d
    return lo


def check():
    from fractions import Fraction as F
    from pathlib import Path
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    from depth_independent import partitions,supported
    import depth_graphs as graphs

    def confirm(lst,row):
        if not lst:
            assert row is None
            return False
        x,j = min(lst)
        assert row[0]==j and F(row[1],row[2])==x
        return sum(y==x for y,_ in lst)>1

    # At even j for graphs the normalized value equals 1 + coeff/denominator.
    examples = trials = ties = 0
    for N in range(2,25):
        for parts in partitions(N,N):
            h,n = len(parts),parts[0]
            if h<2: continue
            a = [1]+[sum(comb(s,j) for s in parts) for j in range(1,n+1)]
            best = 0
            for d in range(1,n+1):
                p = supported(a,d)
                row = graph_test(parts,d)
                assert passes(row)==(min(p)>=0)
                ties += confirm([(1+F(p[j],(h-1)*comb(d,j)),j)
                                 for j in range(0,d+1,2)],row)
                trials += 1
                if min(p)>=0: best = d
            assert best==partite(parts)
            examples += 1
    print(examples,'multipartite graphs,',trials,'depths,',ties,'tied minima')
    for n in range(1,97):
        for m in range(1,n+1): assert graphs.depth(n,m)==partite((n,m))
    print('4656 bipartite depths agree')
    count = 0
    for n in range(1,151):
        for h in (2,3,4,7,16,32,64,128,512):
            assert equal(n,h)==partite([n]*h)
            count += 1
    print(count,'equal-part depths agree')

    # Compare all trials, including those skipped by both bisections.
    examples = trials = ties = 0
    for n in range(2,71):
        for m in range(1,41):
            N = n+m
            a = [comb(N,j)-(comb(n,j-m) if j>m else 0) for j in range(N+1)]
            assert min(supported(a,N-1))<0
            best = 0
            for b in range(2,n+1):
                d = N-b
                p = supported(a,d)
                row = budget_test(n,m,b)
                assert passes(row)==(min(p)>=0)
                ties += confirm([(1+F(p[m+k],comb(n-b,k)),k)
                                 for k in range(1,n-b+1,2)],row)
                trials += 1
                if min(p)>=0: best = max(d,best)
            assert best==compulsory(n,m)
            examples += 1
    print(examples,'compulsory quotients,',trials,'budgets,',ties,'tied minima')
    for n in (116,1739,3209,11876):
        d = compulsory(n,n-1)
        b = 2*n-1-d
        print('n',n,'depth',d,'minimizers at b and b-1:',
              budget_test(n,n-1,b)[0],budget_test(n,n-1,b-1)[0])
    assert d==21577


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    check()
