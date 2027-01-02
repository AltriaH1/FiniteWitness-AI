"""Optical loss, phase averaging and an asymmetric pointer kernel.
Run beside replies_tangent.py. NumPy and SciPy. No outside data.
"""

import os

for name in ("MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np
from scipy.special import log_ndtr
from scipy.integrate import quad
from itertools import product
from math import comb, pi, sqrt, log, exp
from replies_tangent import fisher, chi

if not __debug__:
    raise RuntimeError("enable assertions")
rng = np.random.default_rng(2037791)


def rand(shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def herm(x):
    return (x + x.conj().T) / 2


def unit(x):
    return x / np.linalg.norm(x)


def loss(m, n, d):
    occ = [x for x in product(range(n + 1), repeat=m) if sum(x) <= n]
    O = {x: i for i, x in enumerate(occ)}
    D = len(occ)
    A = np.zeros((D, D, D))
    for i, x in enumerate(occ):
        for j, y in enumerate(occ):
            z = tuple(a + b for a, b in zip(x, y))
            if z not in O:
                continue
            v = d ** sum(x) * (1 - d) ** sum(y)
            for a, b in zip(z, x):
                v *= comb(a, b)
            A[i, j, O[z]] = sqrt(v)
    np.testing.assert_allclose(A.reshape(-1, D).T @ A.reshape(-1, D), np.eye(D), atol=1e-12)
    return A, np.array(list(map(sum, occ)))


def random_channels():
    checks = 0
    for m, n in [(1, 1), (1, 4), (1, 7), (2, 4), (3, 3), (4, 2)]:
        for d in [0.5, 0.53, 0.593, 0.65, 0.84]:
            L, q = loss(m, n, d)
            N = len(q)
            g = 0.5 * log(d / (1 - d))
            K = exp(2 * g * n)
            D = np.exp(g * q)
            k = (K - 1) / (K + 1)

            def Pi(A):
                return (
                    D[:, None]
                    * (D[:, None] * A + D[None, :] * A.T)
                    / (D[:, None] ** 2 + D[None, :] ** 2)
                )

            def J(A):
                return D[:, None] * A.T * D[None, :]

            v = L[:, :, np.flatnonzero(q == n)[0]]
            w = L[:, :, 0]
            np.testing.assert_allclose(fisher(v, w)[0], K / (K + 1) * np.eye(2), atol=1e-10)
            for trial in range(15):
                a, b = np.linalg.qr(rand((N, 2)))[0].T
                V, W = L @ a, L @ b
                F, G = [herm(rand((N, N))) for _ in range(2)]
                for S in (V, D[:, None] * herm(rand((N, N))).real):
                    S = unit(S)
                    X = F @ S
                    Y = G @ S
                    assert abs(np.vdot(X, J(Y)).imag) < 1e-8
                    assert (
                        np.linalg.norm(2 * Pi(X) - X - 2 * J(X) / (1 + K))
                        <= k * np.linalg.norm(X) + 1e-9
                    )
                    f = np.linalg.norm(X)
                    u = np.linalg.norm(Y)
                    assert (
                        np.linalg.norm(Pi(X + 1j * Y)) ** 2
                        <= f**2 + u**2 + 2 * k * f * u + 1e-9
                    )
                assert chi(fisher(V, W)[0]) <= k + 1e-7
                checks += 1
    print(
        "optical one-to-four path cases",
        checks,
        "isometry, equality, reflection and anisotropy OK",
    )


def laplace(x, s):
    # E exp(-abs(N(x,s^2)))
    return np.exp(0.5 * s * s - x + log_ndtr(x / s - s)) + np.exp(
        0.5 * s * s + x + log_ndtr(-x / s - s)
    )


def average(t, d, u, v, g, w, h, c):
    # h is the pointer kernel width. c=0.5 log(s/r).
    R = h * h / (h * h + 4 * w * w)
    b = sqrt(1 - R) * np.exp(-((u - v) ** 2) / (2 * (h * h + 4 * w * w)))
    x = g * (t - (u + v) / 2)
    U = np.exp(x - 0.5 * (g * w) ** 2) * laplace(x, g * w)
    A = g * (d + (u - v) / 2) + c
    T = laplace(A, g * h * sqrt(1 - R) / (2 * R))
    return b * U * T


def integral(t, d, u, v, g, w, h, c):
    # A separate integration in midpoint and difference coordinates. No
    # tilted-Gaussian identity or completing the square used in this check.
    R = h * h / (h * h + 4 * w * w)

    def f(a):
        z = t - a - g * w * w
        return exp(-0.5 * ((a - 0.5 * (u + v)) / w) ** 2 - 2 * g * max(0, -z)) / (
            sqrt(2 * pi) * w
        )

    def k(y):
        return exp(
            -0.5 * (y / h) ** 2
            - (y - u + v) ** 2 / (8 * w * w)
            - abs(g * (d + y / (2 * R)) + c)
        ) / (sqrt(2 * pi) * h)

    def both(fun, x):
        return sum(
            quad(fun, l, r, epsabs=1e-12, limit=200)[0] for l, r in [(-np.inf, x), (x, np.inf)]
        )

    return both(f, t - g * w * w) * both(k, -2 * R * (d + c / g))


def pointer():
    err = 0.0
    for _ in range(72):
        g, w, h, c = rng.uniform([0.07, 0.25, 0.33, 0], [0.63, 1.1, 1.4, 0.74])
        t, d, u, v = rng.integers(-2, 6, size=4)
        a = average(t, d, u, v, g, w, h, c)
        b = integral(t, d, u, v, g, w, h, c)
        e = average(u + v - t, d + u - v, v, u, g, w, h, c)
        err = max(err, abs(a - b), abs(a - e * np.exp(g * (2 * t - u - v))))
    print("direct kernel integrations and reality symmetry", err)
    assert err < 2e-9
    emax = 0.0
    cnt = 0
    for n in [2, 3, 5]:
        for _ in range(40):
            delta, w, h, c = rng.uniform([0.51, 0.25, 0.18, 0.01], [0.82, 1.08, 0.96, 1.15])
            L, p = loss(1, n, delta)
            g = 0.5 * log(delta / (1 - delta))
            s = rng.uniform(0.2, 1)
            r = s * exp(-2 * c)
            v, b = np.linalg.qr(rand((n + 1, 2)))[0].T
            V, W = L @ v, L @ b
            F, G = [herm(rand((n + 1, n + 1))) for j in range(2)]
            X = np.einsum("im,mj,mjl->ijl", F, V, np.eye(n + 1)[np.minimum(n, p[:, None] + p)])
            Y = np.einsum("im,mj,mjl->ijl", G, V, np.eye(n + 1)[np.minimum(n, p[:, None] + p)])
            Htot = 0j
            upper = 0.0
            nu = 0.055
            K = np.exp(-0.125 * (p[:, None] - p) ** 2 / w**2)
            A = np.linalg.cholesky(K)
            D = np.linalg.inv(A)
            for i in p:
                for j in p:
                    H = average(i + j, i - j, p[:, None], p[None, :], g, w, h, c)
                    Htot += np.vdot(X[i, j], H @ Y[j, i])
                    O = D @ H @ D.T
                    assert np.linalg.norm(O, 2) < 1 + 1e-8
                    if i + j > n:
                        continue
                    U = np.eye(n + 1)
                    B = np.block([[U, 1j * (1 - nu) * O], [-1j * (1 - nu) * O.T, U]])
                    f = np.r_[sqrt(s) * W[i, j] * A[i + j], -1j * sqrt(r) * W[j, i] * A[i + j]]
                    upper += np.vdot(f, np.linalg.solve(B, f)).real
            emax = max(emax, abs(Htot.imag))

            def dilate(X):
                return (X[:, :, None] * A[np.minimum(p[:, None] + p, n)]).reshape(n + 1, -1)

            J = fisher(dilate(V), dilate(W))[0]
            lo, hi = np.linalg.eigvalsh(J)
            assert s * hi + r * lo <= upper + 1e-8
            cnt += 1
    print("directed compression", cnt, "maximum imaginary remainder", emax)
    assert emax < 1e-10


def directed():
    for _ in range(600):
        n = int(rng.integers(1, 48))
        d = rng.uniform(0.50001, 0.94)
        g = 0.5 * log(d / (1 - d))
        r, s = sorted(rng.uniform(0.001, 1, 2))
        p = np.array([comb(n, i) * d**i * (1 - d) ** (n - i) for i in range(n + 1)])
        v = 0
        for j, (P, Q) in enumerate(zip(p, p[::-1])):
            w = exp(-abs(g * (2 * j - n) + 0.5 * log(s / r)))
            v += (s * P + r * Q - 2 * w * sqrt(s * P * r * Q)) / (1 - w * w)
        z = max(s * sum(p[k:]) + r * sum(p[n + 1 - k :]) for k in range(n + 1))
        assert abs(v - z) < 1e-8
    print("600 directed optimizations OK")


if __name__ == "__main__":
    random_channels()
    pointer()
    directed()
