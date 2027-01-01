"""Explicit signed phase experiment. Enumerate all 4^9 outcomes of each
nine-group extension before white admixture. Requires phase_moments.py,
phase_parity_replay.py, phase_parity.py, NumPy and the standard library.

The experiment diagnoses a particular assignment. Exclusion of *every*
assignment at level five uses the proof in Phase-moments.md.
"""

import numpy as np
from itertools import product, combinations
from math import comb, pi
import csv
import sys
from phase_parity_replay import System
from phase_moments import weights, ordinary


def sign_grid(m):
    assert m == 9
    d = np.array(list(product([-1, 1], repeat=m)))
    layer = (d > 0).sum(axis=1)
    a, b = weights(m), ordinary(m)
    w = np.array([float((a[j] + 9 * b[j]) / 10) / comb(m, j) for j in layer])
    assert abs(w.sum() - 1) < 1e-13
    # Check all 256 square-free monomials of sign degree up to four.
    V = np.array(
        [d[:, subset].prod(axis=1) for j in range(5) for subset in combinations(range(m), j)]
    )
    assert V.shape == (256, 512)
    eig = np.linalg.eigvalsh((V * w) @ V.T)
    assert eig.min() > -1e-11
    print(
        "cube Gram",
        len(V),
        "minimum eigenvalue",
        format(eig.min(), ".4g"),
        "negative mass",
        format(-w[w < 0].sum(), ".6g"),
    )
    return d, w


def generate(S, d, H):
    # H is one batch of ordinary auxiliary coins. d gives latent signs.
    # Every displayed coordinate is evaluated as a phase from unit values.
    lay = []
    for i in range(S.m):
        sign = d[None, :, i]
        aux = H[:, i, None]
        if i < S.q:
            plus = sign * S.orient(i) > 0
            u = np.where(plus, 1, aux)
            v = np.where(plus, 1, -aux)
            t1 = np.where(plus, 1, np.where(aux > 0, 0.6 - 0.8j, -1))
            t2 = np.where(plus, 1, np.where(aux > 0, 1j, -0.6 - 0.8j))
            lay += [u, v, t1, t2]
        else:
            A = (S.kappa + 1j * np.sqrt((1 - S.kappa) * (1 + S.kappa)) * aux) * np.ones_like(
                sign
            )
            lay += [A, A * (S.c + 1j * S.s * sign), A * (S.c - 1j * S.s * sign)]
    Z = np.stack(lay, axis=-1)
    Z *= Z[:, :, 4 * S.q, None].conj()
    assert np.max(abs(Z[:, :, 4 * S.q] - 1)) < 1e-12
    assert np.max(abs(abs(Z) - 1)) < 1e-12
    return Z.reshape(-1, S.n)


def observations(S, Z):
    values = []
    for j in range(S.m):
        i = S.ix[j]
        if j < S.q:
            x = S.orient(j) * (Z[:, i] + Z[:, i + 1] - 1).real
        else:
            x = (Z[:, i + 1] - Z[:, i + 2]).imag / (2 * S.s)
        values.append(x)
    return np.stack(values, axis=1)


def check(k, d, w):
    S = System(9, k)
    total = 0
    gram = 0
    pair = 0
    seen = 0
    tau = pi / 2
    for H in np.array_split(d, 32):
        Z = generate(S, d, H)
        p = np.tile(w, len(H)) / len(d)
        X = observations(S, Z)
        T = X.sum(axis=1)
        pair += (p * Z.T) @ Z.conj()
        u = np.exp(1j * tau * X[:, :4].sum(axis=1))
        v = np.exp(-1j * tau * X[:, 4:].sum(axis=1))
        ph = np.column_stack([u, v, 1j * T * u])
        gram += ((p * ph.T) @ ph.conj()).real
        total += p @ np.array([np.cos(pi * T) + 1, T * T, -np.sin(tau * T) * T]).T
        seen += len(T)
    err = np.max(abs(pair - S.target()))
    assert err < 2e-11
    assert seen == 4**9
    assert abs(total[1] - gram[2, 2]) < 1e-11 and abs(total[2] - gram[1, 2]) < 1e-11
    assert abs(gram[0, 2]) < 1e-11 and abs(total[0]) < 1e-12
    lam = np.linalg.eigvalsh(gram)[0]
    assert lam < -0.1 and total[1] < 0.951**2 and total[0] < 0.008
    print(
        S.n,
        seen,
        "pair error",
        format(err, ".4g"),
        "slope",
        format(total[2], ".9g"),
        "minimum eigenvalue",
        format(lam, ".9g"),
    )
    return [
        S.n,
        9,
        k,
        seen,
        *["%.9f" % x for x in [total[1], total[2], lam]],
        "yes" if abs(total[0]) < 1e-12 else "no",
    ]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    d, w = sign_grid(9)
    result = [check(k, d, w) for k in range(8, 0, -1)]
    if "--save" in sys.argv:
        with open("Phase-moment-replay.csv", "w", encoding="ascii", newline="") as f:
            wr = csv.writer(f, lineterminator="\n")
            wr.writerow(
                "n groups special signed_outcomes second_moment slope_at_half_pi minimum_eigenvalue final_cos_near_minus_one".split()
            )
            wr.writerows(result)
