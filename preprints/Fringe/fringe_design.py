"""Independent small examples of the scan design theorems in Fringe-witness.
Uses NumPy eigensolvers for diagnostics, not rigorous floating-point proofs.
"""

from itertools import combinations, combinations_with_replacement, product
from math import comb, sqrt
import json
import numpy as np


def graphs(n):
    edges = list(combinations(range(n), 2))
    m = n // 2
    least = m * m + 2 * m * (n % 2)
    wins = 0
    any_count = 0
    for mask in range(1 << len(edges)):
        # mask entries are missing transitions. Find connected components
        # of the complement by merging labels.
        comp = list(range(n))
        for j, (a, b) in enumerate(edges):
            if (mask >> j) & 1 and comp[a] != comp[b]:
                s, t = comp[a], comp[b]
                comp = [t if v == s else v for v in comp]
        if max(comp.count(i) for i in range(n)) <= m:
            any_count += 1
            count = len(edges) - mask.bit_count()
            assert count >= least
            if count == least:
                wins += 1
    expected = comb(n, m) // 2 if n % 2 == 0 else n * comb(n - 1, m) // (2 if n > 3 else 6)
    assert wins == expected
    return [n, 1 << len(edges), any_count, least, wins]


def tree(seq, n):
    deg = [1] * n
    for a in seq:
        deg[a] += 1
    for a in seq:
        b = deg.index(1)
        yield b, a
        deg[b] = 0
        deg[a] -= 1
    a, b = [i for i, e in enumerate(deg) if e == 1]
    yield a, b


def deletion(n):
    nr = 0
    all_equal = 0
    c = sqrt((n - 2) / (n - 1))
    for seq in product(range(n), repeat=n - 2):
        nr += 1
        a, b = np.array(list(tree(seq, n))).T
        leaves = [i for i in range(n) if i not in seq]
        assert len(leaves) >= 2
        w = np.zeros((2, n, n))
        w[0, a, b] = 1
        w[1, a, b] = np.arange(1, n)
        w += w.transpose(0, 2, 1).copy()
        scores = np.linalg.eigvalsh(w)[:, -1]
        sub = []
        for i in leaves:
            x = w.copy()
            x[:, i, :] = 0
            x[:, :, i] = 0
            sub.append(x)
        best = np.linalg.eigvalsh(np.stack(sub))[..., -1].max(0)
        ratio = best / scores
        assert min(ratio) >= c - 1e-10
        assert ratio[1] > c + 1e-8
        assert bool(ratio[0] < c + 1e-8) == (len(leaves) == n - 1)
        all_equal += int(ratio[0] < c + 1e-8)
    assert nr == n ** (n - 2) and all_equal == n
    return [n, nr, all_equal]


def triangle(a, b, c):
    if c == 0:
        return 0, 0
    y = np.array([a, b, c], float)
    if a * (b + c) <= b * c:
        k = 2 * (b + c)
        p = np.array([1.0, c / (b + c), b / (b + c)]) / 2
        W = np.array([0.0, 2.0, 2.0])
    else:
        k = (a * b + b * c + a * c) ** 2 / (2 * a * b * c)
        p = 1 / y
        p /= sum(p)
        W = (1 - 2 * p) / (2 * np.roll(p, -1) * np.roll(p, 1))
    assert abs(sum(p) - 1) < 1e-10 and max(p) < 0.50000001
    assert min(W) > -1e-9 and max(W) < 2.000001
    assert min(2 * k * np.roll(p, -1) * np.roll(p, 1) - y) > -1e-8
    assert abs(W @ y - k) < 1e-7
    G = np.array([[1, 1 - W[2], 1 - W[1]], [1 - W[2], 1, 1 - W[0]], [1 - W[1], 1 - W[0], 1]])
    assert np.linalg.eigvalsh(G).min() > -1e-7 and np.linalg.norm(G @ p) < 1e-8
    if a * a * (b * b + c * c) <= b * b * c * c:
        u = sqrt(b * b + c * c)
        z = np.array([u, c * c / u, b * b / u])
    else:
        z = np.array([b * c / a, a * c / b, a * b / c])
    assert max(z) <= sum(z) / 2 + 1e-8
    assert min(np.roll(z, -1) * np.roll(z, 1) - y * y) > -1e-7
    assert k + 1e-7 >= sum(z)
    return k, sum(z) / 2


def cuts():
    tests = 0
    for d in range(2, 101):
        for k in range(1, d):
            best = []
            for a in range(1, d // 2 + 1):
                b = d - a
                s = min(k / 2, a)
                best.append(sqrt(s * (k - s) / (a * b)))
            assert all(u > v for u, v in zip(best, best[1:]))
            assert abs(best[-1] - k / sqrt(d * d - d % 2)) < 1e-12
            assert (
                abs(best[0] - (sqrt((k - 1) / (d - 1)) if k > 1 else 0.5 / sqrt(d - 1)))
                < 1e-12
            )
            tests += len(best)
    return tests


def check():
    G = [graphs(n) for n in range(2, 7)]
    T = [deletion(n) for n in range(3, 8)]
    t = 0
    for a, b, c in combinations_with_replacement(range(31), 3):
        triangle(a, b, c)
        t += 1
    actual = triangle(*sorted([0.5623443865589313, 0.47717456705103406, 0.4783620023356565]))
    assert 2.283182 < actual[0] < 2.283184 and 0.765301 < actual[1] < 0.765303
    return dict(graphs=G, trees=T, triple_tests=t, cut_tests=cuts(), empirical_K_D=actual)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(json.dumps(check(), indent=2))
