"""The first additional common bit halves the extremal ratio, up to rounding.

A proof companion. Combinatorial comparisons use exact rational arithmetic.
The two given count laws may be symmetrized, including when only agreement
and fairness of word marginals are given. The only new moment argument is
a positive finite difference after removing the shared zero at 0.
"""

from fractions import Fraction as F
from math import comb
from batch_extrema import n, t, Y, starts, interpolate, check_marginals
from batch_replay import packet, upper as cap, certify_upper
from batch_ceiling import upper, envelope, L
from batch_steps import A

r = F(2, 3)
b = 76
M = 1 << n
C = A // 4
assert C == 2**b


def weight(j, i):
    # Normalize the window at j to coefficient 1. It ranges to j+b-1.
    return F(comb(b - 1, i - j) * j * Y[j], i * Y[i]) if j <= i < j + b else F(0)


def windows():
    # Orthogonality against (-1)^i Y_i * i * (polynomial of degree < b-1).
    for j in [1, 2]:
        z = [int((-1) ** i * weight(j, i) * i * Y[i]) for i in range(j, j + b)]
        assert all(a == (-1) ** i * weight(j, i) * i * Y[i] for i, a in enumerate(z, j))
        for k in range(b - 1):
            assert sum(a * comb(i, k) for i, a in enumerate(z, j)) == 0
    # A packing with index 0 in the cheaper channel needs a companion
    # at index 1..3, or even 1..2. An index 0 or 1 forces 2..4.
    for D, j, l, cut in [(13, 1, 3, 10000), (F(13, 2), 1, 2, 1000), (F(13, 2), 2, 4, 2500)]:
        assert 2 ** (l + 1) > D * 3 ** (j - 1)
        assert r**l * min(weight(j, i) for i in range(j, l + 1)) * cut > D
    # For W2 compare P_1 to Q_1 by W1.
    assert all(weight(1, i) <= weight(2, i) for i in range(2, b + 1))
    # So P_0+P_1 <= Q_0+Q_1+W2 <= 2501 W2.
    print("Two positive windows, all moment identities and import bounds passed.")


def make(j, i, half=False):
    # Construct one packet that can be sent to 77 or 78. For the half
    # ceiling only, the size-one receiver is possible at start zero.
    z = 1 if i == 1 else 3**i // 4
    if i == 76:
        z += 1
    if i == 77:
        z = (3**76 + 1) // 2
    a, c = divmod(z * 2 ** (78 - i), 3 ** (i - j))
    a *= 2 ** (i - j)
    total = a * r**j + c * r**i
    assert a >= 2**73 and c > 0
    assert total == A * z * F(1, 3**i)
    assert (total / r**77).denominator == (total / r**78).denominator == 1
    assert total <= (C * (2 if half else 1)) + F(1, 2**40)
    cost = c * r ** (i - j) / a
    assert weight(j + 1, i) * cost < F(1, 10**9)
    return a, c


def packets():
    for i in range(1, b + 1):
        make(0, i, True)
        if i >= 2:
            make(0, i)
        a, c = make(1, i + 1)
        # Turn as many triples of ones as desired into pairs of zeros.
        assert 3 * r == 2 and (a % 3) * 1000000 < a
    # Averaging over at most 76 sites, the selected load needs below
    # one quarter of the receiver mass. At most two selections overlap.
    assert F(1, 10**9) * 76 * 10000 < F(1, 4)
    # If P_1 >= P_0/10^5, the fraction of ones to keep is > 10^-6.
    # Otherwise W1-P1 > P0/10000.
    assert F(1, 1 + 10**5) > F(1, 10**6)
    assert F(1, 1000) - F(1, 10**5) > F(1, 10000)
    print("All new packet weights, divisibility and relative expenditures passed.")


