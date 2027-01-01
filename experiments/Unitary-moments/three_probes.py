"""A polynomial-size dephasing witness and matrix simulations of three measurements.
All labels, amplitudes and effects are constructed explicitly. Python 3.10+ / NumPy.
"""

import numpy as np
from fractions import Fraction as F
from pathlib import Path
import math, json, csv, sys
from itertools import product, combinations_with_replacement
from collections import defaultdict

home = Path(__file__).resolve().parent
rng = np.random.default_rng(235817)
tol = 3e-9
worst = defaultdict(float)


def adj(A):
    return A.conj().swapaxes(-1, -2)


def check(tag, a, b):
    r = float(np.max(np.abs(a - b)))
    assert r < tol, (tag, r)
    worst[tag] = max(worst[tag], r)


def energy(x):
    return float(np.sum(np.abs(x) ** 2) / x.shape[-1])


def haar(d, k=1):
    z = rng.normal(size=(k, d, d)) + 1j * rng.normal(size=(k, d, d))
    return np.linalg.qr(z)[0]


def dmat(z):
    return z[..., None] * np.eye(z.shape[-1])


def where_blocks(m):
    off = 0
    for x in m:
        yield np.arange(off, off + x)
        off += x


def phase_table(N):
    # Sums of three frequencies determine the multiset over this prime field.
    p = max(N, 5)
    while any(p % k == 0 for k in range(2, math.isqrt(p) + 1)):
        p += 1
    j = np.arange(N)
    labels = np.stack([j, j * j, j**3], axis=1) % p
    codes = set()
    for a, b, c in combinations_with_replacement(range(N), 3):
        t = tuple((labels[a] + labels[b] + labels[c]) % p)
        assert t not in codes
        codes.add(t)
    assert len(codes) == math.comb(N + 2, 3)
    T = np.array(list(product(range(p), repeat=3)))
    z = np.exp((2j * np.pi / p) * ((T @ labels.T) % p))
    check("orthogonal", adj(z) @ z / len(z), np.eye(N))
    return z


def reflections(m):
    B = list(where_blocks(m))
    cuts = sorted({F(a, size) for size in m for a in range(size + 1)})
    probs = np.zeros((sum(m), sum(m)))
    for x, y in zip(cuts, cuts[1:]):
        h = float(y - x)
        s = np.concatenate([b[(int(x * len(b)) - np.arange(len(b))) % len(b)] for b in B])
        assert np.array_equal(s[s], np.arange(sum(m)))
        probs += h * np.eye(sum(m))[:, s]
        yield h, s
    for i in B:
        check("block average", probs[np.ix_(i, i)], 1 / len(i))


def matched(s):
    pairs = [(a, b) for a, b in enumerate(s) if a < b]
    fixed = [a for a, b in enumerate(s) if a == b]
    n = 2 * len(pairs) + 1
    w = 1 << ((max(1, len(fixed)) - 1).bit_length())
    z = np.empty((n, w, len(s)), complex)
    for k, (a, b) in enumerate(pairs, 1):
        z[:, :, a] = np.exp(2j * np.pi * k * np.arange(n) / n)[:, None]
        z[:, :, b] = z[:, :, a].conj()
    for k, a in enumerate(fixed):
        z[:, :, a] = np.array([(-1) ** ((k & j).bit_count()) for j in range(w)])
    z = z.reshape(-1, len(s))
    check("paired", z[:, s], z.conj())
    check("orthogonal", adj(z) @ z / len(z), np.eye(len(s)))
    return z


