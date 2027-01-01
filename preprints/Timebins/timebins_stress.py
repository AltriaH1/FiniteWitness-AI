"""Stress tests for static optical frames, spin-one response and phase drift.
No astronomical data. Python, NumPy, SciPy, and timebins_optics.py alongside.
"""

import os

for _k in ("MKL_NUM_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_k] = "1"
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from math import comb, sqrt
import numpy as np
import warnings
from scipy.optimize import OptimizeWarning

warnings.filterwarnings(
    "ignore", message="Unrecognized options detected: .*threads.*", category=OptimizeWarning
)
from scipy.optimize import linprog, minimize_scalar
from timebins_optics import tet, near, gain, lower, basis, amp, adj

if not __debug__:
    raise RuntimeError("Enable assertions")
rng = np.random.default_rng(302601)


def dcrit(m):
    return (sqrt(2 * m * m - 1) - 1) / m


def ucrit(m):
    v = sqrt(2 - dcrit(m)) / 2
    return v / (1 - v)


def limit(u):
    v = u / (1 + u)
    D = 2 - 4 * v * v
    # Even part is rational in squared dot product s.
    a = (5 + 2 * D) / 4
    b = (D + 1) / 2

    def f(y):
        return b * (2 * a - y / 2) / (a * a + (a / 2 - b * b) * y + y * y / 16)

    # Derivative has sign 2 b^2-3a/2 -s/4+s^2/(32a).
    root = 4 * a - np.sqrt(16 * a * a - 32 * a * (2 * b * b - 1.5 * a))
    arg = min(max(root, 0.0), 1.0)
    best = f(arg)
    grid = np.linspace(0.0, 1.0, 1001)
    assert best >= max(f(grid)) - 1e-12
    return 4 * (1 + u) * best / ((1 + 2 * u) * (2 + u)), arg


def mub(m):
    rows = [np.eye(m)]
    a = np.arange(m)
    om = np.exp(2j * np.pi / m)
    for k in range(m):
        rows.append(om ** ((np.outer(a, a) + k * (a * a)) % m) / np.sqrt(m))
    return np.vstack(rows) / np.sqrt(m + 1)


def hesse():
    seed = np.array([0, 1, -1], complex) / sqrt(2)
    return np.array(
        [
            np.roll(seed, k) * np.exp(2j * np.pi * np.arange(3) * i / 3)
            for k in range(3)
            for i in range(3)
        ]
    ) / sqrt(3)


def verify(W, u, k):
    m = W.shape[1]
    near(adj(W) @ W, np.eye(m))
    weights = np.sum(abs(W) ** 2, axis=1) / m
    v = u / (1 + u)
    D = 2 - 4 * v * v
    X = abs(W @ adj(W)) ** 2 / (m * m * np.outer(weights, weights))

    def ev(Y):
        return weights @ Y @ weights

    near(ev(X), 1 / m)
    e = ev(X**2) - 2 / (m * (m + 1))
    assert e >= -1e-12
    A = D * (k * k + 1) + 4 * k
    B = D * D * k * k + 2 * D * k - 2 * k * k + 2
    H = (D + 2) * (k * k + D * k + 1) ** 2
    L = H + A - (2 * k + 1 + D) * B
    fg = ev(X * (1 + X) / (1 + D * X + X**2))
    slack = B + L / m - k * k * A * 2 / (m * (m + 1)) - H * fg
    g = ev((1 - X) * (k * X - 1) ** 2 * (B + A * X) / (1 + D * X + X**2))
    near(slack, k * k * A * e + g, 5e-9)
    if B >= -1e-10:
        assert slack >= -1e-8
    if m == 2:
        t = 2 * X - 1
        P = (1 - X) * (3 * X - 1) ** 2
        p = ev(P)
        assert slack + 1e-9 >= 3 * e * 4 + p / 30
        m3 = ev(t**3)
        m4 = ev(t**4)
        if 4 * e <= 1 / 36:
            assert m3 <= 1 - 3 * m4 + 28 * e + 4.5 * sqrt(max(0, 4 * e * p)) + 1e-10
        Wz = 1 - ev(np.ones_like(X) * (1 - 2 * abs(W[:, 0]) ** 2 / (m * weights)) ** 2)
        eta, _ = limit(u)
        assert gain(W, u) <= eta * (1 + u / 2) / (1 + u) ** 2 * Wz + 1e-10
    return slack


def random_frame(n, m):
    return np.linalg.qr(rng.normal(size=(n, m)) + 1j * rng.normal(size=(n, m)))[0]


def frame_checks():
    for m in (3, 5, 7):
        near(verify(mub(m), ucrit(m), m), 0, 2e-8)
    U = hesse()
    V = mub(3)
    near(verify(U, 0, 4), 0, 1e-9)
    assert gain(U, 0) > gain(V, 0)
    assert gain(U, ucrit(3)) < gain(V, ucrit(3))
    print(
        "3 modes: SIC and complete MUB",
        gain(U, 0),
        gain(V, 0),
        gain(U, ucrit(3)),
        gain(V, ucrit(3)),
    )
    for u in np.linspace(0, 1, 21):
        near(verify(tet(), u, 3), 0, 2e-10)
    n = 0
    for m in [2, 3, 4, 5, 6]:
        for k in range(130):
            W = random_frame(int(rng.integers(m, m * m + 14)), m)
            u = rng.uniform()
            verify(W, u, m + 1)
            n += 1
    print(n, "random frame checks and exact-geometry examples")
    # Nearly aligned pair of bases checks sharpness at the phase-loss threshold.
    for u in np.linspace(0, 1, 31):
        scale, s = limit(u)
        t = min(0.999, sqrt(s))
        a, b = sqrt((1 + t) / 2), sqrt((1 - t) / 2)
        eps = 0.00001
        R = np.vstack([np.eye(2) * sqrt(1 - eps), np.array([[a, b], [-b, a]]) * sqrt(eps)])
        verify(R, u, 3)
        L = (1 + u / 2) / (1 + u) ** 2

        def target(angle):
            x = (1 + angle) / 2
            d = 2 - 4 * (u / (1 + u)) ** 2

            def resp(y):
                return (d + 2 * y) / (1 + d * y + y * y)

            return 4 * (1 + u) * (resp(x) + resp(1 - x)) / 2 / ((1 + 2 * u) * (2 + u))

        near(gain(R, u) / (eps * (1 - t * t) * L), (1 - eps) * target(t), 3.0e-6)
        near(target(min(1 - 1.0e-9, sqrt(s))), scale, 2.0e-9)
    print("31 phase thresholds", limit(0), limit(1))


def ctrl(u, eta):
    t = eta * eta
    v = u / (1 + u)

    def F(r):
        return r / (1 - v * v * r)

    def slope(z):
        return (F(4 * t * z * (1 - z)) - F(1)) / z

    lo = 1 / (1 + t)
    z = minimize_scalar(
        lambda y: -slope(y), bounds=(lo, 1), method="bounded", options={"xatol": 1.0e-12}
    ).x
    z = max([z, lo, 1], key=slope)
    d = 2 * (F(1) + slope(z)) / (1 + u) ** 3
    return max(0.0, d), z


def drift_checks():
    # One-body matrices directly from spin-one amplitudes.
    c = np.array([lower(2, 2, i) for i in range(2)])
    ps = rng.normal(size=(3000, 3)) + 1j * rng.normal(size=(3000, 3))
    ps /= np.linalg.norm(ps, axis=1)[:, None]
    p = abs(ps[:, 1]) ** 2
    a = (c @ ps.T).transpose(2, 0, 1)
    H = a @ a.conj().transpose(0, 2, 1)
    z = np.linspace(0, 1, 1501)
    nit = 0
    for eta in [0, 0.2, 0.45, 0.5, 0.55, 0.6, 0.75, 0.95, 1]:
        t = eta * eta
        r = H.copy()
        r[:, 0, 1] *= eta
        r[:, 1, 0] *= eta
        Q = (np.linalg.eigvalsh(r)[:, 1] - 1) ** 2

        def envelope(p):
            w = np.minimum(t * p, 1 - p)
            return (1 - p) ** 2 - w * w + 2 * t * p * (1 - p + w)

        assert np.max(Q - envelope(p)) <= 1e-12
        for u in [0, 0.5, 0.99999]:
            v = u / (1 + u)
            y = envelope(z)
            y = y / (1 - v * v * y)
            sol = linprog(
                -y,
                A_eq=np.vstack([z * 0 + 1, z]),
                b_eq=[1, 1 / 3],
                method="highs",
                options={
                    "threads": 1,
                    "dual_feasibility_tolerance": 1e-9,
                    "primal_feasibility_tolerance": 1e-9,
                },
            )
            assert sol.success
            value = -sol.fun
            gain0 = 6 * (value - 2 / (3 * (1 - v * v))) / (1 + u) ** 3
            best, opt = ctrl(u, eta)
            near(gain0, best, 4e-6)
            if u == 0:
                near(best, 2 * max(0, 2 * eta - 1) ** 2)
            assert (best > 1e-10) == (4 * t * (1 - v * v) > 1)
            nit += 1
    print(nit, "spin envelope LP checks across 3000 complex amplitudes")


def totals():
    for m in [2, 3, 8]:
        for a, b in [(0.01, 0.5), (0.2, 0.3), (0.1, 1.1)]:
            k = np.arange(180, dtype=float)
            w = lambda x: np.array(
                [comb(m + i - 1, i) * (x / (1 + x)) ** i / (1 + x) ** m for i in range(len(k))]
            )
            x = k[:, None]
            y = k[None, :]
            V = x**2 * y * (m - 1) * (m + y) / (m * m * (m + 1))
            T = (x * y / m - b * x - a * y + m * a * b) ** 2
            E = lambda q: w(a) @ q @ w(b) / ((1 + a) * (1 + b)) ** 2
            near(E(T + V), m * a * b / ((1 + a) * (1 + b)) * (1 + (m - 1) * a / (1 + a)))
            near(
                E(np.maximum(V.T - V, 0)),
                (m - 1) / (m * (m + 1)) * E(x * y * np.maximum(y - x, 0)),
            )
    print("9 sector sums at zero passed")


if __name__ == "__main__":
    frame_checks()
    drift_checks()
    totals()
