"""Verify filtered examples without importing the coefficient search.

The two test decisions are bounded by Taylor inequalities and the uniform
iid Berry-Esseen inequality with constant 1/2. All arithmetic before printing
diagnostics uses integers, fractions or outward-rounded binary intervals.
"""

import json
import argparse
from pathlib import Path
from fractions import Fraction as F
from math import comb, isqrt
from batch_calls import I, S, gaussian_tail
from batch_replay import upper, lower, marginal
from batch_packets import assign

root = Path(__file__).resolve().parent


def grid(x):
    return I(x.numerator) / x.denominator


def decision(chi, R):
    # chi=E_P[(Q/P-1)^2].  R includes a separate bound for the rare gap.
    # See the proof for the log-likelihood mean, variance and moment bounds.
    assert 0 < R < chi / 10**10 and chi < F(1, 10**30)
    u = grid(R / chi)
    sigma_lo = (1 - 4 * u - grid(chi)).sqrt()
    sigma_hi = (1 + 4 * u).sqrt()

    def risk(m):
        t = grid(m * chi).sqrt()
        zlo = t * (I(1) / 2 - 2 * u) / sigma_hi
        zhi = t * (I(1) / 2 + 2 * u) / sigma_lo
        radius = 16 * u / (t * sigma_lo * sigma_lo * sigma_lo)
        return (gaussian_tail(zhi) - radius).lo, (gaussian_tail(zlo) + radius).hi

    def fail(m):
        return risk(m)[0] * 20 > S

    def success(m):
        return risk(m)[1] * 20 <= S

    # Report a short enclosing bracket. Only the two endpoints are needed.
    step = 10 ** max(0, len(str(int(1 / chi))) - 23)

    def search(test):
        a = int(10 / chi) // step
        b = int(12 / chi) // step + 1
        while a + 1 < b:
            z = (a + b) // 2
            if test(z * step):
                b = z
            else:
                a = z
        return a * step, b * step

    left, _ = search(lambda m: not fail(m))
    _, right = search(success)
    assert left < right and fail(left) and success(right)
    return left + 1, right


def affinity_check(p, q, l, h):
    # A separate square-root bound requiring no normal approximation.
    # The distributions are integer vectors of equal mass.
    assert sum(p) == sum(q)
    scale = 1 << 896
    num = sum(isqrt(x * y * scale**2) for x, y in zip(p, q))
    lo = num // sum(p)
    hi = -(-(num + len(p)) // sum(p))

    def power(x, n, up):
        t = scale
        bias = scale - 1 if up else 0
        while n:
            if n % 2:
                t = (t * x + bias) // scale
            x = (x * x + bias) // scale
            n //= 2
        return t

    # Independently establish a lower bound of l/2 and an upper of 3*h.
    assert power(lo, 2 * (l // 2), False) * 100 > 19 * scale
    assert power(hi, 3 * h, True) * 20 < scale


def check(k):
    n = 1024
    d = json.loads((root / f"Batch-filter-{k}.json").read_text(encoding="utf-8"))
    assert (d["k"], d["n"], d["t"], len(d["coefficient"])) == (k, n, 512, 512)
    assert all(type(x) is int for x in d["coefficient"])
    f = [0] * (n + 1)
    for j, z in enumerate(d["coefficient"]):
        b = 1
        for i in range(j, n + 1):
            f[i] += b * z
            b = b * (i + 1) // (i + 1 - j)
    u = 1 << d["bits"]
    g = [u + (-1) ** i * x for i, x in enumerate(f)]
    assert g[0] == u and not any(g[1:k]) and max(map(abs, f[k:])) * 4 < u
    H = 1 << (3 * n)
    V = [(H - 1) * x + u for x in g]
    assert min(V) == u and V[0] == H * u
    marginal(V, n, n // 2, H * u)
    marginal(g, n, n // 2, u)
    y = [comb(n, i) for i in range(n + 1)]
    p = [x * H * u for x in y]
    q = [x * v for x, v in zip(y, V)]
    w = [x * z for x, z in zip(y, g)]
    assert sum(p) == sum(q)
    a, b = 7 * n // 16, 3 * n // 4
    s = [2**i * 3 ** (n - i) for i in range(n + 1)]
    small = upper(n, 1, [(y, 1)])
    cap = upper(n, k, [(w, k), (y, 1)])
    for j, t, z in [(1, small, y), (k, cap, w), (1, cap, y)]:
        assign(s, a, b, j, t, z)
    big, depth = lower(n, k, cap, q)
    assert big // small > (330_000_000_000 if k == 40 else 5_680_000_000_000_000_000)
    delta = [abs(v - H * u) for v in V]
    tv = F(sum(x * z for x, z in zip(y, delta)), 2 * sum(p))
    chi = F(sum(x * z * z for x, z in zip(y, delta)), H * u * sum(p))
    third = F(sum(x * z**3 for x, z in zip(y, delta)), (H * u) ** 2 * sum(p))
    R = third + (3 * n) ** 3 * F(sum(y[1:k]), sum(y))
    left, right = decision(chi, R)
    affinity_check(p, q, left, right)
    assert tv < (F(43, 10**82) if k == 40 else F(31, 10**25))
    print(
        f"k={k} factor {big//small} TV {float(tv):.9g} chi {float(chi):.9g} R/chi {float(R/chi):.7g}"
    )
    print("test calls", left, right)
    return dict(
        k=k,
        n=n,
        product_upper=small,
        hidden_lower=big,
        hidden_upper=cap,
        depth=depth,
        ratio=big // small,
        tv_upper_scaled_1e100=-(-tv.numerator * 10**100 // tv.denominator),
        chi_bounds_1e190=[int(chi * 10**190), int(chi * 10**190) + 1],
        at_least=left,
        at_most=right,
    )


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    p = argparse.ArgumentParser()
    p.add_argument("--save", action="store_true")
    args = p.parse_args()
    data = [check(k) for k in [40, 64]]
    path = root / "Batch-filtered.json"
    if args.save:
        path.write_bytes((json.dumps(data, sort_keys=True, indent=2) + "\n").encode())
    elif path.exists():
        assert data == json.loads(path.read_text("utf8"))


if __name__ == "__main__":
    main()
