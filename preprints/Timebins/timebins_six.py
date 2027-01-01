"""Exact lower bound for a 36-output six-mode passive receiver.
Uses integers and rational endpoints, including all radicals. No libraries.
The printed floating decimals are for display only.
"""

from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")
# Each pair (a,b) stands for a + i sqrt(3) b. The norm is common to all rays.
seed = list(
    zip(
        [2277981075, -3568995495, -3186206210, 3111780018, 800931441, 484757089],
        [0, 3323909933, -1074925288, 1796587031, 1970852968, 1066774561],
    )
)
m = 6


def conj(z):
    return (z[0], -z[1])


def mul(z, w):
    return (z[0] * w[0] - 3 * z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def norm(z):
    return z[0] ** 2 + 3 * z[1] ** 2


def total(terms):
    a, b = zip(*terms)
    return sum(a), sum(b)


def inner(f, g):
    return total(mul(conj(a), b) for a, b in zip(f, g))


# Twice each complex sixth root. The phase ramp and cyclic shift separately
# give columns, so the frame remains exact even though the seed is rounded.
ph = [(2, 0), (1, 1), (-1, 1), (-2, 0), (-1, -1), (1, -1)]


def ray(shift, rate):
    return [mul(ph[(rate * i) % m], seed[(i - shift) % m]) for i in range(m)]


V = [ray(i, j) for i in range(m) for j in range(m)]
T = inner(V[0], V[0])[0]
assert T > 0 and all(inner(o, o) == (T, 0) for o in V)
for i in range(m):
    for j in range(m):
        z = total(mul(o[i], conj(o[j])) for o in V)
        assert z == (6 * T if i == j else 0, 0)


# Divide the conjugate of each ray by sqrt(6*T) for the physical isometry.
def overlaps(v):
    return sorted(Q(norm(inner(v, o)), T * T) for o in V)


xs = overlaps(V[0])
for o in V[1:]:
    assert overlaps(o) == xs
assert sum(xs) == 6 and xs[-1] == 1
err = max(abs(x - Q(1, 7)) for x in xs[:-1])
assert 0 < err < Q(6, 10**11)


def rt(q):
    n = 10**28
    x = isqrt(q.numerator * n * n // q.denominator)
    assert Q(x * x, n * n) <= q < Q((x + 1) ** 2, n * n)
    return Q(x, n), Q(x + 1, n)


dlo, dhi = [(x - 1) / m for x in rt(Q(71))]
vlo = rt(2 - dhi)[0] / 2
vhi = rt(2 - dlo)[1] / 2
lo = vlo / (1 - vlo)
hi = vhi / (1 - vhi)


def energy(t, d, mode):
    # Positive numerators and denominators, round explicitly only at the end.
    def f(x):
        return x * (1 + x) / (1 + d * x + x * x)

    if mode == "frame":
        es = sum(f(x) for x in xs) / (m * m)
    elif mode == "cap":
        es = (f(Q(1)) + m * m * f(Q(1, m))) / (m * (m + 1))
    else:
        raise ValueError(mode)
    return 4 * m * m * es - 2 * m / (1 - t * t)


def box(mode):
    l = energy(vhi, dhi, mode) / (1 + hi) ** 3
    h = energy(vlo, dlo, mode) / (1 + lo) ** 3
    assert 0 < l <= h and h - l < Q(1, 10**24)
    print(mode, float(l))
    return l, h


print("rows", len(V), "common squared norm", T)
print("maximum deviation from 1/7 off the diagonal", float(err))
print("critical squared visibility", float(lo))
f0, f1 = box("frame")
b0, b1 = box("cap")
assert Q(12051800682, 10**10) < f0 <= f1 < Q(12051800683, 10**10)
assert Q(12057510005, 10**10) < b0 <= b1 < Q(12057510006, 10**10)
assert Q(99952649, 10**8) < f0 / b1 <= f1 / b0 < Q(99952650, 10**8)
print("fraction of upper coefficient", float(f0 / b1))
print("All 1296 ordered overlaps checked. This is not an exact SIC.")
