"""Enumerate cubic bipartite tables and check the missing-degree-three simplex.

At each step choose the least remaining row up to permutations of equal
column prefixes. Earlier stabilizers may have permitted a later row to be
smaller. Discard that branch. This visits at least one representative
of every class; no multiplicity is interpreted as an isomorphism count.
"""
from csv import writer
from itertools import combinations
from math import comb
import sys


def columns(N, d=3, twins_first=False):
    full = (1 << N)-1
    possible = sorted(sum(1<<i for i in c) for c in combinations(range(N),d))
    stack = []

    def visit(groups, options, left):
        if not left:
            yield tuple(stack)
            return
        must = sum(m for m, cap in groups if cap == left)
        cannot = sum(m for m, cap in groups if cap == 0)

        def canonical(row):
            out = 0
            for m, cap in groups:
                a = (m & row).bit_count()
                if a:
                    bit = m & -m
                    out += ((1 << a)-1)*bit
            return out

        opt = [(r, canonical(r)) for r in options if not (r & cannot) and (r & must) == must]
        for r, representative in opt:
            if (twins_first and len(stack)==1 and stack[0] != r) or r != representative:
                continue
            # This row must have been minimal among all unused rows.
            new = []
            for m, cap in groups:
                if m & r:
                    new.append((m & r, cap-1))
                if m & ~r:
                    new.append((m & ~r, cap))
            stack.append(r)
            yield from visit(new, [a for a,b in opt if b >= r], left-1)
            stack.pop()
    yield from visit([(full,d)], possible, N)


def components(rows):
    todo = set(rows)
    c = 0
    while todo:
        c += 1
        mask = todo.pop()
        while True:
            add = {s for s in todo if s & mask}
            if not add:
                break
            for x in add:
                mask |= x
            todo -= add
    return c


def codegrees(rows):
    N = len(rows)
    a = [0]*4
    for u,v in combinations(rows,2):
        a[(u&v).bit_count()] += 1
    twin_r = [sum(1 for r in rows if r & p == p) for p in
              (1<<i | 1<<j for i,j in combinations(range(N),2))]
    t = a[3] + twin_r.count(3)
    s = 3*a[3] + a[2]
    assert s == 3*twin_r.count(3) + twin_r.count(2)
    b = sum(rows.count(x)==3 for x in set(rows))
    # Check after subtracting the contribution of complete components.
    u, v, w = s-9*b, t-6*b, N-3*b
    assert 10*v <= 4*u <= 6*w+v
    return s,t,b


def exact(rows):
    """A second calculation by counting arbitrary subsets of the first part."""
    N = len(rows)
    weights = [(0,0)]
    for row in rows:
        weights.extend([(u|row,d+1) for u,d in weights])
    v = [0]*(2*N+1)
    for u,d in weights:
        free = N-u.bit_count()
        for j in range(free+1):
            v[d+j] += comb(free,j)
    return tuple(v)


def test(N):
    triples = set()
    sparse, connected, dense, one, seen = set(), set(), set(), set(), set()
    count = 0
    mask = (1<<N)-1
    for rows in columns(N):
        count += 1
        t = codegrees(rows)
        triples.add(t)
        # A degree three matrix may reappear with permuted rows or columns.
        if N <= 9 or t not in seen:
            f = exact(rows)
            sparse.add(f)
            if components(rows)==1:
                connected.add(f)
            q = exact([mask ^ s for s in rows])
            d = [2*comb(N,j) if j else 1 for j in range(2*N+1)]
            d[2] += 3*N
            d[3] += 6*N
            d[4] += 2*N + t[0]
            d[5] += t[1]
            d[6] += t[2]
            assert q == tuple(d)
            dense.add(q)
            one.add(sum(q))
            seen.add(t)
    assert len(dense) == len(triples)
    return (N, count, len(sparse) if N<=9 else '', len(connected) if N<=9 else '',
            len(triples),len(one)), sorted(triples)


def main():
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    ns = int(sys.argv[1]) if len(sys.argv)>1 else 10
    table, cells = [], []
    for N in range(3,ns+1):
        row, triples = test(N)
        print(*row, flush=True)
        table.append(row)
        cells.extend([[N,*v] for v in triples])
    if '--save' in sys.argv:
        with open('Partitions-small.csv','w',encoding='utf8',newline='') as f:
            o = writer(f,lineterminator='\n')
            o.writerow(('N','generated_matrices','cubic','connected_cubic','defect_three','defect_three_at_one'))
            o.writerows(table)
        with open('Partitions-vertices.csv','w',encoding='utf8',newline='') as f:
            o = writer(f,lineterminator='\n')
            o.writerow(('N','squares','twin_pairs','complete_components'))
            o.writerows(cells)


if __name__ == '__main__':
    main()
