"""Independent integer check of the icosahedral bound and the measurement schedule.
Uses only the 40 seed entries and their scale from icosa_certificate.py.
Standard library, Python 3.10+. Run --save to write the table, otherwise compare it.
"""

import sys, csv
from itertools import product, permutations
from fractions import Fraction as F
from math import isqrt, ceil, log, log1p, sqrt
from pathlib import Path
from icosa_certificate import orbit, scale


def conference():
    # Coordinates a+b phi, phi=(1+sqrt(5))/2. Use phi^2=1+phi.
    def dot(x, y):
        return (
            sum(a * c + b * d for (a, b), (c, d) in zip(x, y)),
            sum(a * d + b * c + b * d for (a, b), (c, d) in zip(x, y)),
        )

    X = []
    for u in range(3):
        for s in (1, -1):
            v = [(1, 0), (0, s), (0, 0)]
            X.append(v[-u:] + v[:-u])
    C = [[dot(x, y)[1] if i != j else 0 for j, y in enumerate(X)] for i, x in enumerate(X)]
    for i, x in enumerate(X):
        for j, y in enumerate(X):
            assert dot(x, y) == ((2, 1) if i == j else (0, C[i][j]))
    return C


def full_form(C):
    L = sorted(
        t for t in product((-1, 0, 1), repeat=6) if t.count(-1) == 1 and t.count(1) == 2
    )
    H = {}
    # Find all signed actions instead of fixing the sign at any vertex.
    actions = 0
    for p in permutations(range(6)):
        for s in product((-1, 1), repeat=6):
            if any(s[i] * s[j] * C[i][j] != C[p[i]][p[j]] for i in range(6) for j in range(i)):
                continue
            actions += 1
            R = [tuple(r[k] for k in p) for r in L]
            for i, j, w in orbit:
                x, y = R[i], R[j]
                for a, b, c in zip(x, y, s):
                    if (a - b) % 2:
                        w *= c
                assert H.get((x, y), w) == w
                H[x, y] = H[y, x] = w
    assert len(H) == 3600 and actions == 120
    coeff = {}
    for (x, y), w in H.items():
        v = tuple(a - b for a, b in zip(x, y))
        coeff[v] = coeff.get(v, 0) + w
    for v, w in coeff.items():
        if all(z == 0 for z in v):
            assert w == 12 * scale
        elif sum(abs(j) for j in v) == 2:
            assert w == -C[v.index(1)][v.index(-1)] * scale
        else:
            assert w == 0
    assert len([w for w in coeff.values() if w]) == 31
    return [[H[x, y] for y in L] for x in L]


def poly(H):
    # Each factor has no negative root by its alternating signs.
    # Check the entire annihilating polynomial, with all computations integral.
    Fcts = [
        [1, 0],
        [1, -105426, 1941915933],
        [1, -103116, 2915860032, -21786649827552],
        [
            1,
            -169562,
            10003196075,
            -232971095065468,
            1666866695295103303,
            -2096576175190312824138,
            610799992158411506764269,
        ],
    ]
    m = len(H)
    E = [[int(i == j) for j in range(m)] for i in range(m)]
    assert all(H[i][j] == H[j][i] for i in range(m) for j in range(m))
    for coeff in Fcts:
        B = E
        for k, t in enumerate(coeff[1:], 1):
            assert t * (-1) ** k >= 0
            U = list(zip(*E))
            E = [
                [sum(x * y for x, y in zip(row, col)) + t * B[i][j] for j, col in enumerate(U)]
                for i, row in enumerate(H)
            ]
        assert coeff[0] == 1
    assert all(not any(x) for x in E)
    print("signed actions 120; integral annihilator degree", sum(len(x) - 1 for x in Fcts))


def shot(d, denom):
    # Prove threshold n by rational bounds for 1/2−1/sqrt(5).
    scale0 = 10**25
    s = isqrt(5 * scale0**2)
    lo = (F(1, 2) - F(scale0, s)) / d
    hi = (F(1, 2) - F(scale0, s + 1)) / d
    n = ceil(log(1 / denom) / log1p(-float(lo)))
    assert (1 - lo) ** n <= F(1, denom) < (1 - hi) ** (n - 1)
    return n


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    poly(full_form(conference()))
    seq = [0, 1, 3, 8, 12, 18]
    assert sorted((x - y) % 31 for x in seq for y in seq if x != y) == list(range(1, 31))
    cases = [1, 3, 5, 7, 9, 11, 15, 19, 31, 51, 99]
    table = [
        ["odd_uniform_size", "loss", "diamond", "calls_both_5pct", "calls_zero_miss_5pct"]
    ]
    for d in cases:
        t = (0.5 - 1 / sqrt(5)) / d
        table.append(
            [str(d), "%.11g" % t, "%.11g" % (2 * t), str(shot(d, 19)), str(shot(d, 20))]
        )
    path = Path(__file__).resolve().with_name("Icosa-calls.csv")
    if "--save" in sys.argv:
        with path.open("w", encoding="utf-8", newline="") as out:
            csv.writer(out, lineterminator="\n").writerows(table)
    with path.open(encoding="utf-8") as h:
        assert list(csv.reader(h)) == table
    print("all 30 directed differences; exact thresholds", 2 * len(cases))
    print(table[2])
