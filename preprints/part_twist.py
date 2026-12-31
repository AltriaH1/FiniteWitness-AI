"""Two boundary conditions for a hard-core gas. Standard library only.
The physical graphs have no marks or fields. Color is metadata for checks.
"""
from collections import Counter, defaultdict
from math import ceil


class Graph:
    def __init__(self):
        self.color = []
        self.edge = set()
        self.degree = []

    def site(self, side):
        self.color.append(side)
        self.degree.append(0)
        return len(self.color) - 1

    def join(self, u, v):
        key = min(u, v), max(u, v)
        assert u != v and key not in self.edge, key
        self.edge.add(key)
        self.degree[u] += 1
        self.degree[v] += 1

    def check(self, d=None, bip=True):
        adj = [set() for _ in self.color]
        for x, y in self.edge:
            adj[x].add(y)
            adj[y].add(x)
            assert not bip or self.color[x] != self.color[y]
        assert list(map(len, adj)) == self.degree
        assert d is None or min(self.degree) == max(self.degree) == d
        seen, todo = {0}, [0]
        while todo:
            for y in adj[todo.pop()]:
                if y not in seen:
                    todo.append(y)
                    seen.add(y)
        assert len(seen) == len(self.color)
        return self

    def pairs(self):
        return sorted(self.edge)


class Logic(Graph):
    """A contact is an ordinary exclusion; a wire will cost a ten-site unit."""
    def __init__(self):
        super().__init__()
        self.wires = []
        self.free = {}

    def wire(self, x, y):
        assert self.color[x] == self.color[y] and x != y
        self.wires.append((x, y))
        self.degree[x] += 1
        self.degree[y] += 1

    def var(self, name, side, size, negative=False):
        assert size >= 1 and (name, True) not in self.free
        v = [self.site(side) for j in range(2*size)]
        for x, y in zip(v, v[1:]):
            self.wire(x, y)
        if not negative:
            self.wire(v[-1], v[0])
        self.free[name, True] = v[::2]
        self.free[name, False] = v[1::2]
        return v

    def port(self, name, value=True):
        return self.free[name, value].pop()

    def clause(self, terms):
        """Clause variables must all have the same color."""
        ends = [self.port(u, bit) for u, bit in terms]
        side = 1 - self.color[ends[0]]
        chain = self.var(('clause', len(self.color)), side, len(terms), negative=True)
        for u, t in zip(ends, chain[::2]):
            assert self.color[u] != self.color[t]
            self.join(u, t)

    def reflect(self):
        n = len(self.color)
        for c in self.color[:]:
            self.site(1-c)
        for u, v in self.pairs():
            self.join(n+u, n+v)
        for u, v in self.wires[:]:
            self.wire(n+u, n+v)
        return n

    def finish_three(self):
        """Plug every spare port with a neutral pair. No recursive completion."""
        nfill = 0
        for u, d in enumerate(self.degree[:]):
            assert d <= 3
            c = self.color[u]
            for _ in range(3-d):
                a, b, h = self.site(c), self.site(c), self.site(1-c)
                self.wire(a, b)
                self.wire(a, b)
                for v in (a, b, u):
                    self.join(h, v)
                nfill += 1
        assert set(self.degree) == {3}
        return nfill

    def interleave(self):
        """Insert neutral pairs after the first occurrence of the port owner.
        Only the order of the eventual physical units changes.
        """
        last = len(self.wires)
        old = {}
        for i, link in enumerate(self.wires):
            for v in link:
                old.setdefault(v, i)
        centers = set(range(len(self.color))) - set(old)
        parents = defaultdict(list)
        for u, v in self.pairs():
            if u in centers:
                parents[u].append(v)
            if v in centers:
                parents[v].append(u)
        rank = {i:3*i for i in range(last)}
        for h, adj in parents.items():
            if len(adj) != 3:
                continue
            v, a, b = sorted(adj)
            j = old.get(a, last)
            if j+1 < last and self.wires[j] == self.wires[j+1] == (a, b):
                base = 3*old.get(v, last)
                rank[j], rank[j+1] = base+1, base+2
        self.wires = [t for i, t in sorted(enumerate(self.wires), key=lambda p:rank[p[0]])]

    def pad44(self):
        a = self.var(('p', len(self.color)), 0, 1)
        b = self.var(('p', len(self.color)), 1, 1)
        for u, v in zip(a, b):
            self.join(u, v)

    def pad94(self):
        self.join(self.site(0), self.site(1))


