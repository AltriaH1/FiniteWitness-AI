"""Find planes for two order-invariant tests. The search is optional.
Run fringe_order.py for independent outward checks of the reported planes.
"""

from fringe_evidence import tables, design, read_arrays
from scipy.optimize import minimize
from scipy.special import logsumexp
import numpy as np
import sys, json


def stat(Y, R, mode, n=14, rate=0.6, offset=1 / 3, amt=4 / 9, cl=0.985, limit=4 / 3):
    k = np.arange(14) * 2 * np.pi / 7
    theta = np.arange(n) * 2 * np.pi / n
    h = np.cos(k[None, :] - theta[:, None])
    z = offset + amt * h
    x = np.clip(rate * h / (1 - rate * h * z), -cl, cl)[None, :, :, None]
    V = design()[:, 1:3].T / 7

    def log_grad(v):
        u = v.reshape(3, 1, 14, 1)
        r = 1 + x * u
        p = 1 + x * Y[:, None, :, :] / np.where(R[:, None, :, :] > 0, R[:, None, :, :], 1)
        L = (R[:, None, :, :] * np.log(p / r)).sum((2, 3))
        G = -R[:, None, :, :] * x / r
        if mode == "pooled":
            p = r + x * (Y[:, None, :, :] - R[:, None, :, :] * u)
            L = np.log(p / r).sum((2, 3))
            G = (1 - R[:, None, :, :]) * x / p - x / r
        Z = logsumexp(L, axis=1)
        w = np.exp(L - Z[:, None])
        g = (G.sum(-1) * w[:, :, None]).sum(1)
        return (Z - np.log(n)).sum(), g.ravel(), w

    def score(v):
        return log_grad(v)[:2]

    def slack(v):
        return limit - np.linalg.norm(v.reshape(3, 14) @ V.T, axis=1).sum()

    def slopes(v):
        a = v.reshape(3, 14) @ V.T
        return -(a / np.maximum(1.0e-12, np.linalg.norm(a, axis=1, keepdims=True)) @ V).ravel()

    def obj(t):
        f, g = score(t)
        return f / 10, g / 10

    start = Y.sum(2) / R.sum(2).clip(min=0.001)
    res = minimize(
        obj,
        start.ravel(),
        jac=True,
        method="SLSQP",
        constraints=[dict(type="ineq", fun=slack, jac=slopes)],
        bounds=[(-1.0, 1.0)] * 42,
        options={"ftol": 1.0e-13, "maxiter": 200},
    )
    u = res.x
    m, g = score(u)
    d = slopes(u)
    use = (abs(u) < 0.98) & (abs(d) > 1.0e-3)
    t = max(1.0e-6, np.median(g[use] / d[use]))
    cost = np.sum(abs(g - t * d))
    b = m - g @ u - cost
    # Any plane is valid, including a non-optimal one.
    q, g, w = log_grad(u)
    return dict(
        t="%.10f" % t,
        anchor=[" ".join("%.10f" % x for x in row) for row in u.reshape(3, 14)],
        weights=[" ".join(str(int(round(10**13 * x))) for x in row) for row in w],
        log=b - t * limit,
        cost=cost,
        converged=bool(res.success),
    )


if __name__ == "__main__":
    raw, _ = read_arrays(sys.argv[1] if len(sys.argv) > 1 else None)
    out = {}
    for mode in ("loaded", "pooled", "all"):
        y, r = tables(raw, mode == "all")
        out[mode] = stat(y[:, :14] / 12, r[:, :14] / 12, mode)
    print(json.dumps(out, indent=2))
