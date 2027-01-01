"""A 947-position common record, with the probability at zero fixed.

Both laws are individually fair on up to 512 switches. They also agree
with each other on 947. The ratio comparison applies to a supremum over
such pairs, conditional on equal, positive zero-word probabilities.
Use Python 3.10+, with assertions, from the supplement directory.
"""

from fractions import Fraction as F
from math import prod
from batch_extrema import n, starts, Y, interpolate, check_marginals
from batch_steps import vertices, A
from batch_ceiling import upper, envelope, L
from batch_replay import packet, upper as cap, certify_upper

r = F(2, 3)
g = 77
M = 2**n


def tail():
    # Solve the moment equations after charging 1/64 of the fair
    # probability to each permitted tail word. V has total weight 2^n.
    nodes = [n] + [i for a in starts for i in (a, a + 1)]
    law = interpolate(nodes, [x * (64 - int(i >= g)) for i, x in enumerate(Y)])
    V = [(q + int(i >= g) * y) / 64 for i, (q, y) in enumerate(zip(law, Y))]
    assert not any(V[:g]) and all(64 * V[i] >= Y[i] for i in range(g, n + 1))
    check_marginals(V)
    return V


def difference():
    # Score one at 1..76, zero at zero. Degree 76 after undoing parity.
    c = [(-2) ** j - (-1) ** j for j in range(g)]
    score = []
    for i in range(n + 1):
        score.append((-1) ** i * c[0])
        c = [u + v for u, v in zip(c, c[1:])] + [c[-1]]
    assert score[0] == 0 and score[1:g] == [1] * (g - 1)
    assert max(map(abs, score)) < 2**463
    a = score[:]
    for _ in range(g - 1):
        a = [x + y for x, y in zip(a, a[1:])]
    assert all(a[j] != 0 and a[j] == -a[j + 1] for j in range(n - g + 1))
    z = [x + y for x, y in zip(a, a[1:])]
    assert len(z) == 948 and set(z) == {0}
    return score


def make(V, delta):
    # Use all 0<delta<=2^-512 in the proof. Check the largest value here.
    s = difference()
    eta = F(1, 8**n)
    P = [(1 - delta) * v + delta * y for v, y in zip(V, Y)]
    Q = [p - delta * (1 - eta) * y * z for p, y, z in zip(P, Y, s)]
    assert min(Q) > 0 and min(P) > 0 and sum(P) == sum(Q) == M
    assert P[0] == Q[0] == delta
    assert all(Q[i] == delta * eta * Y[i] for i in range(1, g))
    check_marginals(P)
    check_marginals(Q)
    assert all(p - q == delta * (1 - eta) * y * z for p, q, y, z in zip(P, Q, Y, s))
    assert sum(Q[i] / r**i for i in range(1, g)) * 2**g < Q[0]
    assert sum(Q[i] / r**i for i in range(g)) * 2**g < M
    tv = sum(abs(x - y) for x, y in zip(P, Q)) / (2 * M)
    print("TV", float(tv), "top probability times 2^1536", Q[0] * 2**1536 / M)
    return P, Q