def formula(clauses, names, negative=()):
    """Literals are (name, bool). Use the same sign convention in the reader."""
    core = Logic()
    needed = Counter(item for clause in clauses for item in clause)
    for name in names:
        core.var(name, 0, max(1, needed[name, True], needed[name, False]), name in negative)
    for clause in clauses:
        core.clause(clause)
    return core


def compare_sat(f, g, n):
    """Inputs on the same n variables, written as +/-1, ..., +/-n."""
    s = 0
    clauses = [[(s, mode)] + [(abs(t), t > 0) for t in clause]
               for group, mode in ((f, True), (g, False)) for clause in group]
    x = formula(clauses, range(n+1), {s})
    x.reflect()
    plugs = x.finish_three()
    power = 4*len(x.wires) + len({t for link in x.wires for t in link})//2
    return x, plugs, power


def track(x, k, side, edge_tag):
    def h(i):
        return ('prefix', side, i)

    def mark(i):
        return ('mark', side, i)

    rules = [[(h(0), True)], [(h(k), False)]]
    for i in range(k):
        rules.extend([[(h(i+1), False), (h(i), True)],
                      [(mark(i), False), (h(i), True)],
                      [(mark(i), False), (h(i+1), False)],
                      [(h(i), False), (h(i+1), True), (mark(i), True)]])
    occ = Counter(t for c in rules for t in c)
    for i in range(k+1):
        x.var(h(i), side, max(occ[h(i), True], occ[h(i), False] + (i > 0)))
    for i in range(k):
        x.var(mark(i), side, max(occ[mark(i), True]+1, occ[mark(i), False]))
    for clause in rules:
        x.clause(clause)
    for i in range(1, k+1):
        a = x.site(1-side)
        x.join(a, x.port(h(i), False))
        if edge_tag:
            x.join(a, x.site(side))
    return [x.port(mark(i)) for i in range(k)]


def matrix(k, contacts, mirror=None):
    """Use a fixed mirror with equally many edges, or default to the same matrix."""
    x = Logic()
    a, b = track(x, k, 0, False), track(x, k, 1, True)
    n = x.reflect()
    if mirror is None:
        mirror = contacts
    assert len(contacts) == len(mirror)
    for group, off in ((contacts, 0), (mirror, n)):
        for i, j in sorted(group):
            x.join(a[i]+off, b[j]+off)
    return x


def unit(graph, x, y):
    """Left, right, straight and crossed midpoints, then two blockers."""
    t = graph.color[x]
    assert t == graph.color[y]
    a, b = [graph.site(1-t) for _ in range(2)], [graph.site(1-t) for _ in range(2)]
    mid = [[graph.site(t) for _ in range(2)] for _ in range(2)]
    for j, end in enumerate((x, y)):
        v = graph.site(1-t)
        graph.join(v, end)
        for i, w in enumerate(mid[j]):
            graph.join(w, a[i])
            graph.join(w, b[i ^ j])
            graph.join(w, v)
    return a, b, mid


def realize(x, twist, extra=0, alternating=True):
    """Thread all units through one ring. extra counts pairs per color if bipartite."""
    g = Graph()
    for t in x.color:
        g.site(t)
    for u, v in x.pairs():
        g.join(u, v)
    ring, pairs, guards = [], [], []
    wires = list(x.wires)
    if alternating:
        side = [[p for p in wires if x.color[p[0]] == t] for t in (1, 0)]
        assert len(side[0]) == len(side[1])
        wires = [p for group in zip(*side) for p in group]
    for u, v in wires:
        left, right, mid = unit(g, u, v)
        ring.append((left, right))
        pairs += [left, right, *mid]
    for j in range(extra * (2 if alternating else 1)):
        pair = [g.site(j % 2), g.site(j % 2)]
        guards.append(pair)
        ring.append((pair, pair))
    for j, (left, right) in enumerate(ring):
        nxt = ring[(j+1) % len(ring)][0]
        for i in range(2):
            g.join(right[i], nxt[i ^ int(twist and j+1 == len(ring))])
    return g, pairs, guards


def boundary_pair(x, cubic=True):
    g, h = [realize(x, twist)[0].check(3 if cubic else None) for twist in (0, 1)]
    assert len(g.edge ^ h.edge) == 4 and g.degree == h.degree
    return g, h
