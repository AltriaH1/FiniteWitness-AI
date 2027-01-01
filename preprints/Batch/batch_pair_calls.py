"""Ideal readout risk for the 947-position pair at delta=2^-512.

The full relative difference on the shared tail is below 2^-42.
Apply the likelihood envelope after accounting separately for the gap.
No powers of tiny probabilities are represented by machine floats in
the proof. The normalized upper and lower endpoints are independently
checked by an outward-rounded affinity bound.
"""

from fractions import Fraction as F
from math import isqrt
from batch_records import M, n, g, tail, make
from batch_calls import gaussian_tail, I, S


def grid(r):
    return I(r.numerator) / r.denominator


def mix():
    delta = F(1, 2**512)
    P, Q = make(tail(), delta)
    # P and Q are count weights of total M.
    unit = 2**1024
    total = 0
    aff = 0
    for i, (p, q) in enumerate(zip(P, Q)):
        x = q / p - 1
        if i == 0 or i >= g:
            assert abs(x) < F(1, 2**42)
        else:
            assert x + 1 == F(1, 8**n)
        total += int(unit * p * x * x / M)
        aff += isqrt(int(p * q * unit**2 / M**2))
    lo = F(total, unit)
    hi = F(total + n + 1, unit)
    tail3 = (3 * n) ** 3 * sum(P[1:g]) / M
    # Off the gap |X|^3 <= 2^-42 X^2. Add a full extra gap mass.
    w = F(1, 2**42) + (tail3 + sum(P[1:g]) / M) / lo
    assert 0 < lo < hi < F(1, 10**30) and w < F(1, 10**10)
    A = (1 - 4 * grid(w) - grid(hi)).sqrt()
    B = (1 + 4 * grid(w)).sqrt()
    # The same bracket on N times the second moment as in the sensor file.
    a = int(F(108221736, 10**7) / hi)
    b = -(-F(108221741, 10**7) // lo)
    z = grid(a * hi).sqrt()
    y = grid(b * lo).sqrt()
    err = 16 * grid(w) / (grid(a * lo).sqrt() * A * A * A)
    assert 20 * (gaussian_tail(z * (I(1) / 2 + 2 * grid(w)) / A) - err).lo > S
    assert 20 * (gaussian_tail(y * (I(1) / 2 - 2 * grid(w)) / B) + err).hi <= S

    def power(base, N, up):
        value = unit
        bias = unit - 1 if up else 0
        while N:
            if N % 2:
                value = (value * base + bias) // unit
            base = (base * base + bias) // unit
            N //= 2
        return value

    assert power(aff, 2 * (a // 2), False) * 100 > 19 * unit
    assert power(aff + n + 1, 3 * b, True) * 20 < unit
    print("Chi-square", float(lo), "upper remainder ratio", float(w))
    print("First successful call number between", a + 1, "and", b)
    return a + 1, b


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    mix()
