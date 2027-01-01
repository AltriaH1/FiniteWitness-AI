"""A sharp total-variation supremum forced by a near-extremal dimension gap.

All arguments concern the specified joint-interaction model. Neither
permutational symmetry of the original pair nor knowledge of a particular
packing is needed for the upper bound. See the article for the proof.
Use Python 3.10+ with assertions enabled.
"""

from math import prod, comb
from fractions import Fraction as F
from batch_extrema import check_marginals
from batch_records import common_grid
from batch_ceiling import upper, envelope
from batch_replay import packet

n = 1024
d = 76
m = n - d
r = F(2, 3)
A = 2**78
B = 465 * 10**20
Y = [comb(n, i) for i in range(n + 1)]
Z = [0] * d + [comb(m, i) for i in range(m + 1)]
starts = [
    77,
    85,
    91,
    97,
    103,
    108,
    112,
    117,
    122,
    126,
    131,
    135,
    139,
    143,
    147,
    151,
    155,
    159,
    163,
    167,
    170,
    174,
    178,
    182,
    185,
    189,
    192,
    196,
    199,
    203,
    206,
    210,
    213,
    217,
    220,
    224,
    227,
    230,
    234,
    237,
    240,
    244,
    247,
    250,
    254,
    257,
    260,
    264,
    267,
    270,
    273,
    276,
    280,
    283,
    286,
    289,
    292,
    296,
    299,
    302,
    305,
    308,
    311,
    315,
    318,
    321,
    324,
    327,
    330,
    333,
    336,
    340,
    343,
    346,
    349,
    352,
    355,
    358,
    361,
    364,
    367,
    370,
    373,
    376,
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
    419,
    422,
    425,
    428,
    431,
    434,
    437,
    440,
    443,
    446,
    449,
    452,
    455,
    458,
    461,
    464,
    467,
    470,
    473,
    476,
    479,
    482,
    485,
    488,
    491,
    494,
    497,
    500,
    503,
    506,
    509,
    512,
    515,
    518,
    521,
    524,
    527,
    530,
    533,
    536,
    539,
    542,
    545,
    548,
    551,
    554,
    557,
    560,
    563,
    566,
    569,
    572,
    575,
    578,
    581,
    584,
    587,
    590,
    593,
    596,
    599,
    602,
    605,
    608,
    611,
    614,
    617,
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
    654,
    657,
    660,
    663,
    666,
    669,
    672,
    676,
    679,
    682,
    685,
    688,
    691,
    694,
    697,
    700,
    704,
    707,
    710,
    713,
    716,
    719,
    722,
    726,
    729,
    732,
    735,
    738,
    742,
    745,
    748,
    751,
    754,
    758,
    761,
    764,
    768,
    771,
    774,
    777,
    781,
    784,
    787,
    791,
    794,
    798,
    801,
    804,
    808,
    811,
    815,
    818,
    822,
    825,
    829,
    832,
    836,
    840,
    843,
    847,
    851,
    854,
    858,
    862,
    866,
    870,
    874,
    878,
    882,
    886,
    890,
    894,
    899,
    903,
    908,
    912,
    917,
    922,
    928,
    934,
    940,
]
roots = [k for j in starts for k in (j, j + 1)]
values = [prod(i - k for k in roots) for i in range(n + 1)]
yf = sum(a * b for a, b in zip(Y, values))
zf = sum(a * b for a, b in zip(Z, values))
tau = F(yf, 2**d * zf)


