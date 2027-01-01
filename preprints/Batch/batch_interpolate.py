"""Independent cross-check of every noisy projection reported in the lab.

Convert a symmetric array via affine interpolation (a change of Bernstein
control points), with no Walsh or Krawtchouk recurrence. Exact integers at
all stages. For the measured likelihood rows also compare every entry.
"""

import json
from pathlib import Path
from fractions import Fraction as F

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text("utf8"))


def interpolate(a, p):
    # A reported zero means the original bit is one with probability p/100.
    # First keep j of the arguments at 1, all others at p/100.
    n = len(a) - 1
    points = []
    for k in range(n, -1, -1):
        points.append(a[-1] * 100**k)
        a = [(100 - p) * x + p * y for x, y in zip(a, a[1:])]
    # A reported one corresponds to (100-p)/100. Mix p/100 with 1 in
    # the ratio p to (100-2p). All results share denominator 100**n.
    a = points[::-1]
    out = []
    power = 1
    for k in range(n + 1):
        v, r = divmod(a[0], power)
        assert r == 0
        out.append(v)
        a = [p * x + (100 - 2 * p) * y for x, y in zip(a, a[1:])]
        power *= 100 - p
    return out


def from_newton(c, n):
    # Differencing table stepped one position at a time.
    scores = []
    a = c[:]
    for i in range(n + 1):
        scores.append((-1) ** i * a[0])
        a = [x + y for x, y in zip(a, a[1:])] + [a[-1]]
    return scores


def checked(a, b, s):
    if s == "0":
        assert a == 0
        return
    z, e = s.split("e")
    assert F(z) * F(10) ** int(e) <= F(a, b) < (F(z) + F(1, 100000)) * F(10) ** int(e)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    # The comparison to invert concerns the entire 1024-switch score only.
    from batch_sensors import invert
    from batch_observations import spectrum

    tables = read("Batch-observations.json")
    n = 1024
    rows = [[1]]
    for m in range(1, n + 1):
        a = rows[-1]
        rows.append([1] + [x + y for x, y in zip(a, a[1:])] + [1])
    tests = 0
    for data in tables:
        k = data["g"]
        stem = "filter" if data["filtered"] else "1024"
        cfg = read(f"Batch-{stem}-{k}.json")
        U = 1 << cfg["bits"]
        V = 1 << (3 * n)
        z = from_newton(cfg["coefficient"], n)
        for label, curve in data["chi"].items():
            p = int(label)
            w = interpolate(z, p) if p else z[:]
            scal = 100**n if p else 1
            if p == 1:
                A = spectrum(n, cfg["coefficient"])
                c = [x * 49**j * 50 ** (n - j) for j, x in enumerate(A)]
                r = invert(n, c)
                assert all(
                    x * (1 << len(cfg["coefficient"])) * 50**n == y * scal
                    for x, y in zip(w, r)
                )
            for m in range(n, 511, -1):
                y = rows[m]
                base = U * V * scal << (n - m)
                sq = sum(f * x * x for f, x in zip(y, w))
                checked(sq * (V - 1) ** 2, base * base << m, curve[m - 512])
                if p == 0:
                    tot = sum(f * abs(x) for f, x in zip(y, w))
                    checked(tot * (V - 1), base << (m + 1), data["tv"][m - 512])
                w = [x + y for x, y in zip(w, w[1:])]
                tests += 1
            assert not any(w)
            print(stem, k, p, tests, flush=True)
    assert tests == 10260
    print(
        "All 10260 chi-square labels and 2052 noiseless variations checked from affine interpolation."
    )


if __name__ == "__main__":
    main()
