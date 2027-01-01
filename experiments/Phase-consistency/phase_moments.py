"""Rational checks for the narrow transition in phase moments.

Python 3.10+, standard library only. See Phase-moments.md. The continuous
argument is a proof in the note. This script independently checks the
signed extension on the bit cube, its spectrum formula, and all constants
in the high-order test. Use --save to write the accompanying table.
"""

import csv
import sys
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations
from functools import lru_cache


@lru_cache(maxsize=None)
def fall(x, k):
    assert k >= 0
    y = F(1)
    for j in range(k):
        y *= x - j
    return y


def choose(x, k):
    return fall(x, k) / factorial(k)


@lru_cache(maxsize=None)
def mu(m, k):
    return fall(F(m, 2), k) / fall(m, k)


def weights(m):
    # ONE layer weight for the whole layer with b positive signs.
    r = m // 2
    h = F(m, 2)
    assert m == 2 * r + 1
    return [choose(h, b) * choose(h, m - b) for b in range(m + 1)]


def ordinary(m):
    return [F(int(abs(2 * b - m) == 1), 2) for b in range(m + 1)]


def real_spectrum(m):
    # Incidence filtration on r-subsets. Verify both expressions for the
    # eigenvalue and the trace identity with the standard multiplicities.
    r = m // 2
    h = F(m, 2)
    eigen = []
    for j in range(r + 1):
        diff = sum((-1) ** (j - i) * comb(j, i) * mu(m, r + j - i) for i in range(j + 1))
        l = choose(h - j, r - j) * diff
        f = choose(h - j, r - j) * fall(h, r) * fall(m - h, j) / fall(m, r + j)
        assert f == l and l > 0
        eigen.append(l)
    trace = sum(t * (comb(m, j) - (comb(m, j - 1) if j else 0)) for j, t in enumerate(eigen))
    assert trace == comb(m, r) * mu(m, r)
    return eigen


def direct(m):
    # Exact Gram action on one particular j-set for each j. Permuting the
    # coordinates covers all j-sets. Enumerate actual subsets.
    r = m // 2
    h = F(m, 2)
    A = frozenset(range(r))
    sets = list(map(frozenset, combinations(range(m), r)))
    for j in range(r + 1):
        for i in range(j + 1):
            J = frozenset(list(range(i)) + list(range(r, r + j - i)))
            assert len(J) == j and len(A & J) == i
            v = sum(mu(m, len(B | A)) for B in sets if J <= B)
            assert v == choose(h - j, r - j) * mu(m, r + j - i)


def half_step(m, p):
    # On the latent signs, evaluate the cross moment of i T U and V
    # at pi/2. For odd m, cos(pi T/2)=0 and sin(pi T/2)=±1.
    def g(j):
        S = 2 * j - m
        return S if S % 4 == 1 else -S

    return sum(a * g(j) for j, a in enumerate(p))


def cube(m):
    r = m // 2
    t = weights(m)
    z = ordinary(m)
    assert sum(t) == 1 and t == t[::-1] and min(t) < 0
    for j in range(m + 1):
        assert sum(t[k] * F(comb(k, j), comb(m, j)) for k in range(j, m + 1)) == mu(m, j)
    assert all(sum(t[k] * (2 * k - m) ** j for k in range(m + 1)) == 0 for j in range(1, m))
    assert min(fall(F(m, 2), i) * fall(F(m, 2), r + 1 - i) for i in range(r + 2)) > 0
    C = F(factorial(m), 4**r * factorial(r) ** 2)
    assert half_step(m, t) == C > 1
    assert half_step(m, z) == 1
    mixed = [(a + 9 * b) / 10 for a, b in zip(t, z)]
    E = sum(v * (2 * k - m) ** 2 for k, v in enumerate(mixed))
    assert E == F(9, 10)
    speed = half_step(m, mixed)
    assert speed == (C + 9) / 10 and E - speed**2 < 0
    rho = (E - m) / (m * (m - 1))
    assert rho == (-1 + F(9, 10 * m)) / (m - 1)
    if m <= 13:
        direct(m)
    ev = real_spectrum(m)
    return [m, r, r + 1, str(C), str(speed), str(E - speed**2), str(min(ev)), str(rho)]


def parameters():
    # t=ell/sqrt(m), eps<=h/m for m>=9. All occurrences of
    # pi in this rational audit use 3<pi<22/7.
    ell = F(1, 10**4)
    h = F(1, 10**16)
    p0 = F(17, 40)
    mx = ell / 3
    assert (1 - p0) / p0 / (1 - mx) ** 2 < 2  # 1-kappa < t^2
    reg = 3200 * 18 * (F(4, 5) * ell**2 + 3 * h) + 2 * (2 * ell**2 + h)
    assert reg < F(461, 10**6)
    assert 6 * h / ell**2 < F(1, 4000) ** 2
    assert 4 * mx + 2 * h / (3 * ell) < F(14, 100000)
    # Full group count already absorbed in reg.
    end = 2 * (reg + 8 * (F(1, 4000) + F(14, 100000)) + F(1, 10**9))
    assert end < F(8, 1000)
    top = (F(19, 20) + 6 * ell) ** 2 + h * (3 + 4 / (3 * ell))
    assert top < F(951, 1000) ** 2
    a = 1 + F(1, 10**6)
    b = 1 + F(2, 10**6)
    assert a < b and F(951, 1000) ** 2 + F(1, 10**6) < F(952, 1000) ** 2
    # If the endpoint is <= -.992 and the start is 1, the angles of F/b
    # differ by at least pi-.133. But the angular bound is .952 pi.
    for value, radius in [(1, F(3, 1000)), (F(992, 1000), F(13, 100))]:
        assert value**2 * (1 + radius**2) > b**2
    assert 3 * (1 - F(952, 1000)) > F(133, 1000)
    print("upper bounds on second moment and endpoint", float(top), float(end))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parameters()
    rows = [cube(m) for m in list(range(9, 66, 2)) + [101, 201]]
    print("sizes checked", len(rows), "first row", rows[0])
    if "--save" in sys.argv:
        with open("Phase-moments.csv", "w", encoding="ascii", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(
                "m last_pass first_fail latent_slope_zero latent_slope_mixed latent_determinant min_r_subset_eigenvalue rho".split()
            )
            w.writerows(rows)
