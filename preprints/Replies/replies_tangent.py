"""Finite-dimensional checks of the two-level test. NumPy only.
The two SLD fractions are calculated from derivative matrices. We then
compute them independently as best predicted real observables. These
tests concern first derivatives even at a change of support.
"""

import os

for name in ("MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np
from math import sqrt

if not __debug__:
    raise RuntimeError("enable assertions")
rng = np.random.default_rng(2027010207)


def draw(shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def adj(a):
    return a.conj().T


def herm(a):
    return (a + adj(a)) / 2


def vec(a):
    return a / np.linalg.norm(a)


def hs(a, b):
    return np.vdot(a, b).real


def dual(rho, n):
    p, U = np.linalg.eigh(rho)
    D = p[:, None] + p[None, :]
    g = adj(U) @ n @ U
    return U @ np.divide(2 * g, D, out=np.zeros_like(g), where=D > 1e-13) @ adj(U)


def fisher(V, W):
    A = V @ adj(V)
    B = W @ adj(V)
    T = [herm(B), herm(-1j * B)]
    F = [dual(A, x) for x in T]
    J = np.array([[hs(x, y) for x in T] for y in F])
    assert np.max(abs(J - J.T)) < 2e-8
    return J, F


def chi(J):
    lo, hi = np.clip(np.linalg.eigvalsh(J), 0, 1)
    return max(0, sqrt(lo * hi) - sqrt((1 - lo) * (1 - hi)))


def realproj(V, W):
    d = len(V)
    cols = []
    for i in range(d):
        for j in range(i + 1):
            A = np.zeros((d, d), complex)
            A[i, j] = 1
            cols.append(herm(A) @ V)
            if i != j:
                cols.append(herm(1j * A) @ V)

    def stack(xs):
        a = np.stack(xs).reshape(len(xs), -1)
        return np.concatenate([a.real, a.imag], axis=1).T

    L = stack(cols)
    Y = stack([W, -1j * W])
    return Y.T @ L @ np.linalg.lstsq(L, Y, rcond=1e-11)[0]


def response(V, W, F, t, r, s):
    A = V @ adj(V)
    B = W @ adj(V)
    C = W @ adj(W)
    true = 0
    for z, f, L in zip([s, r], F, [herm(B), herm(-1j * B)]):
        x = hs(f, L)
        if x > 1e-15:
            true += z * x * x / hs(adj(f) @ f, A + t * t * C)
    return true


def test_random():
    mx = 0
    success = 0
    fail = 0
    for sample in range(380):
        M = int(rng.integers(2, 7))
        E = int(rng.integers(1, 7))
        iso = np.linalg.qr(draw((M * E, min(5, M * E))))[0]
        V, W = iso[:, :2].T.reshape(2, M, E)
        J, F = fisher(V, W)
        lo, hi = np.linalg.eigvalsh(J)
        assert -1e-9 <= lo <= hi <= 1 + 1e-9
        mx = max(mx, np.max(abs(J - realproj(V, W))))
        Je, _ = fisher(V.T, W.T)
        rot = np.array([[0.0, -1], [1, 0]])
        H = np.eye(2) - J - rot.T @ Je @ rot
        assert np.linalg.eigvalsh(H)[0] > -2e-9
        assert abs(np.trace(H)) < 1e-8
        # Test all directions of an unrestricted pair of observables.
        B = 1 + rng.uniform(0.03, 15)
        h = B - 1 / B
        z = rng.uniform(1, B)
        s = (B - 1 / z) / h
        r = (B - z) / h
        O, P = [herm(draw((M, M))) for _ in range(2)]

        def lift(X):
            return adj(iso) @ np.kron(X, np.eye(E)) @ iso

        C = s * lift(O) + 1j * r * lift(P)
        K = s * lift(O @ O) + r * lift(P @ P)
        d = 4
        a = np.diag(np.sqrt(np.arange(1, d)), 1)
        f = np.kron(2 * a, np.eye(len(K))) - np.kron(np.eye(d), C)
        S = (
            np.kron(2 * adj(a), C)
            + np.kron(2 * a, adj(C))
            - np.kron(np.eye(d), K)
            - 4 * np.kron(adj(a) @ a, np.eye(len(K)))
        )
        assert np.linalg.norm(S + adj(f) @ f - np.kron(np.eye(d), adj(C) @ C - K)) < 1e-10
        # Maximize the score by minimizing l2*z+l1/z.
        z = min(B, sqrt(hi / max(lo, 1e-15)))
        s = (B - 1 / z) / h
        r = (B - z) / h
        if abs(1 - B * chi(J)) > 1e-6:
            assert (chi(J) > 1 / B) == (s * hi + r * lo > 1 + 1e-11)
        if chi(J) > 1 / B + 1e-5:
            x, y = np.linalg.eigh(J)[1][:, -1]
            W = (x - 1j * y) * W
            J2, F = fisher(V, W)
            np.testing.assert_allclose(J2, np.diag([hi, lo]), atol=1e-8)
            t = 1 / 16
            for _ in range(50):
                if response(V, W, F, t, r, s) > 1:
                    break
                t *= 0.5
            else:
                raise AssertionError("no strict two-level realization")
            success += 1
        else:
            fail += 1
    assert mx < 3e-8 and success > 30 and fail > 30
    print(
        "random isometries",
        success + fail,
        "strict realizations",
        success,
        "non-strict or boundary",
        fail,
        "max discrepancy",
        mx,
    )


def test_channels():
    for u in np.linspace(0.05, 0.99, 33):
        for _ in range(5):
            x, y = np.linalg.qr(draw((2, 2)))[0].T

            def er(a):
                return np.array(
                    [
                        [sqrt(u) * a[0], 0, 0],
                        [sqrt(u) * a[1], 0, 0],
                        [0, sqrt(1 - u) * a[0], sqrt(1 - u) * a[1]],
                    ]
                )

            def damp(a):
                return np.array([[a[0], sqrt(1 - u) * a[1]], [sqrt(u) * a[1], 0]])

            for phi in [er, damp]:
                J, _ = fisher(phi(x), phi(y))
                np.testing.assert_allclose(J, u * np.eye(2), atol=1e-8)
            # Unital random Pauli channel, sorted singular axes.
            probs = rng.dirichlet(np.ones(4) * 0.45)
            P = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], np.diag([1, -1])])
            t = np.sort(abs(2 * (probs[0] + probs[1:]) - 1))[::-1]

            def pauli(a):
                return ((P @ a) * np.sqrt(probs)[:, None]).T

            J, _ = fisher(pauli(x), pauli(y))
            assert np.max(np.linalg.eigvalsh(J)[::-1] - t[:2] ** 2) < 1e-8
            pole = np.argmin(abs(2 * (probs[0] + probs[1:]) - 1))
            e, z = np.linalg.eigh(P[1 + pole])[1].T
            J, _ = fisher(pauli(e), pauli(z))
            np.testing.assert_allclose(np.linalg.eigvalsh(J)[::-1], t[:2] ** 2, atol=1e-8)
    print("erasure, damping and unital qubit comparisons OK")


def test_residual():
    # Coherent-state density of the displaced |0>,|1> mixture.
    for a in [0.05, 0.2, 1, 3]:
        for t in [0.01, 0.2, 0.7, 1]:
            p = t * t / (1 + t * t)
            width = a / 8
            alpha = 1 / width - 1 / a
            c = 1 - p / width
            d = p / width**2
            x = max(0, 1 / alpha - c / d)
            M = a / width * (c + d * x) * np.exp(-alpha * x)
            eps = 1 / (2 * M)
            assert 0 < eps < 1
            for k in range(40):
                z = 1 + 1 / width
                # Laplace integral of e^(-|alpha|^2)|alpha|^(2k)/k! times the density
                g = (c + d * (k + 1) / z) / (width * z ** (k + 1))
                thermal = a**k / (1 + a) ** (k + 1)
                assert 0 <= g * eps <= thermal * (0.5 + 1e-12)
            grid = np.linspace(0, 20 * width, 2000)
            assert (
                np.max(eps * a / width * (c + d * grid) * np.exp(-alpha * grid)) <= 0.5 + 1e-11
            )
    print("thermal remainder: analytic majorant and number diagonals OK")


if __name__ == "__main__":
    test_random()
    test_channels()
    test_residual()
