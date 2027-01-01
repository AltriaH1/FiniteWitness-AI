"""Integer and rational data for Batch-lab.html. Python 3.10+.

Run python batch_lab_data.py --check to compare the embedded tables.
Run without arguments to print a short numerical check.

Extra calculation for the first panel. The noiseless word difference in
section 32, up to an overall scale and sign, is (-1)^i times a Newton
polynomial of degree d. When a bit is omitted, summing its two possible
values removes the first Newton coefficient, up to a common sign.
At k retained positions the count generating polynomial therefore is

    sum_j a[j] binom(k,j) (-z)^j (1-z)^(k-j).

A flip with probability p/100 replaces -z by -(p+(100-p)z)/100
and 1-z by (100-2p)(1-z)/100. Every summand has at least 948 powers
of the second factor. Take those out and evaluate the small polynomial.
Given the count, the output word is uniform for this exchangeable pair.
The sum of absolute coefficients gives its full L1 norm.

The data are display values. The two certificates for the paper use
neither this program nor any of the plotted numbers.
"""

import argparse
import json
from fractions import Fraction as F
from math import comb
from pathlib import Path
from batch_records import difference
from batch_visibility import tau
from batch_steps import A, vertices

here = Path(__file__).resolve().parent
n, d = 1024, 76
ell = n - d
rates = [0, 1, 5, 10, 20]


def row(k):
    w = [1]
    for j in range(k):
        w.append(w[-1] * (k - j) // (j + 1))
    return w


def mul(a, u, v):
    return [u * x + v * y for x, y in zip(a + [0], [0] + a)]


def signals(k, p, a, common):
    # Compute (1-z)^ell times a homogeneous polynomial of degree r.
    # common = coefficients of (1-z)^ell. Suppress the positive scale.
    r = k - ell
    assert len(a) == r + 1 and len(common) == ell + 1
    w = row(k)
    low = [a[r] * w[r]]
    scale = 1
    for j in range(r - 1, -1, -1):
        low = mul(low, -p, -(100 - p))
        scale *= 100 - 2 * p
        c = a[j] * w[j] * scale
        if c:
            low = [z + c * (-1) ** h * x for h, (z, x) in enumerate(zip(low, row(r - j)))]
    out = [0] * (k + 1)
    for j, c in enumerate(low):
        if c:
            for i, x in enumerate(common):
                out[i + j] += c * x
    assert sum(out) == 0
    assert sum(out[::2]) - sum(out[1::2]) == (100 - 2 * p) ** r * sum(
        c * w[j] * 2 ** (k - j) for j, c in enumerate(a)
    )
    return out


def short(q):
    if q == 0:
        return "0"
    assert 0 < q < 1
    e = len(str(q.numerator)) - len(str(q.denominator))
    if q < F(10) ** e:
        e -= 1
    digits = str(int(q * F(10) ** (10 - e)))
    assert len(digits) == 11
    return digits[0] + "." + digits[1:] + "e" + str(e)


def first():
    a = [(-2) ** j - (-1) ** j for j in range(d + 1)]
    v = difference()
    common = [x * (-1) ** i for i, x in enumerate(row(ell))]
    base = F(1 - F(1, 8**n), 2 ** (n + 513))
    arrays = {str(p): [] for p in rates}
    for k in range(n, ell - 1, -1):
        share = F(comb(k, ell), comb(n, ell))
        y = row(k)
        plain = sum(abs(x) * z for x, z in zip(v, y)) * base
        prev = plain
        for p in rates:
            w = signals(k, p, a[n - k :], common)
            scale = F((100 - 2 * p) ** ell, 100**k)
            val = sum(map(abs, w)) * base * scale
            top = min(tau, F(1086, 1000) * tau * share * F(100 - 2 * p, 100) ** ell)
            assert 0 < val <= min(top, prev)
            if p == 0:
                assert val == plain
                assert all(
                    x == (-1) ** (n - k) * z * b * 100 ** (k - ell) for x, z, b in zip(w, v, y)
                )
            if k == ell:
                assert val == plain * F(100 - 2 * p, 100) ** k
            prev = val
            arrays[str(p)].append(
                [short(val), short(top), short(tau * share) if not p else ""]
            )
        v = [x + y for x, y in zip(v, v[1:])]
    assert not any(v)
    for u in arrays.values():
        u.reverse()
    return arrays


def value(key):
    return json.loads((here / ("Batch-" + key + ".json")).read_text(encoding="utf8"))


def data():
    vis = first()
    u, v, p, _ = vertices()
    xy = [float(A * (x / p - 1)) for x in (u, v)]
    assert -1.012 < xy[0] < -1.011 and -0.253 < xy[1] < -0.252
    sensors = value("sensors")
    small = value("observations")
    for s in small:
        k, filt = s["g"], s["filtered"]
        assert list(sorted(map(int, s["chi"]))) == rates
        assert all(len(a) == 513 and a[0] == "0" for a in [*s["chi"].values(), s["tv"]])
        r = next(
            x for x in value("filtered" if filt else "calls") if x["n"] == n and x["k"] == k
        )
        s["tests"] = {"1024-0": [str(r["at_least"]), str(r["at_most"]), s["tv"][-1]]}
        for t in sensors:
            if t["g"] == k and t["filtered"] == filt:
                i, e = t["read"], t["percent"]
                assert t["chi_floor"] == s["chi"][str(e)][i - 512]
                s["tests"][f"{i}-{e}"] = [str(t["at_least"]), str(t["at_most"]), t["tv_floor"]]
        assert len(s["tests"]) == 3
    return dict(visibility=vis, steps=xy, examples=small)


def encoded():
    return json.dumps(data(), separators=(",", ":"), sort_keys=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    doc = encoded()
    result = json.loads(doc)
    print(
        "TV, upper, limiting at 948 and 1024",
        result["visibility"]["0"][0],
        result["visibility"]["0"][-1],
    )
    print("At 1 percent recording noise", result["visibility"]["1"][-1][:2])
    print("Payload length", len(doc))
    if args.check:
        path = here / "Batch-lab.html"
        if not path.exists():
            path = here.parent / path.name
        a = path.read_text(encoding="utf8").split(
            '<script id="tables" type="application/json">'
        )
        assert len(a) == 2 and a[1].split("</script>", 1)[0] == doc
        print("All embedded tables match.")
