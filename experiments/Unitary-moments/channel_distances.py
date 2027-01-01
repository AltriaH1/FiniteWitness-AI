"""Finite-dimensional checks for Schur-distance.md, Python 3.10+ and NumPy.
Each trial uses complex random input, complex Kraus blocks and an explicit twirl.
The random trials check identities, not a search for the worst channel.
"""

import sys, csv, itertools, math
from pathlib import Path
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(731119)
worst = {}


def adj(A):
    return A.conj().T


def check(name, A, B, tol=4e-12):
    error = float(np.max(np.abs(A - B)))
    worst[name] = max(worst.get(name, 0), error)
    assert error < tol, (name, error)


def unit(A):
    u, _, v = np.linalg.svd(A)
    return u @ v


def rand(m, n):
    return rng.normal(size=(m, n)) + 1j * rng.normal(size=(m, n))


def correlation(k):
    V = rand(k, 2)
    V /= np.linalg.norm(V, axis=1)[:, None]
    return V @ adj(V)


def atom_pair(M):
    u, s, v = np.linalg.svd(M)
    assert s.max() < 1 + 1e-13
    w = 1j * np.sqrt(np.maximum(0, 1 - s * s))
    A = (u * (s + w)) @ v
    B = (u * (s - w)) @ v
    check("mean", (A + B) / 2, M)
    for R in (A, B):
        check("atom", R @ adj(R), np.eye(len(s)))
    return A, B


def gram(R):
    return np.einsum("iab,jab->ij", R, R.conj()) / R.shape[-1]


def symbols(U, d, k):
    # U acts on label first and on the d-level register second.
    W = U.reshape(k, d, k, d)
    diag = np.array([W[j, :, j, :] for j in range(k)])
    A = gram(diag)
    B = A.copy()
    np.fill_diagonal(B, 1.0)
    P = np.sum(abs(W) ** 2, axis=(1, 3)) / d
    check("doubly stochastic", P.sum(1), np.ones(k))
    check("doubly stochastic", P.sum(0), np.ones(k))
    check("diagonal", A.diagonal(), P.diagonal())
    atoms = itertools.product(*(atom_pair(M) for M in diag))
    exact = sum(gram(np.array(Y)) for Y in atoms) / (2**k)
    check("rounding", exact, B)
    return B, P


def test(d, k, r):
    U = unit(rand(k * d, k * d))
    C = correlation(k)
    B, P = symbols(U, d, k)
    p = rng.dirichlet(np.ones(k) * 0.67)
    A = np.sqrt(p)
    H = np.outer(A, A) * (C - B)
    vals, V = np.linalg.eigh(H)
    X = (V * np.sign(vals)) @ adj(V)
    x = (np.diag(X).real + 1) / 2
    target = sum(abs(vals)) / 2
    check("norming effect", np.trace(X @ H) / 2, target)
    colors = rng.integers(0, r, size=k) if r < k else np.arange(k)
    same = colors[None, :] == colors[:, None]
    rows = np.arange(k) * r + colors
    vector = np.zeros(k * r, complex)
    vector[rows] = A
    rho = np.outer(vector, vector.conj())
    effect = np.zeros_like(rho)
    effect[np.ix_(rows, rows)] = (np.eye(k) + X) / 2
    target_out = np.kron(C, np.ones((r, r))) * rho
    mixed = np.kron(rho, np.eye(d) / d)
    # No matrix Kraus simplification on this branch: reorder label,ref,wire
    # to label,wire,ref, then trace over the last wire in the original order.
    perm = np.arange(k * r * d).reshape(k, r, d).transpose(0, 2, 1).ravel()
    inv = np.argsort(perm)
    large = np.kron(U, np.eye(r))[np.ix_(inv, inv)]
    phase = np.exp(2j * np.pi * np.arange(3) / 3)
    out = np.zeros_like(rho)
    for roots in itertools.product(phase, repeat=k - 1):
        h = np.repeat([1, *roots], r * d)
        J = large * h[None, :] * h[:, None].conj()
        O = J @ mixed @ adj(J)
        out += np.trace(O.reshape(k * r, d, k * r, d), axis1=1, axis2=3) / (3 ** (k - 1))
    measured = np.trace(effect @ (target_out - out))
    leak = P.copy()
    np.fill_diagonal(leak, 0)
    error = sum(
        p[j] * leak[i, j] * (x[j] - same[i, j] * x[i]) for i in range(k) for j in range(k)
    )
    check("direct test", measured, target + error)
    if r >= k:
        assert measured.real + 4e-12 >= target
    # Reconstruct the sign projection by independent real masks on the two sides.
    Z = unit(rand(k, k))

    def compacted(R):
        return (
            (U @ np.kron(R, np.eye(d) / d) @ adj(U))
            .reshape(k, d, k, d)
            .trace(axis1=1, axis2=3)
        )

    phases = np.array(list(itertools.product((-1, 1), repeat=k - 1)))
    phases = np.c_[np.ones(len(phases)), phases]
    Y = np.zeros_like(Z)
    for l, v in itertools.product(phases, repeat=2):
        Q = np.outer(l, v)
        Y += Q * compacted(Q * Z) / (len(phases) ** 2)
    M = B.copy()
    np.fill_diagonal(M, P.diagonal())
    check("two-sided masks", Y, M * Z)
    # Controlled unitary copy (before compression) at every reference size r=k.
    shared = np.zeros((k * k, k * k), complex)
    shared[:: k + 1, :: k + 1] = Z
    S = np.kron(np.eye(k), U)
    joint = S @ np.kron(shared, np.eye(d) / d) @ adj(S)
    R = joint.reshape(k * k, d, k * k, d).trace(axis1=1, axis2=3)
    recovered = R[:: k + 1, :: k + 1].copy()
    np.fill_diagonal(recovered, np.diag(R).reshape(k, k).sum(1))
    check("coherent copy", recovered, B * Z)
    return [
        d,
        k,
        r,
        format(target, ".11f"),
        format(error, ".11f"),
        format(measured.real, ".11f"),
    ]


