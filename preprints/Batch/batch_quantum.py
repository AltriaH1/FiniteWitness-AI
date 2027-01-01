"""Numerical unitary, spin and spectral cross-checks for the batch theorem.
NumPy is used for checks only. Matching laws and all dimension inequalities
in the separate certificate files use integers.
"""

from math import comb
import numpy as np


def close(x, y, tol=1e-10):
    e = np.max(abs(np.asarray(x) - np.asarray(y)))
    assert e < tol, e


def gram(u):
    s = u.shape[-1]
    v = u.reshape((len(u), s * s))
    return v @ v.conj().T / s


def controls(sizes, i):
    s = sizes[i]
    eye = np.eye(s, dtype=complex)
    j = np.arange(s)
    R = eye[:, (-j) % s]
    B = np.diag(np.exp(2j * np.pi * j / s))
    T = eye[:, (1 - j) % s]
    z = np.exp(1j * np.pi / s)

    def bridge(a, b):
        close(a.conj().T @ b, b.conj().T @ a)
        return (a + 1j * b) / np.sqrt(2.0)

    u = [eye, R, B, bridge(eye, R), bridge(R, B)]
    m = len(sizes)
    flags = []
    for k in range(m - 1):
        flag = eye if i == k else -eye
        u.extend([flag, bridge(eye, flag)])
        flags.append((eye + flag) / 2)
    flags.append(eye - sum(flags))
    for k, d in enumerate(sizes):
        A = z * T if k == i else R
        Z = eye + (np.exp(1j * np.pi / d) - 1) * flags[k]
        u.extend([A, bridge(B, A), bridge(A, Z)])
        path = [eye, R, B, A, Z]
        prod = eye
        for a, b in zip(path, path[1:]):
            prod = prod @ (a.conj().T @ b)
        close(prod, Z)
        close(np.linalg.det(Z), -1 if k == i else 1)
    assert len(u) == 5 * m + 3
    u = np.array(u)
    close(u.conj().transpose(0, 2, 1) @ u, eye)
    return u


def dephase(u, rng):
    c = gram(u)
    m = len(u)
    s = u.shape[-1]
    z = rng.normal(size=m) + 1j * rng.normal(size=m)
    z /= np.linalg.norm(z)
    rho = np.outer(z, z.conj())
    actual = np.zeros_like(c)
    for i in range(s):
        psi = (z[:, None] * u[:, :, i]).reshape(m, s)
        actual += psi @ psi.conj().T / s
    close(actual, c * rho)
    return c


def packing(sizes, a, U, C):
    d = sum(s * k for s, k in zip(sizes, a))
    assert d > 0
    w = np.zeros((len(C[0]), d, d), dtype=complex)
    z = 0
    for s, k, u in zip(sizes, a, U):
        for _ in range(k):
            w[:, z : z + s, z : z + s] = u
            z += s
    close(gram(w), sum((s * k / d) * c for s, k, c in zip(sizes, a, C)))


def spin(n):
    # S_x, S_y, S_z in the spin n/2 sector
    i = np.arange(n + 1, dtype=float)
    up = np.diag(np.sqrt((i[:-1] + 1) * (n - i[:-1])), 1)
    sx = (up + up.T) / 2
    sy = (up - up.T) / (2j)
    sz = np.diag(n / 2 - i)
    close(sx @ sy - sy @ sx, 1j * sz)
    J = (n / 2) * np.eye(n + 1) - sx
    b = (i[:-1] + 1) * (n - i[:-1])
    A = np.diag(np.r_[0, b] + np.r_[b, 0]) - np.diag(b, 1) - np.diag(b, -1)

    def comm(x, y):
        return x @ y - y @ x

    f = np.cos(i) + 1j * np.sin(i * 0.75)
    diag = np.diag(f)
    close(sum(comm(s, comm(s, diag)) for s in [sx, sy, sz]), np.diag(A @ f), 1e-9)
    close(np.linalg.eigvalsh(A), i * (i + 1), 1e-8)
    # Independently sum the sign characters at a given weight.
    W = np.zeros((n + 1, n + 1))
    for r in range(n + 1):
        for k in range(n + 1):
            t = sum((-1) ** j * comb(k, j) * comb(n - k, r - j) for j in range(r + 1))
            W[r, k] = t * np.sqrt(comb(n, k) / (2**n * comb(n, r)))
    close(W, W.T)
    close(W @ W, np.eye(n + 1))
    close(J @ W, W * i)
    return W


def twirl(d, rng):
    # A random two-qubit experiment comparing a shared, twirled environment
    # with two fresh environments, including an untouched reference.
    j = np.arange(d)
    z = np.exp(2j * np.pi / d)
    Ws = [np.eye(d)[:, (j + a) % d] @ np.diag(z ** (j * b)) for a in j for b in j]
    m = 8 * d

    def random(t):
        return rng.normal(size=t) + 1j * rng.normal(size=t)

    eye = np.eye(d) / d
    psi = random(8)
    rho = np.outer(psi, psi.conj()) / np.vdot(psi, psi)

    def full(u, which):
        tensor = np.kron(np.eye(4), u).reshape((2, 2, 2, d) * 2)
        return tensor.swapaxes(2, which).swapaxes(6, 4 + which).reshape(m, m)

    def trace(x):
        return np.trace(x.reshape(8, d, 8, d), axis1=1, axis2=3)

    unitaries = [full(np.linalg.qr(random((2 * d, 2 * d)))[0], a) for a in [0, 1]]
    U, V = unitaries
    start = np.kron(rho, eye)
    mid = U @ start @ U.conj().T
    fresh = trace(V @ np.kron(trace(mid), eye) @ V.conj().T)
    total = np.zeros_like(fresh)
    for W in Ws:
        M = V @ np.kron(np.eye(8), W) @ U
        total += trace(M @ start @ M.conj().T) / len(Ws)
    close(fresh, total)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng = np.random.default_rng(100123)
    p = 0
    for n in range(1, 5):
        sizes = [2**k * 3 ** (n - k) for k in range(n + 1)]
        U = [controls(sizes, i) for i in range(n + 1)]
        C = [dephase(u, rng) for u in U]
        for _ in range(6):
            a = rng.integers(0, 3, size=n + 1)
            a[rng.integers(n + 1)] += 1
            packing(sizes, a, U, C)
            p += 1
    for n in [1, 2, 3, 4, 5, 6, 7, 8, 11, 14, 17, 21, 32, 47, 64, 96, 128]:
        spin(n)
    for d in range(1, 8):
        for _ in range(4):
            twirl(d, rng)
    print(
        f"14 dephasing branches, {p} direct sums, 17 spin sectors through spin 64 and 28 repeated-environment comparisons passed."
    )


if __name__ == "__main__":
    main()
