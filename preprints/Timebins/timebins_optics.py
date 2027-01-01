"""Independent optical enumeration. Photon sectors up to the indicated N.
Full Fock space is used in the paper. This script uses dense low sectors.
One thread, NumPy. Outputs contain no astronomical data.
"""

import os

for _k in ("MKL_NUM_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_k] = "1"
from functools import lru_cache
from itertools import product
from math import comb, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
rng = np.random.default_rng(183361)


def near(x, y, t=1e-10):
    np.testing.assert_allclose(x, y, rtol=t, atol=t)


def adj(u):
    return u.conj().T


def ket(p):
    return np.outer(p, p.conj())


@lru_cache(None)
def basis(m, n):
    if m == 1:
        return [(n,)]
    return [(q,) + t for q in range(n, -1, -1) for t in basis(m - 1, n - q)]


@lru_cache(None)
def lower(m, k, i):
    big = basis(m, k)
    small = basis(m, k - 1)
    z = np.zeros((len(small), len(big)))
    for j, v in enumerate(big):
        if v[i]:
            a = list(v)
            a[i] -= 1
            z[small.index(tuple(a)), j] = sqrt(v[i])
    return z


def amp(W, k):
    # Direct optical transition amplitudes via creation recurrences.
    n, m = W.shape
    parent = np.ones((1, 1), complex)
    for r in range(1, k + 1):
        M = np.zeros((len(basis(n, r)), len(basis(m, r))), complex)
        for i in range(n):
            for j in range(m):
                if W[i, j] != 0:
                    M += W[i, j] / r * lower(n, r, i).T @ parent @ lower(m, r, j)
        parent = M
    return parent


def X_terms(m, k, l):
    # Build exchange matrices solely via paired annihilation and transpose.
    a = len(basis(m, k))
    b = len(basis(m, l))
    C = np.eye(a * b)
    L = [C]
    for j in range(1, min(k, l) + 1):
        C = (
            sum(np.kron(lower(m, k - j + 1, i), lower(m, l - j + 1, i)) for i in range(m))
            @ C
            / j
        )
        X = (C.T @ C).reshape(a, b, a, b).transpose(0, 3, 2, 1).reshape(a * b, a * b)
        L.append(X)
        near(np.trace(X) / (a * b), comb(k, j) * comb(l, j) / comb(m + j - 1, j))
        near(np.linalg.norm(X, 2), comb(k, j) * comb(l, j))
    return L


def scalars(m, N, d, u):
    p = d / (1 + d)
    z = p * (1 - p * u) / (1 - p * p * u)
    h = u * ((1 - p) / (1 - p * u)) ** 2
    hp = (1 - p) ** 2 * (1 + p * u) / (1 - p * u) ** 3
    w = (1 - p) ** (2 * m) * z**N / (1 - p * p * u) ** m
    R = (N + m) * p * p / (1 - p * p * u) - N * p / (1 - p * u)
    return z, h, hp, w, R


def kernel(m, k, l, d, u):
    # Q-symbol of the physical thermal state. No partial transpose and
    # no exchange polynomials enter this route.
    I = np.eye(m)
    V = d * np.block([[I, sqrt(u) * I], [sqrt(u) * I, I]])
    K = np.eye(2 * m) + V
    T = np.linalg.solve(K, V)
    inds = [i for i, x in enumerate(basis(2 * m, k + l)) if sum(x[:m]) == k]
    return amp(T, k + l)[np.ix_(inds, inds)] / np.linalg.det(K)


def state(m, k, l, d, u):
    L = X_terms(m, k, l)
    z, h, hp, w, R = scalars(m, k + l, d, u)
    P = sum(h**j * T for j, T in enumerate(L))
    P1 = sum(j * h ** (j - 1) * T for j, T in enumerate(L) if j)
    return P * w, (P * R + P1 * hp) * w


def check_kernel():
    total = 0
    for m, K in [(2, 5), (3, 3), (4, 2)]:
        for N in range(K + 1):
            for k in range(N + 1):
                l = N - k
                d, u = rng.uniform(0.02, 0.9), rng.uniform(0.1, 0.85)
                P, L = state(m, k, l, d, u)
                w = scalars(m, N, d, u)[3]
                near(P / w, kernel(m, k, l, d, u) / w)
                e = 1e-5
                near(
                    L / w,
                    (kernel(m, k, l, d, u + e) - kernel(m, k, l, d, u - e)) / (2 * e * w),
                    3e-9,
                )
                total += P.size
    print("independent amplitude kernel and derivative entries:", total)


def split():
    r = sqrt(0.5)
    return np.array([[r, 0], [0, r], [0.5, 0.5], [0.5, -0.5]], complex)


def tet():
    W = [[1, 0]] + [[1 / sqrt(3), sqrt(2 / 3) * np.exp(-2j * np.pi * r / 3)] for r in range(3)]
    return np.array(W) / sqrt(2)


def raybasis(W, pattern):
    # Only the occupied output labels are used for feedback. For k<=2
    # the prescribed settings diagonalize the sum of the indicated rays.
    # For k>2 this script uses the time basis at the second telescope.
    if sum(pattern) > 2 or not sum(pattern):
        return np.eye(W.shape[1])
    H = sum(r * ket(v.conj()) / np.vdot(v, v) for r, v in zip(pattern, W))
    return adj(np.linalg.eigh(H)[1])


def probabilities(W, k, l, op, feedback=True):
    m = W.shape[1]
    a = amp(W, k)
    near(adj(a) @ a, np.eye(a.shape[1]))
    # Rows of B are the actual detector amplitudes on the two input spaces.
    b = []
    for pattern, row in zip(basis(len(W), k), a):
        v = raybasis(W, pattern) if feedback else np.eye(m)
        b.append(np.kron(row.reshape(1, -1), amp(v, l)))
    B = np.vstack(b)
    near(adj(B) @ B, np.eye(B.shape[1]))

    def measure(M):
        z = np.sum((B @ M) * B.conj(), axis=1)
        near(z.sum(), np.trace(M))
        near(z.imag, 0)
        return z.real

    return [measure(x) for x in op]


def info(out):
    p, q = out
    assert p.min() > 0
    return (q * q / p).sum()


def gain(W, u):
    m = W.shape[1]
    v = u / (1 + u)
    D = 2 - 4 * v * v
    p = np.sum(abs(W) ** 2, axis=1) / m
    X = abs(W @ adj(W)) ** 2 / (m * m * np.outer(p, p))
    E = p @ (X * (1 + X) / (1 + D * X + X * X)) @ p
    return (4 * m * m * E - 2 * m / (1 - v * v)) / (1 + u) ** 3


def count_test(W, d, u, Nmax=3):
    m = W.shape[1]
    near(adj(W) @ W, np.eye(m))
    total = ref = 0
    mass = 0
    gain3 = None
    for N in range(Nmax + 1):
        for k in range(N + 1):
            l = N - k
            op = state(m, k, l, d, u)
            t = info(probabilities(W, k, l, op))
            s = info([a.diagonal() for a in op])
            mass += np.trace(op[0])
            if N <= 3 and (k, l) != (2, 1):
                near(t, s, 1e-13)
            total += t
            ref += s
        if N == 3:
            z, h, hp, w, R = scalars(m, 3, d, u)
            gain3 = (total - ref) / w / hp**2
            near(gain3, gain(W, h), 2e-8)
    return total, ref, mass, gain3


def main():
    check_kernel()
    number = 0
    for m in [2, 3, 4, 6]:
        for u in [0, 0.25, 0.9999]:
            for extra in [0, 2, 4]:
                W = np.linalg.qr(
                    rng.normal(size=(m + extra, m)) + 1j * rng.normal(size=(m + extra, m))
                )[0]
                count_test(W, 0.04, u)
                number += 1
    print(number, "random sorters compared with same network in photon amplitudes")
    print(
        "N<=7. Optical design, squared visibility, FI minus counting in units of delta^3, low-sector coefficient"
    )
    d = 1 / 2000
    for name, W in [("split", split()), ("tetra", tet())]:
        for u in [0, 0.25, 0.75, 0.9999]:
            t, s, mass, b = count_test(W, d, u, 7)
            assert abs(mass - 1) < 5e-14
            if not u:
                near(s, 2 * d * d / (1 + d) ** 2, 2e-18)
            assert (t - s) > d**3 / 11 - 165 * d**4
            v = u / (1 + u)
            C = (
                (1 + 2 * u - u * u / 2) / ((1 + u) * (1 + 2 * u) * (1 + 2 * u + u * u / 4))
                if name == "tetra"
                else 2 * (3 + 6 * u - u * u) / ((1 + u) * (1 + 2 * u) * (9 + 18 * u + u * u))
            )
            near(C, gain(W, u))
            print(name, u, "%.9f %.9f" % ((t - s) / d**3, b))


if __name__ == "__main__":
    main()
