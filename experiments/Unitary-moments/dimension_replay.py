"""Independent matrix check of the ten labels and direct-sum simulation.
Python 3.10+ and NumPy. No imports from the packing constructor.
"""

import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import numpy as np

rng = np.random.default_rng(28832)
root = Path(__file__).resolve().parent
worst = {}


def adj(X):
    return X.conj().T


def test(k, X, Y):
    r = float(np.max(abs(X - Y)))
    assert r < 5e-12, (k, r)
    worst[k] = max(worst.get(k, 0), r)


def rotation(p, q, d, sign):
    # d in (p,q). In the q branch flag f = -1.
    z = np.exp(1j * np.pi / d)
    I = np.eye(d, dtype=complex)
    R = I[:, (-np.arange(d)) % d]
    D = np.diag(np.exp(2j * np.pi * np.arange(d) / d))
    T = I[:, (1 - np.arange(d)) % d]
    A = [I, sign[0] * R, sign[1] * D, sign[2] * z * T]
    f = 1 if d == p else -1
    U = (
        A
        + [(a + 1j * b) / np.sqrt(2) for a, b in zip(A, A[1:] + [z * I])]
        + [f * I, (I + 1j * f * I) / np.sqrt(2)]
    )
    for X in U:
        test("unitarity", X @ adj(X), I)
    cycle = I.copy()
    for a, b in zip(A, A[1:] + [z * I]):
        S = adj(a) @ b
        test("reflection", S, adj(S))
        cycle = cycle @ S
    test("cycle", cycle, z * I)
    test("real determinant", np.linalg.det(cycle), -1.0)
    return np.stack(U)


def trgram(U):
    return np.einsum("iab,jab->ij", U, U.conj()) / U.shape[1]


def lower_example(D):
    p, q = D - 1, D
    K = np.zeros((10, 10), complex)
    for d in [p, q]:
        direct = np.zeros_like(K)
        for signs in product((-1, 1), repeat=3):
            U = rotation(p, q, d, signs)
            direct += trgram(U) / 8
            if D <= 9:
                padded = np.stack([np.kron(np.eye(p * q // d), a) for a in U])
                test("common dimension", trgram(padded), trgram(U))
        # Independent symbolic factor using four orthonormal anchors.
        E = np.eye(4, dtype=complex)
        z = np.exp(1j * np.pi / d)
        f = 1 if d == p else -1
        rows = np.vstack(
            [
                E,
                (E + 1j * np.vstack([E[1:], z * E[0]])) / np.sqrt(2),
                f * E[0],
                (1 + 1j * f) * E[0] / np.sqrt(2),
            ]
        )
        test("anchor average", direct, rows @ adj(rows))
        K += direct / 2
    test("flag", K[8, 0], 0.0)
    # Check the five common exact linear dependencies of the Gram.
    U = np.eye(10, dtype=complex)
    P = (U[0] + U[8]) / 2
    Z = np.exp(1j * np.pi / p) * P + np.exp(1j * np.pi / q) * (U[0] - P)
    eqs = [U[9] - (U[0] + 1j * U[8]) / np.sqrt(2)]
    for j in range(4):
        end = U[j + 1] if j < 3 else Z
        eqs.append(U[j + 4] - (U[j] + 1j * end) / np.sqrt(2))
    test("Gram relations", np.array(eqs) @ K, np.zeros((5, 10)))
    assert np.linalg.matrix_rank(K, tol=1e-10) == 5


def verify_examples():
    items = json.loads((root / "Packing-examples.json").read_text())
    for branch in items:
        p = {int(k): F(u) for k, u in branch["request"].items()}
        D = max(p)
        d = branch["fixed_size"]
        assert (D - 1) ** 2 <= d <= D * (D - 1)
        lottery = branch["lottery"]
        assert sum(F(x["probability"]) for x in lottery) == 1
        aggregate = {}
        for row in lottery:
            w = F(row["probability"])
            assert w > 0
            dim = 0
            for label, n in row["block_counts"].items():
                a = int(label)
                assert 0 < a <= D and isinstance(n, int) and n > 0
                dim += a * n
                aggregate[a] = aggregate.get(a, 0) + w * F(a * n, d)
            assert dim == d
        answer = {}
        for a, w in p.items():
            b = max(v for v in range(1, D + 1) if v % a == 0)
            answer[b] = answer.get(b, 0) + w
        assert aggregate == answer
    print("packing records", len(items))


def unitary(n):
    A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return np.linalg.qr(A)[0]


def blocks(X):
    n = sum(len(x) for x in X)
    y = np.zeros((n, n), complex)
    k = 0
    for x in X:
        y[k : k + len(x), k : k + len(x)] = x
        k += len(x)
    return y


def channel(U, rho):
    # Ancilla placed before the input. rho can be a matrix unit.
    a = len(U) // len(rho)
    x = U @ np.kron(np.eye(a) / a, rho) @ adj(U)
    return np.trace(x.reshape(a, len(rho), a, len(rho)), axis1=0, axis2=2)


def test_full_channel():
    record = json.loads((root / "Packing-examples.json").read_text())[2]
    n = 3
    weights = {int(k): float(F(v)) for k, v in record["request"].items()}
    D = max(weights)
    padded = {a: a * (D // a) for a in weights}
    assert len(set(padded.values())) < len(weights)
    # Different interactions even for sizes which merge after padding.
    Us = {a: unitary(n * a) for a in weights}
    ensemble = []
    for entry in record["lottery"]:
        labels = {int(b): c for b, c in entry["block_counts"].items()}
        preimages = [[a for a in weights if padded[a] == b] for b in labels]
        for selection in product(*preimages):
            X = []
            prob = float(F(entry["probability"]))
            for a, b, choices in zip(selection, labels, preimages):
                prob *= weights[a] / sum(weights[t] for t in choices)
                X += [Us[a]] * (labels[b] * (b // a))
            U = blocks(X)
            assert len(U) == n * record["fixed_size"]
            test("block unitary", adj(U) @ U, np.eye(len(U)))
            ensemble.append((prob, U))
    test("total probability", np.array(sum(p for p, _ in ensemble)), 1.0)
    for rho in np.eye(n * n).reshape(n * n, n, n):
        X = sum(p * channel(Us[a], rho) for a, p in weights.items())
        Y = sum(p * channel(U, rho) for p, U in ensemble)
        test("channel", X, Y)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify_examples()
    test_full_channel()
    for D in range(2, 31):
        lower_example(D)
    print("ten labels D=2..30")
    print(worst)


if __name__ == "__main__":
    main()
