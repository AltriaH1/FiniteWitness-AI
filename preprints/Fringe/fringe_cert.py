"""Check the one-bit result directly from the 45x31x5x24 raw records.

The public data hash is enforced by clock_array. Apart from its array loader
this file imports no scientific dependencies. Arithmetic on the estimator,
proposals, scores and auxiliary tangent uses integer-based real intervals.
See the paper for the assumptions. This is a retrospective analysis.
"""

import sys, json
from clock_array import read_arrays
from clock_interval import I, D, PI, log, trig

# Optimizer outputs are auxiliary. A poor certificate can only weaken a lower bound.
witness = {
    "loaded": {
        "t": "115.28399838",
        "u": [
            "0.681694038 0.770472541 0.547015522 0.110021784 -0.203332094 -0.103348435 0.540050342 0.741438089 0.762588055 0.605891062 0.061787942 -0.207663692 0.062477004 0.311650958",
            "0.150332419 0.669884170 0.720485927 0.481288159 0.264353761 -0.029602592 -0.019513845 0.523906075 0.691243894 0.663795419 0.527845029 0.183823181 0.008129343 -0.016757106",
            "0.260030562 0.039323685 -0.160945635 -0.059266040 0.591740735 0.684200020 0.685010866 0.490659017 0.032401495 -0.118271624 0.066426882 0.386067633 0.713676556 0.724375410",
        ],
    },
    "all": {
        "t": "119.97119400",
        "u": [
            "0.780538157 0.759213232 0.606435599 0.064212323 -0.153444227 -0.053722872 0.389765661 0.730600542 0.757724808 0.572975235 0.056953871 -0.141279503 -0.022021619 0.443325622",
            "0.255454468 0.630392633 0.684000684 0.568167889 0.133559683 -0.016192331 0.039906543 0.301452125 0.680433532 0.695271059 0.593754324 0.145594123 -0.029338661 0.007584497",
            "0.451582522 -0.036847053 -0.171724864 -0.030068107 0.462676350 0.654871880 0.665867942 0.496547216 0.045174848 -0.054439108 0.099094149 0.572839589 0.729248830 0.687503337",
        ],
    },
}


def dot(a, b):
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


def clipped(q, c):
    assert c.u == c.l and c.l > 0

    def one(s):
        return min(c.l, max(s, -c.l))

    return I(one(q.l), one(q.u))


def norm(a, b):
    r = a * a + b * b
    return I(max(0, r.l), r.u).sqrt()


def unit(a, b):
    l = norm(a, b)
    d = I(max(l.l, D // 100), max(l.u, D // 100))
    return a / d, b / d


grid = [(I(1), *trig(2 * PI * k / 7), *trig(PI * k / 7)) for k in range(14)]


def project(mu):
    return [dot(mu, col) / div for col, div in zip(zip(*grid), (14, 7, 7, 7, 7))]


def proposal(cum_y, cum_r):
    mu = [I(y) / max(1, r) for y, r in zip(cum_y, cum_r)]
    coef = project(mu)
    a, b = unit(*coef[1:3])
    ans = []
    for x in grid:
        h = a * x[1] + b * x[2]
        z = clipped(dot(x, coef) - I(".06") * h, I(1))
        q = I(".6") * h
        ans.append(clipped(q / (1 - q * z), I(".985")))
    return ans


def score_at(x, u, y, r):
    h = 1 + x * u
    g = h + x * (y - u * r)
    assert min(g.l, h.l) > 0
    slope = -x * (r + x * y) / (g * h)
    return log(g / h), slope


def record(raw, mode):
    t = I(witness[mode]["t"])
    assert t.l > 0 and mode in ("loaded", "all")
    value, intercept, penalty, drift = I(0), I(0), I(0), I(0)
    total = use = empty = 0
    amplitudes = []
    for j, row in enumerate(witness[mode]["u"]):
        a = [I(v) for v in row.split()]
        assert len(a) == 14 and all(v.inside(-1, 1) for v in a)
        d, e = unit(*project(a)[1:3])
        # The true norm is at most one by definition of unit.
        g = [I(0) for k in range(14)]
        cumulative = [0] * 14
        loaded = [0] * 14
        for step in range(31):
            x = [I(0)] * 14 if step < 2 else proposal(cumulative, loaded)
            for k in range(14):
                frames = raw[3 * k + j, step]
                y = r = 0
                for i in range(12):
                    if mode == "all" or (frames[1, i] and frames[1, i + 12]):
                        y += 1 if frames[4, i] == frames[4, i + 12] else -1
                        r += 1
                empty += int(r == 0)
                total += r
                if step >= 2:
                    use += r
                cumulative[k] += y
                loaded[k] += r
                f, s = score_at(x[k], a[k], I(y) / 12, I(r) / 12)
                value += f
                g[k] += s
                drift += s.mag()
        assert min(loaded) > 0
        means = [I(v) / n for v, n in zip(cumulative, loaded)]
        amplitudes.append(norm(*project(means)[1:3]))
        intercept -= dot(g, a)
        for k in range(14):
            penalty += (g[k] + t * (d * grid[k][1] + e * grid[k][2]) / 7).mag()
    bound = value + intercept - penalty
    evidence = bound - t * 4 / 3
    s = sum(amplitudes)

    def endpoint(tests):
        return (bound - log(tests * 20)) / t

    if mode == "loaded":
        assert total == 14856 and s.inside("1.51788095", "1.51788096")
        assert evidence.inside("14.28388", "14.28391") and evidence.l > log(1597000).u
        assert endpoint(1).l > I("1.43124").u
        assert endpoint(3072).l > I("1.36159").u
        assert endpoint(32768).l > I("1.34106").u
        assert endpoint(65536).l > (I(4) / 3).u
        assert (drift / t).u < I("3.818").l
        assert endpoint(1).l > transport(".13").u
        assert endpoint(3072).l > transport(".05").u
    else:
        assert total == 15624 and s.inside("1.44760743", "1.44760745")
        assert evidence.inside("6.15159", "6.15162") and evidence.l > log(469).u
        assert endpoint(1).l > I("1.35963").u
        assert endpoint(3072).u < (I(4) / 3).l
    return dict(
        pairs=total,
        pairs_after_pilot=use,
        empty_rows=empty,
        amplitudes=[a.report() for a in amplitudes],
        S=s.report(),
        log_value=value.report(),
        t=t.report(),
        penalty=penalty.report(),
        B=bound.report(),
        log_lower=evidence.report(),
        max_bias_coefficient=(drift / t).report(),
        lower_enclosures_at_05={
            str(c): endpoint(c).report() for c in (1, 3, 3072, 32768, 65536)
        },
    )


def transport(x):
    t = I(x)
    return (4 + (4 - t + (4 + t * t).sqrt()) * t * t) / (3 - t - t * t / 4)


def check(path=None):
    raw = read_arrays(path)[0]
    return {name: record(raw, name) for name in ("loaded", "all")}


if __name__ == "__main__":
    print(json.dumps(check(sys.argv[1] if len(sys.argv) > 1 else None), indent=2))
