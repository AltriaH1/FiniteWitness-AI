"""The first feasible ideal count experiment is bracketed within 4.2 percent.

Both hypotheses are known, observations are independent, and each of the
two errors must be at most five percent. This compares the *easiest* pair
under the 1024/512/947 and exact cost-ratio promises. The lower bound here
uses counts. For a tester seeing entire words use batch_visibility.py.
"""

from math import comb, prod
from fractions import Fraction as F
from batch_visibility import tau, n, m, d, Y, Z, kernel
from batch_extrema import check_marginals
from batch_ceiling import verify, propose

N = 52874 * 10**16
U = 5507 * 10**17
left, right = 450, 650
sign = F(3, 5)
limit = F(543, 250)
eps = F(1, 10**7)


def cover():
    # If a relation has mean H*q^2 greater than E q^2/16,
    # with H at most 4 on the triple and nonpositive outside, at
    # least one site in the triple has P_i >= y_i/64.
    profiles = [kernel(j) for j in range(1, d + 1)]

    def positive(v):
        debit = sum(2**i * w for i, w in enumerate(v, 1))
        assert min(v) > 0 and 27 * debit < 2**75 * min(v[:2])

    for i in range(left, right + 1):
        assert verify(i - 1, i + 1, propose(i - 1, i + 1)) > F(1, 16)
        positive([v[i] for v in profiles])
        for j in (i - 1, i + 1):
            positive([5 * v[j] - 3 * v[i] for v in profiles])
            positive([v[j] for v in profiles])
    tail = 1 + sum(Z[:left]) + sum(Z[right + 1 :])
    assert limit * tail < eps * 2**m
    # Total squared error between the square roots of the two
    # unnormalized no-flag measures, multiplied by the sample count.
    # Sum Z_i^2/y_i with upward rounding before multiplication.
    unit = 2**128
    second = sum(
        -(-(unit * Z[i] ** 2 * 2**n) // (Y[i] * 2 ** (2 * m)))
        for i in range(left - 1, right + 2)
    )
    v = F(second, unit)
    assert v < 256
    a = limit * tau
    E = N * 64 * a * a * v / (1 - tau)
    print("N times squared distance <", float(E))
    assert E < eps**2
    print("All central triples, signs and adjacent ratios passed.")


def log_test():
    # If both errors are <=1/20, then (1-x)^-N+(1-y)^-N >=20(1-eps).
    # For x=tau*u,y=tau*v check the convex expression at the vertices
    # of the feasible polygon by nested upward integer powers.
    def inv(flag):
        unit = 2**260
        v = 1 - flag
        mult = -(-(v.denominator * unit) // v.numerator)
        out = unit
        k = N
        while k:
            if k % 2:
                out = -(-(out * mult) // unit)
            k //= 2
            mult = -(-(mult * mult) // unit)
        return F(out, unit)

    s = sign / 2
    line = 1 + s * eps
    z = line / (1 + s)
    assert eps < z < 1
    # u+s*v <=1+s*eps and v+s*u <= 1+s*eps in the unit square.
    for u, v in ((1, eps), (z, z), (eps, 1)):
        bound = inv(u * tau) + inv(v * tau)
        print("Vertex", float(u), float(v), "upper", float(bound))
        assert bound < 20 * (1 - eps)
    assert 1000 * (U - N) < 42 * N


# Pick a different common measure with very little mass on odd
# counts near the bulk of Z. Only these weights, not an optimization
# over all such supports, enter the upper bracket.
starts = [
    77,
    84,
    91,
    97,
    102,
    107,
    112,
    117,
    121,
    126,
    130,
    134,
    139,
    143,
    147,
    151,
    155,
    159,
    162,
    166,
    170,
    174,
    177,
    181,
    185,
    188,
    192,
    195,
    199,
    202,
    206,
    209,
    213,
    216,
    220,
    223,
    226,
    230,
    233,
    236,
    240,
    243,
    246,
    250,
    253,
    256,
    260,
    263,
    266,
    269,
    272,
    276,
    279,
    282,
    285,
    288,
    292,
    295,
    298,
    301,
    304,
    307,
    311,
    314,
    317,
    320,
    323,
    326,
    329,
    332,
    335,
    338,
    342,
    345,
    348,
    351,
    354,
    357,
    360,
    363,
    366,
    369,
    372,
    375,
    378,
    381,
    384,
    387,
    390,
    393,
    396,
    399,
    402,
    405,
    408,
    411,
    414,
    417,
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
    464,
    467,
    470,
    473,
    476,
    479,
    482,
    484,
    487,
    490,
    493,
    495,
    498,
    500,
    503,
    505,
    507,
    509,
    512,
    516,
    520,
    524,
    528,
    532,
    536,
    540,
    544,
    548,
    552,
    556,
    560,
    564,
    568,
    572,
    576,
    580,
    584,
    588,
    591,
    593,
    595,
    597,
    600,
    602,
    605,
    607,
    610,
    613,
    615,
    618,
    621,
    624,
    627,
    630,
    633,
    636,
    639,
    641,
    644,
    647,
    650,
    653,
    656,
    659,
    662,
    665,
    668,
    671,
    674,
    677,
    680,
    683,
    687,
    690,
    693,
    696,
    699,
    702,
    705,
    708,
    711,
    714,
    717,
    721,
    724,
    727,
    730,
    733,
    736,
    740,
    743,
    746,
    749,
    752,
    756,
    759,
    762,
    765,
    768,
    772,
    775,
    778,
    782,
    785,
    788,
    792,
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
    829,
    833,
    837,
    840,
    844,
    847,
    851,
    855,
    859,
    862,
    866,
    870,
    874,
    878,
    882,
    886,
    890,
    895,
    899,
    904,
    908,
    913,
    918,
    923,
    928,
    934,
    941,
]


def alternative():
    nodes = [k for j in starts for k in (j, j + (2 if 510 <= j < 590 else 1))]
    assert len(set(nodes)) == len(nodes) == 512 and min(nodes) == 77
    f = [prod(i - j for j in nodes) for i in range(n + 1)]
    val = F(sum(a * h for a, h in zip(Y, f)), sum(b * h for b, h in zip(Z, f)) * 2**d)
    assert tau > val > F(53, 10**22)
    # f is a moment equation. Unlike the main dual polynomial its
    # sign is unrestricted on the full grid.
    w = [y * val.denominator - z * 2**d * val.numerator for y, z in zip(Y, Z)]
    C = [F(0)] * (n + 1)
    support = [(i, x * t) for i, (x, t) in enumerate(zip(w, f)) if x * t]
    assert sum(x for i, x in support) == 0
    for j in nodes:
        den = prod(j - k for k in nodes if k != j)
        C[j] = (w[j] + F(sum(z // (i - j) for i, z in support), den)) / val.denominator
        assert C[j] > 0
    P = [x + 2 ** (d + 1) * val * y * int(i % 2 == 0) for i, (x, y) in enumerate(zip(C, Z))]
    Q = [x + 2 ** (d + 1) * val * y * int(i % 2 == 1) for i, (x, y) in enumerate(zip(C, Z))]
    for V in [P, Q]:
        assert min(V) == 0 and sum(V) == 2**n
        check_marginals(V)
    assert not any(P[:76]) and not any(Q[:77])
    assert all(
        p - q == (-1) ** i * 2 ** (d + 1) * val * z for i, (p, q, z) in enumerate(zip(P, Q, Z))
    )
    event = [i for i in range(1, n + 1, 2) if i not in nodes]
    assert not any(P[i] for i in event)
    probability = sum(Q[i] for i in event) / 2**n
    print("Alternative TV", float(val), "one-sided event", float(probability))
    # A fair comparison uses a randomized decision if the event
    # does not occur. This one declares Q with probability 0.04999.
    unit = 2**180
    mult = -(-((1 - probability) * unit) // 1)
    out = unit
    u = U
    while u:
        if u % 2:
            out = -(-(out * mult) // unit)
        u //= 2
        mult = -(-(mult * mult) // unit)
    bias = F(4999, 100000)
    pollution = F(U, 2**128)
    errors = (bias + pollution, (1 - bias) * F(out, unit) + pollution)
    assert max(errors) < F(1, 20)
    print("Both errors below five percent", *(float(q) for q in errors))
    print("Easiest pair, count readout, more than", N, "and at most", U)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cover()
    log_test()
    alternative()
