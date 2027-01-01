"""Construct a dyadic polynomial for matching random environment dimensions.
Projection is used to find coefficients. Integer replay certifies the final laws.
No third-party packages. Run Python 3.10 or later with assertions enabled.
"""

from fractions import Fraction as F
from math import comb, lcm
from pathlib import Path
import argparse
import json


def rnd(a, b):
    # Nearest integer with one deterministic rule at ties.
    if b < 0:
        return rnd(-a, -b)
    assert b > 0
    return (a + b // 2) // b


def scaled_q(n, m, z):
    # binomial(n,i)*Q_m(i), with Q_m(0)=1
    a, d = 1, 0
    for i in range(z):
        yield a
        new, rem = divmod(
            ((i + 1) * (n - i) + i * (n - i + 1) - m * (m + 1)) * a - (n - i + 1) ** 2 * d,
            (i + 1) ** 2,
        )
        assert rem == 0
        a, d = new, a


def kernel(n, h, k):
    assert 2 <= k < h <= n
    c = [comb(n, i) for i in range(h)]
    w = [F((2 * j + 1) * comb(n, j), (n + j + 1) * comb(n + j, j)) for j in range(h)]
    den = lcm(*(v.denominator for v in w))
    diag = [0] * k
    for m, u in enumerate(w):
        z = den * u.numerator // u.denominator
        for i, x in enumerate(scaled_q(n, m, k)):
            diag[i] += z * x * x
    last = list(scaled_q(n, h - 1, h))
    nxt = list(scaled_q(n, h, h))
    fac = -w[-1] * F(h * (n - h + 1), 2 * (2 * h - 1))

    def entry(i, j, scale):
        if i == j:
            return rnd(diag[i] * scale, den * c[i] * c[i])
        return rnd(
            scale * fac.numerator * (nxt[i] * last[j] - last[i] * nxt[j]),
            fac.denominator * c[i] * c[j] * (i - j),
        )

    return entry


def solve(a, b, scale):
    # Integer fixed point. An independent verification does not need this solve.
    n = len(b)
    for i in range(n):
        p = a[i][i]
        assert p > 0
        for j in range(i + 1, n):
            x = a[j][i]
            for k in range(j, n):
                a[k][j] = a[j][k] = a[j][k] - rnd(x * a[i][k], p)
            b[j] -= rnd(x * b[i], p)
    u = [0] * n
    for i in range(n - 1, -1, -1):
        u[i] = rnd(scale * b[i] - sum(a[i][j] * u[j] for j in range(i + 1, n)), a[i][i])
    return u


def forward(v):
    v = v[:]
    while v:
        yield v[0]
        v = [b - a for a, b in zip(v, v[1:])]


def extend(a, n):
    a = a[:]
    for i in range(n + 1):
        yield a[0]
        for j in range(len(a) - 1):
            a[j] += a[j + 1]


def propose(n, h, k):
    kernel_value = kernel(n, h, k)
    bits = n + 32
    scale = 1 << (bits + h + 96)
    # The first k data values constrain the least-squares polynomial.
    v = [0] + [(-1) ** (i + 1) * scale for i in range(1, k)]
    matrix = [[kernel_value(i, j, scale) for j in range(k)] for i in range(k)]
    diag = sum(scale - matrix[i][i] for i in range(k))
    u = solve(matrix, v[:], scale)
    vals = v + [
        rnd(sum(kernel_value(i, j, scale) * u[j] for j in range(k)), scale)
        for i in range(k, h)
    ]
    coeff = [rnd(x, scale >> bits) for x in forward(vals)]
    values = list(extend(coeff, n))
    assert values[0] == 0 and all(
        values[i] == (-1) ** (i + 1) * (1 << bits) for i in range(1, k)
    )
    peak = max(map(abs, values[k:]))
    return (
        dict(n=n, t=n - h, first=k, bits=bits, coefficient=coeff),
        peak / (1 << bits),
        diag / scale,
    )


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--save", action="store_true", help="write the coefficient certificates")
    args = ap.parse_args()
    for n, h, k in [
        (128, 64, 9),
        (256, 128, 15),
        (512, 256, 32),
        (1024, 512, 40),
        (1024, 512, 64),
    ]:
        z, peak, trace = propose(n, h, k)
        path = Path(__file__).with_name(f"Batch-{n}-{k}.json")
        out = json.dumps(z, sort_keys=True, indent=2) + "\n"
        assert 0 < peak < 0.25
        if args.save:
            path.write_bytes(out.encode())
        elif path.exists():
            assert path.read_text(encoding="utf-8") == out, path
        print(f"{n:4}  {k:2}  max absolute tail {peak:.6g}  projection trace loss {trace:.6g}")
    print("Five polynomial proposals. Use batch_replay.py for independent exact checks.")


if __name__ == "__main__":
    main()
