"""Rational certificates for Phase-parity.md. Standard library, Python 3.10+.

Run python phase_parity.py to verify the local laws and the global rounding
certificate. Add --save to write Phase-parity-atoms.csv. All probabilities
used in the four base laws are solved for and checked over the rationals.
"""

import csv
import sys
from fractions import Fraction as Q


class Z:
    def __init__(self, x=0, y=0):
        if isinstance(x, Z):
            self.r, self.i = x.r, x.i
        else:
            self.r, self.i = Q(x), Q(y)

    def __repr__(self):
        return str((self.r, self.i))

    def __add__(x, y):
        y = Z(y)
        return Z(x.r + y.r, x.i + y.i)

    __radd__ = __add__

    def __neg__(x):
        return Z(-x.r, -x.i)

    def __sub__(x, y):
        return x + (-y)

    def __rsub__(x, y):
        return -x + y

    def __mul__(x, y):
        y = Z(y)
        return Z(x.r * y.r - x.i * y.i, x.i * y.r + x.r * y.i)

    __rmul__ = __mul__

    def bar(x):
        return Z(x.r, -x.i)

    def norm(x):
        return x.r**2 + x.i**2

    def __truediv__(x, y):
        y = Z(y)
        t = x * y.bar()
        return Z(t.r / y.norm(), t.i / y.norm())

    def __complex__(self):
        return complex(float(self.r), float(self.i))


def coeff(p, q):
    return (p + q) / 2, (1 - p) / 2, (1 - q) / 2


a, b, c = coeff(Z(-1), Z(3, -4) / 5)
d, e, f = coeff(Z(-3, -4) / 5, Z(0, 1))


def readout(u, v):
    return [u, v, a + b * u + c * v, d + e * u + f * v]


def triple(drop):
    if drop == 0:
        return c * (-e / b) + f, e / b, Z(-1)
    if drop == 1:
        return b * (-f / c) + e, f / c, Z(-1)
    if drop == 2:
        return e, f, Z(-1)
    if drop == 3:
        return b, c, Z(-1)
    raise ValueError(drop)


def atom(drop, word):
    u, v = [(1, 1), (1, -1), (-1, 1)][int(word[0])]
    coords = readout(Z(u), Z(v))
    coords.pop(drop)
    coef = triple(drop)
    w = [x * y for x, y in zip(coords, coef)]
    for letter in word[1:]:
        j, k = [(0, 1), (0, 2), (1, 2)][int(letter)]
        t = w[j] + w[k]
        if not t.norm():
            raise ZeroDivisionError()
        r = t / t.bar()
        w[j], w[k] = w[j].bar() * r, w[k].bar() * r
    x, y, z = [s / t for s, t in zip(w, coef)]
    if drop == 0:
        u, v = (y - a - c * x) / b, x
    elif drop == 1:
        u, v = x, (y - a - b * x) / c
    else:
        u, v = x, y
    rest = readout(u, v)
    rest.pop(drop)
    assert all(z.norm() == 1 and not (z - t).norm() for z, t in zip(rest, [x, y, z]))
    return u, v


def moments(u, v, R):
    h = u * v.bar()
    return [
        Q(1),
        u.r,
        u.i,
        v.r,
        v.i,
        h.r,
        h.i,
        u.norm(),
        v.norm(),
        Q(R),
        R * u.r,
        R * u.i,
        R * v.r,
        R * v.i,
        Q(R * R),
    ]


def target(k):
    return [
        Q(v) for v in (1, Q(1, 2), 0, Q(1, 2), 0, 0, 0, 1, 1, 0, -Q(1, 2), 0, -Q(1, 2), 0, k)
    ]


PATHS = [
    [
        ("0", -2),
        ("0", 0),
        ("1", 2),
        ("2", 0),
        ("2", 2),
        ("00", 0),
        ("01", 0),
        ("01", 2),
        ("10", 0),
        ("12", 2),
        ("21", 2),
    ],
    [
        ("0", -2),
        ("11", 0),
        ("102", 0),
        ("112", 0),
        ("221", 2),
        ("0010", 0),
        ("0121", -2),
        ("1021", -2),
        ("2010", 2),
        ("2012", 0),
        ("2102", 2),
    ],
    [
        ("0", -2),
        ("0", 0),
        ("1", 2),
        ("2", 2),
        ("00", 0),
        ("11", 2),
        ("22", 2),
        ("101", 0),
        ("102", 0),
        ("110", 2),
        ("220", 0),
    ],
    [
        ("0", -2),
        ("1", 2),
        ("2", 2),
        ("00", 0),
        ("10", 0),
        ("11", 2),
        ("22", 2),
        ("102", 0),
        ("102", 2),
        ("0020", 0),
        ("1020", 0),
    ],
]