class Hard:
    def __init__(self, m):
        self.m = m
        self.N = sum(m)
        self.z = phase_table(self.N)
        self.r = []
        length = len(self.z)
        for h, s in reflections(m):
            t = matched(s)
            self.r.append((h, s, t, length))
            length += 1 + 3 * len(t)
        self.k = length

    def tuple(self, j):
        """A conditional unitary tuple on branch j."""
        b = list(where_blocks(self.m))[j]
        U = [dmat(self.z[:, b])]
        for h, s, y, o in self.r:
            W = np.eye(len(b))[:, s[b] - b[0]]
            V = dmat(y[:, b])
            U.append(W[None])
            U.append(V)
            U.append((W + 1j * V) / np.sqrt(2))
            U.append((W - 1j * V) / np.sqrt(2))
        U = np.concatenate(U)
        check("target unitarity", U @ adj(U), np.eye(len(b)))
        assert U.shape[0] == self.k
        return U

    def probes(self, c):
        """Yield (setting weight, label indices, real amplitudes, binary effect).
        On unlisted labels extend the effect by its constant diagonal.
        """
        n = len(self.z)
        G = self.z / np.sqrt(n)
        m = self.m
        P = (G * np.repeat(63 - np.array(c), m)) @ adj(G) / 64
        yield 64 / 280, np.arange(n), np.ones(n) / np.sqrt(n), P
        u = 1 / np.sqrt(2)
        rows = np.array([[-u, -1j * u, 1, 0], [-u, 1j * u, 0, 1]], complex)
        proj = np.eye(4) - adj(rows) @ rows / 2
        for h, s, y, o in self.r:
            r = len(y)
            for j in range(r):
                yield 144 * h / (280 * r), np.array(
                    [o, o + 1 + j, o + 1 + j + r, o + 1 + j + 2 * r]
                ), np.ones(4) / 2, proj
            C = G @ adj(y / np.sqrt(r))
            E = np.eye(n + r, dtype=complex)
            E[:n, n:] = C
            E[n:, :n] = adj(C)
            yield 72 * h / 280, np.r_[np.arange(n), np.arange(o + 1, o + 1 + r)], np.r_[
                np.ones(n) / np.sqrt(2 * n), np.ones(r) / np.sqrt(2 * r)
            ], E / 2


def coefficients(z, V):
    return np.einsum("ti,tab->iab", z.conj(), V) / len(z)


def diagnose(hard, U, w, c, R):
    """Recalculate every inequality in the three-probe argument."""
    d = U.shape[-1]
    check("unitary", adj(U) @ U, np.eye(d))
    G = hard.z
    V = U[: len(G)]
    B = coefficients(G, V)
    A = np.einsum("ti,iab->tab", G, B)
    Delta = energy(V - A) / len(V)
    C = adj(B) @ B
    mu = np.trace(C, axis1=1, axis2=2).real / d
    check("parseval", sum(mu) + Delta, 1)
    L = sum(mu) - energy(C)
    M = adj(A) @ A - np.eye(d)
    M2 = energy(M) / len(V)
    assert energy(A @ M) / len(V) <= 4 * M2 + tol
    assert M2 <= 9 * Delta + tol and L <= 10 * Delta + tol
    H = X = variation = 0.0
    for h, s, z, o in hard.r:
        t = len(z)
        W = U[o]
        Y0 = U[o + 1 : o + 1 + t]
        Bp = coefficients(z, Y0)
        x = 1 - float(np.vdot(Bp, B).real / d)
        a = 0.0
        for i, sign in enumerate([1, -1]):
            Y = U[o + 1 + (1 + i) * t : o + 1 + (2 + i) * t]
            a += energy(Y - (W + sign * 1j * Y0) / np.sqrt(2)) / t
        anti = energy(adj(W) @ Y0 - adj(Y0) @ W) / t
        assert anti <= 8 * a + tol
        assert energy(adj(W) @ Bp - adj(Bp[s]) @ W) <= anti + tol
        assert energy(B - Bp) <= 2 * x - Delta + tol
        S = energy(adj(W) @ B - adj(B[s]) @ W)
        assert S <= 12 * a + 12 * (2 * x - Delta) + tol
        m = np.abs(mu - mu[s]).sum()
        assert m <= 1.5 * S + 6 * L + tol
        variation += h * m
        H += h * a
        X += h * x
    mismatch = Delta + 2 * L + variation
    M = 63 * Delta + 18 * H + 36 * X
    assert mismatch <= M + tol
    groups = np.array([sum(mu[I]) for I in where_blocks(hard.m)])
    gain = M + np.dot(c, groups - w)
    assert gain >= R - tol
    return gain, Delta, L, H, X


