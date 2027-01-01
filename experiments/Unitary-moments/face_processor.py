"""One joint unitary per block and a common pure input. Python 3.10+, NumPy.
The large (9,10) example only uses the low rank action, no square Choi tensor.
To write a compact dimension table, pass --save. Otherwise the table is checked.
"""

import numpy as np
from pathlib import Path
from collections import defaultdict
import csv, sys

home = Path(__file__).resolve().parent
rng = np.random.default_rng(812142)
res = defaultdict(float)


def adj(A):
    return A.conj().swapaxes(-2, -1)


def check(tag, x, y):
    err = float(np.max(np.abs(x - y)))
    assert err < 3e-9, (tag, err)
    res[tag] = max(res[tag], err)


def sample(shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def states(m, pure=False):
    y = [sample((a, 1 if pure else a)) for a in m]
    x = [u @ adj(u) for u in y]
    return [u / sum(np.trace(w).real for w in x) for u in x]


def row(m):
    K = sum(a * a for a in m)
    v = np.concatenate([np.eye(a).ravel() * np.sqrt(a / K) for a in m])
    t = 0
    rows = []
    for a in m:
        b = np.zeros((K, a, a))
        b[t : t + a * a] = np.eye(a * a).reshape(-1, a, a) / np.sqrt(a)
        t += a * a
        rows.append(b.transpose(1, 0, 2).reshape(a, K * a))
    return v, rows


def interaction(m):
    """Returns v and triples (B, size, action). act(X) applies the unitary to columns."""
    v, rows = row(m)
    K = len(v)
    ops = []
    for a, B in zip(m, rows):
        eye = np.eye(a)
        check("BB*", B @ B.T, eye)
        check("Bv", B @ np.kron(v[:, None], eye), eye / np.sqrt(K))
        if K == 2:

            def act(X, B=B, a=a):
                x = X[:-a]
                y = X[-a:]
                return np.vstack([B @ x, x + B.T @ (y - B @ x)])

        else:
            F = B + np.kron(v[None, :], eye)
            alpha = 1 + 1 / np.sqrt(K)
            check("FF*", F @ F.T, 2 * alpha * eye)

            def act(X, F=F, alpha=alpha):
                return X - F.T @ (F @ X) / alpha

        ops.append((B, a, act))
    return (np.array([0.0, 0.0, 1.0]) if K == 2 else v), ops


def read(m):
    v, ops = interaction(m)
    K = sum(a * a for a in m)
    n = len(v)
    for pure in [False, True]:
        sigma = states(m, pure)
        R = np.zeros((n, n), complex)
        Y = R.copy()
        off = int(K == 2)
        for S, (B, a, act) in zip(sigma, ops):
            A = act(np.kron(v[:, None], np.eye(a)))
            check("read-vector", A, np.vstack((np.zeros((a, a)), B.T)) if K == 2 else -B.T)
            A = A.reshape(n, a, a)
            R += np.einsum("iab,bc,jac->ij", A, S, A.conj(), optimize=True)
            Y[off : off + a * a, off : off + a * a] = np.kron(S, np.eye(a) / a)
            off += a * a
            X = sample((a * n, 5))
            check("action-isometry", adj(act(X)) @ act(X), adj(X) @ X)
        check("complex-output", R, Y)
        check("normalization", np.trace(R), 1.0)
    return v, ops


def coefficients(m, ops, n):
    C = []
    for B, a, act in ops:
        U = act(np.eye(a * n))
        check("unitarity", adj(U) @ U, np.eye(a * n))
        C.extend(U.reshape(n, a, n, a).transpose(1, 3, 0, 2).reshape(-1, n, n))
    return np.array(C)


def ranks(m):
    v, ops = read(m)
    n = len(v)
    D = coefficients(m, ops, n)
    K = len(D)
    r = int(np.linalg.matrix_rank(D.reshape(K, -1), tol=1e-8))
    T = np.einsum("aij,bik->abjk", D.conj(), D).reshape(K * K, -1)
    svals = np.linalg.svd(T, compute_uv=False)
    s = int((svals > 1e-8).sum())
    assert r == K and s == K * K - K + 1
    assert svals[s - 1] > 1e-3 and (s == len(svals) or svals[s] < 1e-11)
    return ["+".join(map(str, m)), K, n, r, s, r * r - s]


if __name__ == "__main__":
    table = [
        [
            "blocks",
            "algebra_dimension",
            "system_size",
            "choi_rank",
            "constraint_rank",
            "face_dimension",
        ]
    ]
    ms = [
        (1,),
        (1, 1),
        (1, 1, 1),
        (2,),
        (1, 1, 1, 1),
        (1, 2),
        (2, 2),
        (3,),
        (1, 3),
        (1, 1, 2, 2),
        (2, 3),
        (1, 2, 3),
        (4,),
        (3, 3),
        (2, 4),
        (1, 2, 4),
        (3, 4),
        (5,),
    ]
    for m in ms:
        table.append(list(map(str, ranks(m))))
    for m in [(7, 8), (9, 10), (1, 4, 5, 7)]:
        read(m)
    fname = home / "Face-checks.csv"
    if "--save" in sys.argv:
        with fname.open("w", encoding="utf-8", newline="") as h:
            csv.writer(h, lineterminator="\n").writerows(table)
    with fname.open(encoding="utf-8") as h:
        assert table == list(csv.reader(h))
    print(
        "constraint ranks verified for",
        len(ms),
        "block lists; readout checked for",
        len(ms) + 3,
    )
    print({s: "%.2g" % e for s, e in res.items()})