def common_grid(E):
    # Use the ceiling proof for V: no ranks below 77. Shorter first
    # jumps suffice. Intervals, right bundles and anchors are unchanged.
    d0 = cap(n, 1, [(Y, 1)])
    scale = 2**448 * 3**315
    d = -(-d0 // scale) * scale
    certify_upper(n, 1, d, Y, 448, 768)
    D = F(d, 3**n)
    assert 3 < D < F(13, 4)
    intervals = [(u, u + 6) for u in range(79, 353, 7)]
    assert intervals[-1] == (352, 358)
    for k in range(g, 358):
        j = max(j for j, (a, b) in enumerate(intervals) if b <= k + 42)
        if j < 39:
            a, b = intervals[j]
            assert 30 <= a - k <= b - k <= 42
    for i in range(79, 352):
        load = 2 * sum(E[g : max(g, i - 29)]) * F(2) ** (13 - 30)
        assert load * L < E[i]
    # No special outcomes in this branch. All starters can be rounded.
    # There are no positive counts below 77.
    left = sum((2**42 + 2**13 * r / (1 - r)) * r**i for i in range(g, 358))
    right = sum(3 ** (i - 709) * r**i for i in range(710, n + 1))
    bad = sum(2 * E[i] * r**i for i in range(352, 716)) / L
    tail = F(n, 4 * (n // 2 - 358) ** 2)
    rounding = sum(r**i for i in range(352, 716))
    assert (bad + tail) * D + left + right + rounding < D / 2
    assert D * min(E[352:716]) / (2 * L) > 2**13 + 3**13
    return D


def interpolation_bound(U, u):
    # For 768 or more equal observations, the relative difference
    # with parity removed has degree <=255. Use the zero at zero.
    half = [
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        41,
        42,
        43,
        44,
        45,
        46,
        47,
        48,
        49,
        50,
        51,
        52,
        53,
        54,
        55,
        56,
        58,
        60,
        62,
        64,
        66,
        69,
        71,
        74,
        76,
        79,
        81,
        84,
        87,
        90,
        93,
        96,
        99,
        102,
        105,
        108,
        112,
        115,
        118,
        122,
        126,
        129,
        133,
        137,
        140,
        144,
        148,
        152,
        156,
        160,
        164,
        168,
        173,
        177,
        181,
        186,
        190,
        194,
        199,
        204,
        208,
        213,
        218,
        222,
        227,
        232,
        237,
        242,
        247,
        252,
        257,
        262,
        267,
        272,
        277,
        283,
        288,
        293,
        299,
        304,
        309,
        315,
        320,
        326,
        331,
        337,
        342,
        348,
        354,
        359,
        365,
        371,
        376,
        382,
        388,
        394,
        400,
        405,
        411,
        417,
        423,
        429,
        435,
        441,
        446,
        452,
        458,
        464,
        470,
        476,
        482,
        488,
        494,
        500,
        506,
    ]
    nodes = half + [512] + [n - x for x in half[::-1]]
    assert len(nodes) == 255 and len(set(nodes)) == 255 and min(nodes) > 2
    denom = [prod(abs(i - j) for j in nodes if j != i) for i in nodes]
    total = 0
    for k in [1, 2]:
        prod_k = prod(i - k for i in nodes)
        for i, d in zip(nodes, denom):
            num = Y[k] * k * prod_k * U[i].numerator
            den = (i - k) * Y[i] * i * d * U[i].denominator
            # Ceiling on a common dyadic grid.
            total += -(-(num << 1024) // den)
    assert 100 * total < u * (1 << 1024)
    print("First two count errors / first transition below", float(F(total, 1 << 1024) / u))
    assert F(2, 27) - F(1, 100) > F(1, 20)
    # If either site alone supplies >1/40 of the top mass, one
    # special packet type suffices, still reserving half its load.
    for i, z in [(1, 1), (2, 4)]:
        b, c = divmod(z * 2 ** (78 - i), 3**i)
        assert 80 * c < b * 3**i and 2 * A * z <= A * 3**i


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    V = tail()
    make(V, F(1, 2**512))
    U = upper()
    E = envelope(U)
    u = vertices()[0]
    interpolation_bound(U, u)
    D = common_grid(E)
    assert 16 * sum(E[:256]) < 1
    lower = F(packet(n, 256, 1), 3**n)
    assert 3 < lower <= D and 2 * lower < F(13, 2)
    lo = F(2**77) / D
    hi = (2**77 + F(1, 2**30)) / lower
    print("Ratio floor", int(lo), int(hi))
    assert (hi - lo) * 2**106 < lo and int(lo) == int(hi) == 46575379131627673665959
    print(
        "Matched to 947 and distinct at 948. Ratio identified to relative 2^-106 for 768 through 947."
    )


if __name__ == "__main__":
    main()
