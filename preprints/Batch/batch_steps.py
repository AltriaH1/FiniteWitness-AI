"""Exact certificates for four cost ranges when the largest-block probability varies.

Use Python 3.10 or newer with assertions enabled. Companion to
batch_ceiling.py and batch_extrema.py. No floating-point check enters.
"""

from fractions import Fraction as F
from math import prod
from batch_extrema import interpolate, check_marginals, starts, Y, n, t

A = 1 << 78
mass = 1 << n
adjacent = [
    85,
    92,
    97,
    103,
    108,
    113,
    118,
    122,
    127,
    131,
    135,
    140,
    144,
    148,
    152,
    155,
    159,
    163,
    167,
    171,
    175,
    178,
    182,
    186,
    189,
    193,
    196,
    200,
    203,
    207,
    210,
    214,
    217,
    221,
    224,
    227,
    231,
    234,
    238,
    241,
    244,
    247,
    251,
    254,
    257,
    261,
    264,
    267,
    270,
    274,
    277,
    280,
    283,
    287,
    290,
    293,
    296,
    299,
    302,
    306,
    309,
    312,
    315,
    318,
    321,
    324,
    328,
    331,
    334,
    337,
    340,
    343,
    346,
    349,
    352,
    355,
    359,
    362,
    365,
    368,
    371,
    374,
    377,
    380,
    383,
    386,
    389,
    392,
    395,
    398,
    401,
    404,
    407,
    410,
    413,
    416,
    420,
    423,
    426,
    429,
    432,
    435,
    438,
    441,
    444,
    447,
    450,
    453,
    456,
    459,
    462,
    465,
    468,
    471,
    474,
    477,
    480,
    483,
    486,
    489,
    492,
    495,
    498,
    501,
    504,
    507,
    510,
    513,
    516,
    519,
    522,
    525,
    528,
    531,
    534,
    537,
    540,
    543,
    546,
    549,
    552,
    555,
    558,
    561,
    564,
    567,
    570,
    573,
    576,
    579,
    582,
    585,
    588,
    591,
    594,
    597,
    600,
    603,
    606,
    609,
    612,
    615,
    618,
    621,
    624,
    627,
    630,
    633,
    636,
    639,
    642,
    645,
    648,
    651,
    655,
    658,
    661,
    664,
    667,
    670,
    673,
    676,
    679,
    682,
    685,
    689,
    692,
    695,
    698,
    701,
    704,
    707,
    710,
    714,
    717,
    720,
    723,
    726,
    729,
    733,
    736,
    739,
    742,
    745,
    749,
    752,
    755,
    758,
    762,
    765,
    768,
    771,
    775,
    778,
    781,
    785,
    788,
    791,
    795,
    798,
    802,
    805,
    809,
    812,
    815,
    819,
    822,
    826,
    830,
    833,
    837,
    840,
    844,
    848,
    851,
    855,
    859,
    863,
    867,
    871,
    875,
    879,
    883,
    887,
    891,
    896,
    900,
    905,
    909,
    914,
    919,
    925,
    931,
    937,
    945,
]
steps = [
    1,
    4,
    7,
    34,
    113,
    191,
    573,
    35,
    6596,
    13192,
    79152,
    204791,
    270121,
    270121,
    5323211,
    10646422,
    63878532,
    42124655,
    429545144,
    1667757327,
    5003271981,
    15616158301,
]
base = [78, n] + [i for k in adjacent for i in (k, k + 1)]


def score(i):
    return F(prod(j - i for j in base), prod(base))


