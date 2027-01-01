"""Outward check of the phase-blind array-level confidence calculation.

No optimization or floating point evaluation of the estimates in this file.
NumPy is used to load the two published arrays, already pinned by clock_array.
"""

from collections import Counter
import json, sys
from clock_interval import I, PI, trig, log
from clock_array import read_arrays

T = I("0.00841293551")
weights = [
    {3: 5314589212, 4: 2771767451, 23: 14320060, 33: 312258787},
    {8: 7034821890, 9: 1362084246, 32: 16029373},
    {10: 3136122, 24: 847163302, 25: 7496341192, 33: 66294894},
]
anchors = [
    tuple(map(I, r.split()))
    for r in (
        "0.029375 0.466382 0.317968",
        "0.034460 -0.022134 0.506224",
        "0.046457 0.105907 -0.510824",
    )
]


def observations(raw, option=None):
    def digit(b):
        return {3: 0, 9: 1, 5: 2}.get(sum((1 << j) for j in range(4) if b[j + 1]), -1)

    def one(pair_images):
        y = n = 0
        for j in range(12):
            a, b = (digit(pair_images[:, i]) for i in (j, j + 12))
            if min(a, b) < 0:
                continue
            n += 1
            if option is None:
                y += int(a == b)
            elif min(a, b) > 0 if option == 0 else max(a, b) < 2:
                y += 1 if a == b else -1
        return y, n

    return [Counter(one(i) for i in row) for row in raw]


def tangent(x, mu, table):
    intercept, slope = I(0), I(0)
    r = 1 + x * mu
    for (y, n), count in table.items():
        Y, R = I(y) / 12, I(n) / 12
        h = r + x * (Y - R * mu)
        assert r.l > 0 and h.l > 0
        d = -x * (R + x * Y) / (r * h)
        slope += count * d
        intercept += count * (log(h / r) - mu * d)
    return intercept, slope


def certify(path=None):
    scan, pop = read_arrays(path)
    angles = [trig(2 * PI * k / 7) for k in range(15)]
    record = {}
    total = I(0)
    penalty = I(0)
    scale = I(1)
    details = []
    for j in range(3):
        data = observations(scan[j::3], j)
        w = weights[j]
        assert all(0 <= k < 34 and v > 0 for k, v in w.items())
        bias = I(0)
        grad = [I(0) for _ in range(3)]
        slack = I(0)
        for idx, value in w.items():
            u, v = trig(PI * idx / 16) if idx < 32 else (None, None)
            weight = T * value / sum(w.values())
            for (a, b), table in zip(angles, data):
                x = I("0.99") * (a * u + b * v if idx < 32 else (1 if idx == 32 else -1))
                assert x.inside("-0.991", "0.991")
                direction = [I(1), a, b]
                mu = sum(g * f for g, f in zip(anchors[j], direction))
                assert mu.inside(-1, 1)
                t, z = tangent(x, mu, table)
                bias += weight * t
                slack += weight * z.mag()
                for n, h in enumerate(direction):
                    grad[n] += weight * z * h
        norm = (grad[1] * grad[1] + grad[2] * grad[2]).sqrt()
        if norm.u > scale.u:
            scale = norm.mag()
        total += bias - grad[0].mag()
        penalty += slack
        details.append(
            dict(
                bias=bias.report(),
                grad=[z.report() for z in grad],
                norm=norm.report(),
                slack=slack.report(),
            )
        )
    S0 = (total - T * log(34**3 * 25)) / scale
    C, G = tangent(I(4), I("0.95458"), observations(pop)[0])
    assert G.u < 0
    P0 = (C - log(100)) / (-G)
    assert S0.inside("1.42059", "1.42060")
    assert P0.inside("0.95458", "0.95459")
    record.update(
        planes=details,
        scale=scale.report(),
        S_lower=S0.report(),
        P_lower=P0.report(),
        sensitivity=(penalty / scale).report(),
    )
    out = []
    for eps in ("0", "0.005", "0.01", "0.02", "0.03", "0.04", "0.05", "0.06"):
        # Separate evaluations under different fixed conditional-bias assumptions.
        P = P0 - I(eps)
        S = S0 - I(eps) * penalty / scale
        entry = dict(epsilon=eps, P=P.report(), S=S.report(), sum_PS=(P + S).report())
        if S.l > 0 and (3 * S * S).l > I(4).u:
            L = P / 2 + ((S * S - P * P) / 12).sqrt()
            entry["L"] = L.report()
            if eps == "0":
                assert L.inside("0.78099", "0.78101")
        out.append(entry)
    record["conditional"] = out
    return record


if __name__ == "__main__":
    print(json.dumps(certify(sys.argv[1] if len(sys.argv) > 1 else None), indent=2))
