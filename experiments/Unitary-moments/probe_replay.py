"""Recheck the phase designs and four-transition failures by full matrices.

Python 3.10+ and NumPy. All data here are simulated.
"""

import numpy as np
from itertools import product
from math import prod
from collections import Counter, defaultdict
from probe_design import C, PRECISE, BAD_TEN, N, I0, J2, J4, perms

C = np.array(C)
P = (np.eye(6) + C / np.sqrt(5)) / 2
alpha = 0.5 - 1 / np.sqrt(5)
rng = np.random.default_rng(156002)
phi = (1 + np.sqrt(5)) / 2
X = np.array([np.roll([1, s * phi, 0], j) for j in range(3) for s in [1, -1]]) / np.sqrt(
    1 + phi**2
)
sigma = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
A = np.einsum("ik,kab->iab", X, sigma)
small = Counter()
max_error = defaultdict(float)


def check(key, x, y):
    v = np.max(np.abs(np.array(x) - y))
    assert v < 1e-9, (key, v)
    max_error[key] = max(max_error[key], v)


def zphase(exps):
    return np.exp(np.pi * 1j * np.array(exps) / 3)


def cyc(m, a):
    return np.exp(2j * np.pi * np.outer(np.arange(m), a) / m)


def signs(r):
    return np.array([(1, *w) for w in product([1, -1], repeat=5) if prod(w) == r])


def adj(x):
    return x.conj().swapaxes(-1, -2)


def haar(d):
    u, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    return u * np.sign(np.diag(r).real)


def prob(U, s, rho):
    d = len(rho)
    B = U.reshape(6, d, 6, d)
    # System states after each of the probes.
    M = np.einsum("iajb,rj->riab", B, s / np.sqrt(6), optimize=True)
    Y = np.einsum("riab,bc,rjac->rij", M, rho, M.conj(), optimize=True)
    check("trace", np.trace(Y, axis1=1, axis2=2), 1)
    H = P[None] * s[:, :, None] * s[:, None, :].conj()
    vals = np.einsum("rij,rji->r", H, Y)
    assert vals.real.min() > -1e-10 and vals.real.max() < 1 + 1e-10
    return vals.mean().real


def score(U, s, d=3):
    return (prob(U, s, np.eye(d) / d) - 0.5) * 12 * np.sqrt(5) * d


def controlled(p, d):
    W = np.zeros((6, d, 6, d), complex)
    for i in N:
        if d % 2:
            W[i, 0, i, 0] = p[i]
        for j in range(d % 2, d, 2):
            W[i, j : j + 2, i, j : j + 2] = A[i]
    return W.reshape(6 * d, 6 * d)


def check_protocols():
    settings = {
        "sign +": signs(1),
        "sign -": signs(-1),
        "eleven": cyc(11, PRECISE),
        "31": cyc(31, [0, 1, 3, 8, 12, 18]),
    }
    for s in settings.values():
        check("orthogonality", adj(s) @ s / len(s), np.eye(6))
    for d in range(1, 10):
        for weights in [
            np.ones(d),
            np.sort(rng.random(d)),
            np.arange(d) if d > 1 else np.ones(d),
        ]:
            weights = weights / weights.sum()
            m = weights[0] if d % 2 else 0
            Q = haar(d)
            rho = Q @ np.diag(weights) @ adj(Q)
            p = zphase([0, 1, -1, 2, 0, -2])
            actions = [controlled(p, d) @ np.kron(np.eye(6), adj(Q))]
            actions.extend(haar(6 * d) for _ in range(3))
            for k, U in enumerate(actions):
                check("unitary", adj(U) @ U, np.eye(6 * d))
                for label, s in settings.items():
                    r = prob(U, s, rho)
                    assert r <= 1 - m * alpha + 1e-10
                    if k == 0:
                        check("optimal", r, 1 - m * alpha)
                    small[label] += 1


def signed(q):
    return np.array([1] + [C[0, i] * C[q[0], q[i]] for i in range(1, 6)])


