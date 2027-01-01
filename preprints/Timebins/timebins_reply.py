"""One return inside a photon sector. Numerical cross-check and exact finite example.
NumPy, SciPy and timebins_optics.py. No telescope observations.
"""

from fractions import Fraction as Q
from pathlib import Path
import sys, os

for k in ("MKL_NUM_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[k] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from scipy.linalg import solve_sylvester
from scipy.optimize import linprog, OptimizeWarning
import warnings

warnings.filterwarnings(
    "ignore", message="Unrecognized options detected: .*threads.*", category=OptimizeWarning
)
from timebins_optics import X_terms, ket, near, adj, scalars, state

if not __debug__:
    raise RuntimeError("Enable assertions")

rng = np.random.default_rng(955680)
XZ = np.diag([1.0, 0.0, -1.0])
paulis = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
j = np.array(
    [
        [[0, 1, 0], [1, 0, 1], [0, 1, 0]],
        [[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]],
        XZ * np.sqrt(2),
    ]
) / np.sqrt(2)
I3 = np.eye(3)
I2 = np.eye(2)
b = I3[:, 1]
X = X_terms(2, 2, 1)[1]
I = np.eye(6)
A = np.kron(XZ, paulis[2])
B = sum(np.kron(p, q) for p, q in zip(j[:2], paulis[:2]))
near(A + B, X - I)
Z = np.kron(ket(b), I2)


def bound(h, t):
    v = h / (1 + h)
    a = 1 / (1 - v * v)
    g = t / (1 - v * v * t)
    z = min(1, np.sqrt(a / (4 * g))) if t else 1.0
    slope = 4 * g * (1 - 2 * z) if z < 1 else -a
    f = 4 * g * z * (1 - z)
    return v, a, g, z, slope, f


def jitter(M, eta):
    # A symmetric pair of opposite phases giving exactly the requested visibility retention.
    angle = np.arccos(eta)
    U = np.kron(I3, np.diag([1, np.exp(1j * angle)]))
    return (U @ M @ adj(U) + adj(U) @ M @ U) * 0.5


def instrument(h, eta):
    # Actually construct the late measurement. Use the local logarithmic derivative
    # after the two coarse Kraus filters instead of solving the contact ellipse.
    v, a, g, z, slope, f = bound(h, eta**2)
    Y = jitter(X - I, eta)
    near(Y, A + eta * B)
    effect = []
    if z == 1:
        return [ket(t) for t in I], Y
    p = 1 / (3 * z)
    for i in [0, 2]:
        for r in I2:
            effect.append(1.5 * (1 - p) * np.kron(ket(I3[:, i]), ket(r)))
    for op, spin in zip(paulis[:2], j[:2]):
        e = spin @ b
        F = np.column_stack((np.sqrt(1 - z) * e, np.sqrt(z) * b)) * np.sqrt(1.5 * p)
        for ray in np.linalg.eigh(op)[1].T:
            K = np.kron(F, ray.reshape(-1, 1))
            R = adj(K) @ (I + v * Y) @ K
            d = adj(K) @ Y @ K
            L = solve_sylvester(R, R, 2 * d)
            near(L, adj(L))
            pair = [ket(K @ w) for w in np.linalg.eigh(L)[1].T]
            near(sum(pair), K @ adj(K))
            effect.extend(pair)
    near(sum(effect), I)
    return effect, Y


def tr(a):
    assert abs(a.trace().imag) < 1e-8
    return a.trace().real


def check(h, eta):
    v, a, g, z, slope, f = bound(h, eta**2)
    effect, Y = instrument(h, eta)
    D = a * I + slope * Z - v * (a * A + eta * f * B)
    gain = 0
    for E in effect:
        w = tr(E)
        q = tr(E @ Y) / w
        gain += w * q * q / (1 + v * q)
        near(tr(E @ D), w * q * q / (1 + v * q))
    near(gain, 6 * a + 2 * slope)
    c = 2 * (gain - 4 * a) / (1 + h) ** 3
    near(c, 4 * max(0, 2 * np.sqrt(g) - np.sqrt(a)) ** 2 / (1 + h) ** 3)
    return c


def finite(d, u, eta):
    _, h, hp, w, R = scalars(2, 3, d, u)
    E, Y = instrument(h, eta)
    rho, drho = [jitter(x, eta) / w for x in state(2, 2, 1, d, u)]

    def fi(ops):
        return sum(tr(x @ drho) ** 2 / tr(x @ rho) for x in ops)

    gain = 2 * (fi(E) - fi([ket(q) for q in I]))
    near(gain, hp**2 * check(h, eta))
    return gain * w / d**3


def product_test(h, t, n=2500):
    # Random product effects plus the finite construction. Solve a linear program
    # constrained only by their four trace moments. Every product column must
    # satisfy the certificate. LP is a numerical test, not the proof of optimality.
    eta = np.sqrt(t)
    v, a, g, z, slope, f = bound(h, t)
    E, Y = instrument(h, eta)

    def unit(m):
        x = rng.normal(size=(n, m)) + 1j * rng.normal(size=(n, m))
        return x / np.linalg.norm(x, axis=1)[:, None]

    p = np.einsum("bi,bj->bij", unit(3), unit(2)).reshape(-1, 6)

    def values(M):
        return np.concatenate(
            [np.einsum("bi,ij,bj->b", p.conj(), M, p).real, [tr(J @ M) / tr(J) for J in E]]
        )

    T = np.stack([values(M) for M in [I, Z, A, eta * B]])
    q = T[2] + T[3]
    G = q * q / (1 + v * q)
    slack = np.array([a, slope, -v * a, -v * f]) @ T - G
    assert min(slack) > -1e-9
    res = linprog(-G, A_eq=T, b_eq=[1, 1 / 3, 0, 0], method="highs", options={"threads": 1})
    assert res.success
    near(-res.fun, a + slope / 3, 2e-7)


def finite_proof():
    # Exact lower and upper comparison with sender chosen after totals. Applies
    # to every 0<delta<=d with receiver tuned to the nominal parameter.
    d = Q(1, 200000)
    u = Q(24, 25)
    t = Q(16, 49)
    v = u / (1 + u)
    h0 = u * (1 - d) ** 2
    v0 = h0 / (1 + h0)
    assert t * (4 - 4 * v0**2) < 1
    g0 = t / (1 - v0**2 * t)
    a = 1 / (1 - v * v)
    gl = Q(59521, 100000)
    au = Q(114701, 100000)
    assert gl**2 < g0 and au**2 > a
    c0 = 4 * (2 * gl - au) ** 2 * (1 - d) ** 14 / (1 + u) ** 3
    assert 2 * gl > au and c0 > Q(1, 1000) > 165 * d
    return float(c0)


if __name__ == "__main__":
    print("finite rational guarantee", finite_proof())
    print("direct through three photons", finite(1 / 200000, 24 / 25, 4 / 7))
    count = 0
    for h in np.linspace(0, 1, 16):
        for eta in np.linspace(0, 1, 33):
            check(h, eta)
            count += 1
    print(count, "independent late measurements or counts")
    for u in [0, 0.4, 0.77, 0.95, 1]:
        for t in [0, 0.2, 0.28, 0.31, 0.35, 0.6, 0.9, 1]:
            product_test(u, t)
    print("40 linear programs with 100,000 random product columns in total")
    for _ in range(100):
        finite(rng.uniform(0.00001, 0.5), rng.uniform(0.01, 0.99), rng.random())
    print("100 finite comparisons with full (2,1) Fock matrices passed")
