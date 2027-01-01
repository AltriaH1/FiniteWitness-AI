"""The minimum conditional entropy deficit for a fixed size.
Exact supporting certificates for fair pairs and several-block examples.
No third-party packages. Use --save to regenerate the CSV, otherwise check it.
"""

import csv, math, sys
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import Counter

home = Path(__file__).resolve().parent


def frontier(p, q, d):
    # At fixed A take the largest B. Discard dominated and below-chord points.
    P = []
    for a in range(d // p + 1):
        b = (d - p * a) // q
        while P and P[-1][1] <= b:
            P.pop()
        while len(P) > 1:
            x, y = P[-2]
            u, v = P[-1]
            if (u - x) * (b - v) < (v - y) * (a - u):
                break
            P.pop()
        P.append((a, b))
    return P


def optimum(p, q, d):
    P = frontier(p, q, d)
    best = F(-1)
    for i, (a, b) in enumerate(P):
        if a * b > best:
            best = F(a * b)
            answer = (F(a), F(b))
        if i > 0:
            h, k = P[i - 1]
            t = F(a * (k - b) + b * (h - a), -2 * (k - b) * (h - a))
            if 0 < t < 1:
                A, B = a + t * (h - a), b + t * (k - b)
                if A * B > best:
                    best = A * B
                    answer = A, B
    A, B = answer
    # Independent KKT check against every maximal integral count, in integer arithmetic.
    assert A * B == best
    x = A.numerator * B.denominator
    y = B.numerator * A.denominator
    t = 2 * A.numerator * B.numerator
    for a in range(d // p + 1):
        b = (d - p * a) // q
        assert y * a + x * b <= t, (p, q, d, a, b, A, B)
    return A, B


def sweep(stop=40):
    table = [
        [
            "p",
            "q",
            "sizes_checked",
            "first_best_d",
            "last_best_d",
            "count",
            "exp_minus_2_cost",
            "deficit_nats",
        ]
    ]
    choices = 0
    sizes = 0
    for p in range(2, stop + 1):
        q = p + 1
        P = p + q
        wins = []
        for d in range(1, p * q):
            A, B = optimum(p, q, d)
            sizes += 1
            choices += 1 + d // p
            prod = F(P * P, d * d) * A * B
            assert prod <= 1
            if prod == 1:
                wins.append(d)
        assert wins == list(range(P, p * q, P))
        z = F(4 * p * q, P * P)
        table.append(
            list(
                map(
                    str,
                    [
                        p,
                        q,
                        p * q - 1,
                        wins[0],
                        wins[-1],
                        len(wins),
                        z,
                        "%.12f" % (-math.log1p(-1 / (P * P)) / 2),
                    ],
                )
            )
        )
    print("exact pairs", stop - 1, "sizes", sizes, "support checks", choices)
    return table


def pack(m, d):
    return [
        a
        for a in product(*(range(1 + d // s) for s in m))
        if sum(s * k for s, k in zip(m, a)) <= d
    ]


def price(m, d, scores):
    # Construct a target from an exposed packing face. Then check both sides
    # of the KL bound exactly using the probabilities before taking logs.
    C = pack(m, d)

    def value(a):
        return sum(c * k * s for c, k, s in zip(scores, a, m))

    top = max(map(value, C))
    act = [a for a in C if value(a) == top]
    mass = sum(range(1, len(act) + 1))
    v = [F(i, mass) for i in range(1, len(act) + 1)]
    x = [sum(t * F(a[i] * s, d) for t, a in zip(v, act)) for i, s in enumerate(m)]
    if min(x) == 0:
        return None
    w = [t * c * F(d, top) for t, c in zip(x, scores)]
    assert sum(w) == 1 and all(
        sum(F(s * k, d) * u / t for s, k, u, t in zip(m, a, w, x)) <= 1 for a in C
    )
    lam = [[b * F(2 * j, s * (s + 1)) for j in range(1, s + 1)] for b, s in zip(w, m)]
    # Compute each active density, including its zero slots and the probability of every bin.
    avg = [[F(0)] * s for s in m]
    charge = Counter()
    for t, a in zip(v, act):
        rho = []
        for i, k in enumerate(a):
            for j, b in enumerate(lam[i]):
                r = m[i] * b / (d * x[i])
                avg[i][j] += t * k * r
                rho.extend([r] * k)
                charge[d * r] += t * k * r
        rho.extend([F(0)] * (d - len(rho)))
        assert sum(rho) == 1 and len(rho) == d
    assert avg == lam
    # Likelihood-ratio histograms match before applying the logarithm.
    required = Counter()
    for i, s in enumerate(m):
        for b in lam[i]:
            required[s * b / x[i]] += b
    assert required == charge
    return len(act), sum(x) < 1


def checks():
    tally = Counter()
    for m in [(2, 3), (2, 3, 4), (3, 4, 5), (2, 3, 5, 7), (1, 2, 4)]:
        for d in range(max(m), min(19, 4 * max(m) + 1)):
            for scores in product([1, 2, 3], repeat=len(m)):
                v = price(m, d, scores)
                if v is not None:
                    k, slack = v
                    tally["cases"] += 1
                    tally["slack"] += int(slack)
                    tally["multi"] += int(k > 1)
    assert optimum(2, 3, 4) == (F(1), F(1, 2))
    assert price((2, 3), 4, (3, 4)) == (2, True)
    print("multi-block tilts", dict(tally))


if __name__ == "__main__":
    table = sweep()
    checks()
    fname = home / "Entropy-pairs.csv"
    if "--save" in sys.argv:
        with fname.open("w", encoding="utf-8", newline="") as h:
            csv.writer(h, lineterminator="\n").writerows(table)
    with fname.open(encoding="utf-8") as h:
        assert table == list(csv.reader(h))
