"""Exact finite checks for color collisions. Only the standard library is used."""

from fractions import Fraction as F
from functools import lru_cache
from math import factorial


@lru_cache(None)
def law(x, r, u):
    # Each remaining interval of possible cut values is moved to its left endpoint.
    if r == 1 or u == 0:
        return {(0,) * len(x): F(1)}
    pts = sorted(set((F(0), u, *x)))
    result = {}
    for a, b in zip(pts, pts[1:]):
        for C, w in law(tuple(min(t, a) for t in x), r - 1, a).items():
            D = tuple(0 if t > a else 1 + c for t, c in zip(x, C))
            result[D] = result.get(D, 0) + w * (b - a) / u
    assert sum(result.values()) == 1 and min(result.values()) > 0
    assert all(max(c) < r for c in result)
    return result


def recursive():
    for r in range(2, 9):
        x = tuple(F(t, 10) for t in range(11))
        A = law(x, r, F(1))
        err = max(
            y * sum(w for c, w in A.items() if c[i] == c[j]) - v
            for i, v in enumerate(x)
            for j, y in enumerate(x)
        )
        assert err <= F(1, 2**r)
        print("levels", r, "colorings", len(A), "largest excess", err, "bound", F(1, 2**r))


def pairing(i, J, offset):
    out, pos = divmod(i + offset, 2 * J)
    return (out, pos % J)


def below_exp(t):
    # Taylor through odd order, lower bound at -t <= 0 by the remainder sign.
    return sum((-t) ** n / factorial(n) for n in range(26))


def paired():
    h = F(4, 5)
    p = [F(a, 100) for a in [40, 37, 16, 7]]
    knots = [F(1), *(q / 2 for q in p), F(0)]
    assert sum(p) == 1
    for m, v in enumerate(knots):
        exact = sum(
            q * F(sum(pairing(0, J, a) == pairing(m, J, a) for a in range(2 * J)), 2 * J)
            for J, q in enumerate(p, 1)
        )
        assert exact == v
    for r in range(5, 101):
        N = 2 * r - 8
        for J in range(1, 5):
            for offset in range(2 * J):
                count = len(set(pairing(i, J, offset) for i in range(N)))
                assert count <= N // 2 + J <= r
    # Lines between consecutive knots lie below tangents to exp(-t).
    for j, a in enumerate([0, F(8, 5), F(2), F(14, 5), F(16, 5)]):
        for k in [j, j + 1]:
            assert 1 + a - k * h >= 0
            assert knots[k] <= below_exp(a) * (1 + a - k * h)
    print("exact knots", *[str(a) for a in knots])
    print("all tangent certificates and color budgets through 100 passed")


if __name__ == "__main__":
    recursive()
    paired()
