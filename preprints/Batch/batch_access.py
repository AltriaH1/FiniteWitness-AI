"""Additional matrix and exact flow checks for sections 7, 25 and 30.

Run with NumPy installed. The Fourier readouts use small environment
matrices and a separate 1025-position transform for the largest count.
Flow checks on integer configurations use rational arithmetic.
"""

from fractions import Fraction as F
from itertools import product
import numpy as np
from batch_quantum import close, controls, dephase, packing


def matrix_check(rng):
    tests = 0
    for n in range(1, 5):
        m = n + 1
        sizes = [2**k * 3 ** (n - k) for k in range(m)]
        states = []
        all_u = []
        all_c = []
        for i, s in enumerate(sizes):
            short = controls(sizes, i)
            labels = np.exp(2j * np.pi * np.arange(1, m) * i / m)
            u = np.concatenate([short, labels[:, None, None] * np.eye(s)])
            assert len(u) == 6 * m + 2
            c = dephase(u, rng)
            ids = np.r_[0, len(short) : len(u)]
            rho = c[np.ix_(ids, ids)] / m
            measured = np.fft.fft(np.fft.ifft(rho, axis=1), axis=0)
            target = np.zeros((m, m))
            target[i, i] = 1
            close(measured, target)
            states.append(rho)
            all_u.append(u)
            all_c.append(c)
            tests += 1
        for _ in range(3):
            a = rng.integers(0, 2, size=m)
            a[rng.integers(m)] += 1
            packing(sizes, a, all_u, all_c)
            p, q = [rng.dirichlet(np.ones(m)) for _ in range(2)]
            diff = np.tensordot(p - q, np.array(states), axes=(0, 0))
            close(np.linalg.eigvalsh(diff), np.sort(p - q))
            close(np.linalg.svd(diff, compute_uv=False).sum(), abs(p - q).sum())
    m = 1025
    err = 0
    for i in range(m):
        phase = np.exp(2j * np.pi * ((np.arange(m) * i) % m) / m)
        t = np.fft.fft(phase) / m
        t[i] -= 1
        err = max(err, abs(t).max())
    assert err < 1e-12
    print(
        tests,
        "enriched branches, 12 direct sums, 12 trace norms, 1025 large readouts. Largest Fourier amplitude error",
        err,
    )


def one_flow(sizes, a, q):
    n = len(a) - 1
    d = sum(t * s for t, s in zip(a, sizes))
    p = [F(t * s, d) for t, s in zip(a, sizes)]
    assert min(q) >= 0 and sum(q) == 1
    diff = [x - y for x, y in zip(p, q)]
    assert 5 * sum(map(abs, diff)) <= 4 * min(p)
    f = [sum(diff[: i + 1]) for i in range(n + 1)] + [0]
    assert f[n] == 0
    avg = [0] * (n + 1)
    for i, (s, mass) in enumerate(zip(sizes, p)):
        up = F(3, 2) * max(f[i], 0) / mass
        down = max(-f[i - 1], 0) / mass
        assert up + down <= 1
        for chance, blocks in [
            (up, [(i, 1), (i + 1, 3)]),
            (down, [(i - 1, 2)]),
            (1 - up - down, [(i, 3)]),
        ]:
            if not chance:
                continue
            assert all(0 <= j <= n for j, z in blocks)
            assert sum(sizes[j] * z for j, z in blocks) == 3 * s
            for j, z in blocks:
                avg[j] += chance * a[i] * z * sizes[j] / (3 * d)
    assert avg == q


def flows():
    total = 0
    for n in range(1, 8):
        sizes = [2**k * 3 ** (n - k) for k in range(n + 1)]
        for a in [[1] * (n + 1), [i + 1 for i in range(n + 1)]]:
            d = sum(t * s for t, s in zip(a, sizes))
            p = [F(t * s, d) for t, s in zip(a, sizes)]
            allowance = F(2, 5) * min(p)
            for i, j in product(range(n + 1), repeat=2):
                q = p[:]
                q[i] -= allowance
                q[j] += allowance
                one_flow(sizes, a, q)
                total += 1
    print(total, "exact local transfer checks at the TV boundary or zero.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    matrix_check(np.random.default_rng(20270101))
    flows()
