"""Independent exact graph audit, reading just an edge list and vertex order.
A state records blocked future vertices. There is no sign or wire logic here.
"""
def count(n, edges, order, z=1, limit=500000):
    assert sorted(order) == list(range(n)) and type(z) is int
    index = {v:i for i,v in enumerate(order)}
    future = [0] * n
    for u, v in edges:
        i, j = sorted((index[u], index[v]))
        assert i != j and not (future[i] >> j) & 1
        future[i] |= 1 << j
    rows = {0:1}
    maximum = 1
    power = z.bit_length()-1 if z > 0 and z & (z-1) == 0 else None
    for i, ban in enumerate(future):
        bit = 1 << i
        nxt = {}
        for status, c in rows.items():
            if status & bit:
                v = status ^ bit
                nxt[v] = nxt.get(v, 0) + c
            else:
                nxt[status] = nxt.get(status, 0) + c
                v = status | ban
                nxt[v] = nxt.get(v, 0) + (c << power if power is not None else c*z)
        rows = nxt
        maximum = max(maximum, len(rows))
        if maximum > limit:
            raise ValueError((i, maximum, limit))
    assert list(rows) == [0]
    return rows[0], maximum


def spectrum(n, edges, order, limit=50000):
    """Use a larger digit than 2^n; expand the exact integer in that radix."""
    z = 1 << (n+1)
    s, width = count(n, edges, order, z, limit)
    a = []
    while s:
        a.append(s & (z-1))
        s >>= n+1
    assert a[:3] == [1, n, n*(n-1)//2-len(edges)]
    return a, width


def transfer_order(n, edges, start):
    """Treat each consecutive bundle of ten labels as a block.
    Expose its two external neighbors as they arise. An ordering heuristic only.
    """
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    order, seen = [], set()

    def visit(t):
        if t not in seen:
            order.append(t)
            seen.add(t)
    for i in range(start, n, 10):
        for j in (8,9):
            for t in sorted(adj[i+j]):
                if t < start:
                    visit(t)
                    for u in sorted(adj[t]):
                        if u < start and max(adj[u]) < start:
                            visit(u)
        for j in (0,1,8,9,4,5,6,7,2,3):
            visit(i+j)
    for i in range(start):
        visit(i)
    return order


def delta(n, edges, other, order, z=1, limit=100000, packed=False):
    """Another raw frontier run. Merge two integer sums with opposite signs once
    the processed prefix touches all edited edges. Zero states are discarded.
    Optional exact packing uses a common power-of-two scale for economy.
    """
    assert sorted(order) == list(range(n))
    idx = {v: i for i, v in enumerate(order)}
    rec = []
    for graph in (edges, other):
        f = [0] * n
        for u, v in graph:
            i, j = sorted((idx[u], idx[v]))
            assert i != j and not (f[i] >> j) & 1
            f[i] |= 1 << j
        rec.append(f)
    stop = max(i for i in range(n) if rec[0][i] != rec[1][i])
    width, scaled = 1, 0
    bits = n+2
    if packed:
        z = 1 << bits

    def step(i, ban, rows):
        bit = 1 << i
        dest = {}
        for mask, c in rows.items():
            if mask & bit:
                v = mask ^ bit
                dest[v] = dest.get(v, 0) + c
            else:
                dest[mask] = dest.get(mask, 0) + c
                v = mask | ban
                dest[v] = dest.get(v, 0) + (c << bits if packed else c*z)
        if len(dest) > limit:
            raise ValueError((i, len(dest)))
        return {v: a for v, a in dest.items() if a}

    running = [{0: 1}, {0: -1}]
    for r in range(2):
        for i in range(stop+1):
            running[r] = step(i, rec[r][i], running[r])
            width = max(width, len(running[r]))
    rows = running[0]
    for mask, c in running[1].items():
        rows[mask] = rows.get(mask, 0) + c
    rows = {v: a for v, a in rows.items() if a}
    for i in range(stop+1, n):
        if not rows:
            return 0, width
        rows = step(i, rec[0][i], rows)
        width = max(width, len(rows))
        if packed and rows and i % 6 == 0:
            common = min((c & -c).bit_length()-1 for c in rows.values())
            if common > 0:
                rows = {v: c >> common for v, c in rows.items()}
                scaled += common
    assert not rows or list(rows) == [0]
    return rows.get(0,0) << scaled, width
