"""Integer and rational checks of explicit six-path simulators.
Python 3.10+, standard library. The only radicals needed in the scores are
sqrt(3), sqrt(5) and their product. Imaginary coefficients cancel at the end.
"""

from fractions import Fraction as F
from math import isqrt
from itertools import product
from probe_design import C, N, BAD_TEN, I0, J2, J4, wrong


def scalar(v):
    if isinstance(v, K):
        return v
    assert isinstance(v, (int, F))
    return K({0: F(v)})


class K:
    # Sparse monomials: bit values 1,2,4 represent sqrt(3),sqrt(5),i.
    def __init__(self, terms):
        self.w = {i: F(v) for i, v in terms.items() if v}

    def __add__(self, v):
        q = self.w.copy()
        for i, r in scalar(v).w.items():
            q[i] = q.get(i, 0) + r
        return K(q)

    __radd__ = __add__

    def __mul__(self, v):
        q = {}
        for i, a in self.w.items():
            for j, b in scalar(v).w.items():
                c = i & j
                root = (3 if c & 1 else 1) * (5 if c & 2 else 1) * (-1 if c & 4 else 1)
                q[i ^ j] = q.get(i ^ j, 0) + a * b * root
        return K(q)

    __rmul__ = __mul__

    def __truediv__(self, v):
        return self * F(1, v)

    def __neg__(self):
        return self * (-1)

    def __sub__(self, v):
        return self + (-v)

    def __rsub__(self, v):
        return v + (-self)

    def __eq__(self, v):
        return self.w == scalar(v).w

    def conj(self):
        return K({i: r * (-1 if i & 4 else 1) for i, r in self.w.items()})

    def rational(self):
        assert set(self.w) <= {0}
        return self.w.get(0, F(0))

    def bounds(self):
        assert set(self.w) <= {0, 1, 2, 3}
        D = 10**18
        lo = hi = F(0)
        for i, r in self.w.items():
            m = (1, 3, 5, 15)[i]
            z = isqrt(m * D**2)
            assert z * z <= m * D**2 < (z + 1) ** 2
            a = r * z / D
            b = r * (z + 1) / D
            lo += min(a, b)
            hi += max(a, b)
        return lo, hi


S3, S5, I = [K({i: 1}) for i in (1, 2, 4)]
one = scalar(1)
zero = scalar(0)


def conj(v):
    return scalar(v).conj()


def phase(n):
    t = one
    for _ in range(n % 6):
        t = t * (1 + I * S3) / 2
    return t


def inner(x, y):
    assert len(x) == len(y)
    return sum(conj(a) * b for a, b in zip(x, y))


def form(x, y):
    return sum(conj(x[i]) * y[j] * C[i][j] for i, j in product(N, N))


def real(x):
    return (x + conj(x)) / 2


def optimizer(exps):
    p = list(map(phase, exps))
    assert form(p, p) == 12 and all(conj(x) * x == 1 for x in p)
    lam = [(conj(p[i]) * sum(C[i][j] * p[j] for j in N)).rational() for i in N]
    assert sorted(lam) == [1, 1, 1, 3, 3, 3]
    return p, lam


def scalar_rotations():
    p, _ = optimizer((0, 1, -1, 2, 0, -2))
    x = (S3 + I) / 2
    y = -p[2] * p[4] * conj(x)
    assert y == I and p[0] * p[1] * conj(x) == x
    v = [
        p,
        [p[0], p[1], 0, 0, 0, 0],
        [x, -x, 0, 0, 0, 0],
        [0, 0, p[2], 0, p[4], 0],
        [0, 0, x, 0, y, 0],
    ]
    # The joint coin cancels open cross terms with one sine factor.
    expected = (
        (24, 4, 0, 12, 0),
        (4, -2, 0, 5, S3),
        (0, 0, 4, 0, 4),
        (12, 5, 0, 2, 0),
        (0, S3, 4, 0, 2),
    )
    for i, j in product(range(5), repeat=2):
        assert 2 * real(form(v[i], v[j])) == expected[i][j]
    w = [p, [p[0], 0, -p[2], 0, 0, 0], [p[0], 0, p[2], 0, 0, 0]]
    G = ((12, -2, 4), (-2, -1, 0), (4, 0, 1))
    for i, j in product(range(3), repeat=2):
        assert real(form(w[i], w[j])) == G[i][j]
    assert (-F(3, 16) - F(10, 25) + F(4, 5)) / 16 == F(17, 1280) > F(1, 80)
    print("two sign gains checked by exact Gram matrices")


