"""Two-setting population-floor test from direct system-environment matrices.
Python 3.10+, NumPy. Keep next to face_processor.py and rigidity_metric.py.
"""

from face_processor import check, adj, res, interaction, sample
from rigidity_metric import build, constants
from collections import Counter
from itertools import product
from pathlib import Path
import sys, csv, math
import numpy as np
from scipy.linalg import block_diag, expm

rng = np.random.default_rng(94121)
tally = Counter()


def haar(d):
    return np.linalg.qr(sample((d, d)))[0]


def full(m, d):
    return [
        a
        for a in product(*(range(1 + d // s) for s in m))
        if sum(x * y for x, y in zip(m, a)) == d
    ]


def realization(m, d, a):
    v, ops = interaction(m)
    K = len(v)
    V = np.zeros((K, d, K, d), complex)
    h = 0
    for n, (_, s, act) in zip(a, ops):
        w = n * s
        U = act(np.eye(K * s))
        if w:
            V[:, h : h + w, :, h : h + w] = np.kron(U, np.eye(n)).reshape(K, w, K, w)
        h += w
    assert h == d
    return np.einsum("za,iajb,bt->izjt", haar(d), V, haar(d), optimize=True).reshape(
        K * d, K * d
    )


def columns(m, d, i, idx):
    # Stinespring columns for a pure program in block i, then complete arbitrarily.
    v, ops = interaction(m)
    K = len(v)
    s = m[i]
    U = ops[i][-1](np.eye(K * s)).reshape(K, s, K, s)
    W = np.zeros((K, d, K), complex)
    W[:, :s, :] = U[:, :, :, idx]
    Q = np.linalg.qr(W.reshape(K * d, K), mode="complete")[0][:, K:]
    V = np.empty((K * d, K, d), complex)
    V[:, :, 0] = W.reshape(K * d, K)
    V[:, :, 1:] = (Q @ haar(K * (d - 1))).reshape(K * d, K, d - 1)
    return V.reshape(K * d, K * d)


def measurements(m, d, V, rho, i, empty, eta):
    k = sum(s * s for s in m)
    g, b0, gamma = constants(k)
    v, D, T = build(m)
    C = D.reshape(k, k * k).T
    A = V.reshape(k, d, k, d).transpose(0, 2, 1, 3).reshape(k * k, d * d)
    coeff = np.linalg.lstsq(C, A, rcond=None)[0]
    Vp = (C @ coeff).reshape(k, k, d, d).transpose(0, 2, 1, 3).reshape(k * d, k * d)
    E = (A - C @ coeff).reshape(k * k, d, d)
    beta = np.linalg.norm(E)
    leakage = np.einsum("xab,bc,xac->", E, rho, E.conj(), optimize=True).real / k
    assert leakage + 1e-12 >= eta * beta**2 / k
    read = (V @ np.kron(v[:, None], np.eye(d))).reshape(k, d, d)
    Y = np.einsum("xab,bc,yac->xy", read, rho, read.conj(), optimize=True)
    check("state", np.trace(Y), 1.0)
    h = sum(s * s for s in m[:i])
    Q = (
        Y[h : h + m[i] ** 2, h : h + m[i] ** 2]
        .reshape(m[i], m[i], m[i], m[i])
        .trace(axis1=1, axis2=3)
    )
    q = np.trace(Q).real
    f = Q[-1, -1].real if empty else 0
    assert leakage + f + 1e-12 >= gamma * eta * q
    tally["unitaries"] += 1
    if beta >= b0:
        tally["large"] += 1
        return leakage, q, f
    X = coeff.reshape(k, d, d).transpose(1, 0, 2).reshape(d, k * d)
    Y = X.conj().T @ X
    check(
        "restricted products",
        (T @ Y.reshape(k, d, k, d).transpose(0, 2, 1, 3).reshape(k * k, d * d))
        .reshape(k, k, d, d)
        .transpose(0, 2, 1, 3)
        .reshape(k * d, k * d),
        adj(Vp) @ Vp,
    )
    u = beta * (2 + beta)
    r = u / g
    Zs = []
    Zps = []
    counts = []
    Z = []
    W = []
    h = 0
    for s in m:
        size = s * s * d
        B = (
            Y[h : h + size, h : h + size].reshape(s, s * d, s, s * d).trace(axis1=0, axis2=2)
            / s
        )
        h += size
        Zs.append(B)
        val, V0 = np.linalg.eigh(B)
        # Add tolerance only to classify exact zero modes in floating point.
        keep = val > r + 1e-11
        t = int(sum(keep))
        counts.append(t)
        T0 = adj(V0[:, keep]) * np.sqrt(val[keep])[:, None]
        Zps.append(adj(T0) @ T0)
        W.append(np.sqrt(s) * T0.reshape(t, s, d).reshape(s * t, d))
        Z.extend([B] * s)
    W = np.vstack(W)
    Ybar = block_diag(*Z)
    assert tuple(counts) in full(m, d)
    assert np.linalg.norm(Y - Ybar) <= r + 2e-9
    assert np.linalg.norm(np.eye(d) - adj(W) @ W, ord=2) <= u + np.sqrt(k) * r + 2e-9
    assert np.linalg.norm(np.eye(d) - W @ adj(W), ord=2) <= u + np.sqrt(k) * r + 2e-9
    if counts[i] == 0:
        tally["absent"] += 1
        assert q <= (beta + 2 * r) ** 2 + 1e-10
    elif empty:
        tally["singular"] += 1
        assert f + 1e-10 >= eta * (np.sqrt(0.5) - beta) ** 2
    else:
        raise AssertionError
    return leakage, q, f


def tests():
    table = [
        [
            "blocks",
            "d",
            "watched_group",
            "reason",
            "K",
            "cutoff",
            "gamma",
            "eta",
            "mean_gap",
            "fixed_error_calls",
        ]
    ]
    for m, d, i, empty in [
        ((2,), 2, 0, True),
        ((1, 2), 3, 1, True),
        ((2, 3), 4, 1, False),
        ((2, 3), 5, 0, True),
        ((2, 3), 6, 1, True),
        ((2, 4), 5, 1, False),
        ((3, 4), 6, 1, False),
        ((1, 1, 2), 2, 2, True),
        ((2, 2), 3, 1, False),
    ]:
        k = sum(s * s for s in m)
        g, b0, gamma = constants(k)
        choices = full(m, d)
        assert empty or all(a[i] == 0 for a in choices)
        phi = haar(d)[:, 0]
        # One arbitrary state and the saturating minimum population in d-1 directions.
        eta = 0.02 / d
        rho = eta * np.eye(d) + (1 - d * eta) * np.outer(phi, phi.conj())
        for a in choices:
            U = realization(m, d, a)
            H = sample((k * d, k * d))
            H = (H + adj(H)) / np.linalg.norm(H + adj(H))
            for scale in [0, 0.03, 0.4, 0.85, 3, 50]:
                V = expm(1j * scale * b0 * H) @ U
                measurements(m, d, V, rho, i, empty, eta)
        for _ in range(2):
            measurements(m, d, haar(d * k), rho, i, empty, eta)
        # Uniform mixture over pure preparations. The last row in a singular group is empty.
        pack = []
        for j, s in enumerate(m):
            rank = s - int(empty and i == j)
            assert rank > 0
            for t in range(rank):
                pack.append((columns(m, d, j, t), 1 / len(m) / rank))
        a0 = 1 / len(m)
        a1 = sum(
            t * np.array(measurements(m, d, U, np.diag([1] + [0] * (d - 1)), i, empty, 0.0))
            for U, t in pack
        )
        check("ideal losses", a1, np.array([0, a0, 0]))
        errs = []
        for eps in [eta, eta / 10, eta / 100]:
            r0 = np.diag([1 - (d - 1) * eps] + [eps] * (d - 1))
            l, q, f = sum(
                t * np.array(measurements(m, d, U, r0, i, empty, eps)) for U, t in pack
            )
            errs.append((l + f + gamma * eps * (a0 - q)) / eps)
            assert l + f + 1e-11 >= gamma * eps * q
        # The score includes the known eps-dependent coefficient of the group measurement.
        check("quadratic score", errs[0] - errs[1], 10 * (errs[1] - errs[2]))
        calls = math.ceil(16 * math.log(20) / (gamma * eta * a0 * a0))
        table.append(
            list(
                map(
                    str,
                    [
                        "+".join(map(str, m)),
                        d,
                        i + 1,
                        "null" if empty else "absent",
                        k,
                        "%.9g" % b0,
                        "%.9g" % gamma,
                        "%.9g" % eta,
                        "%.9g" % (gamma * eta * a0 / 2),
                        calls,
                    ],
                )
            )
        )
    return table


if __name__ == "__main__":
    table = tests()
    print(dict(tally))
    print({s: "%.2g" % e for s, e in res.items()})
    path = Path(__file__).resolve().with_name("Floor-test.csv")
    if "--save" in sys.argv:
        with path.open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(table)
    with path.open(encoding="utf-8") as f:
        assert list(csv.reader(f)) == table
