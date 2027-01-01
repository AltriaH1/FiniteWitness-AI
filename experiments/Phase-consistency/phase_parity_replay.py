"""Independent whole-matrix reconstruction for the parity construction.

Enumerate signs of all intact groups for nine and eleven groups. Condition on
their sum and combine the explicit unit phases within each group. Compare
with a Gram construction that never samples the signs. Python 3.10+, NumPy.
Requires only phase_parity.py for the base distributions. See Phase-parity.md.
"""

from functools import lru_cache
from itertools import product
from math import sqrt
import csv
import sys
import numpy as np
from phase_parity import finite


def regular(u, v):
    # The three sign states have the phase pairs (1,1), (q1,q2), (p1,p2).
    p = np.array([-1, (-3 - 4j) / 5])
    q = np.array([(3 - 4j) / 5, 1j])
    return [u, v, *((p + q + (1 - p) * u + (1 - q) * v) / 2)]


def mix(atoms):
    weights = np.array([t for t, z in atoms])
    X = np.array([z for t, z in atoms], complex)
    assert min(weights) >= 0 and abs(weights.sum() - 1) < 1e-12
    err = np.max(np.abs(np.abs(X) - 1))
    assert err < 1e-12
    return weights @ X, (weights * X.T) @ X.conj()


def angles(x):
    # The two endpoints of a horizontal chord in a rotated disk.
    r = abs(x)
    assert r < 1 + 1e-12
    radius = sqrt(max(0, 1 - r * r))
    w = x / r if r else 1
    return [(0.5, x + h * 1j * w * radius) for h in (-1, 1)]


