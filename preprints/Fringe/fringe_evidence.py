"""Search for auxiliary planes for a one-frame dimension test.

The solver has no role in the proof. Independently check numerical certificates
with fringe_cert.py. Read Clock-single-test.md before interpreting the numbers.
Rows are replayed in an artificial interleaving, not a claim of chronology.
"""

import sys
import numpy as np
from scipy.optimize import minimize
from clock_array import read_arrays, asvars


def tables(raw, all_slots=False, frame=4):
    a, b = np.split(raw[:, :, frame, :], 2, axis=-1)
    y = 1 - 2 * (a != b)
    L, R = np.split(raw[:, :, 1, :], 2, axis=-1)
    ok = (L & R) if not all_slots else np.ones_like(L)

    def matrix(z):
        return z.sum(2).reshape(15, 3, 31).transpose(1, 0, 2)

    return matrix(y * ok), matrix(ok)


def design():
    p = np.arange(14) * np.pi / 7
    return np.column_stack((np.ones(14), np.cos(2 * p), np.sin(2 * p), np.cos(p), np.sin(p)))


def proposal(Y, R, rate=0.6, warm=2):
    """Fixed, predictable proposal in the round-interleaved order."""
    assert Y.shape == R.shape == (3, 14, 31)
    X = design()
    W = X.T / 7
    W[0] *= 0.5
    Z = Y.cumsum(2) / R.cumsum(2).clip(min=0.001)
    coef = W @ Z
    d = coef[:, 1:3, :]
    unit = d / np.maximum(0.01, np.linalg.norm(d, axis=1, keepdims=True))
    h = X[:, 1:3] @ unit
    z = (X @ coef - 0.06 * h).clip(-1, 1)
    history = (rate * h / (1 - rate * h * z)).clip(-0.985, 0.985)
    return np.concatenate((np.zeros((3, 14, warm)), history[:, :, warm - 1 : -1]), axis=2)


def search(Y, R, rate=0.6, warm=2, limit=4 / 3):
    """Arbitrary means at the 42 settings, not a harmonic model for inference."""
    x = proposal(Y, R, rate, warm)
    V = design()[:, 1:3].T / 7

    def score(v):
        u = v.reshape(3, -1, 1)
        r = 1 + x * u
        p = r + x * (Y - R * u)
        return np.log(p / r).sum(), (((1 - R) * x / p - x / r).sum(2)).ravel()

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
    return dict(
        opt_ok=bool(res.success),
        anchor=u.reshape(3, 14),
        local_log=m,
        t=t,
        l1_error=cost,
        B=b,
        lower_log=b - t * limit,
        bound_05=(b - np.log(20)) / t,
        bound_3072=(b - np.log(20 * 3072)) / t,
        bound_32768=(b - np.log(20 * 32768)) / t,
        drift_cost=np.abs(
            (1 - R) * x / (1 + x * Y + x * (1 - R) * u.reshape(3, 14, 1))
            - x / (1 + x * u.reshape(3, 14, 1))
        ).sum()
        / t,
    )


def fit(raw):
    out = {}
    for name in ("loaded", "all"):
        y, r = tables(raw, name == "all")
        Y, R = y[:, :14] / 12, r[:, :14] / 12
        vals = search(Y, R)
        tests = []
        for warm in (1, 2, 4, 6):
            for rate in (0.5, 0.6, 0.7):
                a = search(Y, R, rate, warm)
                tests.append([warm, rate, a["lower_log"], a["bound_05"]])
        out[name] = dict(
            plane=vals, pilot_rate_log_lower=tests, criterion="lower_log applies to S <= 4/3"
        )
    return out


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(asvars(fit(read_arrays(sys.argv[1] if len(sys.argv) > 1 else None)[0])))
