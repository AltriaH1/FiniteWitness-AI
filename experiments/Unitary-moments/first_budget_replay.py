"""Independent matrix and laboratory replay of the eight-label separation.
Python 3.10+ with NumPy. No imports from the rational checker.
"""

from itertools import product
import sys, csv
from pathlib import Path
import numpy as np

rng = np.random.default_rng(83071)
alpha = 11 / 25
pi = np.pi
k = 8
I = np.eye(4)
pk = np.array([1, 1, 1, np.exp(1j * pi * alpha)])
P = pk[:, None] * np.roll(I, 1, axis=1)


def star(A):
    return A.conj().T


def gram(ops):
    v = np.stack(ops)
    return np.einsum("iab,jab->ij", v, v.conj()) / v.shape[1]


def random_unitary(n):
    U, _, V = np.linalg.svd(rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n)))
    return U @ V


def angle_matrix(t):
    return (np.exp(-1j * t) * I + 1j * np.exp(1j * t) * P) / np.sqrt(2)


def symbol(t):
    V = np.vstack([I, angle_matrix(t)])
    return V @ star(V)


C = symbol(0)
errors = {}


def same(tag, A, B, tol=8e-11):
    e = float(np.max(abs(A - B)))
    errors[tag] = max(errors.get(tag, 0), e)
    assert e < tol, (tag, e)


def edge_bound(d):
    l, up, down = {2: (0.072, 0.109, 0.09), 3: (-0.024, 0.06, 0.06)}[d]
    return l, up, down


def operator(l):
    M = angle_matrix(0)
    T = np.hstack([-M, I])
    Z = (1j * I + P) / np.sqrt(2)
    L = np.block([[-P - star(P), star(Z)], [Z, np.zeros((4, 4))]])
    K = star(T) @ T - l * L
    same("zero witness", np.trace(K @ C), 0.0)
    return K


def check_one(ops, d):
    """Compute the angle lift from eigenspaces, independently form the 8x8 witness."""
    l, up, down = edge_bound(d)
    f = (d * alpha) % 1
    a = pi * f / (4 * d)
    b = pi * (1 - f) / (4 * d)
    val = 0
    T = 0
    for j in range(4):
        W = pk[j] * star(ops[j]) @ ops[(j + 1) % 4]
        Y = star(ops[j]) @ ops[j + 4]
        E = Y - (np.eye(d) + 1j * W) / np.sqrt(2)
        L = np.sqrt(2) * (np.trace(Y).imag + np.trace(star(W) @ Y).real) - 2 * np.trace(W).real
        v = (np.vdot(E, E).real - l * L) / d
        diag, U = np.linalg.eig(W)
        # For repeated eigenvalues, unitarize inside each eigenspace.
        Z, _, B = np.linalg.svd(U)
        U = Z @ B
        same("eigenbasis", W @ U, U * diag)
        r = 0
        for z, u in zip(diag, U.T):
            s = 1 if z.real >= 0 else -1
            x = np.angle(s * z)
            T += x / d
            q = (np.exp(-1j * (s * pi / 4 + x / 2)) * np.vdot(u, Y @ u)).real
            h = np.linalg.norm(E @ u) ** 2
            R = np.cos(x / 2) - s * np.sin(x / 2)
            D = np.cos(x / 2) + s * np.sin(x / 2)
            same("scalar defect", h, 1 + R * R - 2 * q * R)
            score = h - l * 2 * s * D * (q - R)
            assert score >= 0.0035 + max(up * (x - a), -down * (x + b)) - 5e-12
            r += score / d
        same("scalar linear identity", r, v)
        val += v
    T = d * (T / pi - alpha)
    same("lift is on grid", T, round(T))
    same("matrix witness", np.trace(operator(l) @ gram(ops)), val)
    assert val >= 0.014 - 1e-10
    return val


def construction(d):
    z = np.exp(1j * pi / d)
    t = pi * (1 / d - alpha) / 8
    R = np.eye(d)[:, (-np.arange(d)) % d]
    D = np.diag(np.exp(2j * pi * np.arange(d) / d))
    T = np.eye(d)[:, (1 - np.arange(d)) % d]
    base = [np.eye(d), R, D, z * T]
    average = np.zeros_like(C)
    vals = []
    for signs in product((-1, 1), repeat=4):
        ops = [signs[j] * np.exp(-2j * j * t) * base[j] for j in range(4)]
        V = np.einsum("ij,jab->iab", angle_matrix(t), np.stack(ops))
        ops = ops + list(V)
        for X in ops:
            same("branch unitary", star(X) @ X, np.eye(d))
        average += gram(ops) / 16
        vals.append(check_one(ops, d))
    same("direct lottery", average, symbol(t))
    return average, np.mean(vals)


def measured_output(U, d):
    # Explicit uniform probe on the labels, third-root twirl and trace over the wire.
    out = np.zeros((k, k), complex)
    roots = np.exp(2j * pi * np.arange(3) / 3)
    for t in product(roots, repeat=k - 1):
        h = np.array([1, *t])
        X = (U @ np.kron(h[:, None], np.eye(d))).reshape(k, d, d) * h.conj()[:, None, None]
        out += np.einsum("iab,jab->ij", X, X.conj()) / (d * k * 3 ** (k - 1))
    return out


def rounded(U, d):
    V = U.reshape(k, d, k, d)
    blocks = [V[j, :, j, :] for j in range(k)]
    B = gram(blocks)
    np.fill_diagonal(B, 1)
    return B


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    sigma = {}
    for d in [2, 3]:
        sigma[d], v = construction(d)
        l, _, _ = edge_bound(d)
        vals = np.linalg.eigvalsh(operator(l))
        assert 4 * np.ptp(vals) < 12.125
        print("wire", d, "witness width", np.ptp(vals), "lottery score", v)
        for _ in range(80):
            check_one([random_unitary(d) for _ in range(k)], d)
        for _ in range(3):
            U = random_unitary(k * d)
            B = rounded(U, d)
            same("twirled measured output", measured_output(U, d), B / k)
            assert np.trace(operator(l) @ B).real >= 0.014
    p = 89 / 250
    H = C - (p * sigma[3] + (1 - p) * sigma[2])
    q = 15 / 16
    T = np.diag(np.sqrt([1 - q] * 4 + [q] * 4))
    t = np.linalg.inv(T)
    eig, U = np.linalg.eigh(T @ H @ T)
    R = t @ ((U * abs(eig)) @ star(U)) @ t
    for s in (-1, 1):
        assert np.linalg.eigvalsh(R + s * H).min() >= -1e-12
    val = np.diag(R).real
    same("two common diagonals", val, np.repeat([val[0], val[4]], 4))
    assert val.max() < 0.00112
    print("direct upper diagonals", val[0], val[4])
    rows = []
    for n in range(1001):
        b = n / 1000
        x = np.sqrt(np.array([(1 - b) / 4] * 4 + [b / 4] * 4))
        g = sum(abs(np.linalg.eigvalsh(x[:, None] * H * x[None, :])))
        assert g <= val.max() + 1e-12
        rows.append((f"{b:.3f}", f"{g:.12f}"))
    print("best sampled trace response", max(rows, key=lambda z: float(z[1])))
    for key, val in sorted(errors.items()):
        print(key, format(val, ".4g"))
    if "--save" in sys.argv:
        with open(
            Path(__file__).with_name("Three-trace.csv"), "w", encoding="utf8", newline=""
        ) as fp:
            writer = csv.writer(fp, lineterminator="\n")
            writer.writerow(["total_bridge_probability", "weighted_trace_norm"])
            writer.writerows(rows)


if __name__ == "__main__":
    main()
