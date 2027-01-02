"""Photon-cutoff and exact central binomial checks. Python standard library.
No quantum-capacity result or high-precision packages are needed.
"""

from math import comb, sqrt, log
from fractions import Fraction as F
from statistics import NormalDist

if not __debug__:
    raise RuntimeError("enable assertions")


def twirl_cmp(n, u, v, B, k=None):
    # Exact sign of chi-1/B from the binomial numerators.
    # The transmission is u/v. This includes equality at the threshold.
    k = k or (n + 1) // 2
    powers = [comb(n, i) * u**i * (v - u) ** (n - i) for i in range(n + 1)]
    Z = v**n
    P = sum(powers[k:])
    R = sum(powers[n + 1 - k :])
    assert sum(powers) == Z
    U = P * R
    V = (Z - P) * (Z - R)
    T = B * B * (U - V) - Z**2
    if T < 0:
        return -1
    H = T * T - 4 * B * B * Z * Z * V
    return (H > 0) - (H < 0)


def stable_cmp(n, u, v, B):
    D = (B - 1) * u**n - (B + 1) * (v - u) ** n
    return (D > 0) - (D < 0)


def gain(r, n):
    d = F(13, 20)
    p = 1 / (1 + r)
    q = r * p * p
    k = 4 * p * q * d**n / (p * (d**n + (1 - d) ** n) + q)
    return (F(3, 4) * k - 2 * r) / 4


def compare_angles(P, R, D):
    # Numerically check strict centrality when angular gaps are not tiny.
    return (sqrt(P * R) - sqrt((D - P) * (D - R))) / D


def finite():
    hits = 0
    checks = 0
    for n in range(1, 44):
        for u, v in [(6, 10), (51, 100), (2, 3), (4, 5), (7, 13)]:
            a = [comb(n, j) * u**j * (v - u) ** (n - j) for j in range(n + 1)]
            D = v**n
            prev = -1.0
            for k in range(1, (n + 1) // 2 + 1):
                P, R = sum(a[k:]), sum(a[n + 1 - k :])
                g = compare_angles(P, R, D)
                assert g >= prev - 3.0e-14
                prev = g
                hits += 1
                for B in (2, 3, 5, 8):
                    s = twirl_cmp(n, u, v, B, k)
                    if abs(g - 1 / B) > 1e-10:
                        assert s * (g - 1 / B) > 0
                    t = twirl_cmp(n, u, v, B)
                    assert s <= t
                    if t > 0:
                        assert stable_cmp(n, u, v, B) > 0
                    checks += 1
    print("central comparisons", hits, "rational threshold tests", checks)


def minimal(rule, u, v, B):
    lo = 0
    hi = 1
    while rule(hi, u, v, B) <= 0:
        lo = hi
        hi *= 2
    while hi - lo > 1:
        m = (hi + lo) // 2
        if rule(m, u, v, B) > 0:
            hi = m
        else:
            lo = m
    assert rule(hi, u, v, B) > 0 and (hi == 1 or rule(hi - 1, u, v, B) <= 0)
    return hi


def main():
    a = gain(F(1, 50), 2)
    b = gain(F(1, 42), 4)
    assert a > F(78, 100000) and b > F(21, 10000)
    print("gains at 65 percent", a, float(a), b, float(b))
    print(
        "B=3, transmission, stable threshold / exact cutoff, random threshold / exact cutoff"
    )
    z = NormalDist().inv_cdf(2 / 3)
    for u, v in [
        (3, 4),
        (2, 3),
        (13, 20),
        (3, 5),
        (11, 20),
        (21, 40),
        (13, 25),
        (51, 100),
        (101, 200),
    ]:
        e = u / v - 0.5
        so = minimal(stable_cmp, u, v, 3)
        ro = minimal(twirl_cmp, u, v, 3)
        print(f"{u/v:.3f} {log(2)/(4*e):.3f} {so} {z*z/(4*e**2):.3f} {ro}")
        assert ro >= so
        if (u, v) == (2, 3):
            assert stable_cmp(1, 2, 3, 3) == 0 and so == 2
    finite()
    print("OK")


if __name__ == "__main__":
    main()
