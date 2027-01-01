"""Independent replay of the integer LP. Standard library. No solver imports.
Each dual has sup norm <=1 and bounds every nonnegative vector of counts.
"""

from fractions import Fraction as F
from pathlib import Path
import json
import csv
from math import lcm

base = Path(__file__).resolve().parent


def check(x):
    m = x["sizes"]
    d = x["fixed"]
    w = list(map(F, x["weights"]))
    c = list(map(F, x["dual"]))
    r = F(x["R"])
    assert d >= 1 and min(m) > 0 and len(m) == len(c) == len(w)
    assert min(w) >= 0 and sum(w) == 1 and max(map(abs, c)) <= 1
    z = [F(0)] * len(w)
    cost = prob = F(0)
    for law in x["packs"]:
        h = F(law["prob"])
        a = law["counts"]
        assert h > 0 and len(a) == len(m) and all(type(v) is int and v >= 0 for v in a)
        v = [t * y for t, y in zip(a, m)]
        assert abs(sum(v) - d) < max(m)
        z = [b + h * t / d for b, t in zip(z, v)]
        prob += h
        cost += h * abs(sum(v) - d) / d
    assert prob == 1 and cost == r and z == w
    # Check every count vector with sum m_i a_i<d+max(m).
    # Removing a block when the sum is larger cannot increase the lower estimate.
    den = lcm(*(v.denominator for v in c))
    slope = [int(j * k * den) for j, k in zip(c, m)]
    threshold = (sum(v * u for v, u in zip(c, w)) + r) * den * d
    assert threshold.denominator == 1
    T = int(threshold)
    seen = 0

    def visit(i, load, rate):
        nonlocal seen
        if i == len(m):
            assert rate + den * abs(load - d) >= T
            seen += 1
            return
        for k in range(load, d + max(m), m[i]):
            visit(i + 1, k, rate)
            rate += slope[i]

    visit(0, 0, 0)
    return seen


def check_ranges(table):
    expected = {}
    with open(base / "Consecutive.csv", encoding="utf8") as fp:
        for row in csv.DictReader(fp):
            p, q, d = (int(row[j]) for j in ("p", "q", "d"))
            assert q == p + 1
            assert (p, d) not in expected
            expected[p, d] = F(row["R"])
            assert float(expected[p, d]) == float(row["R_float"])
    for p in range(1, 14):
        q = p + 1
        vals = [expected[p, d] for d in range(1, p * q)]
        assert expected[p, p * q] == 0
        if p == 1:
            assert vals == [F(1, 2)]
        else:
            assert min(vals) == F((q // 2), p * q * (p + q))
            assert vals[(p // 2) * (p + q) - 1] == min(vals)
    assert len(expected) == 910
    for row in table:
        if len(row["sizes"]) == 2 and row["sizes"][0] in range(1, 14):
            assert F(row["R"]) == expected[row["sizes"][0], row["fixed"]]
    assert len([row for row in table if row["sizes"] == [9, 10]]) == 90
    best = [d for d in range(1, 90) if expected[9, d] == F(1, 342)]
    assert best == [76]
    print("9,10 all 90 LPs independently certified. Best d<90:", best)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cert = json.loads((base / "Mismatch-certificates.json").read_text())
    print("certificates", len(cert), "integer alternatives", sum(check(x) for x in cert))
    check_ranges(cert)