def solve(data, y):
    # rectangular system with independent columns
    n = len(data)
    rows = [list(row) + [t] for row, t in zip(zip(*data), y)]
    for col in range(n):
        k = next(j for j in range(col, len(rows)) if rows[j][col])
        rows[col], rows[k] = rows[k], rows[col]
        rows[col] = [a / rows[col][col] for a in rows[col]]
        for j in range(len(rows)):
            if j != col:
                f = rows[j][col]
                rows[j] = [x - f * z for x, z in zip(rows[j], rows[col])]
    x = [row[n] for row in rows[:n]]
    assert all(sum(v * t for v, t in zip(x, line)) == a for line, a in zip(zip(*data), y))
    return x


def bridge(drop):
    pool = []
    for word, R in PATHS[drop]:
        u, v = atom(drop, word)
        pool.append(moments(u, v, R))
    last = [Q(0)] * (len(target(0)) - 1) + [Q(-1)]
    x = solve(pool + [last], target(0))
    assert min(x) > 0 and x[-1] < Q(9, 5)
    return x[:-1], x[-1]


# m(x,y)=(x,y,xy,x^2y,xy^2,x^2y^2)
powers = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (2, 2)]
G = [
    [2048, -2559, -2048, 3585, -4166, -1959],
    [-2559, 5248, 512, -6484, 9217, 402],
    [-2048, 512, 4150, -1625, 110, 4030],
    [3585, -6484, -1625, 8322, -11197, -1536],
    [-4166, 9217, 110, -11197, 16386, 0],
    [-1959, 402, 4030, -1536, 0, 4098],
]
J = [1, 1, 2, -1, -1, -2]


def product_matrix(H):
    result = {}
    for (i, j), row in zip(powers, H):
        for (k, l), weight in zip(powers, row):
            t = (i + k, j + l)
            result[t] = result.get(t, 0) + weight
    return result


def minors(H):
    # Rational elimination without permutations. Return leading principal minors.
    M = [[Q(v) for v in line] for line in H]
    vol = Q(1)
    values = []
    while M:
        p = M[0][0]
        assert p > 0
        vol *= p
        assert vol.denominator == 1
        values.append(int(vol))
        M = [
            [M[i][j] - M[i][0] * M[0][j] / p for j in range(1, len(M))]
            for i in range(1, len(M))
        ]
    return values


def times(H, K):
    # Polynomials in real half-angle variables x,y with Gaussian rational entries.
    t = {}
    for (i, j), w in H.items():
        for (k, l), v in K.items():
            key = (i + k, j + l)
            t[key] = t.get(key, Z()) + w * v
    return t


def star(H):
    return {key: z.bar() for key, z in H.items()}


def plus(*items):
    t = {}
    for coef, h in items:
        for key, v in h.items():
            t[key] = t.get(key, Z()) + coef * v
    return t


def equal(H, K):
    assert all(not v.norm() for v in plus((1, H), (-1, K)).values())


def real(H):
    return {key: Z(z.r) for key, z in H.items()}


def prove_rounding():
    # u=P/conj(P), v=L/conj(L)
    P = {(0, 0): Z(1), (1, 0): Z(0, 1)}
    L = {(0, 0): Z(1), (0, 1): Z(0, 1)}
    H = times(star(P), star(L))
    U, V = times(P, star(L)), times(star(P), L)
    D = times(H, star(H))
    U0, V0 = real(times(U, star(H))), real(times(V, star(H)))
    W = real(times(U, star(V)))
    X = plus((1, U0), (1, V0), (-1, D))
    F = plus((1, D), (-1, U0), (-1, V0), (1, W))

    def difference(a, b, c):
        Z0 = plus((a, H), (b, U), (c, V))
        return plus((1, times(Z0, star(Z0))), (-1, D))

    E1, E2 = difference(a, b, c), difference(d, e, f)
    left = plus((3200, times(E1, E1)), (3200, times(E2, E2)), (2, times(F, D)))
    right = plus((1, times(D, D)), (-1, times(X, X)))
    equal(left, plus((4, product_matrix(G))))
    equal(
        right,
        plus(
            (4, product_matrix([[J[i] if i == j else 0 for j in range(6)] for i in range(6)]))
        ),
    )
    for sgn in (-1, 1):
        H = [[G[i][j] + (sgn * J[i] if i == j else 0) for j in range(6)] for i in range(6)]
        assert H == list(map(list, zip(*H)))
        print("leading minors", sgn, *minors(H))