def matchings(S):
    if not S:
        yield ()
        return
    a, *others = S
    for j, b in enumerate(others):
        for T in matchings(others[:j] + others[j + 1 :]):
            yield ((a, b),) + T


def werner(d):
    # Exact test on a real matrix-unit basis, with integer Choi coordinates.
    N = d * d
    flip = np.eye(N, dtype=np.int64).reshape(d, d, d, d).transpose(0, 1, 3, 2).reshape(N, N)
    chol = np.zeros_like(flip)
    count = 0
    for M in matchings(list(range(d))):
        for signs in itertools.product((-1, 1), repeat=len(M)):
            U = np.zeros((d, d), dtype=np.int64)
            for (i, j), s in zip(M, signs):
                U[i, j] = s
                U[j, i] = -s
            chol += np.outer(U.ravel(), U.ravel())
            count += 1
    assert np.array_equal((d - 1) * chol, count * (np.eye(N, dtype=np.int64) - flip))
    # Check the eigenspaces of the amplified flip output for d*delta - d*Phi_minus.
    I = np.eye(d, dtype=np.int64)
    O = I.reshape(N)
    R = d * np.outer(O, O) - np.eye(N, dtype=np.int64)
    assert np.array_equal(R @ O, (d * d - 1) * O)
    # The scaled ordinary difference is d X^T - tr(X) I.
    X = 2 * np.diag([1] + [0] * (d - 1)) - I
    assert np.max(np.abs(d * X - X.trace() * I)) == 2 * (d - 1)
    print(
        "Werner",
        d,
        "unitaries",
        count,
        "norm",
        F(2, d),
        "cb",
        F(d + 1, d),
        "ratio",
        F(d + 1, 2),
    )


def tetrahedron():
    # X is a Hermitian conference matrix divided by sqrt(3).
    X = np.array([[0, 1, 1, 1], [1, 0, 1j, -1j], [1, -1j, 0, 1j], [1, 1j, -1j, 0]]) / np.sqrt(
        3
    )
    I = np.eye(4)
    check("tetrahedron", X @ X, I)
    C = I + X
    V = C / abs(C)
    B = V @ adj(V) / 4
    check("tetrahedron", B, I + np.sqrt(3) / 2 * X)
    check("tetrahedron", np.trace((C - B) @ X) / 4, 1 - np.sqrt(3) / 2)


def go():
    rows = []
    for d in (1, 2, 3, 5):
        for k in (2, 3, 4, 5):
            for r in range(1, k + 1):
                rows.append(test(d, k, r))
    for d in (2, 4, 6, 8):
        werner(d)
    tetrahedron()
    print(len(rows), "dimension triples")
    for q, v in sorted(worst.items()):
        print(q, format(v, ".4g"))
    if "--save" in sys.argv:
        with open(
            Path(__file__).with_name("Distance-checks.csv"), "w", encoding="utf-8", newline=""
        ) as out:
            w = csv.writer(out, lineterminator="\n")
            w.writerow(
                [
                    "d",
                    "k",
                    "r",
                    "schur_part",
                    "population_correction",
                    "direct_probability_gap",
                ]
            )
            w.writerows(rows)


if __name__ == "__main__":
    go()
