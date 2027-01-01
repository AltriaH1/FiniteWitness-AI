"""Solve the unbiased block-packing problem over the rationals.
All certificates are exact. Python 3.10+. Pivots in dimension_lottery.py.
"""

from pathlib import Path
from fractions import Fraction as F
from math import lcm
import csv, json, sys
from dimension_lottery import simplex


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def price(sizes, w, d, c):
    """Find the cheapest count vector by unbounded integer knapsack in the proved window."""
    D = max(sizes)
    scale = lcm(*(v.denominator for v in c))
    costs = [int(a * v * scale) for a, v in zip(sizes, c)]
    V = [None] * (d + D)
    V[0] = 0
    back = [None] * len(V)
    for j, a in enumerate(sizes):
        for k in range(a, len(V)):
            if V[k - a] is None:
                continue
            x = V[k - a] + costs[j]
            if V[k] is None or x < V[k]:
                V[k] = x
                back[k] = j
    value, r = min(
        (V[k] + abs(k - d) * scale, k)
        for k in range(max(0, d - D + 1), d + D)
        if V[k] is not None
    )
    a = [0] * len(c)
    while r:
        j = back[r]
        r -= sizes[j]
        a[j] += 1
    return F(value, scale * d) - dot(w, c), tuple(a)


def game(sizes, w, d, radius):
    """Double oracle. A penalty of 2 forces exact means in the optimal mixture."""
    t = len(sizes)
    assert min(sizes) > 0 and min(w) >= 0 and sum(w) == 1
    A = [price(sizes, w, d, [F(0)] * t)[1]]
    C = [(radius,) * t, (-radius,) * t]
    scale = 8 + max(sizes) // d

    def pay(a, c):
        x = tuple(F(i * j, d) for i, j in zip(sizes, a))
        return (abs(sum(x) - 1) + dot(c, x) - dot(c, w)) / scale

    while True:
        x, y, v = simplex([[pay(a, c) for a in A] for c in C])
        v *= scale
        b = [dot(y, col) for col in zip(*C)]
        best, a = price(sizes, w, d, b)
        assert best <= v
        avg = [dot(x, col) * size / d for size, col in zip(sizes, zip(*A))]
        c = tuple(radius if g >= h else -radius for g, h in zip(avg, w))
        z = scale * sum(u * pay(p, c) for p, u in zip(A, x))
        assert z >= v
        if z == v == best:
            if radius == 1:
                assert max(map(abs, b)) <= 1
                return v, [], b
            assert list(w) == avg
            support = [(a, u) for a, u in zip(A, x) if u]
            assert sum(u * abs(dot(a, sizes) - d) for a, u in support) == v * d
            assert sum(u for a, u in support) == 1
            return v, support, b
        if best < v:
            assert a not in A
            A.append(a)
        if z > v:
            assert c not in C
            C.append(c)


def solve(sizes, counts, d):
    w = tuple(F(n, sum(counts)) for n in counts)
    v, sup, _ = game(sizes, w, d, 2)
    cost, _, dual = game(sizes, w, d, 1)
    assert v == cost
    return dict(
        sizes=sizes,
        weights=list(map(str, w)),
        fixed=d,
        R=str(v),
        dual=list(map(str, dual)),
        packs=[dict(prob=str(u), counts=a) for a, u in sup],
    )


def consecutive(p, d):
    q = p + 1
    h = p // 2
    if p == 1:
        return F(1, 2)
    assert d == h * (p + q)
    return F(p - h, p * q * (p + q))


def direct_bound(p, d):
    q = p + 1
    k, r = divmod((p + q) * d, 2 * p * q)
    lo = r * ((k + 1) * p - d)
    hi = (2 * p * q - r) * (d - k * q)
    return F(max(lo, hi), p * q * d)


def check_pair(P):
    for p in range(1, P + 1):
        d = max(1, (p // 2) * (2 * p + 1))
        exact = consecutive(p, d)
        num, den = exact.numerator, exact.denominator
        q = p + 1
        Q = 2 * q * p
        for r in range(1, p * q):
            k, h = divmod((p + q) * r, Q)
            x = max(h * ((k + 1) * p - r), (Q - h) * (r - k * q))
            assert x * den >= num * p * q * r
        assert direct_bound(p, d) == exact
        if p > 1:
            a = p // 2
            points = [(2 * a + 1, 0), (a + 1, a - 1), (a, a)]
            weight = [a, (p - a) * a, Q - a * (p - a + 1)]
            assert min(weight) > 0
            assert (
                2 * p * dot(weight, [x for x, y in points])
                == Q * d
                == 2 * q * dot(weight, [y for x, y in points])
            )
            assert F(dot(weight, [abs(p * x + q * y - d) for x, y in points]), Q * d) == exact
    print("lower envelopes and attaining laws through p", P)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    rows = []
    cert = []
    for p in range(1, 14):
        q = p + 1
        best = []
        for d in range(1, p * q + 1):
            r = solve((p, q), (1, 1), d)
            v = F(r["R"])
            if d < p * q:
                assert v >= direct_bound(p, d)
                best.append((v, d))
            else:
                assert v == 0
            rows.append(
                [p, q, d, str(v), float(v), str(direct_bound(p, d)) if d < p * q else ""]
            )
            if p in (2, 9) or d in [p * q, max(1, p // 2 * (p + q))]:
                cert.append(r)
        d0 = max(1, p // 2 * (p + q))
        assert (consecutive(p, d0), d0) in best
        assert min(best)[0] == consecutive(p, d0)
        print(p, q, min(best)[0], [d for u, d in best if u == min(best)[0]])
    for m, w, dimensions in [
        ((2, 3, 5), (1, 1, 2), (1, 4, 5, 8, 9, 10, 11, 14, 15, 17, 20)),
        ((3, 7, 8, 9), (1, 3, 5, 7), (8, 17, 23, 30, 35, 51, 69, 72)),
        ((5, 7, 8, 9, 10), (3, 2, 1, 7, 3), (10, 14, 22, 39, 52, 72, 90)),
        ((7, 8, 9, 10, 11, 12), (1, 5, 7, 5, 1, 3), (7, 12, 19, 34, 70, 126)),
        ((1009, 1010), (1, 1), (2019, 10000)),
    ]:
        for d in dimensions:
            cert.append(solve(m, w, d))
    print("rows", len(rows), "full certificates", len(cert))
    check_pair(256 if "--full" in sys.argv else 75)
    if "--save" in sys.argv:
        assert "--full" in sys.argv
        out = Path(__file__).resolve().parent
        (out / "Mismatch-certificates.json").write_bytes(
            ("[\n"+",\n".join(json.dumps(x,separators=(",",":")) for x in cert)+"\n]" + "\n").encode()
        )
        with open(out / "Consecutive.csv", "w", newline="", encoding="utf8") as f:
            c = csv.writer(f, lineterminator="\n")
            c.writerow(["p", "q", "d", "R", "R_float", "two_lines"])
            c.writerows(rows)


if __name__ == "__main__":
    main()
