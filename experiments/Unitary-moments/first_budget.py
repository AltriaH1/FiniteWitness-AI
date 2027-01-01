"""Strict separation at the smallest budget. Standard library only.
All acceptance decisions use fractions and integers. Decimal display only.
Run with --save to record the Bernstein and spectral certificates.
"""

from fractions import Fraction as F
from math import factorial, comb, isqrt
from pathlib import Path
import csv, sys


def atan(x):
    assert 0 < x < 1
    p = sum((-1) ** j * x ** (2 * j + 1) / (2 * j + 1) for j in range(14))
    return p, p + x**29 / 29


a, b = atan(F(1, 5))
c, d = atan(F(1, 239))
# Machin's formula. Remainders from alternating series.
pi = F("3.141592653589793")
pi_err = F(1, 10**15)
assert pi < 16 * a - 4 * d < 16 * b - 4 * c < pi + pi_err
assert F(11, 7) * 2 > pi + pi_err


def trig(k, sin=True):
    if k % 2 != int(sin):
        return F(0)
    return F((-1) ** (k // 2), factorial(k))


def expand_intercept(s, p, l, m, shift):
    # Lower bound for h^2 - l*L - m*(x-shift*pi) - .0035.
    assert m * shift > 0
    limit = F(11, 7)
    err = F(1, 10**6)
    # Each of the four Taylor polynomials uses terms through degree 12.
    assert (1 + 2 * abs(l) + 4 * (1 + abs(l))) * limit**13 / factorial(13) < err
    coeff = []
    for k in range(13):
        S = trig(k)
        C = trig(k, False)
        v = -s * S + 2 * s * l * C - 2 * p * ((1 + s * l) * C + (l - s) * S) / 2**k
        if k == 0:
            v += 2 - F("0.0035") + m * shift * pi - err
        if k == 1:
            v -= m
        coeff.append(v)
    return coeff


def bernstein(poly, L, H):
    # Taylor shift x=L+(H-L)y, then monomials to Bernstein basis.
    # c_k y^k contributes c_k choose(i,k)/choose(n,k) to coefficient i.
    n = len(poly) - 1
    coeff = [
        sum(poly[j] * comb(j, k) * L ** (j - k) for j in range(k, n + 1)) * (H - L) ** k
        for k in range(n + 1)
    ]
    return [
        sum(coeff[k] * F(comb(i, k), comb(n, k)) for k in range(i + 1)) for i in range(n + 1)
    ]


def leaves(poly, L, H, depth=0):
    cert = bernstein(poly, L, H)
    if min(cert) > 0:
        yield L, H, depth, min(cert)
        return
    assert depth < 14
    mid = (L + H) / 2
    yield from leaves(poly, L, mid, depth + 1)
    yield from leaves(poly, mid, H, depth + 1)


def lower():
    rows = []
    for d, l, up, down in [
        (2, F("0.072"), F("0.109"), F("0.09")),
        (3, F("-0.024"), F("0.06"), F("0.06")),
    ]:
        # Width <= 3+6*l^2, times 8/2 for the trace witness.
        assert 12 + 24 * l * l < F(97, 8)
        f = d * F(11, 25) % 1
        for slope, shift in [(up, f / (4 * d)), (-down, (f - 1) / (4 * d))]:
            for p in (-1, 1):
                for s in (-1, 1):
                    terms = expand_intercept(s, p, l, slope, shift)
                    nodes = list(leaves(terms, -F(11, 7), F(11, 7)))
                    assert nodes[0][0] == -F(11, 7) and nodes[-1][1] == F(11, 7)
                    assert all(x[1] == y[0] for x, y in zip(nodes, nodes[1:]))
                    for L, H, n, v in nodes:
                        rows.append([d, l, slope, shift, p, s, L, H, n, v])
    lo = 4 * F("0.0035") / F(97, 8)
    assert lo > F("0.00115")
    print("lower", lo, "on", len(rows), "subintervals, max depth", max(r[-2] for r in rows))
    print("smallest Bernstein coefficient", float(min(r[-1] for r in rows)))
    return rows


def unit(c, j):
    # Approximation to exp(i*(c*pi+j*pi/2)). Each component error < 10^-13.
    t = c * pi
    assert abs(t) <= F(1, 2)
    assert abs(c) * pi_err + abs(t) ** 17 / factorial(17) < F(1, 10**13)
    u = sum(trig(n, False) * t**n for n in range(17))
    v = sum(trig(n) * t**n for n in range(17))
    for _ in range(j % 4):
        u, v = -v, u
    return u, v


def symbol(delta, j):
    # Real and imaginary parts of sqrt(2) M_delta, and |M_delta|^2.
    angle = F(11, 100)
    u, v = unit(-delta, 0)
    h, k = unit(angle + delta, j)
    _, b = unit(angle + 2 * delta, j)
    return u - k, v + h, 1 - b


def error_box(x):
    # The coefficients in any difference sum to at most 4 in absolute
    # value. Round outwards after including Taylor and angle errors.
    scale = 10**11
    z = abs(x) * scale
    n = z.numerator // z.denominator
    return max(F(0), F(n - 1, scale)), F(n + 2, scale)


def upper():
    q = F(15, 16)
    p = F(89, 250)
    assert (F(1, 3) - F(11, 25)) / 8 == -F(1, 75)
    assert (F(1, 2) - F(11, 25)) / 8 == F(3, 400)
    cert = []
    for j in range(4):
        m = symbol(0, j)
        a = symbol(-F(1, 75), j)
        b = symbol(F(3, 400), j)
        ((u, U), (v, V), (x, X)) = [
            error_box(t - p * l - (1 - p) * r) for t, l, r in zip(m, a, b)
        ]
        y = (u * u + v * v) / 2
        Y = (U * U + V * V) / 2
        h = q * q * x * x + 4 * q * (1 - q) * y
        f = F(isqrt((h.numerator * 10**28) // h.denominator), 10**14)
        assert f > 0 and f * f <= h
        diag0 = 2 * q * Y / f
        diag1 = (q * X * X + 2 * (1 - q) * Y) / f
        cert.append([j, x, X, y, Y, f, diag0, diag1])
    tops = [sum(z[t] for z in cert) / 4 for t in (6, 7)]
    print("upper diagonal bounds", *[float(t) for t in tops])
    assert max(tops) < F("0.00112")
    return cert


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    A = lower()
    B = upper()
    if "--save" in sys.argv:
        for name, rows, header in [
            (
                "Three-lower.csv",
                A,
                "d lambda slope shift_in_pi p s left right depth smallest_coefficient",
            ),
            (
                "Three-upper.csv",
                B,
                "mode abs_x_low abs_x_high abs_y_sq_low abs_y_sq_high f_low diag0_high diag1_high",
            ),
        ]:
            with open(Path(__file__).with_name(name), "w", encoding="utf8", newline="") as f:
                w = csv.writer(f, lineterminator="\n")
                w.writerow(header.split())
                w.writerows(rows)
    print("Certified 0.00112 < 0.00115")


if __name__ == "__main__":
    main()
