"""Check the spectrum theorem in two ways, using complex states.
* Compare a restricted unitary with the block partial trace channel on every input matrix unit.
* Use a linear program over eigenvalue allocations to reconstruct its entire induced program.
Python 3.10+, NumPy, SciPy. Keep this file next to face_processor.py.
"""

import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import linprog
from itertools import permutations
from collections import Counter
from face_processor import interaction, coefficients, adj, check, res

rng = np.random.default_rng(79871)


def unitary(n):
    return np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]


def pack(m, d, lo=0):
    """Integer multiplicities, lo <= occupied <= d."""
    if not m:
        if lo <= 0:
            yield ()
        return
    for a in range(d // m[0] + 1):
        for tail in pack(m[1:], d - a * m[0], lo - a * m[0]):
            yield (a,) + tail


def vertices(m, spec):
    # Brute force for small examples. Permute eigenvalue labels directly.
    d = len(spec)
    for a in pack(m, d, np.count_nonzero(spec)):
        n = sum(x * y for x, y in zip(m, a))
        b = np.repeat(a, m)
        bins = np.repeat(np.arange(sum(m)), b)
        for order in set(permutations(spec)):
            if any(order[n:]):
                continue
            z = np.bincount(bins, weights=order[:n], minlength=sum(m))
            yield tuple(z), (a, order)


def recover(m, spec, target, expected=True):
    D = dict(vertices(m, tuple(spec)))
    if not D:
        assert not expected
        return 0
    A = np.array(list(D)).T
    lp = linprog(
        np.zeros(A.shape[1]),
        A_eq=A,
        b_eq=target,
        method="highs",
        options={"primal_feasibility_tolerance": 1e-9},
    )
    assert lp.success == expected, (lp.message, m, target)
    if not expected:
        assert lp.status == 2
        return 0
    out = np.zeros(sum(m))
    for j in np.flatnonzero(lp.x > 0):
        a, order = D[tuple(A[:, j])]
        i = 0
        t = 0
        for size, rep in zip(m, a):
            if rep:
                h = order[i : i + size * rep]
                out[t : t + size] += lp.x[j] * np.reshape(h, (size, rep)).sum(axis=1)
            t += size
            i += size * rep
        assert sum(order[i:]) == 0
    check("allocation replay", out, target)
    check("coin mass", np.sum(lp.x), 1)
    return len(D)


def channel(V, rho):
    # V has shape system_out x aux_out x system_in x aux_in.
    return np.einsum("uakb,bc,valc->ukvl", V, rho, V.conj(), optimize=True)


def trial(m, spec, counts):
    d = len(spec)
    r = np.count_nonzero(spec)
    rho = np.diag(spec[:r])
    dim = sum(x * y for x, y in zip(m, counts))
    assert d >= dim >= r
    v, ops = interaction(m)
    k = len(v)
    J = unitary(d)[:, :dim]
    W = unitary(dim)[:, :r]
    R = W @ rho @ adj(W)
    i = 0
    lam = []
    sigma = []
    Z = np.zeros((k, dim, k, dim), complex)
    Y = np.zeros((k, k, k, k), complex)
    for (_, a, act), t in zip(ops, counts):
        w = a * t
        U = act(np.eye(k * a)).reshape(k, a, k, a)
        if t:
            Z[:, i : i + w, :, i : i + w] = np.kron(
                U.reshape(k * a, k * a), np.eye(t)
            ).reshape(k, w, k, w)
        S = R[i : i + w, i : i + w].reshape(a, t, a, t).trace(axis1=1, axis2=3)
        sigma.append(S)
        lam.extend(np.maximum(0, np.linalg.eigvalsh(S)))
        Y += channel(U, S)
        i += w
    V = np.einsum("ai,uilj,jb->ualb", J, Z, W, optimize=True)
    T = V.reshape(k * d, k * r)
    check("isometry", adj(T) @ T, np.eye(k * r))
    check("Choi matrix", channel(V, rho), Y)
    readout = block_diag(*[np.kron(x, np.eye(a) / a) for x, a in zip(sigma, m)])
    if len(readout) < k:
        readout = block_diag(np.zeros((1, 1)), readout)
    check("readout", np.einsum("ujvl,j,l->uv", Y, v, v), readout)
    # Decompose the restricted action in independent system coefficients.
    C = coefficients(m, ops, k)
    X = np.linalg.lstsq(
        C.reshape(len(C), k * k).T, V.transpose(0, 2, 1, 3).reshape(k * k, d * r), rcond=None
    )[0].reshape(-1, d, r)
    check("coefficient replay", np.einsum("tul,tab->ualb", C, X), V)
    i = 0
    rows = []
    for a, t in zip(m, counts):
        M = X[i : i + a * a].reshape(a, a, d, r).transpose(0, 2, 1, 3).reshape(a, d, a * r)
        for B in M:
            assert np.linalg.matrix_rank(B, tol=1e-8) == min(t, a * r)
            check("equal Gram", adj(B) @ B, adj(M[0]) @ M[0])
            for A in rows:
                check("orthogonal", adj(A) @ B, 0.0)
            rows.append(B)
        i += a * a
    return recover(m, spec, lam)


if __name__ == "__main__":
    sizes = [(1, 1), (2,), (1, 2), (2, 2), (2, 3), (1, 1, 2), (1, 3)]
    spectra = [
        [1, 0, 0, 0],
        [0.6, 0.4, 0, 0],
        [0.4, 0.3, 0.2, 0.1],
        [0.5, 0.2, 0.2, 0.1, 0],
        [0.5, 0.3, 0.2, 0, 0, 0],
        [0.3, 0.2, 0.2, 0.1, 0.1, 0.1],
        [0.25, 0.25, 0.25, 0.25, 0, 0, 0],
    ]
    total = Counter()
    checks = 0
    for m in sizes:
        for spec in spectra:
            a = list(pack(m, len(spec), np.count_nonzero(spec)))
            if not a:
                continue
            for j in rng.choice(len(a), min(3, len(a)), replace=False):
                total["lp_columns"] += trial(m, spec, a[j])
                total["singular" if min(spec) == 0 else "faithful"] += 1
    # An arbitrarily small positive floor can obstruct exact simulation.
    for eps in [1e-3, 1e-7, 1e-12]:
        recover([2, 3], [1 - 3 * eps, eps, eps, eps], [0.25, 0.25, 1 / 6, 1 / 6, 1 / 6], False)
        checks += 1
    recover([2, 3], [1, 0, 0, 0], [0.25, 0.25, 1 / 6, 1 / 6, 1 / 6])
    recover([2, 3], [0.25] * 4, [0.25, 0.25, 1 / 6, 1 / 6, 1 / 6], False)
    recover([2, 3], [0.25, 0.25, 1 / 6, 1 / 6, 1 / 6], [0.25, 0.25, 1 / 6, 1 / 6, 1 / 6])
    recover([2, 3], [0.2] * 5, [0.25, 0.25, 1 / 6, 1 / 6, 1 / 6], False)
    print(dict(total), "additional feasible", 2, "additional infeasible", checks + 2)
    print({s: "%.2g" % e for s, e in res.items()})
