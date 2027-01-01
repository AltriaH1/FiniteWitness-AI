"""Construct phase atoms for four tracial unitaries and check a finite Fourier version.
Python 3.10+ and NumPy. Run with --save to write Four-checks.csv.
The convention is C_ij = phi(U_j^* U_i). Rows of an atom array are phase vectors.
"""

import numpy as np
from pathlib import Path
import sys, csv

rng = np.random.default_rng(412355)


def adj(X):
    return X.conj().T


def error(A, B):
    return float(abs(A - B).max())


def random(d):
    return rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))


def unit(d):
    L, _, R = np.linalg.svd(random(d))
    return L @ R


def density(d):
    b = random(d)
    r = b @ adj(b)
    return r / r.trace().real


def gram(V, rho):
    return np.array([[np.trace(rho @ adj(B) @ A) for B in V] for A in V])


def assemble(w, Z):
    return Z.T @ (w[:, None] * Z.conj())


def split3(X):
    """A 3 x 3 complex correlation into at most rank(X) phase atoms.
    For rank two choose an equal-modulus image by projective geometry.
    Two real linear constraints on the three Bloch coordinates leave a direction.
    """
    assert error(np.diag(X), np.ones(3)) < 1e-10
    E = X.copy()
    weights = []
    points = []
    for _ in range(3):
        val, U = np.linalg.eigh((E + adj(E)) / 2)
        assert val.min() > -1e-10
        pos = val > 1e-11
        L = U[:, pos] * np.sqrt(val[pos])
        r = L.shape[1]
        if r == 0:
            break
        if r == 3:
            v = np.linalg.solve(L, np.ones(3))
        elif r == 2:
            A = np.array([np.outer(b.conj(), b) for b in L])
            D = A[1:] - A[:1]
            sx = np.array([[0, 1], [1, 0]], complex)
            sy = np.array([[0, -1j], [1j, 0]], complex)
            sz = np.diag([1, -1])
            P = [sx, sy, sz]
            axes = np.array([[np.trace(d @ p).real for p in P] for d in D])
            n = np.linalg.svd(axes)[2][-1]
            v = np.linalg.eigh(sum(a * p for a, p in zip(n, P)))[1][:, -1]
        else:
            v = np.ones(1)
        col = L @ (v / np.linalg.norm(v))
        assert np.ptp(abs(col) ** 2) < 2e-10
        w = np.mean(abs(col) ** 2)
        if w < 1e-14:
            break
        z = col / abs(col)
        points.append(z / z[0])
        weights.append(w)
        E -= np.outer(col, col.conj())
    weights = np.asarray(weights)
    points = np.asarray(points)
    assert abs(sum(weights) - 1) < 2e-10 and np.min(weights) > 0
    assert error(assemble(weights, points), X) < 2e-10
    return weights, points


def reduce(w, Z):
    """Caratheodory compression in the 12 off-diagonal real coordinates."""
    w = w.copy()
    i, j = np.triu_indices(4, 1)
    X = Z[:, i] * Z[:, j].conj()
    B = np.c_[np.ones(len(w)), X.real, X.imag].T
    while len(w) > 13:
        n = np.linalg.svd(B[:, :14])[2][-1]
        ix = np.where(n > 0)[0]
        t = ix[np.argmin(w[ix] / n[ix])]
        w[:14] -= n * (w[t] / n[t])
        w = np.delete(w, t)
        Z = np.delete(Z, t, axis=0)
        B = np.delete(B, t, axis=1)
    assert w.min() > -1e-12 and abs(sum(w) - 1) < 1e-10
    return w, Z


