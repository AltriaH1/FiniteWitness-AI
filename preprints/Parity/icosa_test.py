"""Physical matrix checks for the six-level parity witness. NumPy, Python 3.10+.
No communication with a quantum device. The exact proof is separate.
"""

import numpy as np
from collections import Counter, defaultdict
from icosa_certificate import C, angle, group

rng = np.random.default_rng(552048)
worst = defaultdict(float)
tally = Counter()
N = 6
P = (np.eye(N) + np.array(C) / np.sqrt(5)) / 2
T = 2 * P
Tc = 2 * (np.eye(N) - P)
alpha = 0.5 - 1 / np.sqrt(5)
ids = [0, 1, 3, 8, 12, 18]
phase = np.exp(2j * np.pi * np.outer(np.arange(31), ids) / 31)
S = phase / np.sqrt(N)
probe = phase[:, :, None] * P[None] * phase[:, None, :].conj()


def check(k, x, y):
    err = float(np.max(np.abs(x - y)))
    assert err < 5e-10, (k, err)
    worst[k] = max(worst[k], err)


def adj(x):
    return x.conj().swapaxes(-1, -2)


def haar(d):
    Z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return np.linalg.qr(Z)[0]


def pauli():
    t = (1 + np.sqrt(5)) / 2
    X = np.array([np.roll([1, s * t, 0], j) for j in range(3) for s in [1, -1]]) / np.sqrt(
        1 + t * t
    )
    check("axis Gram", X @ X.T, T)
    sigma = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    A = np.einsum("ia,abc->ibc", X, sigma)
    check(
        "Pauli products",
        (A[:, None] @ A[None, :] + A[None, :] @ A[:, None]) / 2,
        T[:, :, None, None] * np.eye(2),
    )
    return A


def phases():
    orbit = set()
    for p, s in group():
        t = [(angle[i] + 3 * (sign < 0)) % 6 for i, sign in zip(p, s)]
        for k in [1, -1]:
            orbit.add(tuple((k * (x - t[0])) % 6 for x in t))
    Z = np.exp(1j * np.pi * np.array(sorted(orbit)) / 3)
    check("phase optimum", np.einsum("ti,ij,tj->t", Z.conj(), P, Z) / N, 1 - alpha)
    check("phase twirl", Z.T @ Z.conj() / len(Z), (1 - alpha) * T + alpha * Tc)
    return Z


def controlled(V):
    return np.einsum("ij,iab->iajb", np.eye(N), V)


def correlation(V, rho):
    return np.einsum("iab,bc,jac->ij", V, rho, V.conj(), optimize=True)


def tester(U, rho):
    # Apply all 31 pure inputs, trace out the environment and measure the accepted subspace.
    B = np.einsum("iajb,tj->tiab", U, S, optimize=True)
    Y = np.einsum("tiab,bc,tjac->tij", B, rho, B.conj(), optimize=True)
    p = np.einsum("tij,tji->t", probe, Y).real
    assert min(p) > -1e-9 and max(p) < 1 + 1e-9
    X = np.array([U[j, :, j, :] for j in range(N)])
    G = correlation(X, rho)
    predicted = 0.5 + np.sum((P - 0.5 * np.eye(N)) * G).real / N
    check("31-input identity", np.mean(p), predicted)
    tally["protocols"] += 1
    return 1 - np.mean(p), Y


def optimum(w, Q, A, Z):
    # Minimum eigenvalue is first. Swap and determinant signs are handled by a classical coin.
    d = len(w)
    r = d % 2
    H = np.zeros((N, d, d), complex)
    target = alpha * w[0] * r
    R = Q @ np.diag(w) @ adj(Q)
    hits = []
    Gs = []
    for s in [1, -1]:
        for z in Z if r else Z[:1]:
            if r:
                H[:, 0, 0] = z
            for j in range(r, d, 2):
                H[:, j : j + 2, j : j + 2] = A if s == 1 else A.conj()
            check("unitary", adj(H) @ H, np.eye(d))
            # First rotate the supplied density to a fixed eigenbasis.
            V = H @ adj(Q)
            Gs.append(correlation(V, R))
            hits.append(tester(controlled(V), R)[0])
    check("optimal loss", np.mean(hits), target)
    check("optimizer channel", np.mean(Gs, axis=0), (1 - target) * T + target * Tc)
    return R, target


def run():
    check("projector", P @ P, P)
    A = pauli()
    Z = phases()
    check("ideal", tester(controlled(A), np.eye(2) / 2)[0], 0.0)
    # Rotation by the orthogonal complementary frame changes every signal into a loss.
    val, X = np.linalg.eigh(Tc)
    W = X[:, val > 1] * np.sqrt(2)
    B = np.array([[[z, x - 1j * y], [x + 1j * y, -z]] for x, y, z in W])
    check("complement", tester(controlled(B), np.eye(2) / 2)[0], 1.0)
    for d in range(1, 10):
        x = np.sort(rng.random(d))
        x = x / sum(x)
        cases = [np.ones(d) / d, x]
        if d >= 2:
            cases.append(np.r_[0.0, np.ones(d - 1) / (d - 1)])
        for w in cases:
            Q = haar(d)
            rho, cut = optimum(w, Q, A, Z)
            tally["spectra"] += 1
            for _ in range(4):
                for U in [
                    haar(N * d).reshape(N, d, N, d),
                    controlled(np.array([haar(d) for _ in range(N)])),
                ]:
                    loss, _ = tester(U, rho)
                    assert loss >= cut - 1e-10
                    tally["other operations"] += 1
    print("phase orbit modulo common phase", len(Z), dict(tally))
    print({k: "%.3g" % v for k, v in worst.items()})


if __name__ == "__main__":
    run()
