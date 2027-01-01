"""A second pass through all certificates using integer packet frequencies.
It constructs actual extremal residuals and rounds the interior coordinates.
Run in the directory with the five Batch coefficient files and Batch-bounds.
"""

from pathlib import Path
import json
from math import comb, gcd

root = Path(__file__).resolve().parent


def interior(s, a, b, w, R):
    n = len(s) - 1
    # Pick a signed integer solution, starting at the left.
    rest = R
    fixed = {}
    for i in range(a, b):
        g = 2**i * 3 ** (n - b)
        assert rest % g == 0 and s[i] // g % 2 == 1
        fixed[i] = rest // g % 2
        rest -= fixed[i] * s[i]
    assert rest % s[b] == 0
    fixed[b] = rest // s[b]
    assert sum(s[i] * v for i, v in fixed.items()) == R
    M = sum(w[a : b + 1])
    z = 0
    previous = 0
    lo = {a - 1: 0, b: 0}
    hi = lo.copy()
    # The prefix discrepancy divided by 2*s_i is the real carry.
    for i in range(a, b + 1):
        assert R * w[i] >= M * 6 * s[i]
        z += R * w[i] - M * s[i] * fixed[i]
        if i < b:
            d = 2 * M * s[i]
            lo[i] = z // d
            hi[i] = -(-z // d)
            assert d * lo[i] <= z <= d * hi[i] and 0 <= hi[i] - lo[i] <= 1
        else:
            assert z == 0
        # The smallest possible count is attained at these two endpoints.
        assert fixed[i] + 2 * lo[i] - 3 * hi[i - 1] >= 0
        # Linear expectation, using the preceding index's width ratio.
        assert fixed[i] * s[i] * M + z - previous == w[i] * R
        previous = z
    for j in [lo, hi, {k: (lo if k % 2 else hi)[k] for k in lo}]:
        counts = [fixed[i] + 2 * j[i] - 3 * j[i - 1] for i in range(a, b + 1)]
        assert min(counts) >= 0 and sum(x * y for x, y in zip(counts, s[a : b + 1])) == R


def assign(s, a, b, k, d, w):
    n = len(s) - 1
    # Fixed-size integer grid, chosen to make every count integral.
    mass = sum(w)
    T = mass * 6**n * 2 ** (a + k + 3)
    X = []
    for u, y in zip(w, s):
        x, r = divmod(T * d * u, mass * y)
        assert not r
        X.append(x)
    assert sum(x * y for x, y in zip(X, s)) == T * d
    early = []
    other = []
    for i in range(a):
        if not X[i]:
            continue
        g = k if i == 0 else 1
        t, r = divmod(X[i], 2**g)
        assert r == 0 and t > 0
        X[i] = 0
        size = s[i] * 2**g
        for j in range(i + g, a):
            u, r = divmod(size, s[j])
            assert not r
            if u % 2:
                size += s[j]
                X[j] -= t
                assert X[j] >= 0
        assert size % s[a] == 0
        (early if i < max(6, k) else other).append((t, size))
    for i in range(b + 1, n + 1):
        g = s[b] // gcd(s[b], s[i])
        t, r = divmod(X[i], g)
        assert r == 0
        X[i] = 0
        other.append((t, g * s[i]))
    assert all(x == 0 for x in X[:a] + X[b + 1 :])
    assert sum(x * y for x, y in zip(X, s)) + sum(t * y for t, y in early + other) == T * d
    free = T - sum(t for t, y in early)
    assert free > 0
    maxsingle = max(y for t, y in early)
    most = least = 0
    for count, width in other:
        baseline, left = divmod(count, free)
        least += baseline * width
        most += (baseline + int(left != 0)) * width
        assert baseline * (free - left) + (baseline + 1) * left == count
    assert 0 <= least <= most < d and maxsingle < d
    for used in [least, most, maxsingle]:
        interior(s, a, b, w, d - used)
    return len(early) + len(other)


def arithmetic(s, w, k, l, u, m):
    # Necessity independent of the upper construction: union bounds, then
    # round each prefix total up to the next divisibility class.
    v = [w[i] * (6 ** (len(s) - 1) // s[i]) for i in range(len(s))]
    scale = 6 ** (len(s) - 1)
    assert u * sum(v[:m]) < sum(w) * scale
    assert u * sum(v[1:k]) < w[0] * scale
    n = len(s) - 1
    mass = 2**k * 3**n
    for j in range(k + 1, m + 1):
        mod = 2**j * 3 ** (n - j + 1)
        mass += (-mass) % mod
    assert l == mass <= u


def audit(row):
    n, k = row["n"], row["gap_parameter"]
    data = json.loads((root / f"Batch-{n}-{k}.json").read_text("utf8"))
    # Forward recurrence, followed by direct binomially weighted projections.
    c = data["coefficient"][:]
    h = len(c)
    assert n - h == row["t"]
    u = 1 << data["bits"]
    law = []
    for i in range(n + 1):
        law.append(u + (-1) ** i * c[0])
        c = [x + y for x, y in zip(c, c[1:] + [0])]
    assert law[0] == u and min(law) == 0 and not any(law[1:k])
    H = [comb(h, i) for i in range(h + 1)]
    assert all(sum(a * b for a, b in zip(H, law[j:])) == u * 2**h for j in range(n - h + 1))
    y = [comb(n, i) for i in range(n + 1)]
    w = [a * b for a, b in zip(y, law)]
    smooth = [a * (2 ** (3 * n) - 1) + b * u for a, b in zip(w, y)]
    assert min(smooth) > 0
    dist = sum(abs(z - u) * b for z, b in zip(law, y)) * (2 ** (3 * n) - 1)
    assert row["variation_num"] * 2 * sum(smooth) == row["variation_den"] * dist
    p, P = row["product"]
    q, Q = row["correlated"]
    assert q // P == row["guaranteed_factor"]
    a, b = 7 * n // 16, 3 * n // 4
    s = [3**n]
    for _ in range(n):
        s.append(2 * (s[-1] // 3))
    arithmetic(s, y, 1, p, P, row["product_depth"])
    arithmetic(s, smooth, k, q, Q, row["correlated_depth"])
    sizes = [assign(s, a, b, j, d, z) for j, d, z in [(1, P, y), (k, Q, w), (1, Q, y)]]
    print(f"{n:4} {k:2}  packets {sizes}, 27 interior corner checks")
    return sum(sizes)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rows = json.loads((root / "Batch-bounds.json").read_text("utf8"))
    assert [(r["n"], r["gap_parameter"]) for r in rows] == [
        (128, 9),
        (256, 15),
        (512, 32),
        (1024, 40),
        (1024, 64),
    ]
    p = sum(map(audit, rows))
    print(
        f"Checked {p} packets, 135 interior corners, both arithmetic lower bounds and all marginal classes."
    )
