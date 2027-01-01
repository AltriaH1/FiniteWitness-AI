"""Exact projection of the four 1024-switch examples onto any m readings.

These are observations of noisy switch records only. An unrestricted
input to the quantum device can instead read the count in a single call.
All Walsh transforms and decision inequalities use integers. Decimal
display uses a bounded number of significant digits for graphs.
"""

from pathlib import Path
import argparse, json
from fractions import Fraction as F

ROOT = Path(__file__).resolve().parent
NOISE = [0, 1, 5, 10, 20]


def read(name):
    return json.loads((ROOT / name).read_text("utf8"))


def row(m):
    a = [1]
    for i in range(1, m + 1):
        a.append(a[-1] * (m - i + 1) // i)
    return a


def spectrum(n, c):
    # A degree-l binomial basis term counts subsets of l included ones.
    # Multiply by the parity character. A Walsh character of size n-q
    # therefore needs all q complementary positions in that subset.
    h = len(c)
    A = [0] * (n + 1)
    for q in range(h):
        t = 1
        v = 0
        for j in range(q, h):
            v += c[j] * t * (1 << (h - j))
            t = t * (n - j) // (j + 1 - q)
        A[n - q] = v * (-1) ** q
    return A


def scores(n, m, c):
    # Integer perturbations of the likelihood ratio before mixing with
    # the fair law. This route uses no spectral data.
    w = []
    for i in range(m + 1):
        u = 0
        for a, b in zip(c, row(i)):
            u += a * b
        w.append((-1) ** i * u)
    assert m == n
    return w


def show(v, d):
    # Loose diagnostic for plots, rounded down to six significant digits.
    assert 0 <= v
    if v == 0:
        return "0"
    e = (v.bit_length() - d.bit_length()) * 30103 // 100000
    while v * 10 ** max(0, -e) < d * 10 ** max(0, e):
        e -= 1
    while v * 10 ** max(0, -e - 1) >= d * 10 ** max(0, e + 1):
        e += 1
    z = v * 10 ** max(0, 5 - e) // (d * 10 ** max(0, e - 5))
    assert 100000 <= z < 1000000
    return f"{z//100000}.{z%100000:05}e{e}"


def sweep(k, filtered):
    src = read(f"Batch-{'filter' if filtered else '1024'}-{k}.json")
    n = src["n"]
    c = src["coefficient"]
    h = len(c)
    t = n - h
    assert (n, h) == (1024, 512)
    w = scores(n, n, c)
    U = 1 << src["bits"]
    V = 1 << (3 * n)
    assert w[0] == 0 and min(w) == -U and 4 * max(w) < U
    A = spectrum(n, c)
    assert A[t + 1] != 0 and all(z == 0 for z in A[: t + 1])
    E = [z * z for z in A]
    D = (U << h) ** 2
    tv = []
    H = {}
    # The common attenuation factor is (1-1/V).
    mixtures = []
    for percent in NOISE:
        r = F(50 - percent, 50)
        a, b = r.numerator**2, r.denominator**2
        table = [E[j] * a ** (j - t - 1) * b ** (n - j) for j in range(t + 1, n + 1)]
        mixtures.append((percent, table, a ** (t + 1) * (V - 1) ** 2, D * V**2 * b**n))
        H[percent] = []
    for m in range(n, t - 1, -1):
        y = row(m)
        un = sum(x * abs(z) for x, z in zip(y, w))
        sq = sum(x * z * z for x, z in zip(y, w))
        assert sum(x * z for x, z in zip(y, w)) == 0
        base = U << (n - m)
        seen = 0
        for percent, table, num, den in mixtures:
            e = sum(z * x for z, x in zip(table, y[t + 1 :]))
            if percent == 0:
                assert (sq * D) == (e * base * base << m)
                seen = e
            assert 0 <= e and e * num * D <= seen * den
            H[percent].append(show(e * num, den))
        tv.append(show(un * (V - 1), base * V << (m + 1)))
        if m == 513:
            assert len(set(map(abs, w))) == 1 and all(w[i] == -w[i + 1] for i in range(m))
        w = [a + b for a, b in zip(w, w[1:])]
    assert tv[-1] == "0" and set(w) == {0}
    for percent in NOISE:
        H[percent].reverse()
        assert H[percent][0] == "0"
    tv.reverse()
    print(k, filtered, "TV at 513, 768, 1024", tv[1], tv[256], tv[-1], flush=True)
    print("chi-square at 1024", *(H[e][-1] for e in NOISE))
    return {"g": k, "filtered": filtered, "tv": tv, "chi": {str(e): H[e] for e in NOISE}}


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ap = argparse.ArgumentParser()
    ap.add_argument("--save", action="store_true")
    args = ap.parse_args()
    data = [sweep(k, filtered) for k in [40, 64] for filtered in [False, True]]
    f = ROOT / "Batch-observations.json"
    if args.save:
        f.write_bytes(
            (json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode()
        )
    elif f.exists():
        assert read(f.name) == data
    print("The exact chi-squares from both routes agree at 2052 resolutions.")


if __name__ == "__main__":
    main()
