"""Complete the physical examples to prescribed regular degree (or size).
Only uses standard Python. Build the untwisted graph, then do one switch.
"""
from copy import deepcopy
from collections import Counter
from part_twist import Logic, matrix, realize


def close_pair(g, t, d, bipartite):
    """Use exactly the same padding in the two boundary conditions."""
    h = deepcopy(g)
    h.edge.difference_update(t[0])
    h.edge.update(t[1])
    g.check(d, bipartite)
    h.check(d, bipartite)
    assert len(g.edge ^ h.edge) == 4
    return g, h


def padded(x, N, d, bipartite=True):
    """For bipartite graphs N is ONE side, otherwise total order.
    This routine needs q >= d+2 and the stated load checks; slightly
    smaller sizes than the sufficient theorem regime also work.
    """
    assert d >= 4 and max(x.degree) <= d
    if bipartite:
        assert sum(x.color)*2 == len(x.color)
    elif d*N % 2:
        raise ValueError('odd total degree')
    L = (len(x.color) + 10*len(x.wires))//(2 if bipartite else 1)
    extra = (N-L+d-1)//d
    q = N-L-2*extra
    if q < d+2:
        raise ValueError('insufficient padding')
    g, twins, guards = realize(x, 0, extra, bipartite)
    other = realize(x, 1, extra, bipartite)[0]
    switch = g.edge-other.edge, other.edge-g.edge
    old = len(g.color)
    paired = set(t for pair in guards+twins for t in pair)
    pads = [[g.site(1-side) for i in range(q)] for side in range(2 if bipartite else 1)]
    for c, pad in enumerate(pads):
        def side(v):
            return g.color[v] == c or not bipartite

        def assign(group):
            left = d-g.degree[group[0]]
            assert all(g.degree[v] == d-left for v in group) and 0 <= left <= q
            for w in sorted(pad, key=g.degree.__getitem__)[:left]:
                for v in group:
                    g.join(v, w)

        for pair in guards:
            if side(pair[0]):
                assign(pair)
        assert min(g.degree[t] for t in pad) >= 2
        for pair in twins:
            if side(pair[0]):
                assign(pair)
        for t in range(old):
            if side(t) and t not in paired:
                assign([t])
        loads = [g.degree[t] for t in pad]
        assert 2 <= min(loads) and max(loads) <= d and max(loads)-min(loads) <= 2
    # Bipartite degree realization, or ordinary Havel-Hakimi for a single pad.
    if bipartite:
        right = pads[1]
        for u in sorted(pads[0], key=g.degree.__getitem__):
            for v in sorted(right, key=g.degree.__getitem__)[:d-g.degree[u]]:
                g.join(u, v)
    else:
        pool = set(pads[0])
        while pool:
            u = min(pool, key=g.degree.__getitem__)
            pool.remove(u)
            for v in sorted(pool, key=g.degree.__getitem__)[:d-g.degree[u]]:
                g.join(u, v)
    return close_pair(g, switch, d, bipartite)


def two(contacts):
    """Economical two-by-two logical address. 0 and 1 are the two phases."""
    x = Logic()
    x.var('i', 0, 2)
    x.var('j', 1, 2)
    u, v, w = x.site(1), x.site(0), x.site(1)
    x.join(x.port('i', False), u)
    x.join(x.port('j', False), v)
    x.join(v, w)
    a, b = [[x.port(name, t) for t in (False, True)] for name in ('i', 'j')]
    for i, j in sorted(contacts):
        x.join(a[i], b[j])
    x.reflect()
    return x


def example(d, bipartite, N):
    """Smallest illustrative contact table, with a fully regular pad."""
    x = two([(0, 1), (1, 0)])
    return padded(x, N, d, bipartite)


if __name__ == '__main__':
    for bip in (True, False):
        for d in (4, 5, 8, 16, 200, 500):
            N = 1000
            g, h = example(d, bip, N)
            assert len(g.color) == (1+bip)*N
            print(N, bip, d, len(g.color), len(g.edge))
