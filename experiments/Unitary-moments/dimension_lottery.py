"""A fixed maximally mixed wire for a lottery over dimensions.
All weights and all comparisons use fractions. The theorem only needs
the function dominate. The simplex step produces an explicit mixture.
"""

from fractions import Fraction as F
from math import gcd
from itertools import permutations
from pathlib import Path
from collections import Counter
import random, sys, json, csv


def width(D, m):
    assert D >= 2 and D < 2 * m <= 2 * D
    return m * (D * (D - 1) // m)


def dominate(D, m, order):
    """Each pair returned consists of a probability and a packing.
    Counts are in the same order as the input sizes (best first).
    """
    h = len(order)
    assert len(set(order)) == h and m in order and all(D < 2 * x <= 2 * D for x in order)
    d = width(D, m)
    a = order[0]
    K = d // m
    n = [0] * h
    if a == m:
        n[0] = K
        return "top", [(F(1), n)]
    b = order[1]
    assert K >= a
    l = a // gcd(a, m)
    mass = m * l * (K // l)
    n[0] = mass // a
    n[order.index(m)] = (d - mass) // m
    assert mass * 2 >= d and mass % a == 0
    if b == m:
        return "pair", [(F(1), n)]
    if gcd(a, b) == 1:
        # Fill the remaining probability using just the two leading sizes.
        j = (d * pow(b, -1, a)) % a
        r = [(d - b * j) // a, j] + [0] * (h - 2)
        u = F(d, h * mass)
        return "coprime", [(u, n), (1 - u, r)]
    # Work from the end of the list up the prefix gcd chain.
    G = []
    g = 0
    for x in order:
        g = gcd(g, x)
        G.append(g)
    assert d % G[-1] == 0
    r = [0] * h
    rem = d
    for i in range(h - 1, 0, -1):
        step = G[i - 1] // G[i]
        r[i] = ((rem // G[i]) * pow(order[i] // G[i], -1, step)) % step if step > 1 else 0
        rem -= order[i] * r[i]
        assert rem % G[i - 1] == 0
    assert rem >= 0
    r[0] = rem // a
    return "chain", [(F(1), r)]


def audit(D, m, order):
    d = width(D, m)
    assert (D - 1) ** 2 <= d <= D * (D - 1)
    case, law = dominate(D, m, order)
    assert sum(t for t, _ in law) == 1
    h = len(order)
    # Use one denominator for all prefix inequalities.
    den = law[0][0].denominator
    acc = [0] * h
    for t, n in law:
        assert t >= 0 and len(n) == h and min(n) >= 0
        assert sum(a * b for a, b in zip(n, order)) == d
        w = t.numerator * (den // t.denominator)
        assert den % t.denominator == 0
        for i in range(h):
            acc[i] += w * n[i] * order[i]
    z = 0
    for j, v in enumerate(acc, 1):
        z += v
        assert h * z >= d * den * j, (D, m, order, law, j)
    return case


def all_tests(limit):
    rows = []
    for D in range(2, limit + 1):
        count = Counter()
        U = tuple(range(D // 2 + 1, D + 1))
        for h in range(1, len(U) + 1):
            for order in permutations(U, h):
                for m in order:
                    count[audit(D, m, order)] += 1
        rows.append([D] + [count[k] for k in ("top", "pair", "coprime", "chain")])
    return rows


def large():
    rand = random.Random(835606)
    count = Counter()
    for D in [23, 37, 64, 98, 203, 512, 1024, 9999, 100000, 10**6 + 3, 10**12 + 3]:
        for _ in range(450):
            order = rand.sample(
                range(D // 2 + 1, D + 1), rand.randint(1, min((D + 1) // 2, 50))
            )
            count[audit(D, rand.choice(order), order)] += 1
    print("large orders", dict(count))


def lower(limit):
    for D in range(2, limit + 1):
        m, n = D - 1, D
        Q = m * n
        ranks = [[] for _ in range(Q + 1)]
        for r in range(0, Q + 1, m):
            for s in range(0, Q - r + 1, n):
                if r + s:
                    ranks[r + s].append(r)
        assert all(len(x) <= 1 for x in ranks[1:Q])
        assert all(2 * r != d for d in range(1, Q) for r in ranks[d])
        assert set(ranks[-1]) == {0, Q}
    print("fair-coin obstruction through", limit)


def simplex(M):
    """Exact matrix game. Columns minimize, rows maximize.
    Solve max sum x with (1+M)x <= 1. Bland pivot rule.
    """
    m, n = len(M), len(M[0])
    T = [
        [F(1) + x for x in row] + [F(i == j) for j in range(m)] + [F(1)]
        for i, row in enumerate(M)
    ]
    assert min(min(row[:n]) for row in T) > 0
    basis = list(range(n, n + m))
    rc = [F(1)] * n + [F(0)] * (m + 1)
    while True:
        entering = next((i for i, v in enumerate(rc[:-1]) if v > 0), None)
        if entering is None:
            break
        _, _, k = min(
            (r[-1] / r[entering], basis[i], i) for i, r in enumerate(T) if r[entering] > 0
        )
        pivot = T[k][entering]
        T[k] = [v / pivot for v in T[k]]
        basis[k] = entering
        for i, row in enumerate(T + [rc]):
            if i == k or not row[entering]:
                continue
            v = row[entering]
            row[:] = [a - v * b for a, b in zip(row, T[k])]
    z = -rc[-1]
    x = [F(0)] * n
    for i, j in enumerate(basis):
        if j < n:
            x[j] = T[i][-1] / z
    y = [-v / z for v in rc[n:-1]]
    assert sum(x) == sum(y) == 1 and min(x + y) >= 0
    v = 1 / z - 1
    assert max(sum(a * b for a, b in zip(r, x)) for r in M) == v
    assert min(sum(a * b for a, b in zip(r, y)) for r in zip(*M)) == v
    return x, y, v


def distribution(prob):
    """Return a width and a convex list of integral count vectors by size.
    Input is a dictionary positive integer -> positive rational probability.
    A block of size a may be filled by copies of a smaller size dividing a.
    """
    assert prob and sum(prob.values()) == 1 and min(prob) > 0 and min(prob.values()) > 0
    D = max(prob)
    if D == 1:
        return 1, [(F(1), {1: 1})]
    w = Counter()
    for a, p in prob.items():
        assert isinstance(p, (F, int))
        w[a * (D // a)] += p
    sizes = sorted(w, key=lambda a: (-w[a], a))
    m = sizes[0]
    d = width(D, m)
    patterns = []
    seen = set()

    def add(order):
        pos = {a: i for i, a in enumerate(order)}
        for h in range(1, len(sizes) + 1):
            if h != len(sizes) and w[sizes[h - 1]] == w[sizes[h]]:
                continue
            current = sorted(sizes[:h], key=pos.__getitem__)
            _, pairs = dominate(D, m, current)
            for t, n in pairs:
                table = dict(zip(current, n))
                C = tuple(table.get(s, 0) for s in sizes)
                if t and C not in seen:
                    assert min(C) >= 0 and sum(s * c for s, c in zip(sizes, C)) == d
                    patterns.append(C)
                    seen.add(C)

    add(sizes)
    while True:
        # Minimize the largest achieved-to-requested mass ratio.
        M = [[F(a * pack[i], d) / w[a] for pack in patterns] for i, a in enumerate(sizes)]
        x, y, value = simplex(M)
        if value == 1:
            out = [
                (u, {a: c for a, c in zip(sizes, n) if c}) for u, n in zip(x, patterns) if u
            ]
            assert sum(u for u, n in out) == 1
            for a in sizes:
                assert sum(u * n.get(a, 0) * a for u, n in out) == d * w[a]
            return d, out
        assert value > 1
        q = {a: b / w[a] for a, b in zip(sizes, y)}
        before = len(patterns)
        add(sorted(sizes, key=q.__getitem__))
        assert len(patterns) > before


def example_tables():
    raw = [
        {2: 1, 3: 1},
        {3: 1, 4: 1},
        {2: 4, 3: 3, 4: 1, 5: 3},
        {7: 1, 8: 5, 9: 7, 10: 5, 11: 1, 12: 3},
        {d: (d**2 % 11 + 1) for d in range(1, 17)},
        {87: 17, 88: 12, 89: 31, 90: 40},
        {1009: 1, 1010: 1},
    ]
    records = []
    for row in raw:
        p = {a: F(n, sum(row.values())) for a, n in row.items()}
        width, law = distribution(p)
        print("example D", max(p), "fixed", width, "components", len(law))
        records.append(
            dict(
                request={a: str(w) for a, w in p.items()},
                fixed_size=width,
                lottery=[dict(probability=str(w), block_counts=n) for w, n in law],
            )
        )
    return records


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    records = example_tables()
    rows = all_tests(16 if "--full" in sys.argv else 12)
    print("all ordered supports through", rows[-1][0], "tests", sum(sum(t[1:]) for t in rows))
    print("by case", *[sum(r[j] for r in rows) for j in range(1, 5)])
    large()
    lower(130)
    if "--save" in sys.argv:
        assert "--full" in sys.argv
        path = Path(__file__).resolve().parent
        (path / "Packing-examples.json").write_bytes(
            (json.dumps(records, indent=2) + "\n").encode()
        )
        with open(path / "Packing-audit.csv", "w", encoding="utf8", newline="") as file:
            w = csv.writer(file, lineterminator="\n")
            w.writerow(["D", "top", "pair", "coprime", "gcd_chain"])
            w.writerows(rows)


if __name__ == "__main__":
    main()
