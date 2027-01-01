"""Sharp stability of the normalized product identities, independently via spectra.
Python 3.10+, NumPy. Use --save to regenerate Stability.csv.
"""

from face_processor import interaction, coefficients, check, adj, res
import numpy as np
from pathlib import Path
from itertools import combinations_with_replacement
import csv, sys


def projector(m):
    K = sum(s * s for s in m)
    J = np.zeros((K * K, K))
    i = 0
    for s in m:
        for a in range(s):
            for b in range(s):
                for c in range(s):
                    J[(i + a * s + b) * K + i + a * s + c, i + b * s + c] = 1 / np.sqrt(s)
        i += s * s
    check("isometric embedding", J.T @ J, np.eye(K))
    return J @ J.T


def build(m):
    v, ops = interaction(m)
    K = len(v)
    assert K >= 3
    C = coefficients(m, ops, K)
    D = C * np.repeat(np.sqrt(m), np.square(m))[:, None, None]
    T = np.einsum("aij,bik->jkab", D.conj(), D, optimize=True).reshape(K * K, K * K)
    return v, D, T


def constants(K):
    c = K ** (-0.5)
    g = (1 + 2 * c) / (1 + c) ** 2
    cutoff = g / (3 * (np.sqrt(K) + 1 + g))
    return g, cutoff, cutoff**2 / K


def test(m):
    K = sum(s * s for s in m)
    v, D, T = build(m)
    eye = np.eye(K).ravel()
    P = np.outer(v, v).ravel()
    Q = P - eye / K
    Pi = projector(m)
    Qc = np.eye(K * K) - Pi
    g, beta, gamma = constants(K)
    check("Pi(P)", Pi @ P, eye / K)
    check("readout", P @ T, eye)
    check("trace-free coordinate", Q @ T, -(K - 2) * g * Q)
    check("product kernel", T @ Pi, np.outer(eye, eye))
    # The matrix inequality includes *every* Z and the best scalar centering.
    T0 = T - np.outer(eye, eye @ T) / K
    H = T0.T @ T0 - g * g * Qc
    s = np.linalg.eigvalsh(H)
    assert min(s) > -1e-9 and np.sum(s < 1e-8) > K
    assert np.linalg.matrix_rank(T0, tol=1e-8) == K * K - K
    # A real equality direction, found without diagonalizing H.
    E = np.eye(K) - P.reshape(K, K)
    R = np.kron(E, E)
    lam, U = np.linalg.eigh(R @ Qc @ R)
    Z = U[:, -1]
    check("intersection", lam[-1], 1.0)
    check("no product component", Pi @ Z, 0.0)
    check("zero row", Z.reshape(K, K) @ v, 0.0)
    check("zero column", v @ Z.reshape(K, K), 0.0)
    check("sharp", T @ Z, g * Z)
    raw = np.linalg.svd(T, compute_uv=False)[K * K - K]
    if K == 3:
        assert raw < g - 0.05
    return [
        "+".join(map(str, m)),
        K,
        "%.9f" % g,
        "%.9f" % raw,
        int(np.sum(s < 1e-8)),
        "%.9g" % gamma,
    ]


if __name__ == "__main__":
    cases = [
        m
        for j in range(1, 7)
        for m in combinations_with_replacement(range(1, 5), j)
        if 3 <= sum(x * x for x in m) <= 17
    ]
    cases += [(2, 4), (3, 3), (1, 2, 4), (3, 4)]
    table = [["blocks", "K", "sharp_g", "raw_singular", "slack_nullity", "floor_gamma"]]
    for m in cases:
        table.append(list(map(str, test(m))))
    print("complete matrix tests", len(cases))
    print({s: "%.2g" % e for s, e in res.items()})
    path = Path(__file__).resolve().with_name("Stability.csv")
    if "--save" in sys.argv:
        with path.open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(table)
    with path.open(encoding="utf-8") as f:
        assert list(csv.reader(f)) == table
