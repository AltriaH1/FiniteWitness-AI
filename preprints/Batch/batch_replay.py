"""Independent proof checker for five finite joint-batch separations.

Use Python 3.10+ with assertions. Reads only integer coefficients. Does not
import the search program or any numerical package. The proof of packet
placement, including the averaging step, is in the accompanying paper.
"""

import argparse
import json
from fractions import Fraction as F
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ceil_ratio(a, b):
    assert a >= 0 and b > 0
    return (a + b - 1) // b


def marginal(v, n, t, base):
    # Each specific n-bit word of weight i has unnormalized probability v[i].
    # Sum over the two alternatives at one discarded trial, n-t times.
    a = v[:]
    for j in range(n - t):
        a = [x + y for x, y in zip(a, a[1:])]
    assert len(a) == t + 1 and set(a) == {base << (n - t)}
    return len(a)


def laws(n, k):
    src = json.loads((HERE / f"Batch-{n}-{k}.json").read_text(encoding="utf8"))
    assert (src["n"], src["t"], src["first"], src["bits"]) == (n, n // 2, k, n + 32)
    f = src["coefficient"]
    assert len(f) == n // 2 and all(type(x) == int for x in f)
    # Evaluate the Newton series by exact binomial sums (Pascal recurrence).
    v = []
    for i in range(n + 1):
        a = 0
        coeff = 1
        for j in range(min(i + 1, len(f))):
            a += coeff * f[j]
            coeff = coeff * (i - j) // (j + 1)
        v.append(a if i % 2 == 0 else -a)
    u = 1 << src["bits"]
    assert v[0] == 0 and v[1:k] == [-u] * (k - 1) and max(map(abs, v[k:])) * 4 < u
    c = [comb(n, i) for i in range(n + 1)]
    base = u << (3 * n)
    full = [base + ((1 << (3 * n)) - 1) * x for x in v]
    assert min(full) == u and full[0] == base
    rows = marginal(full, n, src["t"], base)
    empty = [u + x for x in v]
    assert min(empty) == 0
    marginal(empty, n, src["t"], u)
    prod = c
    sparse = [x * z for x, z in zip(c, empty)]
    smooth = [x * z for x, z in zip(c, full)]
    assert sum(smooth) == base << n and sum(sparse) == u << n
    assert all(z == ((1 << (3 * n)) - 1) * x + u * y for z, x, y in zip(smooth, sparse, prod))
    tv = F(sum(abs(t - base) * x for x, t in zip(c, full)), 2 * sum(smooth))
    return prod, sparse, smooth, tv, rows


def packet(n, stop, k):
    # An integer prefix at level 0. There are no intermediate levels before k.
    # k=1 gives the usual, ungapped chain. The value is a width, in levels.
    assert 1 <= k <= stop <= n
    raw = 2**k * 3**n
    for j in range(k, stop):
        sj = 2**j * 3 ** (n - j)
        assert raw % sj == 0
        if (raw // sj) % 2:
            raw += sj
        assert raw % (2 * sj) == 0
    assert raw % (2**stop * 3 ** (n - stop)) == 0
    return raw


def certify_upper(n, k, d, w, a, b):
    # w is proportional to the target count law.
    # No skipped levels if k=1. Otherwise the skipped ones have zero weight.
    assert all(x == 0 for x in w[1:k])
    assert all(x > 0 for x in w[k:])
    lead = max(6, k)
    assert lead < a < b < n
    s = [2**i * 3 ** (n - i) for i in range(n + 1)]
    mass = sum(w)
    assert d % (2**a * 3 ** (n - b)) == 0
    # All expected block counts in units of 1/(mass*6^n).
    v = [d * x * 2 ** (n - i) * 3**i for i, x in enumerate(w)]
    unit = mass * 6**n
    assert sum(x * y for x, y in zip(v, s)) == d * unit
    # Each starter at zero uses 2^k blocks. Later starters use two blocks.
    # At most one additional block per intervening level in each such packet.
    used = v[0]
    for i in range(k, a):
        assert (v[i] << k) >= used
        used += v[i] << (k - 1)
    # Reserve disjoint single-packet outcomes for all starters before lead.
    # Their combined probability is at most one quarter.
    early = v[0] + (sum(v[k:lead]) << (k - 1))
    assert 4 * early <= unit << k
    peak = packet(n, a, k)
    assert all(packet(n - i, a - i, 1) * (2**i) <= peak for i in range(k, lead))
    # Elsewhere round means after dividing by the nonreserved probability.
    # A regular left packet at i weighs <=(2+sum(r^j, j>=1))s_i=4s_i.
    # A right bundle at i has 3^(i-b) blocks and is a multiple of s_b.
    rounding = 4 * sum(s[lead:a]) + sum(3 ** (i - b) * s[i] for i in range(b + 1, n + 1))
    tail = sum(w[:a]) + sum(w[b + 1 :])
    occupied = ceil_ratio(4 * d * tail, 3 * mass) + rounding
    left = d - max(peak, occupied)
    assert left > 0
    # The conditional interior counts all exceed the worst carry-rounding loss.
    center = mass - tail
    assert all(left * w[i] >= 6 * s[i] * center for i in range(a, b + 1))
    return left


def upper(n, k, laws):
    a, b = 7 * n // 16, 3 * n // 4
    g = 2**a * 3 ** (n - b)
    slack = 0
    for w, z in laws:
        middle = sum(w[a : b + 1])
        for i in range(a, b + 1):
            slack = max(slack, ceil_ratio(6 * 2**i * 3 ** (n - i) * middle, w[i]))
    d = ceil_ratio(packet(n, a, k) + slack, g) * g
    for w, z in laws:
        certify_upper(n, z, d, w, a, b)
    return d


def lower(n, k, cap, w):
    # Applied to any putative dimension <= the certified upper.
    unit = sum(w) * 6**n
    v = [cap * x * 2 ** (n - i) * 3**i for i, x in enumerate(w)]
    # A top packet without any gap item must have positive probability.
    assert sum(v[1:k]) * sum(w) < unit * w[0]
    # A configuration avoiding the prefix must also occur.
    acc = 0
    m = 0
    while m < n and acc + v[m] < unit:
        acc += v[m]
        m += 1
    assert k <= m
    low = packet(n, m, k)
    # Alternative implementation of the forced carries by ceiling recursion.
    z = 3**k
    for j in range(k, m):
        z = 3 * ((z + 1) // 2)
    assert low == z * (2**m * 3 ** (n - m))
    assert 2**k * 3**n <= low <= cap
    return low, m


def digits(a, b, places):
    v = a * 10**places // b
    return f"{v//10**places}.{v%10**places:0{places}d}"


def check(n, k):
    u, s, f, tv, rows = laws(n, k)
    p = upper(n, 1, [(u, 1)])
    z = upper(n, k, [(s, k), (u, 1)])
    lower0, m0 = lower(n, 1, p, u)
    lower1, m1 = lower(n, k, z, f)
    assert lower1 > p
    a = 3**n
    assert p * 1000 < 3245 * a
    error = F(max(z - lower1, p - lower0), a)
    scale = 0
    while error and error < (F(1, 10) ** (scale + 1)):
        scale += 1
    if n == 1024 and k == 40:
        assert tv < 7 * F(1, 10) ** 16 and lower1 > 330_000_000_000 * p
    if n == 1024 and k == 64:
        assert tv < F(1, 7000) and lower1 > 5_680_000_000_000_000_000 * p
    print(
        f"n={n} K={k} {rows} marginal classes, TV {float(tv):.6g}, ratio >= {lower1//p:,}, widths / 3^n < 1e-{scale}"
    )
    # Decimal and float diagnostics never enter the proof.
    return dict(
        n=n,
        t=n // 2,
        gap_parameter=k,
        marginal_classes=rows,
        product=[lower0, p],
        correlated=[lower1, z],
        product_depth=m0,
        correlated_depth=m1,
        variation_num=tv.numerator,
        variation_den=tv.denominator,
        guaranteed_factor=lower1 // p,
        width_decimal_places=scale,
        normalized_lower=[digits(x, a, 48) for x in [lower0, lower1]],
    )


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--save", action="store_true")
    args = ap.parse_args()
    results = [
        check(n, k) for n, k in [(128, 9), (256, 15), (512, 32), (1024, 40), (1024, 64)]
    ]
    out = json.dumps(results, indent=2, sort_keys=True) + "\n"
    path = HERE / "Batch-bounds.json"
    if args.save:
        path.write_bytes(out.encode())
    elif path.exists():
        assert json.loads(path.read_text(encoding="utf8")) == results
    print("Matched laws and two-sided dimension certificates verified.")


if __name__ == "__main__":
    main()
