"""Test the pilot, all small erasure patterns, and the sector converse.
Needs NumPy and SciPy and replies_tangent.py and replies_diffusion.py.
The qubit tests below use two and three photons with four paths each.
"""

import os

for name in ("MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
from math import comb, factorial, exp, sqrt, expm1
from itertools import product
import numpy as np
from scipy.integrate import quad
from replies_tangent import fisher, adj
from replies_diffusion import loss

if not __debug__:
    raise RuntimeError("enable assertions")
rng = np.random.default_rng(814102)


def tap():
    # Number-basis calculation of the joint state conditioned on y.
    size = 144
    aop = np.diag(np.sqrt(np.arange(1, size)), 1)
    maxerr = 0
    count = 0
    for a in [0.05, 1.0, 3.0]:
        for u in [0.03 * a, 0.12 * a, 0.27 * a]:
            f = (a - u) / (a * (1 + u))
            x = a / (1 + a)
            for j in range(9):
                y = (rng.normal() + 1j * rng.normal()) * sqrt((1 + f * a) / 2)
                psi = np.zeros((size, size), complex)
                for n in range(size):
                    for k in range(n + 1):
                        psi[n, k] = sqrt(
                            comb(n, k) * x**n * (1 - f) ** k * f ** (n - k) / factorial(n - k)
                        ) * y.conjugate() ** (n - k)
                psi /= np.linalg.norm(psi)
                R = aop @ psi
                A = psi @ aop.T
                ar = np.vdot(psi, R)
                aa = np.vdot(psi, A)
                pred = sqrt(x * f) * y.conjugate() / (1 - x * (1 - f))
                ev = max(
                    abs(ar - pred),
                    abs(aa - sqrt(x * (1 - f)) * pred.conjugate()),
                    abs(np.linalg.norm(R - ar * psi) ** 2 - u),
                    abs(np.linalg.norm(A - aa * psi) ** 2 - u),
                    abs(np.vdot(R - ar * psi, A - aa * psi)),
                )
                # Conditional displacement can broaden a finite number cutoff.
                assert np.linalg.norm(psi[-3:]) < 1e-6
                maxerr = max(maxerr, ev)
                count += 1
                assert ev < 1e-7, (a, u, y, ev)
    assert count == 81
    print(count, "joint conditional pilots", maxerr)
    for v in [0.001, 0.05, 1, 5]:
        for ratio in [0.0007, 0.001, 0.02, 0.5, 1.0, 6.0, 30.0]:
            g = 4 * v * ratio
            integral = quad(lambda x: max(g - 4 * v * x, 0) * exp(-x), 0, ratio, epsabs=1e-15)[
                0
            ]
            closed = g + 4 * v * expm1(-ratio)
            assert closed > 0 and abs(closed - integral) < 1e-11 * integral
    print("28 all-pilot integrals OK")


def opt(v, w, keep):
    n = v.ndim
    perm = list(keep) + [i for i in range(n) if i not in keep]
    d = 4 ** len(keep)
    V = v.transpose(perm).reshape(d, -1)
    W = w.transpose(perm).reshape(d, -1)
    return fisher(V, W)[0]


def enc(n, k, s):
    # Multiplication table on four path labels, addition by bitwise xor.
    m = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    psi = np.zeros((4,) * n, complex)
    for a in product(range(4), repeat=k - 1):
        where = []
        for j in range(1, n + 1):
            y = 0
            for u in reversed((s,) + a):
                y = m[j][y] ^ u
            where.append(y)
        psi[tuple(where)] += 1 / sqrt(4 ** (k - 1))
    assert abs(np.linalg.norm(psi) - 1) < 1e-10
    return psi


def designs():
    count = 0
    for n in [1, 2, 3]:
        for k in range(1, n + 1):
            zero, one = [enc(n, k, s) for s in (0, 1)]
            v = (zero + 1j * one) / sqrt(2)
            w = (zero - 1j * one) / sqrt(2)
            for bits in product([0, 1], repeat=n):
                keep = [j for j, b in enumerate(bits) if b]
                both = opt(v, w, keep)
                expect = np.diag([int(sum(bits) >= k), int(sum(bits) >= n + 1 - k)])
                np.testing.assert_allclose(both, expect, atol=2e-11)
                count += 1
    print(count, "optical erasure patterns with two tangent fractions OK")


def vectors(n):
    return np.linalg.qr(rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2)))[0].T


def converse():
    trials = 0
    for paths, n in [(2, 2), (2, 5), (3, 3), (4, 2)]:
        for delta in [0.5, 0.53, 0.69, 0.94]:
            L, q = loss(paths, n, delta)
            same = np.flatnonzero(q == n)
            p = [comb(n, j) * delta**j * (1 - delta) ** (n - j) for j in range(n + 1)]
            for rep in range(12):
                v, w = vectors(len(same))
                V, W = L[:, :, same] @ v, L[:, :, same] @ w
                info = []
                for j, r in enumerate(p):
                    A = V[q == j][:, q == n - j] / sqrt(r)
                    C = W[q == j][:, q == n - j] / sqrt(r)
                    assert abs(np.linalg.norm(A) - 1) < 1e-11
                    info.append(fisher(A, C)[0])
                for j in range(n + 1):
                    assert info[j][0, 0] + info[n - j][1, 1] <= 1 + 5e-10
                # Dephase any superposition by giving the environment
                # an orthogonal record of the total input occupation.
                v, w = vectors(len(q))
                V = np.hstack([L @ (v * (q == j)) for j in range(n + 1)])
                W = np.hstack([L @ (w * (q == j)) for j in range(n + 1)])
                l2, l1 = np.linalg.eigvalsh(fisher(V, W)[0])
                for r in [0.0, 0.2, 0.6, 0.93, 1.0]:
                    assert l1 + r * l2 <= sum(max(x, r * y) for x, y in zip(p, p[::-1])) + 1e-8
                    trials += 1
    print(trials, "weighted comparisons for dephased superpositions OK")


if __name__ == "__main__":
    tap()
    designs()
    converse()