def routing(E):
    # Keep the ordinary charges of batch_ceiling.py for sites >= 2.
    # For 77 or 78, starts at 0,1 together now need <=256(B_0+B_1).
    from batch_ceiling import demand

    assert demand(E) <= F(9, 64)
    for i in [77, 78]:
        assert 256 * 2 * (E[0] + E[1]) * L < E[i] / 4
    # Range of normalized dimensions. Check the exceptional packet
    # bound and the same anchor slack as in the four-scale result.
    G = 2**358 * 3**315
    d = -(-((C + F(1, 2**31)) * 3**n) // G) * G
    D = F(d, 3**n)
    assert C + F(1, 2**31) <= D < C + F(1, 2**30)
    tail = 2**13 * sum(r**j for j in range(79, 352, 7))
    peak = (
        max(
            C + F(1, 2**40) + 256 * r**77,
            2**77 * r**2 + 2**39 * r**53,
            A * r**7,
            max(2**i + 2 ** (85 - i) * r**i for i in range(24, 77)),
        )
        + tail
    )
    assert peak + F(1, 2**32) <= D
    assert 2 * D * sum(E[:140]) < F(1, 8)
    left = (A + 2**14) * sum(r**i for i in range(140, 358))
    right = sum(3 ** (i - 709) * r**i for i in range(710, n + 1))
    middle = sum(r**i for i in range(352, 716))
    bad = sum(2 * E[i] * r**i for i in range(352, 716)) / L
    tails = F(256, 154**2)
    assert F(8, 7) * (bad + tails) * D + left + right + middle < D / 2
    assert F(1, 2**32) * min(E[352:716]) / L > 2**13 + 3**13
    assert 16 * sum(E[:256]) < 1
    print("Incoming bounds, special and ordinary residuals passed.")


def realization(E):
    # Same shape as in batch_records.py. Use g=76, with the original
    # nodes for the residual mass. Check all positions directly.
    nodes = [n] + [i for k in starts for i in (k, k + 1)]
    val = interpolate(nodes, [y * (64 - int(i >= b)) for i, y in enumerate(Y)])
    V = [(x + y * int(i >= b)) / 64 for i, (x, y) in enumerate(zip(val, Y))]
    assert not any(V[:b]) and all(64 * V[i] >= Y[i] for i in range(b, n + 1))
    check_marginals(V)
    score = [
        (-1) ** i * sum(comb(i, j) * ((-2) ** j - (-1) ** j) for j in range(b))
        for i in range(n + 1)
    ]
    assert score[:b] == [0] + [1] * (b - 1) and max(map(abs, score)) < 2**463
    for m in (948, 949):
        signs = [
            sum(comb(n - m, j) * score[i + j] for j in range(n - m + 1)) for i in range(m + 1)
        ]
        if m == 948:
            assert set(signs) == {0}
        else:
            assert signs[0] and all(x == (-1) ** i * signs[0] for i, x in enumerate(signs))
    d = F(1, 2**512)
    cheap = [(1 - d) * v + d * y for v, y in zip(V, Y)]
    expensive = [p - d * (1 - F(1, 8**n)) * y * z for p, y, z in zip(cheap, Y, score)]
    assert min(cheap) > 0 and min(expensive) > 0 and cheap[0] == expensive[0] == d
    check_marginals(cheap)
    check_marginals(expensive)
    assert C * sum(expensive[i] / r**i for i in range(1, b)) < d
    assert C * sum(expensive[i] / r**i for i in range(b)) < M
    H = 2**448 * 3**315
    d = -(-cap(n, 1, [(Y, 1)]) // H) * H
    certify_upper(n, 1, d, Y, 448, 768)
    D = F(d, 3**n)
    for i in range(79, 352):
        assert 2 * sum(E[b : max(i - 29, b)]) * L < E[i] * 2**17
    widths = [(a, a + 6) for a in range(79, 353, 7)]
    for k in range(b, 358):
        l, h = max(pair for pair in widths if pair[1] <= k + 42)
        assert h == 358 or 30 <= l - k <= h - k <= 42
    left = (2**42 + 2**14) * sum(r**i for i in range(b, 358))
    right = sum(3 ** (i - 709) * r**i for i in range(710, n + 1))
    middle = sum(r**i for i in range(352, 716))
    bad = sum(2 * E[i] * r**i for i in range(352, 716)) / L
    assert (bad + F(256, 154**2)) * D + left + right + middle < D / 2
    assert D * min(E[352:716]) / (2 * L) > 2**13 + 3**13
    c = F(packet(n, 256, 1), 3**n)
    assert 3 < c <= D < F(13, 4)
    lo = F(C) / D
    hi = (C + F(1, 2**30)) / c
    print("Floor at 948", int(lo), int(hi))
    print("Relative width times 2^105", float((hi - lo) / lo * 2**105))
    assert int(lo) == int(hi) == 23287689565813836832979 and (hi - lo) * 2**105 < lo


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    windows()
    packets()
    E = envelope(upper())
    routing(E)
    realization(E)


if __name__ == "__main__":
    main()
