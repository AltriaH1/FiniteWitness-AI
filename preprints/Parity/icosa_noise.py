"""Certified minimax sample counts under diamond uncertainty on both sides.
No external libraries. Probabilities are bracketed by outward integer rounding
of the binomial recurrence, starting at a mode. Rates a,b are half-diamond radii.
"""

from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import csv, sys

unit = 10**45
root_scale = 10**25
root = isqrt(5 * root_scale**2)


def weights(n, p):
    a = p.numerator
    b = p.denominator - a
    assert 0 <= a and b > 0
    if a == 0:
        return {0: unit}, {0: unit}
    k = ((n + 1) * a) // (a + b)
    low = {k: unit}
    high = {k: unit}

    def step(i, j, x, y):
        assert 0 < x <= y
        low[j] = low[i] * x // y
        high[j] = (high[i] * x + y - 1) // y

    for i in range(k, 0, -1):
        step(i, i - 1, i * b, (n + 1 - i) * a)
    for i in range(k, n):
        step(i, i + 1, (n - i) * a, (i + 1) * b)
    return low, high


def value(A, B, U, V):
    # For fixed k, randomize the decision when the count is exactly k.
    # The two error curves cross once, even if rounded weights have zeros.
    ta = sum(A.values())
    tb = 0
    for k in range(max(max(A), max(B)) + 1):
        a = A.get(k, 0)
        b = B.get(k, 0)
        ta -= a
        tb += b
        if ta * V <= tb * U:
            if not (a or b):
                return F(ta, U), k, F(0)
            theta = F(tb * U - ta * V, a * V + b * U)
            assert 0 <= theta <= 1
            return (ta + theta * a) / U, k, theta
    raise ArithmeticError


def bound(n, p, q, upper):
    L, H = weights(n, p)
    J, K = weights(n, q)
    if upper:
        return value(H, K, sum(L.values()), sum(J.values()))
    return value(L, J, sum(H.values()), sum(K.values()))


def sample(d, b, a, risk=F(1, 20)):
    assert d % 2 == 1
    lo = (F(1, 2) - F(root_scale, root)) / d - a
    hi = (F(1, 2) - F(root_scale, root + 1)) / d - a
    if b >= hi:
        return None
    assert b < lo
    L = 0
    R = 1
    while bound(R, b, lo, True)[0] > risk:
        R *= 2
    while L + 1 < R:
        m = (R + L) // 2
        if bound(m, b, lo, True)[0] <= risk:
            R = m
        else:
            L = m
    before = bound(R - 1, b, hi, False)[0]
    after, k, theta = bound(R, b, lo, True)
    assert before > risk >= after
    z = 10**12
    # An outward certificate for the short, published decimal decision rule.
    v = F(round(theta * z), z)
    X, Y = weights(R, b)
    U, V = weights(R, lo)
    aa = (sum(t for j, t in Y.items() if j > k) + v * Y.get(k, 0)) / sum(X.values())
    bb = (sum(t for j, t in V.items() if j < k) + (1 - v) * V.get(k, 0)) / sum(U.values())
    assert max(aa, bb) <= risk
    return R, k, "%.12f" % float(v), "%.12f" % float(before), "%.12f" % float(after)


def small():
    from math import comb

    for n in range(1, 24):
        for p, q in [
            (F(0), F(1, 5)),
            (F(1, 7), F(2, 5)),
            (F(4, 9), F(8, 9)),
            (F(1, 2), F(2, 3)),
        ]:

            def pmf(p):
                return {j: comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(n + 1)}

            exact = value(pmf(p), pmf(q), F(1), F(1))[0]
            assert bound(n, p, q, False)[0] <= exact <= bound(n, p, q, True)[0]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    small()
    table = [
        [
            "uniform_d",
            "b",
            "a",
            "calls",
            "threshold",
            "probability_second_at_tie",
            "lower_previous",
            "upper_current",
        ]
    ]
    cases = [
        (3, 0, 0),
        (3, 10, 0),
        (3, 25, 0),
        (3, 50, 0),
        (3, 100, 0),
        (3, 125, 0),
        (3, 0, 25),
        (3, 25, 25),
        (3, 50, 50),
        (3, 100, 25),
        (3, 90, 90),
        (5, 10, 10),
        (9, 5, 5),
    ]
    for d, b, a in cases:
        b = F(b, 10000)
        a = F(a, 10000)
        R = sample(d, b, a)
        if R is None:
            R = ["overlap"] + [""] * 4
        table.append(list(map(str, [d, b, a, *R])))
    print("exact small laws", 4 * 23, "noise cases", len(cases))
    print(*table[1:7], sep="\n")
    path = Path(__file__).resolve().with_name("Icosa-noise.csv")
    if "--save" in sys.argv:
        with path.open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(table)
    with path.open(encoding="utf-8") as f:
        assert list(csv.reader(f)) == table