def vertices():
    assert len(set(base)) == t and len(adjacent) == 255 and min(adjacent) > 78
    assert score(0) == 1 and all(score(i) > 0 for i in range(1, 78))
    assert all(score(i) <= 0 for i in range(78, n + 1))
    zero = interpolate([i for k in starts for i in (k, k + 1)] + [n], Y)
    high = zero[::-1]
    # Check the polynomial giving the maximal possible top mass.
    roots = [i for k in starts for i in (k + 1, k + 2)]
    h = lambda i: prod(j - i for j in roots)
    assert all(h(i) >= 0 for i in range(n + 1))
    assert h(0) > 0 and len(roots) == t
    assert sum(y * h(i) for i, y in enumerate(Y)) == high[0] * h(0)
    assert high[0] > 0 and all(high[i] == 0 for i in range(1, 78))
    assert zero[0] == 0 and not any(zero[:77])
    minimum = interpolate([0] + base, Y)
    cstar = minimum[0] / mass
    assert cstar == F(
        sum(y * prod(j - i for j in base) for i, y in enumerate(Y)), mass * prod(base)
    )
    assert F(1, mass) < cstar < high[0] / mass
    assert not any(minimum[1:78])
    # A second measure with the same prescribed moments. Only the
    # root at index 53 of the paired list moves for this construction.
    shifted = adjacent[:]
    assert shifted[53] == 287
    shifted[53] = 286
    gone = interpolate([1, 78, n] + [i for k in shifted for i in (k, k + 1)], Y)
    assert gone[0] == 0 and gone[1] > 0 and not any(gone[2:78])
    # Determine the two thresholds symbolically first.
    R = score(1)
    first = F(4, A - 4)
    second = F(1, A - 1)
    u = cstar / (1 + R * first)
    v = cstar / (1 + R * second)
    assert F(1, mass) < u < v < cstar
    assert (1 - u / cstar) * A > 1 and 0 < (1 - v / cstar) * A < 1
    # Lower endpoint of the thin interval. Surplus mass is placed at
    # count one and the other weights are solved by interpolation.
    atom = u * first * mass
    residual = [a * atom.denominator for a in Y]
    residual[1] -= atom.numerator
    lip = [x / atom.denominator for x in interpolate([0] + base, residual)]
    lip[1] += atom
    assert lip[0] == u * mass and lip[1] == first * lip[0]
    assert not any(lip[2:78])
    for x in [zero, high, minimum, gone, lip]:
        assert sum(x) == mass and min(x) == 0
        check_marginals(x)
    return u, v, cstar, high[0] / mass


def mandatory():
    # At total D<A the first two nonempty counts fill z units of A/3.
    # For z=1,2 the least possible a1 is 2,1 respectively. A larger
    # a1 makes the required ratio 2*a1/(3*a0) increase.
    low = []
    for z in [1, 2]:
        c = next(j for j in range(3) if (z * A - 2 * j) % 3 == 0)
        b = (z * A - 2 * c) // 3
        assert b > 0 and c == 3 - z
        low.append(F(2 * c, 3 * b))
    assert low == [F(4, A - 4), F(1, A - 1)] and low[1] < low[0]
    return low


def bundles(mid):
    target = F(2 * A, 3) if mid else F(A, 2)
    ratio = mandatory()[int(mid)]
    largest = 0
    for i in range(1, 78):
        s = 3**i
        # z units of the dimension A/3^i. One top block is 3^i
        # times 2^-i in units of size i, so take a multiple of 2^i.
        if i == 1 and mid:
            z = 2
        elif i <= 22:
            z = steps[i - 1]
        elif i == 77:
            z = (s + 1) // 2
        else:
            z = (s + 3) // 4
        a = 2 ** (78 - i)
        k, c = divmod(z * a, s)
        b = k * 2**i
        assert b > 0 and c > 0
        assert b * 3**i + 2**i * c == A * z
        w = F(A * z, s)
        assert w <= target + F(1, 2**40)
        cost = score(i) * F(c, k * s)
        if i == 1:
            assert cost == ratio * score(1)
        else:
            largest = max(largest, cost / (ratio * score(1)))
            assert 2 * cost <= ratio * score(1)
    print("Worst relative weighted filler use after index one", float(largest))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    u, v, p, maxp = vertices()
    # Print exact small bounds, not binary64 subtractions near the jump.
    print("Five positive-on-support laws and their marginals passed.")
    print("Critical reference mass in (4.15509728,4.15509729) * 10^-250")
    assert 415509728 < p * 10**258 < 415509729
    assert 165969009 < maxp * 10**257 < 165969011
    assert F(2528, 10000) < score(1) < F(2529, 10000)
    print("Maximum top probability", float(maxp))
    print("Threshold deficits in units of p/A", float(A * (1 - u / p)), float(A * (1 - v / p)))
    print("Absolute difference", float(v - u))
    assert 10**274 * (v - u) > 10 and 10**274 * (v - u) < 11
    bundles(False)
    bundles(True)
    print("All 154 two-size routes passed.")


if __name__ == "__main__":
    main()
