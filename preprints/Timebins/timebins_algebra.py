"""Rational identities used in the frame, sector and phase-drift proofs.
SymPy. Identities are cleared as rational functions. Nonzero denominators and
inequality directions need the domains in the paper.
"""

import sympy as S

if not __debug__:
    raise RuntimeError("Enable assertions")
m, k, h, t, a, D, u, z, x, s, W, Q, v, p, N = S.symbols(
    "m k h t a D u z x s W Q v p N", real=True
)
one = S.Integer(1)
ratio = S.Rational
n = 0


def check(lhs, rhs=0):
    global n
    value = S.cancel(lhs - rhs)
    assert value == 0, value
    n += 1


def objective(x):
    return x * (1 + x) / (1 + D * x + x * x)


def phi(x):
    return x * x / (1 + h * x)


b = (h / (1 + h)) ** 2
# Gaussian kernel blocks.
g = S.symbols("g", real=True)
V = p / (1 - p) * S.Matrix([[1, g], [g, 1]])
M = S.eye(2) + V
K = V * M.inv()
check(M.det(), (1 - p * p * g * g) / (1 - p) ** 2)
check(K[0, 0], p * (1 - p * g * g) / (1 - p * p * g * g))
check(K[0, 1] / K[0, 0], g * (1 - p) / (1 - p * g * g))
check(
    S.diff(u * ((1 - p) / (1 - p * u)) ** 2, u), (1 - p) ** 2 * (1 + p * u) / (1 - p * u) ** 3
)
# Exchange sector and measurement formulas.
check((phi(1 + x) + phi(1 - x)) / 2, phi(1) + x * x / (1 + h) ** 3 / (1 - b * x * x))
check(
    (phi((1 + x) / 2) + phi((1 - x) / 2)) / 2,
    phi(ratio(1, 2)) + x * x / (4 * (1 + h / 2) ** 3 * (1 - (h / (2 + h)) ** 2 * x * x)),
)
check(1 / ((1 + h / 2) ** 3 * (1 - (h / (2 + h)) ** 2) ** 2), (1 + h / 2) / (1 + h) ** 2)
check(6 * (phi(2) / 2 - (phi(2) + phi(1)) / 3), 2 / ((1 + h) * (1 + 2 * h)))
R2 = 4 * x / (1 + x) ** 2
check((1 + x) * R2 / (1 - b * R2), 4 * objective(x).subs(D, 2 - 4 * b))
check(
    m * (m + 1) / (1 + h) ** 3 * (1 - 2 / (m + 1)) / (1 - b),
    m * (m - 1) / ((1 + h) * (1 + 2 * h)),
)
ct = (1 + 2 * h - h * h / 2) / ((1 + h) * (1 + 2 * h) * (1 + 2 * h + h * h / 4))
cs = 2 * (3 + 6 * h - h * h) / ((1 + h) * (1 + 2 * h) * (9 + 18 * h + h * h))
check(
    6 / (1 + h) ** 3 * (1 / (3 * (1 - b)) + 1 / (2 * (1 - 3 * b / 4)) - 2 / (3 * (1 - b))), ct
)
check(3 / (1 + h) ** 3 * (8 / (9 - 8 * b) - 2 / (3 * (1 - b))), cs)
check(ct.subs(h, 1), ratio(5, 39))
check(cs.subs(h, 1), ratio(2, 21))
# Projective interpolation.
A = D * (k * k + 1) + 4 * k
B = D * D * k * k + 2 * D * k - 2 * k * k + 2
H = (D + 2) * (k * k + D * k + 1) ** 2
L = H + A - (2 * k + 1 + D) * B
q = B + L * x - k * k * A * x * x
check(q - H * objective(x), (1 - x) * (k * x - 1) ** 2 * (B + A * x) / (1 + D * x + x * x))
check(B.subs(D, (S.sqrt(2 * k * k - 1) - 1) / k), 0)
c = x * (1 - x) / (D + 2)
check(objective(x) - x * objective(1), c * (D + 2 * x) / (1 + D * x + x * x))


def tet_average(T):
    return (T.subs(x, 1) + 3 * T.subs(x, ratio(1, 3))) / 4


X = objective(x).subs(D, 2 - 4 * b)
check((16 * tet_average(X) - 4 / (1 - b)) / (1 + h) ** 3, ct)
Y = objective(x).subs(D, 2)
check(
    4 * m * m * ((Y.subs(x, 1) + (m * m - 1) * Y.subs(x, 1 / (m + 1))) / m**2) - 2 * m,
    2 * m * (m - 1) / (m + 2),
)
# Bloch third-moment remainder and coercivity.
check(
    (B + A * x).subs({D: 1, k: 3}) - (8 * x - 1) * (1 + x + x * x), x * (1 - x) * (15 + 8 * x)
)
check((1 - t) * (1 + 3 * t) ** 2 / 8, ((1 - x) * (3 * x - 1) ** 2).subs(x, (1 + t) / 2))
check(t**3 - (7 * t + 2) / 9, (t - 1) * (t + ratio(1, 3)) * (t + ratio(2, 3)))
# Spin one and its tangent.
L0 = (1 - z) ** 2 - W * W + 2 * a * a * z * (1 - z + W)
check(L0, (1 - (1 - a * a) * z) ** 2 - (W - a * a * z) ** 2)
check(L0.subs(W, 1 - z), 4 * a * a * z * (1 - z))
check((4 * a * a * z * (1 - z) - 1) / z - 4 * a * (a - 1), -((1 - 2 * a * z) ** 2) / z)
G = 4 * t * z * (1 - z)
F = G / (1 - v * v * G)
check(
    F - (1 - z) / (1 - v * v),
    (1 - z) * (4 * t * z * (1 - v * v * z) - 1) / ((1 - v * v * G) * (1 - v * v)),
)
check(
    S.diff(F, z, 2),
    8 * t * (-1 + t * v * v * (4 * z * (1 - z) + 4 * (1 - 2 * z) ** 2)) / (1 - v * v * G) ** 3,
)
# Odd-kernel recurrence for phase drift.
r = (D + 2 * x) / (1 + D * x + x * x)
rp = r.subs(x, (1 + t) / 2)
rm = r.subs(x, (1 - t) / 2)
a = (5 + 2 * D) / 4
b0 = (D + 1) / 2
check(
    (rp + rm) / 2, b0 * (2 * a - t * t / 2) / (a * a + (a / 2 - b0 * b0) * t * t + t**4 / 16)
)
P = (4 * D * D + 4 * D - 6) / (5 + 2 * D) ** 2
Z = 1 / (5 + 2 * D) ** 2
check((rp - rm) / 2, t * (-2 * P + 4 * Z * t * t) / (1 - P * t * t + Z * t**4))
check(P.diff(D), (32 * D + 44) / (5 + 2 * D) ** 3)
check((D + (1 - D) * x - r) * (1 + D * x + x * x), x * (1 - x) * (D * D - D - 1 + (D - 1) * x))
check(
    8 / ((1 + h) ** 3 * (4 - 4 * b) * (1 + h / 2) / (1 + h) ** 2),
    4 * (1 + h) / ((1 + 2 * h) * (2 + h)),
)
print(n, "symbolic identities passed")
