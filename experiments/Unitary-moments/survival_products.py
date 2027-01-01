"""Independent integer geometry, finite tests and four score products.
The inequalities and all comparisons of algebraic numbers use rational arithmetic.
Python 3.10+, no external modules. Floating logs are illustrative.
"""

from fractions import Fraction as F
from math import sqrt, log, ceil
from pathlib import Path
from collections import Counter
import sys, csv


def laws(p, d):
    q = p + 1
    for a in range((d + q - 1) // p + 1):
        for b in range(max(0, (d - q - a * p) // q + 1), (d + q - 1 - a * p) // q + 1):
            n = a * p + b * q
            assert d - q < n < d + q
            keep = F(d, n * n) if n > d else F(1, d)
            yield a, b, n, p * a * keep, q * b * keep


def eq1(x):
    return (x > 0) - (x < 0)


def plus_root(a, b):
    """Sign of a + sqrt(b) with b>=0."""
    if a > 0:
        return 1
    if a == 0:
        return int(b > 0)
    return eq1(b - a * a)


def compare(u, v):
    """Compare x+sqrt(y) with z+sqrt(t) exactly."""
    x, y = u
    z, t = v
    if x < z:
        return -compare(v, u)
    delta = x - z
    return plus_root(delta * delta + y - t, 4 * delta * delta * y)


def hull(points):
    # Upper convex envelope, only its downward sloping edges can contribute.
    best = {}
    for x, y in points:
        best[x] = max(y, best.get(x, F(0)))
    out = []
    for x, y in sorted(best.items()):
        while len(out) >= 2:
            a, b = out[-2]
            c, d = out[-1]
            if (x - c) * (d - b) > (y - d) * (c - a):
                break
            out.pop()
        out.append((x, y))
    return out


def affinity(H):
    maximum = (F(0), F(0))
    at = None

    def visit(x, y):
        nonlocal maximum, at
        v = (F(x + y, 2), x * y)
        if compare(v, maximum) > 0:
            maximum = v
            at = x, y

    for x, y in H:
        visit(x, y)
    for (x, y), (u, v) in zip(H, H[1:]):
        if y > v:
            k = (y - v) / (u - x)
            a = (y + k * x) / (k + k * k)
            if x <= a <= u:
                visit(a, a * k * k)
    assert at and min(at) > 0
    # Strong dual check of the gradient direction of the maximizing point.
    a, b = at
    for x, y in H:
        sx, sy = x - a, y - b
        # sx / sqrt(a) + sy / sqrt(b) <= 0
        if sx > 0:
            assert sy < 0 and sx * sx * b <= sy * sy * a
        if sy > 0:
            assert sx < 0 and sy * sy * a <= sx * sx * b
    return maximum, at


def evaluate(v):
    return sqrt(float(v[0]) + sqrt(float(v[1])))


def best_bound(p):
    return (F(1, 2), F(p * (p + 1), (2 * p + 1) ** 2))


def direction(p, d, rows):
    q = p + 1
    P = p + q
    exact = [(a, b) for a, b, n, x, y in rows if n == d]
    assert len(exact) <= 1
    if exact and 5 * exact[0][0] <= 3 * q and 5 * exact[0][1] <= 3 * p:
        a0, b0 = exact[0]
        left = a0 <= b0
        for a, b, n, x, y in rows:
            # Compare the tangent at p/P (or its reversal) to A0 exactly.
            g, j = (x, y) if left else (y, x)
            # (g - p/P) sqrt(q) + (j - q/P) sqrt(p) <= 0
            X = g - F(p, P)
            Y = j - F(q, P)
            if X > 0:
                assert Y < 0 and q * X * X <= p * Y * Y
            if Y > 0:
                assert X < 0 and p * Y * Y <= q * X * X
        return 0 if left else 1
    left = not exact or exact[0][0] * p > exact[0][1] * q
    c = F(1, 2 * p * q)
    alpha = 1 - c / (5 if p >= 4 else 3)
    beta = 1 / (1 - c * c)
    assert compare((alpha * beta, F(0)), best_bound(p)) < 0
    for a, b, n, x, y in rows:
        if not left:
            x, y = y, x
        assert (1 - c) * x + (1 + c) * y <= alpha
    return 2 if left else 3


def law_product(p):
    q = p + 1
    pair = (sqrt((p + q) / (2 * p)), sqrt((p + q) / (2 * q)))
    c = F(1, 2 * p * q)
    a = 1 - c / (5 if p >= 4 else 3)
    scale = sqrt(1 / (1 - c * c) / a)
    ext = (float(1 - c) * scale, float(1 + c) * scale)
    return [
        tuple(min((128 + v) / 129, 129 / 128) for v in row)
        for row in (pair, pair[::-1], ext, ext[::-1])
    ]


def call_source(p, count_p, count_q, failures):
    """Illustration with real logs. Only the two global branch counts and
    total failures enter. Bridge and swap successes multiply by one.
    """
    return failures == 0 and all(
        count_p * log(a) + count_q * log(b) >= 0 for a, b in law_product(p)
    )


def mismatch(p, d):
    q = p + 1
    t = F(d * (p + q), 2 * p * q)
    k = int(t)
    return 2 * max(F(0), (t - k) * (p * (k + 1) - d), (1 + k - t) * (d - q * k)) / d


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    root = Path(__file__).resolve().parent
    curve = {}
    with open(root / "Consecutive.csv", encoding="utf8") as f:
        for row in csv.DictReader(f):
            p = int(row["p"])
            d = int(row["d"])
            assert mismatch(p, d) == F(row["R"])
            curve[p, d] = row["R"]
    print("closed formula agrees with LP at all", len(curve), "points")
    summary = Counter()
    table = []
    total = 0
    for p in range(2, 33 if "--full" in sys.argv else 11):
        q = p + 1
        base = best_bound(p)
        hits = []
        for d in range(1, p * q):
            rows = list(laws(p, d))
            total += len(rows)
            j = direction(p, d, rows)
            summary[j] += 1
            if p <= 13:
                peak, at = affinity(hull([(x, y) for a, b, n, x, y in rows]))
                assert compare(peak, base) <= 0
                if compare(peak, base) == 0:
                    hits.append(d)
                assert (compare(peak, base) == 0) == (d % (p + q) == 0)
                table.append(
                    [
                        p,
                        q,
                        d,
                        curve[p, d],
                        j,
                        *map(str, at),
                        str(peak[0]),
                        str(peak[1]),
                        evaluate(peak),
                    ]
                )
        if p <= 13:
            assert hits == list(range(p + q, p * q, p + q))
            if p in (2, 3, 9, 13):
                print("p", p, "attainers", hits, "A", evaluate(base))
        assert call_source(p, 10000, 10000, 0)
        assert not call_source(p, 10000, 0, 0)
        assert not call_source(p, 10000, 10000, 1)
    print(
        "full convex hulls",
        len(table),
        "directions",
        sum(summary.values()),
        dict(summary),
        "alternatives",
        total,
    )
    for p in [2, 9]:
        A = evaluate(best_bound(p))
        e = 0.05
        print(
            "p",
            p,
            "risk 5% necessary T >=",
            ceil(log(2 * sqrt(e * (1 - e))) / log(A)),
            "sufficient T",
            ceil(4515 * log(4 / e) / (8 * (1 - A))),
        )
    if "--save" in sys.argv:
        assert "--full" in sys.argv
        with open(root / "Survival.csv", "w", newline="", encoding="utf8") as f:
            C = csv.writer(f, lineterminator="\n")
            C.writerow(
                [
                    "p",
                    "q",
                    "d",
                    "R",
                    "direction",
                    "u_p",
                    "u_q",
                    "A_squared_offset",
                    "A_squared_radicand",
                    "A_float",
                ]
            )
            C.writerows(table)


if __name__ == "__main__":
    main()