def matrix_game(hard, w, c):
    k = hard.k
    T = np.zeros((k, k), complex)
    prob = 0.0
    labels = []
    for h, I, x, E in hard.probes(c):
        assert h > 0 and len(set(I)) == len(I) and max(I) < k
        check("input", x @ x, 1.0)
        check("effect diagonal", E.diagonal(), E[0, 0])
        eig = np.linalg.eigvalsh(E)
        assert eig[0] >= -tol and eig[-1] <= 1 + tol
        T[np.ix_(I, I)] += h * x[:, None] * E * x[None, :]
        labels.append((h, I, x, E))
        prob += h
    check("weight", prob, 1)

    def play(U):
        L = U.reshape(k, -1)
        return float(np.vdot(L, T @ L).real / U.shape[-1])

    win = sum(weight * play(hard.tuple(i)) for i, weight in enumerate(w))
    check("closed score", win, (216 + 63 - np.dot(c, w)) / 280)
    return T, labels, play, win


def actual_twirl(hard, T, labels, d):
    """Dense joint unitary on three labels. The other labels are controlled.
    All 27 phases on the coupled labels are applied to the actual input/output.
    Independent phases on uncoupled labels commute with this unitary.
    """
    k = hard.k
    o = hard.r[-1][3]
    J = np.array([0, 1, o])
    F = haar(d * 3)[0]
    X = F.reshape(3, d, 3, d)
    diag = haar(d, k)
    for i, j in enumerate(J):
        diag[j] = X[i, :, i, :]
    # Predicted value uses the means of independent unitary completions.
    diagG = np.einsum("kab,lab->kl", diag, diag.conj()) / d
    np.fill_diagonal(diagG, 1.0)
    pred = float(np.vdot(T, diagG).real)
    actual = 0.0
    for h, I, x, E in labels:
        b = np.zeros(k)
        b[I] = x
        base = diag * b[:, None, None]
        for angles in product(range(3), repeat=3):
            z = np.exp((2j * np.pi / 3) * np.array(angles))
            wave = base.copy()
            wave[J] = np.einsum("iajb,j->iab", X, b[J] * z) * z.conj()[:, None, None]
            check("trace", energy(wave), 1.0)
            out = wave[I].reshape(len(I), -1)
            pop = float(np.vdot(out, out).real / d)
            p = float(np.vdot(out, E @ out).real / d) + float(E[0, 0].real) * (1 - pop)
            actual += h * p / 27.0
    check("population transfer", pred, actual)
    return actual


def unitary_pair(A):
    u, r, v = np.linalg.svd(A, full_matrices=False)
    assert r[0] <= 1 + tol
    root = np.sqrt(np.maximum(1 - r * r, 0))
    return [(u * (r + s * 1j * root)) @ v for s in (-1, 1)]


def choi(A, k):
    n = A.shape[0] // k
    Y = A.reshape(n, k, n, k).transpose(0, 2, 1, 3).reshape(n * n, k * k)
    return Y.T @ Y.conj()


