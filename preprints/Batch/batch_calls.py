"""Certified call bounds for the Fourier-readable version of each channel pair.
All signed arithmetic for the proof uses intervals on a fixed binary grid.
Requires Python 3.10 or newer. Assertions must be enabled.
"""

import argparse
import json
from math import comb, isqrt
from pathlib import Path

root = Path(__file__).resolve().parent
S = 1 << 448


class Interval:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        assert isinstance(lo, int) and isinstance(hi, int) and lo <= hi
        self.lo, self.hi = lo, hi

    @staticmethod
    def exact(x):
        if isinstance(x, Interval):
            return x
        assert isinstance(x, int)
        return Interval(x * S, x * S)

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, u):
        u = Interval.exact(u)
        return Interval(self.lo + u.lo, self.hi + u.hi)

    __radd__ = __add__

    def __sub__(self, u):
        return self + (-u)

    def __rsub__(self, u):
        return -self + u

    def __mul__(self, u):
        if type(u) == int:
            if u < 0:
                return (-self) * (-u)
            return Interval(self.lo * u, self.hi * u)
        a, b = self.lo, self.hi
        c, d = u.lo, u.hi
        v = [a * c, a * d, b * c, b * d]
        return Interval(min(v) // S, -(-max(v) // S))

    __rmul__ = __mul__

    def __truediv__(self, u):
        if type(u) == int:
            assert u > 0
            return Interval(self.lo // u, -(-self.hi // u))
        assert u.lo > 0
        a, b = self.lo * S, self.hi * S
        return Interval(min(a // u.lo, a // u.hi), max(-(-b // u.lo), -(-b // u.hi)))

    def sqrt(self):
        assert self.lo >= 0
        return Interval(isqrt(self.lo * S), isqrt(self.hi * S) + 1)

    def absolute(self):
        if self.lo >= 0:
            return self
        if self.hi <= 0:
            return -self
        return Interval(0, max(self.hi, -self.lo))

    def error(self, u):
        assert u >= 0
        return Interval(self.lo - u, self.hi + u)

    def bounds(self, places):
        p = 10**places
        return [self.lo * p // S, -(-self.hi * p // S)]


I = Interval.exact


def series(a, b, alternating=False):
    # atan(a/b) or atanh(a/b). The first omitted power bounds the
    # absolute remainder after multiplication by 1/(1-(1/3)^2) < 2.
    if a < 0:
        return -series(-a, b, alternating)
    assert 0 <= 3 * a <= b and b > 0
    z = I(a) / b
    z2 = z * z
    v = z
    t = I(0)
    for i in range(500):
        if v.hi <= 2:
            return t.error(2 * v.hi)
        u = v / (2 * i + 1)
        t = t - u if alternating and i % 2 else t + u
        v = v * z2
    raise ArithmeticError("tail")


log2 = 2 * series(1, 3)
pi = 16 * series(1, 5, True) - 4 * series(1, 239, True)
root_pi = (pi * 2).sqrt()


def gaussian_tail(z):
    # Integrate exp(-x^2/2) from 0 to z. Alternating remainder after
    # eight terms is bounded by the magnitude of the next term for z<=3.
    assert z.lo >= 0 and z.hi <= 3 * S
    term = z
    q = z * z / 2
    total = I(0)
    for j in range(250):
        part = term / (2 * j + 1)
        if j >= 8 and part.hi <= 3:
            return I(1) / 2 - total.error(part.hi) / root_pi
        total = total - part if j % 2 else total + part
        term = term * q / (j + 1)
    raise ArithmeticError("normal")


def statistics(v, logr):
    mu = sum(x * p for x, p in zip(logr, v)) / sum(v)
    var = third = I(0)
    for l, p in zip(logr, v):
        x = (l - mu).absolute()
        var = var + p * x * x
        third = third + p * x * x * x
    sd = (var / sum(v)).sqrt()
    skew = third / sum(v) / (sd * sd * sd)
    assert sd.lo > 0 and skew.lo > 0
    return mu, sd, skew


def source(n, k):
    obj = json.loads((root / f"Batch-{n}-{k}.json").read_text(encoding="utf8"))
    coeff = obj["coefficient"][:]
    base = 1 << (3 * n + obj["bits"])
    prod = []
    smooth = []
    log = []
    for i in range(n + 1):
        y = comb(n, i)
        v = base + (-1) ** i * coeff[0] * ((1 << (3 * n)) - 1)
        assert v > 0
        prod.append(y)
        smooth.append(y * v)
        if 0 < i < k:
            assert v << (3 * n) == base
            log.append(-3 * n * log2)
        else:
            log.append(2 * series(v - base, v + base))
        coeff = [x + y for x, y in zip(coeff, coeff[1:] + [0])]
    assert sum(smooth) == sum(prod) * base
    return statistics(prod, log), statistics(smooth, log)


def bounds(n, k):
    (u, a, r), (v, b, s) = source(n, k)
    assert u.hi < 0 < v.lo
    # A threshold tau=(b*u+a*v)/(a+b) on the average log likelihood
    # makes the two standardized distances equal.
    z = (v - u) / (a + b)
    assert z.lo > 0

    def risk(m):
        root = I(m).sqrt()
        norm = gaussian_tail(z * root)
        radius = max((r / root / 2).hi, (s / root / 2).hi)
        return norm.error(radius)

    # The classical Berry-Esseen inequality for iid laws with a finite
    # third absolute central moment holds with constant 1/2. See Shevtsova,
    # https://arxiv.org/abs/1111.6554 . Also applies to strict events by limits.
    def necessary(m):
        return 20 * risk(m).lo > S

    def sufficient(m):
        return 20 * risk(m).hi <= S

    l = (16 * S) ** 2 // (10 * z.hi) ** 2
    u0 = 1 + (17 * S) ** 2 // (10 * z.lo) ** 2
    assert l >= 1 and necessary(l) and sufficient(u0)

    def locate(test):
        a, b = l, u0
        while a + 1 < b:
            m = (a + b) // 2
            if test(m):
                b = m
            else:
                a = m
        return b

    small = locate(lambda x: not necessary(x))
    big = locate(sufficient)
    # Only these two endpoint tests are used. No monotonicity of a
    # numerical enclosure is needed.
    assert necessary(small - 1) and sufficient(big) and small <= big
    print(f"{n:4} K={k:2}  {small:,} <= calls <= {big:,}")
    return dict(
        n=n,
        k=k,
        at_least=small,
        at_most=big,
        scale_decimal_places=55,
        mean_P=u.bounds(55),
        mean_Q=v.bounds(55),
        sd_P=a.bounds(55),
        sd_Q=b.bounds(55),
        balanced_distance=z.bounds(55),
        failed_at_one_fewer=risk(small - 1).bounds(55),
        succeeds=risk(big).bounds(55),
    )


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    a = argparse.ArgumentParser()
    a.add_argument("--save", action="store_true")
    args = a.parse_args()
    assert pi.bounds(15) == [3141592653589793, 3141592653589794]
    assert log2.bounds(15) == [693147180559945, 693147180559946]
    assert gaussian_tail(I(0)).bounds(7) == [5000000, 5000000]
    assert gaussian_tail(I(1)).bounds(9) == [158655253, 158655254]
    results = [
        bounds(n, k) for n, k in [(128, 9), (256, 15), (512, 32), (1024, 40), (1024, 64)]
    ]
    path = root / "Batch-calls.json"
    if args.save:
        path.write_bytes((json.dumps(results, indent=2, sort_keys=True) + "\n").encode())
    elif path.exists():
        assert json.loads(path.read_text(encoding="utf8")) == results
    print("Both error probabilities at most 0.05. One call is a fresh batch.")


if __name__ == "__main__":
    main()
