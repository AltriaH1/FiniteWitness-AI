"""Tests and portable graph witnesses for the independent-set polynomial paper.
python part_audit.py [--save] [--large]
The optional --large adds graphical checks on regular pads and two dense runs.
"""
from itertools import product
from math import comb
import json
from pathlib import Path
import sys

from part_twist import Logic, boundary_pair, compare_sat, matrix, realize
from part_regular import example, two
from part_frontier import count, spectrum, transfer_order, delta


def nonzero(a, b):
    assert len(a) == len(b)
    return {i:x-y for i, (x, y) in enumerate(zip(a, b)) if x != y}


def data(g, h, start):
    # Store graph G plus a four-entry edit, without assuming a formula.
    n = len(g.color)
    a = transfer_order(n, g.edge, start)
    first = [start, start+1]
    order = first + [u for u in a if u not in first]
    return dict(n=n, color=g.color, edges=g.pairs(), remove=sorted(g.edge-h.edge),
                add=sorted(h.edge-g.edge), order=order)


def example_small(sites):
    x = Logic()
    if sites == 44:
        x.pad44()
    else:
        x.pad94()
    x.finish_three()
    g, h = boundary_pair(x)
    record = data(g, h, len(x.color))
    assert sites == record['n']
    a, b = [spectrum(sites, p.edge, record['order'])[0] for p in (g, h)]
    dd = nonzero(a, b)
    assert dd == ({18:4} if sites == 44 else {36:32,37:64})
    z = 1 << (sites+2)
    raw = delta(sites, g.edge, h.edge, record['order'], packed=True)
    assert raw[0] == sum(v*z**j for j, v in dd.items())
    for r in (-3, -1, 1, 5):
        for graph, co in ((g,a), (h,b)):
            assert count(sites, graph.edge, record['order'][::-1], r)[0] == sum(
                v*r**j for j,v in enumerate(co))
    record.update(left=a, right=b)
    print('full spectra', sites, sum(a), sum(b), dd, flush=True)
    return record


def truth(clauses, n):
    return sum(all(any(row[abs(t)-1] == (t>0) for t in clause)
                   for clause in clauses) for row in product((False,True),repeat=n))


def coefficient_gap(record):
    n = record['n']
    g, h = [set(map(tuple, record['edges'])) for _ in range(2)]
    h.difference_update(map(tuple, record['remove']))
    h.update(map(tuple, record['add']))
    s, width = delta(n, g, h, record['order'], limit=200000, packed=True)
    z = 1 << (n+2)
    result = {}
    # Decode signed differences unambiguously by centered radix.
    for i in range(n+1):
        if not s:
            break
        s, c = divmod(s, z)
        if 2*c > z:
            s, c = s+1, c-z
        assert abs(c) <= comb(n, i)
        if c:
            result[i] = c
    assert s == 0
    return result, width


def compare_case(f, g, n):
    x, u, a = compare_sat(f, g, n)
    x.interleave()
    graph, other = boundary_pair(x)
    rec = data(graph, other, len(x.color))
    vals = truth(f,n), truth(g,n)
    target = (vals[0]-vals[1])**2 << (u+1)
    diffs, width = coefficient_gap(rec)
    assert diffs == ({a:target} if target else {})
    rec.update(F=f, G=g, variables=n, counts=vals, degree=a, completions=u, differences=diffs)
    print('equal counts?', rec['n'], vals, diffs, 'max states', width, flush=True)
    return rec


def address(contacts):
    x = two(contacts)
    completions = x.finish_three()
    x.interleave()
    g, h = boundary_pair(x)
    rec = data(g, h, len(x.color))
    a = 4*len(x.wires)+len({v for link in x.wires for v in link})//2
    diffs, width = coefficient_gap(rec)
    # This two-bit example omits the last never-free tag on the second track.
    def predicted(z):
        s = sum((1+z)**(i+1-j)*(1+2*z)**j for i,j in product(range(2),repeat=2)
                if (i,j) not in contacts)
        return (2**(1+completions)) * (z**a) * s*s
    assert max(diffs) <= a+4 and min(diffs) >= a
    for z in range(1, 6):
        assert sum(c*z**i for i,c in diffs.items()) == predicted(z)
    rec.update(contacts=contacts, degree=a, completions=completions, differences=diffs)
    print('two-track', rec['n'], diffs, 'max states', width, flush=True)
    return rec


def compact():
    # Row/column construction. Evaluate all encoded tables on 14 sites.
    k, t = 2, 4
    size = 3*k+2*t
    edge = {(0,1)} | {(k+i,k+j) for i in range(t) for j in range(i+1,t)}
    off = k+t
    for j in range(k):
        edge.add((off+2*j,off+2*j+1))
        for i in range(j+1):
            edge.update([(i,off+2*j),(i,off+2*j+1)])
    for j in range(t):
        for i in range(j+1):
            edge.add((k+i, off+2*k+j))
    all_spectra = set()
    base = spectrum(size, edge | {(i,k+j) for i in range(k) for j in range(t)}, list(range(size)))[0]
    for b in product((0,1),repeat=k*t):
        extra = {(i,k+j) for i,j in product(range(k), range(t)) if b[i*t+j] == 0}
        p = spectrum(size, edge | extra, list(range(size)))[0]
        all_spectra.add(tuple(p))
        for z in (-2, 1, 1 << (size+1)):
            target = sum(c*z**i for i,c in enumerate(base)) + z*z*sum(
                b[i*t+j]*(1+2*z)**i*(1+z)**j for i in range(k) for j in range(t))
            assert sum(c*z**i for i,c in enumerate(p)) == target
    assert len(all_spectra) == 2**(k*t)
    print('binary tables',size,len(all_spectra), flush=True)


def main():
    if not __debug__:
        raise RuntimeError('Please keep assertions enabled')
    compact()
    records = [example_small(n) for n in (44,94)]
    for f,g,n in [([], [[]],0),([[]],[[]],0),([[1]],[],1),([[1]],[[-1]],1)]:
        records.append(compare_case(f,g,n))
    for contacts in ([(0,1),(1,0)], [(0,0),(1,1)]):
        records.append(address(contacts))
    # Sizes here are tested structurally, not by exact enumeration.
    for k in (1,2,3,5):
        x = matrix(k, [(i,i) for i in range(k)])
        x.finish_three()
        g,h = boundary_pair(x)
        assert len(g.color) == 3052*k+1280
        print('structure only, cubic', k, len(g.color), len(g.edge), flush=True)
    if '--large' in sys.argv:
        for bip in (True, False):
            for d in (4,5,8,16,200,500):
                g,h = example(d,bip,1000)
                assert len(g.color) == (1+bip)*1000
                print('structure only, regular',bip,d,len(g.color),len(g.edge), flush=True)
    if '--save' in sys.argv:
        file = Path('Partitions-witnesses.json')
        file.write_bytes((json.dumps(records,sort_keys=True,separators=(',',':'))+'\n').encode())
    print('all tests passed')


if __name__ == '__main__':
    main()
