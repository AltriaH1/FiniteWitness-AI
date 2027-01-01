"""Angular-momentum filter for the two less distinguishable pairs.
This program proposes a polynomial. Independent replay proves its properties.
"""

from fractions import Fraction as F
from math import comb, lcm
from pathlib import Path
import argparse
import json
from batch_build import rnd, scaled_q, solve, forward, extend


def pair_kernel(n, h, k):
    c = [comb(n, i) for i in range(n + 1)]
    w = [F((2 * j + 1) * comb(n, j), (n + j + 1) * comb(n + j, j)) for j in range(h)]
    den = lcm(*(v.denominator for v in w))
    diag = [0] * k
    for m, u in enumerate(w):
        z = den * u.numerator // u.denominator
        for i, x in enumerate(scaled_q(n, m, k)):
            diag[i] += z * x * x
    last = list(scaled_q(n, h - 1, n + 1))
    nxt = list(scaled_q(n, h, n + 1))
    fac = -w[-1] * F(h * (n - h + 1), 2 * (2 * h - 1))

    def entry(i, j, scale):
        if i == j:
            return rnd(diag[min(i, n - i)] * scale, den * c[i] * c[i])
        return rnd(
            scale * fac.numerator * (nxt[i] * last[j] - last[i] * nxt[j]),
            fac.denominator * c[i] * c[j] * (i - j),
        )

    return entry


def damping(n, l):
    # unnormalized Krawtchouk
    a, d = comb(n, l), 0
    G = []
    for j in range(n + 1):
        G.append(a)
        if j < n:
            z, r = divmod((n - 2 * l) * a - j * d, n - j)
            assert r == 0
            a, d = z, a
    return G


def proposal(n, h, k, l):
    assert k * 2 < h - l
    f = pair_kernel(n, h - l, k)
    g = damping(n, l)
    a = list(range(k)) + list(range(n + 1 - k, n + 1))
    bits = n + 40
    scale = 1 << (bits + h + 256)
    v = [0] + [(-1) ** (i + 1) * rnd(scale * g[0], g[i]) for i in range(1, k)] + [0] * k
    mat = [[f(i, j, scale) for j in a] for i in a]
    coeff = solve(mat, v[:], scale)

    def find(i):
        if i < k:
            return v[i]
        return rnd(sum(f(i, j, scale) * u for j, u in zip(a, coeff)), scale)

    vals = [rnd(find(i) * g[i], g[0]) for i in range(h)]
    vals[:k] = [0] + [(-1) ** (i + 1) * scale for i in range(1, k)]
    C = [rnd(x, scale >> bits) for x in forward(vals)]
    values = list(extend(C, n))
    assert values[0] == 0 and all(
        values[i] == (-1) ** (i + 1) * (1 << bits) for i in range(1, k)
    )
    peak = max(map(abs, values[k:]))

    assert peak * 4 < (1 << bits)
    return dict(n=n, t=n - h, k=k, degree=l, bits=bits, coefficient=C)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    a = argparse.ArgumentParser()
    a.add_argument("--save", action="store_true")
    args = a.parse_args()
    for k, l in [(40, 126), (64, 21)]:
        row = proposal(1024, 512, k, l)
        s = Path(__file__).with_name(f"Batch-filter-{k}.json")
        if args.save:
            s.write_bytes((json.dumps(row, sort_keys=True, indent=2) + "\n").encode())
        elif s.exists():
            assert row == json.loads(s.read_text("utf8"))
        print("K =", k, "Krawtchouk degree", l, "512 coefficients")


if __name__ == "__main__":
    main()