def arc_example(J, p, X):
    V = controlled(zphase(p), 3)
    G = np.zeros_like(V)
    for i, j, x in zip(I0, J, X):
        G[3 * i + 1 : 3 * i + 3, 3 * j] = x
        G[3 * j, 3 * i + 1 : 3 * i + 3] = -np.conj(x)
    W = np.linalg.solve(np.eye(18) - G / 32, (np.eye(18) + G / 32) @ V)
    check("Cayley", adj(W) @ W, np.eye(18))
    return W


def reshape_case(W, q, v):
    L = np.zeros((18, 18))
    R = np.zeros_like(L)
    for a, g in enumerate([v, q, q]):
        for i, s in enumerate(signed(g)):
            L[3 * g[i] + a, 3 * i + a] = s
            R[3 * g[i] + a, 3 * i + a] = 1
    U = L @ W @ R.T
    check("relabeled", adj(U) @ U, np.eye(18))
    return U


def rejected():
    G = list(perms())
    pairs = [
        (
            J2,
            (0, -2, 1, -1, 0, 2),
            [(-1, 2 - 1j), (0, 1 + 1j), (1j, -1 - 2j), (-1 + 1j, -1j)],
            0.0021846797,
        ),
        (
            J4,
            (0, 3, -1, 1, -1, -2),
            [(2 + 1j, 1 - 1j), (1 + 1j, -1j), (1 - 2j, -1j), (-1j, -2 - 1j)],
            0.0029683016,
        ),
    ]
    cases = [[0, 1, 2, 3, 5, 4], [0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 6, 5]]
    for m in [6, 7, 8, 10, 11]:
        for a in cases:
            if max(a) >= m:
                continue
            for J, p, x, target in pairs:
                W = arc_example(J, p, x)
                ex = next(
                    (
                        (q, v)
                        for q in G
                        for v in G
                        if len({(a[q[i]] - a[v[j]]) % m for i, j in zip(I0, J)}) == 1
                        and a[q[0]] != a[v[J[0]]]
                    ),
                    None,
                )
                if ex is None:
                    continue
                U = reshape_case(W, *ex)
                val = score(U, cyc(m, a))
                gain = val - 12 - 12 * np.sqrt(5)
                check("finite gain", gain, target)
                assert gain > 0.001
                print("m", m, "labels", a, "gain %.10f" % gain, "relabellings", *ex)
                small["matrix failures"] += 1
                if a == cases[0] and m == 6:
                    # Additional independent check at all six physical inputs.
                    val2 = 0
                    for z in cyc(m, a):
                        H = np.kron(np.diag(z) @ P @ np.diag(z.conj()), np.eye(3))
                        for u in np.eye(3):
                            y = U @ np.kron(z / np.sqrt(6), u)
                            val2 += np.linalg.norm(H @ y) ** 2 / 18
                    check("direct", val2, prob(U, cyc(m, a), np.eye(3) / 3))
                    print(
                        "six input mean pass %.12f" % val2,
                        "allowed ceiling %.12f" % (1 - alpha / 3),
                    )
                    small["six"] += 1
    assert small["six"] > 0
    p = zphase([0, -2, 2, 0, -2, 2])
    H = np.zeros((6, 6), complex)
    for (i, j), x in {(0, 4): -1 - 1j, (2, 3): -1j, (4, 2): -1j, (5, 0): 1j}.items():
        H[i, j] = x * p[j].conj()
        H[j, i] = -H[i, j].conj()
    U = np.linalg.solve(np.eye(6) - H / 40, (np.eye(6) + H / 40) @ np.diag(p))
    check("order ten unitary", adj(U) @ U, np.eye(6))
    gain = score(U, cyc(10, BAD_TEN), 1) - 12
    assert gain > 0.00038
    print("exceptional order ten gain %.10f" % gain)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    check("target", X @ X.T, 2 * P)
    check_protocols()
    rejected()
    print("matrix trials", dict(small))
    print("maximum residuals", {k: "%.3g" % v for k, v in max_error.items()})
