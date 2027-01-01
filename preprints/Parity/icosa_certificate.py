"""An integer certificate for the planar maximum on six icosahedral lines.
Python 3.10+, standard library. No numerical solvers, input files or tolerances.
"""

from itertools import permutations, combinations
from collections import defaultdict
from fractions import Fraction as F

C = (
    (0, -1, 1, 1, 1, -1),
    (-1, 0, -1, -1, 1, -1),
    (1, -1, 0, -1, 1, 1),
    (1, -1, -1, 0, -1, -1),
    (1, 1, 1, -1, 0, -1),
    (-1, -1, 1, -1, -1, 0),
)
angle = (0, 1, -1, 2, 0, -2)  # units of pi/3
scale = 120690
orbit = [
    [0, 0, 25768],
    [0, 1, 11449],
    [0, 2, 9518],
    [0, 5, -6236],
    [0, 6, -2160],
    [0, 8, -3168],
    [0, 10, 677],
    [0, 11, 1725],
    [0, 12, -1777],
    [0, 15, 692],
    [0, 16, -6000],
    [0, 18, -5306],
    [0, 20, -3811],
    [0, 21, 1945],
    [0, 26, 1296],
    [0, 28, 2420],
    [0, 29, -2531],
    [0, 30, -346],
    [0, 33, -3166],
    [0, 35, 1101],
    [0, 36, -803],
    [0, 40, 645],
    [0, 44, -2839],
    [0, 46, 1147],
    [0, 49, -2831],
    [0, 51, 0],
    [0, 52, 0],
    [0, 58, 0],
    [2, 2, 22508],
    [2, 3, -5362],
    [2, 5, -11041],
    [2, 11, 2682],
    [2, 14, 298],
    [2, 15, 1341],
    [2, 19, -894],
    [2, 21, 4321],
    [2, 24, -149],
    [2, 37, 298],
    [2, 48, 2831],
    [2, 53, 0],
]


def group():
    """One sign convention per signed permutation, with first sign positive."""
    for p in permutations(range(6)):
        s = (1,) + tuple(C[0][i] * C[p[0]][p[i]] for i in range(1, 6))
        if all(C[p[i]][p[j]] == s[i] * s[j] * C[i][j] for i, j in combinations(range(6), 2)):
            yield p, s


def monos():
    return sorted(
        tuple((a == i) + (a == j) - (a == k) for a in range(6))
        for i, j in combinations(range(6), 2)
        for k in range(6)
        if k not in [i, j]
    )


def cert(G, L):
    I = {v: i for i, v in enumerate(L)}
    H = [[None] * 60 for _ in L]
    for p, s in G:
        ix = []
        sg = []
        for r in L:
            t = tuple(r[i] for i in p)
            ix.append(I[t])
            v = 1
            for a, b in zip(s, t):
                if b:
                    v *= a
            sg.append(v)
        for a, b, w in orbit:
            i, j = ix[a], ix[b]
            z = sg[a] * sg[b] * w
            assert H[i][j] is None or H[i][j] == z
            H[i][j] = H[j][i] = z
    assert all(None not in row for row in H)
    return H


def psd(H):
    """Integer symmetric elimination, using the previous pivot as exact divisor."""
    R = [x[:] for x in H]
    p = 1
    r = 0
    while R:
        assert all(R[i][i] >= 0 for i in range(len(R)))
        if R[0][0] == 0:
            assert not any(R[0])
            R = [row[1:] for row in R[1:]]
            continue
        r += 1
        q = R[0][0]

        def step(i, j):
            x, y = divmod(q * R[i][j] - R[i][0] * R[0][j], p)
            assert y == 0
            return x

        R = [[step(i, j) for j in range(1, len(R))] for i in range(1, len(R))]
        p = q
    return r


def laurent(H, L):
    # The signed coefficient of every Laurent monomial is checked separately.
    D = defaultdict(int)
    for i, t in enumerate(L):
        for j, u in enumerate(L):
            D[tuple(b - a for a, b in zip(t, u))] += H[i][j]
    size = len(D)
    D[(0,) * 6] -= scale * 12
    for i in range(6):
        for j in range(6):
            D[tuple((k == j) - (k == i) for k in range(6))] += scale * C[i][j]
    assert not any(D.values())
    return size


def verify():
    assert all(C[i][j] == C[j][i] for i, j in combinations(range(6), 2))
    assert all(
        sum(C[i][k] * C[k][j] for k in range(6)) == 5 * (i == j)
        for i in range(6)
        for j in range(6)
    )
    G = list(group())
    L = monos()
    assert len(G) == len(L) == 60
    assert len({(p[0], p[1]) for p, s in G}) == 30
    H = cert(G, L)
    size = laurent(H, L)
    rank = psd(H)
    assert rank == 40
    # Exact optimizer, then the real signed-permutation twirl. Include conjugates.
    cos2 = [2, 1, -1, -2, -1, 1]
    c = [[cos2[(u - v) % 6] for v in angle] for u in angle]
    assert sum(C[i][j] * c[i][j] for i in range(6) for j in range(6)) == 24
    for i in range(6):
        for j in range(6):
            x = sum(s[i] * s[j] * c[p[i]][p[j]] for p, s in G)
            assert F(x, 2 * len(G)) == (i == j) + F(2, 5) * C[i][j]
    print("signed symmetries", len(G), "ordered off-diagonal orbit", 30)
    print("integer matrix entries", len(H) ** 2, "rank", rank, "Laurent coefficients", size)
    print("exact maximum 12, twirl I+(2/5)C")
    return H, L, G


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    verify()