def ten():
    p, L = optimizer((0, -2, 2, 0, -2, 2))
    a = BAD_TEN
    edges = {(0, 4): -1 - I, (2, 3): -I, (4, 2): -I, (5, 0): I}
    assert all((a[i] - a[j]) % 10 == 4 for i, j in edges)
    H = [[zero] * 6 for _ in N]
    for (i, j), x in edges.items():
        H[i][j] = x * conj(p[j])
        H[j][i] = -conj(H[i][j])
    assert all(H[i][j] == -conj(H[j][i]) for i, j in product(N, N))
    T = [[H[i][j] * p[j] for j in N] for i in N]
    V = [[sum(H[i][k] * T[k][j] for k in N) for j in N] for i in N]
    v = sum(
        C[i][k] * conj(T[i][j]) * T[k][l]
        for i, j, k, l in product(N, repeat=4)
        if (a[j] - a[i] - a[l] + a[k]) % 10 == 0
    )
    u = real(form(p, [V[i][i] for i in N]))
    assert u + v == 3 * S3 - 5 and (u + v).bounds()[0] > F(196, 1000)
    print("order ten second coefficient = 3 sqrt(3) - 5 > 0")


R = range(2)


def mm(a, b):
    return [[sum(a[i][j] * b[j][k] for j in R) for k in R] for i in R]


def tr(a):
    return a[0][0] + a[1][1]


def mv(a, x):
    return [sum(a[i][j] * x[j] for j in R) for i in R]


def pauli_pairs():
    h = (1 + S5) / 2
    d = (5 - S5) / 10
    assert h * h == h + 1 and (1 + h * h) * d == 1
    A = []
    for u in range(3):
        for s in (1, -1):
            v = [one, s * h, zero]
            x, y, z = v[-u:] + v[:-u]
            A.append([[z, x - I * y], [x + I * y, -z]])
    # Raw Pauli matrices are normalized only in pairs.
    M = {(i, j): [[d * v for v in row] for row in mm(A[i], A[j])] for i, j in product(N, N)}
    for i, j in product(N, N):
        g = 1 if i == j else C[i][j] * S5 / 5
        for a, b in product(R, R):
            assert M[i, j][a][b] + M[j, i][a][b] == 2 * g * (a == b)
    return M


def four(J, exps, X):
    e = list(zip(I0, J))
    k = wrong(e)
    assert len(set(J)) == len(e) == 4 and all(i != j for i, j in e)
    p, L = optimizer(exps)
    M = pauli_pairs()
    h = [inner(v, v).rational() for v in X]
    D = sum((S5 + L[j]) * h[t] for t, (i, j) in enumerate(e))
    terms = {}
    for s, (i, j) in enumerate(e):
        for t, (u, v) in enumerate(e):
            # Forward entries are p_j x_s, reverse entries are -x_s^* A_i.
            g = C[i][u] * conj(p[j]) * p[v] * inner(X[s], X[t])
            q = C[j][v] * inner(X[s], mv(M[i, u], X[t]))
            terms[s, t] = g + q
    coeff = sum(terms.values()) - D
    assert coeff.bounds()[0] > {2: F(8004, 10000), 4: F(11747, 10000)}[k]
    # Also test one finite move: (I-R/32)^-1 (I+R/32).
    H = {i: [[one, zero], [zero, one]] for i in N}
    a = [F(1)] * 6
    f = []
    for (i, j), v, m in zip(e, X, h):
        a[j] = (1024 - m) / (1024 + m)
        b = 2 / (1024 + m)
        c = 64 / (1024 + m)
        f.append(c)
        assert a[j] * a[j] + m * c * c == 1 and a[j] == 1 - b * m
        H[i] = [[(l == r) - b * v[l] * conj(v[r]) for r in R] for l in R]
    diag = form([v * w for v, w in zip(a, p)], [v * w for v, w in zip(a, p)])
    diag += sum(C[i][j] * tr(mm(mm(H[i], H[j]), M[j, i])) for i, j in product(N, N))
    coh = sum(f[s] * f[t] * q for (s, t), q in terms.items())
    gain = diag + coh - 12 - 12 * S5
    lo, hi = gain.bounds()
    assert lo > F(1, 1000) and hi - lo < F(1, 10**14)
    print(
        "mismatches",
        k,
        "second coefficient %.10f" % float(coeff.bounds()[0]),
        "finite improvement %.10f" % float(lo),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    scalar_rotations()
    ten()
    four(J2, (0, -2, 1, -1, 0, 2), [(-1, 2 - I), (0, 1 + I), (I, -1 - 2 * I), (-1 + I, -I)])
    four(
        J4, (0, 3, -1, 1, -1, -2), [(2 + I, 1 - I), (1 + I, -I), (1 - 2 * I, -I), (-I, -2 - I)]
    )
