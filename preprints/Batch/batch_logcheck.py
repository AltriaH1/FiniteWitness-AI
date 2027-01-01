"""Cross-check filtered decisions. Evaluate the actual log likelihoods
with high precision and check the probability vectors by forward updates.
The rigorous decisions use the independent interval and integer program.
"""

import json
from math import comb
from pathlib import Path
import mpmath as mp

root = Path(__file__).resolve().parent


def values(obj):
    c = obj["coefficient"][:]
    a = []
    for i in range(obj["n"] + 1):
        a.append(c[0] * (-1) ** i)
        for j in range(len(c) - 1):
            c[j] += c[j + 1]
    return a


def check(row):
    k, n = row["k"], row["n"]
    obj = json.loads((root / f"Batch-filter-{k}.json").read_text("utf8"))
    v = values(obj)
    u = 1 << obj["bits"]
    q = [u + x for x in v]
    assert q[0] == u and q[1:k] == [0] * (k - 1) and min(q[k:]) > 0
    h = n - obj["t"]
    B = [comb(h, i) for i in range(h + 1)]
    assert all(sum(a * b for a, b in zip(B, v[j:])) == 0 for j in range(1 + n - h))
    mask = (1 << (3 * n)) - 1
    P = [comb(n, i) * (mask + 1) * u for i in range(n + 1)]
    Q = [comb(n, i) * (mask * z + u) for i, z in enumerate(q)]
    assert min(Q) > 0 and sum(P) == sum(Q)
    tv = mp.mpf(sum(abs(x - y) for x, y in zip(P, Q))) / (2 * sum(P))
    assert tv * 10**100 <= row["tv_upper_scaled_1e100"]
    chi = mp.fsum(mp.mpf((x - y) ** 2) / x for x, y in zip(P, Q)) / sum(P)
    lo, hi = row["chi_bounds_1e190"]
    assert lo <= chi * 10**190 <= hi
    L = [mp.log(mp.mpf(y) / x) for x, y in zip(P, Q)]

    def moments(probs):
        mu = mp.fsum(a * b for a, b in zip(probs, L)) / sum(probs)
        sigma = mp.sqrt(mp.fsum(a * (b - mu) ** 2 for a, b in zip(probs, L)) / sum(probs))
        third = mp.fsum(a * abs((b - mu) / sigma) ** 3 for a, b in zip(probs, L)) / sum(probs)
        return mu, sigma, third

    a, b = row["at_least"], row["at_most"]
    for probs in (P, Q):
        mu, sigma, t = moments(probs)

        def e(m, sign):
            return mp.erfc(abs(mu) * mp.sqrt(mp.mpf(m) / 2) / sigma) / 2 + sign * t / (
                2 * mp.sqrt(m)
            )

        assert e(a - 1, -1) > mp.mpf("0.05") > e(b, 1)
    A = mp.fsum(mp.sqrt(x * y) for x, y in zip(P, Q)) / sum(P)
    assert A ** (a - 1) > mp.mpf("0.19") and A ** (3 * b) < mp.mpf("0.05")
    print(
        k,
        "TV",
        mp.nstr(tv, 14),
        "chi",
        mp.nstr(chi, 14),
        "two call bounds",
        mp.nstr(mp.mpf(a), 25),
        mp.nstr(mp.mpf(b), 25),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    mp.mp.dps = 350
    for row in json.loads((root / "Batch-filtered.json").read_text("utf8")):
        check(row)