def phase_atoms(V, rho=None, m=None):
    """Use spectral conditioning if m is None, else finite Fourier sampling."""
    I, A, B, C = V
    d = len(A)
    triples = [I, B, C]
    pieces = []
    if m is None:
        # This branch is for the normalized trace. Sample unitary matrices
        # here have simple spectrum except in separate degenerate fixtures.
        t, U = np.linalg.eig(A)
        assert error(adj(U) @ U, I) < 1e-9
        for h, v in zip(t, U.T):
            pieces.append((h, np.outer(v, v.conj()) / d))
    else:
        powers = [np.linalg.matrix_power(A, s) for s in range(m)]
        g = np.sin(np.pi * np.arange(1, m + 1) / (m + 1)) * np.sqrt(2 / (m + 1))
        roots = np.exp(2j * np.pi * np.arange(m + 1) / (m + 1))
        for h in roots:
            T = sum(a * h.conjugate() ** s * X for s, (a, X) in enumerate(zip(g, powers)))
            pieces.append((h, T @ rho @ adj(T) / (m + 1)))
    w = []
    Z = []
    for h, D in pieces:
        mass = np.trace(D).real
        if mass < 1e-13:
            continue
        weights, points = split3(gram(triples, D / mass))
        w.extend(mass * weights)
        for z in points:
            Z.append([z[0], h * z[0], z[1], z[2]])
    w, Z = np.array(w), np.asarray(Z)
    assert error(abs(Z), np.ones_like(w[:, None])) < 1e-11
    assert abs(w.sum() - 1) < 2e-10
    a, X = reduce(w, Z)
    assert error(assemble(a, X), assemble(w, Z)) < 2e-10
    return assemble(a, X), len(w), len(a)


def run():
    zero = np.ones((3, 3), complex)
    cube = np.exp(2j * np.pi * np.arange(3) / 3)
    rank2 = (zero + np.outer(cube, cube.conj())) / 2
    for j, M in enumerate([zero, rank2, np.eye(3, dtype=complex)], start=1):
        assert len(split3(M)[0]) == j
    rows = []
    for d in [1, 2, 3, 4, 5, 8, 13, 21]:
        for trial in range(4):
            L = [unit(d) for _ in range(4)]
            I = np.eye(d)
            V = [I] + [adj(L[0]) @ U for U in L[1:]]
            if trial == 0:
                V[1] = np.diag(np.arange(d) % 2 * 2 - 1)
            A = V[1]
            Q = I / d
            target = gram(V, Q)
            if trial:
                assert error(target, gram(L, Q)) < 1e-11
            X, n, r = phase_atoms(V)
            er = error(X, target)
            assert er < 2e-10
            rows.append([d, trial, "spectral", 0, n, r, er, er, 0.0])
            B = density(d)
            rho = 0.998 * Q + 0.002 * B
            diff = sum(abs(np.linalg.eigvalsh(A @ rho @ adj(A) - rho)))
            for m in [2, 5, 16, 41]:
                eta = np.cos(np.pi / (m + 1))
                Y = target.copy()
                Y[1, [0, 2, 3]] *= eta
                Y[[0, 2, 3], 1] *= eta
                X, n, r = phase_atoms(V, Q, m)
                er = error(X, Y)
                assert er < 2e-10
                rows.append([d, trial, "sine", m, n, r, er, error(X, target), 1 - eta])
                X, n, r = phase_atoms(V, rho, m)
                b = 1 - eta + (m - 1) * diff / 2
                er = error(X, gram(V, rho))
                assert er <= b + 2e-10
                rows.append([d, trial, "perturbed", m, n, r, max(0, er - b), er, b])
    for mode in ["spectral", "sine", "perturbed"]:
        R = [a for a in rows if a[2] == mode]
        print(
            mode,
            len(R),
            "max atoms",
            max(a[5] for a in R),
            "max residual or violation",
            format(max(a[6] for a in R), ".4g"),
        )
    print("All checks passed")
    if "--save" in sys.argv:
        with open(
            Path(__file__).with_name("Four-checks.csv"), "w", encoding="utf8", newline=""
        ) as out:
            writer = csv.writer(out, lineterminator="\n")
            writer.writerow(
                [
                    "d",
                    "sample",
                    "method",
                    "m",
                    "terms_before",
                    "terms_after",
                    "residual_or_excess",
                    "error_to_original",
                    "guarantee",
                ]
            )
            for row in rows:
                writer.writerow(row[:6] + [format(v, ".8g") for v in row[6:]])


if __name__ == "__main__":
    run()
