"""Calibrating all nonzero rows of the second readout experiment.

With H the chi-square divergence and N the least number of fresh batches
needed for two errors at most five percent, every one of the 10240
nonzero rows satisfies 10.8139 < N*H < 10.830. See Batch-readout.md.

Use Python 3.10+ with assertions. Run batch_observations.py and
batch_interpolate.py first to verify every input divergence enclosure.
This file computes all remaining moment inequalities.
"""

from fractions import Fraction as F
from batch_calls import gaussian_tail, S, I, series, log2, statistics
from batch_interpolate import interpolate, from_newton, read
from batch_observations import row

n = 1024
left, right = F(108139, 10000), F(10830, 1000)
tight_l, tight_r = F(108221736, 10**7), F(108221741, 10**7)
V = 1 << (3 * n)


def budget(w, den, y):
    # abs(w[i])/den before the final smoothing factor 1-1/V.
    # Stick to a small upward enclosure before taking third powers.
    out = bad = 0
    for r, f in zip(w, y):
        if r == 0:
            continue
        x = abs(r)
        if (x << 2) >= den:
            bad += f
        s = max(0, x.bit_length() - 17)
        out += (f * ((x >> s) + int(s > 0)) ** 3) << (3 * s)
    return out, bad


def common():
    # Section 57 with the exceptional set in section 59.
    # Enclose z also for integer rounding of the two call counts.
    w = I(1) / 10**10
    h = I(1) / 10**20
    a = (I(1) - 4 * w - h).sqrt()
    b = (I(1) + 4 * w).sqrt()
    L = I(tight_l.numerator) / tight_l.denominator
    R = I(tight_r.numerator) / tight_r.denominator
    low = (L - h).sqrt()
    high = R.sqrt()
    insufficient = gaussian_tail(L.sqrt() * (I(1) / 2 + 2 * w) / a) - 16 * w / (
        low * a * a * a
    )
    sufficient = gaussian_tail(high * (I(1) / 2 - 2 * w) / b) + 16 * w / (high * a * a * a)
    assert insufficient.lo * 20 > S and sufficient.hi * 20 < S
    assert left < tight_l < tight_r + F(1, 10**20) < right
    assert 1000 * tight_l > 999 * (tight_r + F(1, 10**20))


def ln(a, b):
    # Reduce a/b to the interval [1/2,2] for the atanh series.
    assert a > 0 and b > 0
    if b <= 2 * a <= 4 * b:
        return 2 * series(a - b, a + b)
    e = a.bit_length() - b.bit_length()
    u, v = a << max(0, -e), b << max(0, e)
    assert v <= 2 * u <= 4 * v
    return e * log2 + 2 * series(u - v, u + v)


def direct(a, den, y, display):
    # Use the two exact means, standard deviations and third moments
    # of the log likelihood ratio in the balanced test of section 56.
    unit = den * V
    m = len(a) - 1
    ratios = [unit + (V - 1) * w for w in a]
    assert min(ratios) > 0 and sum(x * w for x, w in zip(y, ratios)) == unit << m
    H = F(sum(x * (w - unit) ** 2 for x, w in zip(y, ratios)), unit**2 << m)
    assert display <= H < display * F(100001, 100000)
    logs = [ln(w, unit) for w in ratios]
    u, s, r = statistics(y, logs)
    v, t, q = statistics([x * w for x, w in zip(y, ratios)], logs)
    z = (v - u) / (s + t)
    assert u.hi < 0 < v.lo and z.lo > 0

    def check(k):
        root = I(k).sqrt()
        return gaussian_tail(root * z).error(max((r / root / 2).hi, (q / root / 2).hi))

    a = left // H
    b = -(-right // H) - 1
    assert 0 < a < b and a * H <= left < (a + 1) * H < b * H < right
    ra, rb = check(a), check(b)
    print(
        m,
        "times H",
        float(H * a),
        float(H * b),
        "risk certificates",
        ra.lo / S,
        rb.hi / S,
        flush=True,
    )
    assert ra.lo * 20 > S and rb.hi * 20 < S


def verify():
    common()
    U = read("Batch-observations.json")
    rows = [row(k) for k in range(n + 1)]
    assert [(r["g"], r["filtered"]) for r in U] == [
        (40, False),
        (40, True),
        (64, False),
        (64, True),
    ]
    count = exception = 0
    for r in [U[j] for j in [2, 0, 3, 1]]:
        code = read("Batch-%s-%d.json" % ("filter" if r["filtered"] else "1024", r["g"]))
        v = from_newton(code["coefficient"], n)
        for p in [0, 1, 5, 10, 20]:
            den = 2 ** code["bits"] * (100**n if p else 1)
            a = interpolate(v, p) if p else v[:]
            base = den**3
            for m in range(n, 512, -1):
                observed = F(r["chi"][str(p)][m - 512])
                assert observed > 0 and len(a) == m + 1
                if p == 0 and r["g"] == 64 and not r["filtered"] and m >= 1003:
                    direct(a, den, rows[m], observed)
                    exception += 1
                else:
                    assert observed * F(100001, 100000) < F(1, 10**20)
                    cubic, bad = budget(a, den, rows[m])
                    num = (cubic + bad * (3 * n) ** 3 * base) * observed.denominator
                    assert 10**10 * num < (base * observed.numerator) << m
                    count += 1
                a = [x + y for x, y in zip(a, a[1:])]
                den <<= 1
                base <<= 3
            assert not any(a)
            print(r["g"], r["filtered"], p, count, exception, flush=True)
    assert (count, exception) == (10218, 22)
    # Accuracy using six leading digits rounded down in the display file.
    c = F(108221738, 10**7)
    assert F(9992, 10000) < c / right < c * F(100001, 100000) / left < F(10008, 10000)
    assert (
        F(99998, 100000)
        < c / (tight_r + F(1, 10**20))
        < c * F(100001, 100000) / tight_l
        < F(100002, 100000)
    )
    print("All 10240 products strictly between 10.8139 and 10.830.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
