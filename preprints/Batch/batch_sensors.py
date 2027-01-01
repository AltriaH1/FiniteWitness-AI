"""Likelihood bounds for reading 513 specified switches, or all 1024
through independent 1 percent binary flips. Reads the same integer inputs
as batch_observations.py. Includes an independent likelihood reconstruction.
"""

from fractions import Fraction as F
import argparse, json
from batch_observations import ROOT, read, row, spectrum, scores, show
from batch_calls import I, S, gaussian_tail


def decision(H, R):
    # A common bracket for all eight cases from the two normal envelopes.
    assert 0 < H < F(1, 10**20) and 0 < R < H / 10**10
    A = (I(1) - I(4) / 10**10 - I(1) / 10**20).sqrt()
    B = (I(1) + I(4) / 10**10).sqrt()
    v = I(2) / 10**10
    H0 = 108221736
    H1 = 108221741
    left = int(F(H0, 10**7) / H)
    right = -int(-F(H1, 10**7) // H)

    def z(m):
        return (I(m * H.numerator) / H.denominator).sqrt()

    x = z(left)
    y = z(right)
    r = 16 * (I(1) / 10**10) / (x * A * A * A)
    assert 20 * (gaussian_tail(x * (I(1) / 2 + v) / A) - r).lo > S
    assert 20 * (gaussian_tail(y * (I(1) / 2 - v) / B) + r).hi <= S
    return left + 1, right


def invert(m, chars):
    # K_j(i) = (-1)^i K_(m-j)(i). Compute just the small orders.
    w = []
    for i in range(m + 1):
        prev, curr = 0, 1
        x = 0
        for j in range(1 + (m // 2)):
            a = chars[j]
            if m - j > j:
                a += (-1) ** i * chars[m - j]
            x += curr * a
            v, e = divmod((m - 2 * i) * curr - (m - j + 1) * prev, j + 1)
            assert not e
            prev, curr = curr, v
        w.append(x)
    return w


def signals(k, filtered, m, percent):
    d = read(f"Batch-{'filter' if filtered else '1024'}-{k}.json")
    n = d["n"]
    assert m in (513, 1024) and 0 <= percent <= 50
    h = len(d["coefficient"])
    V = 1 << (3 * n)
    U = 1 << d["bits"]
    a = 50 - percent
    b = 50
    if percent == 0:
        a = b = 1
    A = spectrum(n, d["coefficient"])
    chars = [A[j] * a**j * b ** (m - j) for j in range(m + 1)]
    unit = (U << h) * b**m
    if m == 513:
        assert not any(chars[:-1])
        w = [(-1) ** i * chars[-1] for i in range(m + 1)]
        ends = scores(n, n, d["coefficient"])
        omitted = row(n - m)
        assert sum(x * y for x, y in zip(omitted, ends)) * a**m * (1 << h) == (w[0] << (n - m))
    else:
        w = invert(m, chars)
        # Check the two extremes directly by averaging the original score.
        y = row(n)
        t = scores(n, n, d["coefficient"])
        for i, delta in [(0, t), (n, list(reversed(t)))]:
            total = sum(
                y[j] * delta[j] * (100 - percent) ** (n - j) * percent**j for j in range(n + 1)
            )
            assert total * unit == w[i] * U * 100**m
    y = row(m)
    mass = 1 << m
    assert sum(x * u for x, u in zip(y, w)) == 0
    sec = sum(x * u**2 for x, u in zip(y, w))
    assert sec == mass * sum(x * u**2 for x, u in zip(y, chars))
    assert -unit <= min(w) < 0 < max(w) and 4 * max(w) <= unit
    w = [(V - 1) * x for x in w]
    den = unit * V
    H = F(sec * (V - 1) ** 2, mass * den**2)
    third = F(sum(x * abs(z) ** 3 for x, z in zip(y, w)), mass * den**3)
    # Here the exceptional set collects every likelihood deviation >= 1/4.
    tail = sum(x for x, z in zip(y, w) if 4 * abs(z) >= den)
    R = third + F((3 * n) ** 3 * tail, mass)
    tv = F(sum(x * abs(z) for x, z in zip(y, w)), 2 * den * mass)
    if m == 513:
        assert 4 * tv**2 == H
    return tv, H, R


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ap = argparse.ArgumentParser()
    ap.add_argument("--save", action="store_true")
    args = ap.parse_args()
    data = []
    for k in (64, 40):
        for filtered in (False, True):
            for m, percent in ((513, 0), (1024, 1)):
                tv, H, R = signals(k, filtered, m, percent)
                ratio = R / H
                print(
                    k,
                    filtered,
                    m,
                    "TV",
                    show(tv.numerator, tv.denominator),
                    "H",
                    show(H.numerator, H.denominator),
                    "R/H",
                    show(ratio.numerator, ratio.denominator),
                    flush=True,
                )
                l, u = decision(H, R)
                print("calls", show(l, 1), show(u, 1), flush=True)
                data.append(
                    {
                        "g": k,
                        "filtered": filtered,
                        "read": m,
                        "percent": percent,
                        "tv_floor": show(tv.numerator, tv.denominator),
                        "chi_floor": show(H.numerator, H.denominator),
                        "at_least": l,
                        "at_most": u,
                    }
                )
    name = "Batch-sensors.json"
    if args.save:
        (ROOT / name).write_bytes((json.dumps(data, sort_keys=True, indent=2) + "\n").encode())
    elif (ROOT / name).exists():
        assert read(name) == data


if __name__ == "__main__":
    main()
