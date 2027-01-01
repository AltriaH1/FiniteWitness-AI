"""One deformation gives full-support pairs arbitrarily hard to tell apart.

Run after batch_build.py and batch_replay.py. The endpoint is generated
deterministically here. Direct marginal tests validate all proposals.
"""

import argparse
from math import comb
from pathlib import Path
from fractions import Fraction as F
import json
from batch_build import kernel, solve, rnd, forward
from batch_replay import laws, marginal, upper, lower, packet, ceil_ratio
from batch_packets import assign

root = Path(__file__).resolve().parent


def endpoint(n, h, k):
    p = kernel(n, h, k)
    unit = 1 << (n + 32)
    scale = unit << (h + 96)
    v = [(-1) ** (i + 1) * scale for i in range(k)]
    x = solve([[p(i, j, scale) for j in range(k)] for i in range(k)], v[:], scale)
    vals = v + [
        rnd(sum(p(i, j, scale) * z for j, z in enumerate(x)), scale) for i in range(k, h)
    ]
    c = [rnd(a, scale // unit) for a in forward(vals)]

    def evaluate(i):
        t = 0
        b = 1
        for j in range(min(i + 1, h)):
            t += b * c[j]
            b = b * (i - j) // (j + 1)
        return unit + (-1) ** i * t

    v = [evaluate(i) for i in range(n + 1)]
    assert v[:k] == [0] * k and min(v[k:]) > 0
    marginal(v, n, n - h, unit)
    return c, [a * comb(n, i) for i, a in enumerate(v)]


def certify(n, k):
    h = n // 2
    c, v = endpoint(n, h, k)
    y, w, q, tv, rows = laws(n, k)
    a, b = 7 * n // 16, 3 * n // 4
    s = [2**i * 3 ** (n - i) for i in range(n + 1)]
    low = upper(n, 1, [(y, 1)])
    high = upper(n, k, [(w, k), (y, 1)])
    # The limiting endpoint starts at k. Divide all active widths by 2^k.
    g = 2**a * 3 ** (n - b)
    mid = sum(v[a : b + 1])
    need = max(ceil_ratio(6 * s[i] * mid, v[i]) for i in range(a, b + 1))
    peak = 2**k * packet(n - k, a - k, 1)
    endcap = ceil_ratio(peak + need, g) * g
    for cap in [low, high, endcap]:
        assert cap % (2**k) == 0
        assign([u // (2**k) for u in s[k:]], a - k, b - k, 1, cap // (2**k), v[k:])
    very_small, depth = lower(n - k, 1, endcap // (2**k), v[k:])
    very_small *= 2**k
    assert very_small <= endcap < low
    # The gap-free comparison for mixtures with v cancels the common
    # coefficient of y or q, since v vanishes on the entire prefix <k.
    small, ms = lower(n, 1, low, y)
    large, ml = lower(n, k, high, q)
    for d, m in [(low, ms), (high, ml)]:
        # A prefix-free branch is forced at both endpoints, hence everywhere.
        z = sum(d * v[i] * (6**n // s[i]) for i in range(m))
        assert z < 6**n * sum(v)
    assert large // low > (330_000_000_000 if k == 40 else 5_680_000_000_000_000_000)
    # A single branch family can do the same comparisons given direct words.
    gap_p = F(sum(y[1:k]), sum(y))
    assert F(sum(q[1:k]), sum(q)) == gap_p / (1 << (3 * n))
    assert F(y[0], sum(y)) == F(q[0], sum(q)) == F(1, 1 << n)
    print(
        n,
        k,
        "all positive ray parameters, cost ratio at least",
        large // low,
        "limit-to-high factor",
        large // endcap,
        "gap coefficient",
        float(gap_p),
    )
    return dict(
        n=n,
        k=k,
        t=n - h,
        common_endpoint_newton=c,
        bits=n + 32,
        product_ray=[small, low],
        hidden_ray=[large, high],
        ratio=large // low,
        depths=[ms, ml, depth],
        endpoint=[very_small, endcap],
        ratio_to_endpoint=large // endcap,
        gap_numerator=gap_p.numerator,
        gap_denominator=gap_p.denominator,
    )


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    p = argparse.ArgumentParser()
    p.add_argument("--save", action="store_true")
    args = p.parse_args()
    for k in [40, 64]:
        row = certify(1024, k)
        dest = root / f"Batch-ray-{k}.json"
        if args.save:
            dest.write_bytes((json.dumps(row, indent=2, sort_keys=True) + "\n").encode())
        elif dest.exists():
            assert row == json.loads(dest.read_text("utf8"))


if __name__ == "__main__":
    main()
