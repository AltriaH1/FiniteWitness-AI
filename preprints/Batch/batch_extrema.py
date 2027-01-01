"""A 1024-bit integer certificate for two distinct sharp endpoint gaps.

There is no numerical root finder in the verification. The 256 pairs
below specify interpolation nodes for measures with 513 known moments,
including the constant. We also check the marginals by adding adjacent
per-word weights 512 times. Run from the supplement, assertions enabled.
"""

from fractions import Fraction as F
from math import comb, prod, lcm
from pathlib import Path
import json

n, t = 1024, 512
starts = [
    77,
    85,
    91,
    97,
    103,
    108,
    113,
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
    171,
    174,
    178,
    182,
    185,
    189,
    193,
    196,
    200,
    203,
    207,
    210,
    214,
    217,
    220,
    224,
    227,
    231,
    234,
    237,
    241,
    244,
    247,
    251,
    254,
    257,
    260,
    264,
    267,
    270,
    273,
    277,
    280,
    283,
    286,
    290,
    293,
    296,
    299,
    302,
    305,
    309,
    312,
    315,
    318,
    321,
    324,
    327,
    331,
    334,
    337,
    340,
    343,
    346,
    349,
    352,
    355,
    358,
    361,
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
    419,
    422,
    425,
    428,
    431,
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
    654,
    657,
    661,
    664,
    667,
    670,
    673,
    676,
    679,
    682,
    685,
    688,
    691,
    695,
    698,
    701,
    704,
    707,
    710,
    713,
    717,
    720,
    723,
    726,
    729,
    732,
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
    808,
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
Y = [comb(n, i) for i in range(n + 1)]


def interpolate(nodes, mass):
    assert len(nodes) == t + 1 and len(set(nodes)) == len(nodes)
    assert min(nodes) >= 0 and max(nodes) <= n
    unused = [
        (i, x * prod(i - j for j in nodes)) for i, x in enumerate(mass) if x and i not in nodes
    ]
    law = [F(0)] * (n + 1)
    for j in nodes:
        der = prod(j - r for r in nodes if r != j)
        a = 0
        for i, b in unused:
            q, w = divmod(b, i - j)
            assert not w
            a += q
        law[j] = mass[j] + F(a, der)
        assert law[j] > 0
    assert sum(law) == sum(mass)
    return law


def check_marginals(P):
    # P has mass 2^n. Divide by multiplicity to get a per-word score.
    w = [x / y for x, y in zip(P, Y)]
    d = lcm(*(z.denominator for z in w))
    nums = [z.numerator * (d // z.denominator) for z in w]
    assert all(v >= 0 for v in nums)
    for _ in range(n - t):
        nums = [u + v for u, v in zip(nums, nums[1:])]
    assert len(nums) == t + 1 and set(nums) == {d << (n - t)}


def sharp(pinned):
    # With a pinned atom, remove its known contribution. With a free
    # atom the dual polynomial must annihilate it.
    a = starts[0] if pinned else starts[0] + 1
    pairs = [k if pinned else k + 1 for k in starts]
    nodes = [i for k in pairs for i in (k, k + 1)] + [n if pinned else 0]
    residual = Y[:]
    if pinned:
        residual[0] = 0
    Q = interpolate(nodes, residual)
    roots = set(nodes) - {a}
    assert len(roots) == t

    def f(i):
        p = prod(i - r for r in roots)
        return -p if pinned else p

    assert f(a) < 0 and all(f(i) >= 0 for i in range(a + 1, n + 1))
    assert pinned or f(0) == 0
    expect = sum(y * f(i) for i, y in enumerate(residual))
    assert expect == Q[a] * f(a) < 0
    Q[0] += int(pinned)
    assert Q[0] >= 1 and (Q[0] == 1 if pinned else Q[0] > 1)
    assert Q[a] > 0 and sum(Q[1:a]) == 0 and sum(Q) == 2**n
    check_marginals(Q)
    # A useful additional check on the unpinned law.
    if not pinned:
        empty = interpolate([i for k in starts for i in (k, k + 1)] + [n], Y)
        assert empty == Q[::-1]
        check_marginals(empty)
    return a, Q


def strength(a, Q):
    eta = F(1, 8**n)
    # New law as count probabilities.
    P = [((1 - eta) * u + eta * v) / (2**n) for u, v in zip(Q, Y)]
    assert min(P) > 0 and sum(P) == 1 and P[0] >= F(1, 2**n)
    cap = 2**a * 3**n
    x = [cap * p / (2**i * 3 ** (n - i)) for i, p in enumerate(P)]
    assert sum(x[1:a]) < P[0] and sum(x[:a]) < 1
    return P


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rows = json.loads(Path(__file__).with_name("Batch-bounds.json").read_text("utf8"))
    u = next(z["product"][1] for z in rows if z["n"] == n)
    for pin in [True, False]:
        a, Q = sharp(pin)
        P = strength(a, Q)
        s = sum(x for x in Q if x > 0)
        assert s == 2**n
        print("Pinned" if pin else "Free", a, "product cost factor at least", 2**a * 3**n // u)
        print(
            "Top probability",
            float(P[0]),
            "TV from product",
            float(sum(abs(p - F(y, 2**n)) for p, y in zip(P, Y)) / 2),
        )
    print("Triple marginal replay, positivity and both polynomial obstructions passed.")


if __name__ == "__main__":
    main()