def finite(drop, m):
    # Mix the base law with the usual parity law. Independently reset R to
    # zero on a fraction delta/m. Work on a rational grid, with no solver.
    assert m >= 9 and m % 2
    delta = Q(9, 10)
    mass = 1 - delta / m
    K = 1 + delta - 2 * delta / m
    weights, k0 = bridge(drop)
    ratio = (2 - K / mass) / (2 - k0)
    assert 0 < ratio < 1 and Q(9, 5) <= K / mass < 2
    outcomes = [(p * ratio, w, R) for p, (w, R) in zip(weights, PATHS[drop])]
    # Parity law. When X=+1 use R in {-2,0} equiprobably.
    # When X=-1 use R in {0,2} equiprobably.
    for w, prob, nonzero in [("0", Q(1, 2), -2), ("1", Q(1, 4), 2), ("2", Q(1, 4), 2)]:
        for R in [0, nonzero]:
            outcomes.append(((1 - ratio) * prob / 2, w, R))
    values = []
    for p, w, R in outcomes:
        u, v = atom(drop, w)
        for a, l in [(p * mass, R), (p * (1 - mass), 0)]:
            assert a > 0
            values.append((a, u, v, l))
    detail = [(p, moments(u, v, R)) for p, u, v, R in values]
    got = [sum(z * row[i] for z, row in detail) for i in range(15)]
    goal = target(K)
    goal[10] = goal[12] = -mass / 2
    assert got == goal
    assert (K - (m - 1)) / ((m - 1) * (m - 2)) == -mass / (m - 1)
    return values


def bounds():
    # m>=9, t=L/sqrt(m), epsilon=h/m. Use sqrt(m)>=3.
    L = Q(1, 10000)
    h = Q(1, 10**16)
    root = Q(1, 10**8)
    assert root**2 == h
    assert max(a.norm(), d.norm()) <= Q(1, 5)
    for first, second, third in [(a, b, c), (d, e, f)]:
        assert 1 + first.norm() + second.norm() + third.norm() <= 3
    # (|a|+|b|+|c|)<2 by individually rounded bounds.
    for i, v in zip([45, 100, 45, 32, 90, 71], [a, b, c, d, e, f]):
        assert v.norm() <= Q(i, 100) ** 2
    assert max(45 + 100 + 45, 32 + 90 + 71) < 200
    reg = 3200 * 18 * (Q(4, 5) * L**2 + 3 * h) + 2 * (2 * L**2 + h)
    # ||M-cA||_2<=2 sqrt(epsilon), ||B||_2<=2. Also ||Aj-A1||_2<=3t.
    assert 8 * L**2 + 2 * h < 9 * L**2
    special = 4 * root / L + 8 * root / 3 + 2 * L
    assert reg < Q(1, 1000) and special < Q(1, 1000)
    assert 1 - reg - 8 * special > Q(99, 100)
    assert Q(19, 20) ** 2 > Q(9, 10)
    upper = (Q(19, 20) + 6 * L) ** 2 + h * (3 + 4 / (3 * L))
    assert upper < Q(96, 100) ** 2
    print(
        "summed regular bound", reg, "per special bound", special, "upper second moment", upper
    )


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    prove_rounding()
    bounds()
    rows = []
    for drop in range(4):
        w, k0 = bridge(drop)
        print("omission", drop, "E[R^2]", k0, "least mass", float(min(w)))
        for (word, R), z in zip(PATHS[drop], w):
            u, v = atom(drop, word)
            rows.append([drop, word, R, z, u.r, u.i, v.r, v.i])
        for m in [9, 11, 13, 15, 31, 101, 999, 10**12 + 1]:
            finite(drop, m)
    print("All four base distributions and all 32 finite checks passed.")
    if "--save" in sys.argv:
        with open("Phase-parity-atoms.csv", "w", encoding="ascii", newline="") as file:
            w = csv.writer(file, lineterminator="\n")
            w.writerow("drop word R probability re_u im_u re_v im_v".split())
            w.writerows(rows)


if __name__ == "__main__":
    main()