class System:
    def __init__(self, m, k):
        assert m % 2 == 1 and 9 <= m <= 15 and 1 <= k <= 8
        self.m, self.k, self.q = m, k, m - k
        self.n = 4 * m - k
        self.size = np.array([4] * self.q + [3] * k)
        self.ix = np.r_[0, np.cumsum(self.size)]
        self.mass = 1 - 0.9 / m
        self.K = 1.9 - 1.8 / m
        self.p = self.K / 4
        self.t = 1e-4 / sqrt(m)
        self.s, self.c = sqrt(self.t), sqrt(1 - self.t)
        self.kappa = (1 - self.p + self.p * sqrt(1 - self.t / self.p)) / self.c
        assert 1 - 2 * self.t**2 <= self.kappa <= 1

    def orient(self, i):
        return (-1) ** i if i < self.q else 1

    def target(self):
        # Different basis from the conditional distributions below.
        m = self.m
        rho = -self.mass / (m - 1)
        dim = 1 + m + self.q + 2 * self.k
        dots = np.eye(dim)
        dots[1 : m + 1, 1 : m + 1] = (1 - rho) * np.eye(m) + rho
        unit = np.eye(dim)
        one = unit[0]
        labels = []
        for i in range(m):
            h = unit[1 + i]
            if i < self.q:
                D = unit[m + 1 + i] * sqrt(2)
                x = self.orient(i) * h
                u = (one + x + D) / 2
                v = (one + x - D) / 2
                labels.extend(
                    [
                        u,
                        v,
                        -0.2 * one - 0.4j * one + u + (0.2 + 0.4j) * v,
                        (-0.3 + 0.1j) * one + (0.8 + 0.4j) * u + (0.5 - 0.5j) * v,
                    ]
                )
            else:
                j = m + 1 + self.q + 2 * (i - self.q)
                residual = sqrt(1 - self.kappa**2)
                A = self.kappa * one + residual * unit[j]
                B = self.kappa * h + residual * unit[j + 1]
                labels.extend([A, self.c * A + 1j * self.s * B, self.c * A - 1j * self.s * B])
        H = np.array(labels)
        C = H @ dots @ H.conj().T
        assert np.max(abs(np.diag(C) - 1)) < 1e-13
        assert np.linalg.eigvalsh(C)[0] > -1e-12
        return C

    @lru_cache(maxsize=None)
    def intact(self, i, h):
        if i < self.q:
            if self.orient(i) * h == 1:
                return mix([(1, regular(1, 1))])
            return mix([(0.5, regular(1, -1)), (0.5, regular(-1, 1))])
        return mix(
            [
                (p, [z, z * (self.c + 1j * h * self.s), z * (self.c - 1j * h * self.s)])
                for p, z in angles(self.kappa)
            ]
        )

    def broken(self, i, drop):
        # Return weights and actual unit labels in the broken group, with
        # the sum of the signs of all *other* groups in their common orientation.
        if i < self.q:
            for prob, u, v, R in finite(drop, self.m):
                z = regular(complex(u), complex(v))
                z.pop(drop)
                yield float(prob), z, self.orient(i) * R
            return
        p, K, s, c, t = self.p, self.K, self.s, self.c, self.t
        for R, w in [(-2, p / 2), (0, 1 - p), (2, p / 2)]:
            if drop == 0:
                amp = 1 / sqrt(p) if R else 0.0
                H = sqrt(1 - t * amp**2) / c
                for z in (-1, 1):
                    bias = -self.kappa * self.mass * R / (2 * sqrt(K))
                    B = z * amp
                    yield w * (1 + z * bias) / 2, [c * H + 1j * s * B, c * H - 1j * s * B], R
            else:
                xi = s * self.mass / (2 * p)
                L = sqrt(1 - xi * xi)
                sign = 1 if drop == 2 else -1
                value = L - 1j * sign * xi * R / 2 if R else (c - p * L) / (1 - p)
                for p1, z in angles(self.kappa):
                    for p2, y in angles(value):
                        yield w * p1 * p2, [z, z * y], R

    def rest(self, i, R):
        # Explicit sign strings. Independent within-group noise is added
        # as a block-diagonal conditional covariance.
        signs = spins(self.m, R)
        means = []
        var = np.zeros((self.n - self.size[i],) * 2, complex)
        at = 0
        for j, col in zip([j for j in range(self.m) if j != i], signs.T):
            end = at + self.size[j]
            rows = []
            for h in (-1, 1):
                u, H = self.intact(j, h)
                rows.append(u)
                var[at:end, at:end] += (col == h).mean() * (H - np.outer(u, u.conj()))
            means.append(np.array(rows)[(col + 1) // 2])
            at = end
        Z = np.hstack(means)
        return Z.mean(axis=0), var + Z.T @ Z.conj() / len(Z)

    def check(self):
        T = self.target()
        worst = 0
        total = 0
        for i in range(self.m):
            rest = {R: self.rest(i, R) for R in [-2, 0, 2]}
            a, b = self.ix[i : i + 2]
            for drop in range(b - a):
                base = list(self.broken(i, drop))
                labels = np.r_[a:b, :a, b : self.n]
                labels = np.delete(labels, drop)
                Xi = T[np.ix_(labels, labels)]
                Z = 0.0
                for R, rp in [(-2, self.p / 2), (0, 1 - self.p), (2, self.p / 2)]:
                    v, V = rest[R]
                    u, U = mix([(w / rp, y) for w, y, r in base if r == R])
                    block = np.outer(u, v.conj())
                    Z += rp * np.block([[U, block], [block.conj().T, V]])
                gap = np.max(abs(Z - Xi))
                worst = max(worst, gap)
                assert gap < 2e-12, (self.m, self.k, i, drop, gap)
                total += 1
        assert total == self.n
        print("n", total, "worst", format(worst, ".3g"))
        self.intact.cache_clear()
        return self.n, self.m, self.k, total, sum(len(spins(self.m, R)) for R in [-2, 0, 2])


@lru_cache(maxsize=None)
def spins(m, R):
    return np.array([z for z in product([-1, 1], repeat=m - 1) if sum(z) == R], int)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rows = [System(m, k).check() for m in [9, 11] for k in range(8, 0, -1)]
    print(sum(row[3] for row in rows), "whole deletion matrices")
    if "--save" in sys.argv:
        with open("Phase-parity-replay.csv", "w", encoding="ascii", newline="") as file:
            w = csv.writer(file, lineterminator="\n")
            w.writerow("n m special_groups omissions_passed sign_strings_per_omission".split())
            w.writerows(rows)