def compression(n, d, k):
    # Independently average all n^2 cyclic input/output windows; each index
    # is included with probability d/n. Choi matrices are unnormalized.
    U = haar(n * k)[0]
    C = choi(U, k)
    mean = np.zeros_like(C)
    bigger = np.zeros_like(C)
    for i, j in product(range(n), repeat=2):
        a = ((np.arange(d) + i) % n)[:, None] * k + np.arange(k)
        b = ((np.arange(d) + j) % n)[:, None] * k + np.arange(k)
        A = U[np.ix_(a.ravel(), b.ravel())]
        U1, U2 = unitary_pair(A)
        for B in (U1, U2):
            check("completion", B @ adj(B), np.eye(d * k))
        check("contraction mean", (U1 + U2) / 2, A)
        mean += choi(A, k) / (n * n)
        bigger += (choi(U1, k) + choi(U2, k)) / (2 * n * n)
    check("omitted Kraus", mean, (d / n) ** 2 * C)
    for M, t in [(C - mean, n - d * d / n), (bigger - mean, d - d * d / n)]:
        assert np.linalg.eigvalsh(M)[0] >= -tol
        for axis in [0, 1]:
            check(
                "CP marginals",
                np.trace(M.reshape(k, k, k, k), axis1=axis, axis2=axis + 2),
                t * np.eye(k),
            )
    assert n + d - 2 * d * d / n <= 3 * (n - d) + tol


def examples(out):
    rows = json.loads((home / "Mismatch-certificates.json").read_text())
    for m, d in [
        ([2, 3], 1),
        ([2, 3], 3),
        ([2, 3], 5),
        ([2, 3], 6),
        ([2, 3, 5], 8),
        ([9, 10], 76),
    ]:
        entry = next(x for x in rows if x["sizes"] == m and x["fixed"] == d)
        w = np.array([float(F(t)) for t in entry["weights"]])
        c = np.array([float(F(t)) for t in entry["dual"]])
        R = float(F(entry["R"]))
        hard = Hard(m)
        print("labels", m, hard.k, "d", d, "R", R)
        # The large instances are counted. No k-by-k array is needed for them.
        if hard.k > 500:
            out.append(["+".join(map(str, m)), d, hard.k, R, R / 280, "", "", ""])
            continue
        T, lab, play, win = matrix_game(hard, w, c)
        sample = []
        for i in range(len(m)):
            score = diagnose(hard, hard.tuple(i), w, c, 0 if m[i] == d else -2)
            check("ideal", np.array(score[1:]), 0.0)
        U0 = (
            hard.tuple(m.index(d))
            if d in m
            else np.tile(np.eye(d, dtype=complex), (hard.k, 1, 1))
        )
        if R == 0:
            sim = sum(
                v * play(np.stack([np.kron(np.eye(d // m[i]), a) for a in hard.tuple(i)]))
                for i, v in enumerate(w)
            )
            check("exact", win, sim)
        for j in range(60):
            U = haar(d, hard.k)
            if j < 32:
                r = 10.0 ** (-j / 6)
                a, _, b = np.linalg.svd(U0 + r * U, full_matrices=False)
                U = a @ b
            if j == 0:
                U = U0
            g, delta, L, H, X = diagnose(hard, U, w, c, R)
            gap = win - play(U)
            check("binary witness", 280 * gap, g)
            assert gap >= R / 280 - tol
            sample.append(gap)
        mixed = actual_twirl(hard, T, lab, d)
        assert win - mixed >= R / 280 - tol
        out.append(
            ["+".join(map(str, m)), d, hard.k, R, R / 280, win, min(sample), win - mixed]
        )
        print(
            "settings",
            len(lab),
            "ideal",
            win,
            "min sampled gap",
            min(sample),
            "leakage gap",
            win - mixed,
        )


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    out = []
    examples(out)
    for n, d, k in [(3, 2, 3), (5, 1, 4), (5, 4, 3), (8, 6, 2), (10, 9, 3)]:
        compression(n, d, k)
    print(
        "max disagreement",
        max(worst.values()),
        "physical leakage check",
        worst["population transfer"],
    )
    if "--save" in sys.argv:
        with open(home / "Three-probes.csv", "w", newline="", encoding="utf8") as f:
            a = csv.writer(f, lineterminator="\n")
            a.writerow(
                [
                    "sizes",
                    "fixed",
                    "labels",
                    "R",
                    "guaranteed_gap",
                    "target",
                    "min_sampled_gap",
                    "leakage_gap",
                ]
            )
            a.writerows(out)


if __name__ == "__main__":
    main()
