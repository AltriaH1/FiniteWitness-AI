"""Faint-source table using exact integers. Standard library.
The normal quantile only seeds the search. Check both sides of each
crossing using an exact summation tree, including the even threshold.
"""

from math import comb, log
from statistics import NormalDist
from functools import lru_cache
from replies_cutoff import twirl_cmp

if not __debug__:
    raise RuntimeError("enable assertions")


@lru_cache(maxsize=160)
def terms(n, u, v):
    """Two central binomial tail numerators and their denominator."""

    def block(a, b):
        # P/Q = p[b]/p[a]. T/Q = sum(p[a:b])/p[a].
        if b == a + 1:
            p = (n - a) * u
            q = (a + 1) * (v - u)
            return p, q, q
        m = (a + b) // 2
        p, q, t = block(a, m)
        x, y, z = block(m, b)
        return p * x, q * y, t * y + p * z

    k = (n + 1) // 2
    P, Q, T = block(k, n + 1)
    w = comb(n, k) * u**k * (v - u) ** (n - k)
    tail, remainder = divmod(T * w, Q)
    assert P == remainder == 0
    return tail, tail - (w if n % 2 == 0 else 0), v**n


def sign(n, u, v, d):
    # b=1/d. Compare (d+2) chi with d.
    A, C, M = terms(n, u, v)
    U = A * C
    V = (M - A) * (M - C)
    D = (d + 2) ** 2 * (U - V) - (d * M) ** 2
    if D < 0:
        return -1
    H = D**2 - 4 * (d * M * (d + 2)) ** 2 * V
    return (H > 0) - (H < 0)


def cross(cmp, guess):
    n = max(1, guess)
    while n > 1 and cmp(n - 1) > 0:
        n -= 1
    while cmp(n) <= 0:
        n += 1
    assert cmp(n) > 0 and (n == 1 or cmp(n - 1) <= 0)
    return n


def pair(u, v, d):
    chosen = cross(
        lambda n: u**n - (d + 1) * (v - u) ** n, int(log(1 + d) / log(u / (v - u))) + 1
    )
    z = NormalDist().inv_cdf((1 + d) / (2 + d))
    random = cross(lambda n: sign(n, u, v, d), round((z / (2 * u / v - 1)) ** 2))
    return chosen, random


def main():
    for u, v in [(51, 100), (13, 20), (2, 3)]:
        for n in range(1, 61):
            assert sign(n, u, v, 1) == twirl_cmp(n, u, v, 3)
            A, C, M = terms(n, u, v)
            for k, target in [((n + 1) // 2, A), (n + 1 - (n + 1) // 2, C)]:
                assert target == sum(
                    comb(n, i) * u**i * (v - u) ** (n - i) for i in range(k, n + 1)
                )
            assert M == v**n
    print("180 independent summation checks OK")
    print("transmission    b      stable    uniform")
    for u, v in [(13, 20), (51, 100)]:
        for d in [1, 10, 100, 10000, 1000000]:
            stable, uniform = pair(u, v, d)
            print(u / v, 1 / d, stable, uniform)
            assert uniform >= stable


if __name__ == "__main__":
    main()