def forced_bounds():
    # A near extremizer must use nearly no probability at counts 1..76
    # in the expensive law. Otherwise one such site is enough to route
    # all top starts, and the remaining routes of the paper still fit.
    E = envelope(upper())
    c = F(packet(n, 256, 1), 3**n)
    C = common_grid(E)
    assert 3 < c <= C < F(13, 4)
    assert (A + F(1, 2**30)) / B < F(13, 2)
    assert c * B > F(3 * A, 8)
    assert 2**77 / C > B
    assert 16 * sum(E[:256]) < 1
    assert 2 * A * sum(E[:140]) < F(1, 8)
    assert r**2 / F(6) == F(2, 27)
    for i in range(1, d + 1):
        z = 1 if i == 1 else 3**i // 4 + int(i == d)
        k, u = divmod(z * 2 ** (78 - i), 3**i)
        a = k * 2**i
        size = a + u * r**i
        assert a > 0 and u > 0 and size == F(z * A, 3**i)
        assert (size / r**77).denominator == (size / r**78).denominator == 1
        assert 2 * u * r**i / a <= F(2**i, 2**74)
        assert size <= F(A, 3)
    # Check room separately at the coarser cap 3 A/8.
    rest = 2**13 * sum(r**i for i in range(79, 352, 7))
    peak = (
        max(
            F(A, 3) + 256 * r**77,
            max(2**i + 2 ** (85 - i) * r**i for i in range(24, 77)),
            max(2 ** (i - 1) * r + 2 ** (85 - i) * r**i for i in range(24, 79)),
            2**77 * r**2 + 2**39 * r**53,
            A * r**7,
        )
        + rest
    )
    assert peak < F(35 * A, 100)
    G = 2**358 * 3**315
    cost = F(-(-((F(35 * A, 100) + 1) * 3**n) // G) * G, 3**n)
    assert peak + 1 < cost < F(3 * A, 8)
    from batch_ceiling import demand

    assert demand(E) <= F(9, 64)
    assert all(256 * 2 * E[0] * 2**20 < E[i] / 4 for i in (77, 78))
    # As for the A/3 band, ordinary loads and rounding are covered
    # at every dimension at least A/3 on this grid.
    assert F(A, 3) < cost
    print("Concentration of the expensive prefix certified at cost ratio", B)


def kernel(j):
    # One absolute weight at one particular word with j ones.
    c = comb(n - j, d - j)
    k = [0] * j + [1] + [0] * (d - j)
    for i in range(d + 1, n + 1):
        v, w = divmod(c * Z[i] * (i - d), i - j)
        assert not w
        k.append(v)
    assert len(k) == n + 1
    return k


def compare():
    assert Z == kernel(d)
    assert len(set(roots)) == len(roots) == 512 and min(roots) >= 77
    assert min(values) == 0 and yf > 0 and zf > 0
    assert 5568743104026820 < tau * 10**36 < 5568743104026821
    # Use the slack at sites 1 and 2 to cover all possible adverse
    # signed contributions from the expensive law.
    credit = []
    debit = []
    simple = []
    for j in range(1, d + 1):
        k = kernel(j)
        count = sum(k)
        test = sum(x * y for x, y in zip(k, values))
        bound = 2**m * comb(n - j, d - j)
        assert count <= bound
        credit.append(test * 2**m - zf * count)
        debit.append(test * 2**m + zf * count)
        simple.append((test, bound))
    assert min(credit) >= 0 and credit[-1] == 0 and min(credit[:-1]) > 0

    def pool(X, Y):
        return F(2, 27) * min(X[:2]) - sum(F(2**j, 2**74) * y for j, y in enumerate(Y, 1))

    assert pool(credit, debit) > 0
    tests = [v for v, b in simple]
    top = F(2 * yf, 2**n) / pool(tests, tests)
    assert top * 2**1389 < 1
    # The factor 1.086 covers the direction-dependent triangle bound
    # for uniform random partial records of arbitrary original laws.
    x = [1086 * t * 2**m - 1000 * b * zf for t, b in simple]
    y = [1086 * t * 2**m + 1000 * b * zf for t, b in simple]
    assert min(x) > 0 and pool(x, y) > 0
    print("TV supremum", float(tau), "top atom below 2^-1389")


def primal():
    # Signed residual to be reproduced on exactly 512 nodes.
    # All count weights here have mass in units of 2^-n.
    den = tau.denominator
    target = [y * den - z * 2**d * tau.numerator for y, z in zip(Y, Z)]
    unused = [(i, p * h) for i, (p, h) in enumerate(zip(target, values)) if p * h]
    assert sum(b for i, b in unused) == 0
    W = [F(0)] * (n + 1)
    for j in roots:
        a = target[j]
        s = sum(x // (i - j) for i, x in unused)
        h = prod(j - i for i in roots if i != j)
        W[j] = (F(a) + F(s, h)) / den
        assert W[j] > 0
    assert sum(W) == (1 - tau) * 2**n
    P = [u + 2 ** (d + 1) * tau * z * (i % 2 == d % 2) for i, (u, z) in enumerate(zip(W, Z))]
    Q = [2 * (u + 2**d * tau * z) - p for p, u, z in zip(P, W, Z)]
    assert sum(P) == sum(Q) == 2 ** n and min(P) == min(Q) == 0
    assert not any(P[:d]) and P[d] > 0 and not any(Q[: d + 1])
    check_marginals(P)
    check_marginals(Q)
    assert sum(abs(p - q) for p, q in zip(P, Q)) == tau * 2 ** (n + 1)
    # Marginal TV and the sign in every intermediate record.
    # Divide signed word weights by their common nonzero constant.
    v = [(-1) ** (i - d) * comb(i, d) if i >= d else 0 for i in range(n + 1)]
    assert all(
        (p - q) * comb(n, d) == 2 ** (d + 1) * tau * y * z for p, q, y, z in zip(P, Q, Y, v)
    )
    for l in range(n, m - 1, -1):
        assert v == [(-1) ** (i + l - m) * comb(i, l - m) for i in range(l + 1)]
        v = [x + y for x, y in zip(v, v[1:])]
    assert not any(v)
    # Cheap support starts at 76, one position earlier than section 33.
    E = envelope(upper())
    for i in range(79, 352):
        assert 2 * sum(E[d : max(i - 29, d)]) * 2**20 < E[i] * 2**17
    left = (2**42 + 2**14) * sum(r**i for i in range(d, 358))
    right = sum(3 ** (i - 709) * r**i for i in range(710, n + 1))
    middle = sum(r**i for i in range(352, 716))
    bad = sum(E[i] * r**i for i in range(352, 716)) / 2**19
    assert bad + F(256, 154**2) + (left + right + middle) / 3 < F(1, 2)
    print("All residual nodes positive. Both marginal systems and all projection laws passed.")
    return W, P, Q


def at_least(p, N):
    # At most p in TV per call. To force the overlap above 1/10 use
    # (1-p)^N >= exp(-Np/(1-p)). Check log(10) by a positive series.
    z = F(9, 11)
    lower = 2 * sum(z**i / i for i in range(1, 145, 2))
    assert N * p < (1 - p) * lower


def at_most(p, N):
    # Test one-sided cells, then toss a fair coin if none occurs.
    # Allow contamination theta from mixing in a positive pair.
    # Taylor lower bound on exp(N*p), then a union bound.
    from math import factorial

    theta = F(1, 2**128)
    x = F((p * N * 10**12) // 1, 10**12)
    lower = sum(x**i / factorial(i) for i in range(27))
    assert 1 / (2 * lower) + theta * N < F(1, 20)


def tests(W, P, Q):
    at_least(tau, 41348 * 10**16)
    for v in [P, Q]:
        p = sum(x for x, w in zip(v, W) if not w) / 2**n
        assert p > tau / 3
        at_most(p, 124046 * 10**16)
    psi = tau * F(1086, 1000)
    assert tau / comb(n, d) > F(30058, 10**141)
    assert psi / comb(n, d) < F(32644, 10**141)
    at_least(psi / comb(n, d), 70537 * 10**132)
    at_least(psi * F(98, 100) ** m, 79124 * 10**24)
    for ell in [948, 960, 1000, 1023, 1024]:
        k = F(comb(ell, m), comb(n, m))
        print(
            "Read", ell, "limiting example", float(tau * k), "upper", float(min(tau, psi * k))
        )
    print("Calls above 4.1348e20 for all pairs. Some need at most 1.24046e21.")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    forced_bounds()
    compare()
    tests(*primal())


if __name__ == "__main__":
    main()
