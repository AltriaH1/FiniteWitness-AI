"""Independent risk replay. Uses mpmath for diagnostics only.
A second, wider pair of test bounds uses integer square roots and products.
"""

import json
from pathlib import Path
from math import comb, isqrt
import mpmath as mp

here = Path(__file__).resolve().parent


def affinity(numer, denom, P):
    # Affinity=sum_i P_i sqrt(Q_i/P_i). Here P is unnormalized.
    scale = 1 << 352
    x = sum(a * isqrt(b * scale**2 // denom) for a, b in zip(P, numer))
    lo = x // sum(P)
    hi = lo + 2
    assert 0 < lo < hi < scale

    def power(base, m, up):
        y = scale
        bias = scale - 1 if up else 0
        while m:
            if m % 2:
                y = (y * base + bias) // scale
            base = (base * base + bias) // scale
            m //= 2
        return y

    def first(test):
        low, h = 0, 1
        while not test(h):
            low, h = h, h * 2
        while low + 1 < h:
            m = (low + h) // 2
            if test(m):
                h = m
            else:
                low = m
        return h

    # Error <=1/20 on each side implies A^(2N)<=19/100. Conversely
    # A^N<=1/20 suffices using threshold 1 on the likelihood ratio.
    L = first(lambda m: power(lo, 2 * m, False) * 100 <= 19 * scale)
    H = first(lambda m: power(hi, m, True) * 20 <= scale)
    assert (
        power(lo, 2 * (L - 1), False) * 100 > 19 * scale and power(hi, H, True) * 20 <= scale
    )
    return L, H


def replay(row):
    n, k = row["n"], row["k"]
    obj = json.loads((here / f"Batch-{n}-{k}.json").read_text(encoding="utf8"))
    co = obj["coefficient"]
    v = [0] * (n + 1)
    for j, c in enumerate(co):
        b = 1
        for i in range(j, n + 1):
            v[i] += b * c
            b = b * (i + 1) // (i + 1 - j)
    base = 1 << (obj["bits"] + 3 * n)
    q = [base + (-1) ** i * x * ((1 << (3 * n)) - 1) for i, x in enumerate(v)]
    p = [comb(n, i) for i in range(n + 1)]
    assert sum(a * b for a, b in zip(q, p)) == base * sum(p)
    A, B = affinity(q, base, p)
    L, H = row["at_least"], row["at_most"]
    assert A < L <= H < B

    def inside(name, v):
        c, d = row[name]
        x = v * 10 ** row["scale_decimal_places"]
        assert c <= x <= d, (name, mp.nstr(x - c, 12), mp.nstr(d - x, 12))

    logs = [mp.log(mp.mpf(x) / base) for x in q]

    def moments(w):
        def mean(func):
            return mp.fsum(a * func(x) for a, x in zip(w, logs)) / sum(w)

        m = mean(lambda x: x)
        sigma = mp.sqrt(mean(lambda x: (x - m) ** 2))
        return m, sigma, mean(lambda x: abs((x - m) / sigma) ** 3)

    u, a, r = moments(p)
    v, b, s = moments([x * y for x, y in zip(p, q)])
    z = (v - u) / (a + b)
    for name, x in zip(
        ("mean_P", "mean_Q", "sd_P", "sd_Q", "balanced_distance"), (u, v, a, b, z)
    ):
        inside(name, x)

    def risk(m, sign):
        return mp.erfc(z * mp.sqrt(mp.mpf(m) / 2)) / 2 + sign * max(r, s) / (2 * mp.sqrt(m))

    assert risk(L - 1, -1) > mp.mpf("0.05") >= risk(H, 1)
    for name, m in [("failed_at_one_fewer", L - 1), ("succeeds", H)]:
        c, d = row[name]
        assert c <= risk(m, -1) * 10**55 <= risk(m, 1) * 10**55 <= d
    print(n, k, "affinity bracket", A, B, "means, scales and two endpoints reproduced")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    mp.mp.dps = 165
    data = json.loads((here / "Batch-calls.json").read_text("utf8"))
    for row in data:
        replay(row)
