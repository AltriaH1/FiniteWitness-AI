"""Find a short dual certificate for the exploratory array-level fringe bound.

Requires scipy. No optimizer is needed to check the resulting inequalities.
"""

import sys
import numpy as np
from scipy.optimize import linprog
from clock_array import read_arrays, encode, design, parity, asvars


def planes(t, X, Y, R, bets):
    u = X @ t
    r = 1 + bets[:, :, None] * u[None, :, None]
    p = r + bets[:, :, None] * (Y[None, :, :] - R[None, :, :] * u[None, :, None])
    assert min(p.min(), r.min()) > 0
    grad = ((1 - R) * bets[:, :, None] / p - bets[:, :, None] / r).sum(2) @ X
    val = np.log(p / r).sum((1, 2))
    return val - grad @ t, grad


def data(path=None):
    arr, pop = map(encode, read_arrays(path))
    Y = parity(arr).mean(2)
    R = (arr >= 0).mean(2)
    D = np.isin(pop, [0, 4, 8]).mean(2)
    V = (pop >= 0).mean(2)
    return Y, R, D, V


def estimate(path=None):
    Y, R, D, V = data(path)
    X = design(15)
    phase = 2 * np.pi * np.arange(32) / 32
    coeff = np.r_[[[0, np.cos(p), np.sin(p)] for p in phase], [[1, 0, 0], [-1, 0, 0]]]
    bets = 0.99 * coeff @ X.T
    K = len(bets)
    B = np.log(K**3 / 0.04)
    stats = [(Y[j::3], R[j::3]) for j in range(3)]
    anchors = [np.linalg.pinv(X) @ (z.sum(1) / r.sum(1)) for z, r in stats]
    unit = np.array([t[1:] / np.linalg.norm(t[1:]) for t in anchors])
    fit = np.array(anchors)
    sol = []
    for it in range(6):
        terms = [planes(t, X, z, r, bets) for t, (z, r) in zip(fit, stats)]
        b = np.concatenate([f[0] for f in terms])
        g = np.stack([f[1] for f in terms])
        rows = np.zeros((3, 4, 3 * K + 1))
        for q in range(3):
            rows[q, :3, q * K : q * K + K] = g[q].T
            rows[q, 3, q * K : q * K + K] = 1
            rows[q, 3, -1] = -1
        rhs = np.pad(-unit, [(0, 0), (1, 1)])
        o = linprog(np.r_[-b, B], A_eq=rows.reshape(12, -1), b_eq=rhs.ravel(), method="highs")
        assert o.success
        w = o.x[:-1].reshape(3, K)
        point = o.eqlin.marginals.reshape(3, 4)[:, :3]
        sol.append(
            dict(
                lower=-o.fun,
                t=o.x[-1],
                weights=[[[int(j), float(row[j])] for j in np.nonzero(row)[0]] for row in w],
                anchors=fit,
                point=point.copy(),
                direction=unit.copy(),
            )
        )
        if np.max(abs(point @ X.T)) > 0.85:
            break
        fit = 0.7 * fit + 0.3 * point
    z = np.ones((1, 1))
    u = D.sum() / V.sum()
    for _ in range(5):
        x, g = planes(np.array([u]), z, D, V, 4 * z)
        u = float((np.log(100) - x[0]) / g[0, 0])
    P = u
    S = max(m["lower"] for m in sol)
    assert S > 2 / np.sqrt(3)
    return dict(
        points=[m["lower"] for m in sol],
        witness=max(sol, key=lambda m: m["lower"]),
        P=P,
        S=S,
        L=P / 2 + np.sqrt((S * S - P * P) / 12),
        rephased_upper_from_lower_inputs=(P + S) / 3,
        descriptive_only=True,
    )


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("run with assertions")
    print(asvars(estimate(sys.argv[1] if len(sys.argv) > 1 else None)))
