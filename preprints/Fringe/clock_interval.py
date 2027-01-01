"""Elementary real intervals with integer endpoints on a 10^-50 mesh.

Only the standard library is used. Assertions must be enabled. Products and
quotients round outwards. Logarithms, sine, cosine and pi use explicit tails.
This is small research code for independent review, not a verified library.
"""

from fractions import Fraction
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")
D = 10**50


def up(a, b):
    return -((-a) // b)


class I:
    __slots__ = ("l", "u")

    def __init__(self, a, b=None):
        if b is not None:
            self.l, self.u = a, b
        elif isinstance(a, I):
            self.l, self.u = a.l, a.u
        elif isinstance(a, int):
            self.l = self.u = a * D
        else:
            r = Fraction(a)
            self.l = r.numerator * D // r.denominator
            self.u = up(r.numerator * D, r.denominator)
        assert type(self.l) is int and type(self.u) is int and self.l <= self.u

    def __neg__(self):
        return I(-self.u, -self.l)

    def __add__(self, b):
        if type(b) is not I:
            b = I(b)
        return I(self.l + b.l, self.u + b.u)

    __radd__ = __add__

    def __sub__(self, b):
        if type(b) is not I:
            b = I(b)
        return I(self.l - b.u, self.u - b.l)

    def __rsub__(self, b):
        return -self + b

    def __mul__(self, b):
        if type(b) is int:
            if b >= 0:
                return I(self.l * b, self.u * b)
            return I(self.u * b, self.l * b)
        if type(b) is not I:
            b = I(b)
        vals = (self.l * b.l, self.l * b.u, self.u * b.l, self.u * b.u)
        return I(min(vals) // D, up(max(vals), D))

    __rmul__ = __mul__

    def __truediv__(self, b):
        if type(b) is int and b > 0:
            return I(self.l // b, up(self.u, b))
        if type(b) is not I:
            b = I(b)
        if b.u < 0:
            return (-self) / (-b)
        assert b.l > 0
        return I(
            self.l * D // (b.u if self.l >= 0 else b.l),
            up(self.u * D, b.l if self.u >= 0 else b.u),
        )

    def __rtruediv__(self, b):
        return I(b) / self

    def mag(self):
        return I(max(-self.l, self.u), max(-self.l, self.u))

    def sqrt(self):
        assert self.l >= 0
        return I(isqrt(D * self.l), isqrt(D * self.u) + 1)

    def inside(self, a, b):
        return self.l >= I(a).u and self.u <= I(b).l

    def report(self, n=12):
        assert 0 < n <= 50
        m = 10 ** (50 - n)

        def dec(x):
            return (
                ("-" if x < 0 else "")
                + str(abs(x) // 10**n)
                + "."
                + str(abs(x) % 10**n).zfill(n)
            )

        return [dec(self.l // m), dec(up(self.u, m))]

    def __repr__(self):
        return str(self.report(15))


def atan_inverse(n):
    # Alternating series at 1/n. Bound by the next term.
    assert n >= 5 and n**81 > D
    s = sum((-1) ** i * I(1) / ((2 * i + 1) * n ** (2 * i + 1)) for i in range(40))
    return s + I(-1, 1)


PI = 16 * atan_inverse(5) - 4 * atan_inverse(239)


def trig(x):
    # Return cosine, sine through degree 124, Taylor remainder from
    # a derivative globally bounded by 1. Angles are in radians.
    x = I(x)
    assert x.inside(-13, 13) and 13**125 * D < factorial(125)
    a, b, v = I(1), I(0), I(1)
    for k in range(1, 125):
        v = v * x / k
        t = -v if k % 4 >= 2 else v
        if k % 2:
            b += t
        else:
            a += t
    return a + I(-1, 1), b + I(-1, 1)


def log_reduced(a, b):
    # 1 <= a/b <= 2. t = (a/b-1)/(a/b+1) <= 1/3.
    assert b <= a <= 2 * b and b > 0 and 3**111 > 3 * D
    t = I(a - b) / (a + b)
    z = t * t
    y = I(0)
    for j in range(54, -1, -1):
        y = I(1) / (2 * j + 1) + y * z
    # 2*sum t^j/j, j odd >=111, is below 3/3^111.
    return 2 * t * y + I(0, 1)


L2 = log_reduced(2, 1)


def log_point(a):
    assert a > 0
    e = a.bit_length() - D.bit_length()
    b = D << max(0, e)
    a <<= max(0, -e)
    if a < b:
        a *= 2
        e -= 1
    return log_reduced(a, b) + e * L2


def log(x):
    x = I(x)
    return I(log_point(x.l).l, log_point(x.u).u)


if __name__ == "__main__":
    assert PI.inside(
        "3.14159265358979323846264338327950288419716939",
        "3.14159265358979323846264338327950288419716940",
    )
    for i in range(-12, 13):
        a, b = trig(PI * i / 3)
        t = a * a + b * b
        assert t.l <= D <= t.u and t.u - t.l < 10**14
        assert log(I(1)).l <= 0 <= log(I(1)).u
    for i in range(1, 500):
        q = I(2 * i + 1) / 179
        a = log(q) + log(1 / q)
        assert a.l <= 0 <= a.u and a.u - a.l < 10**8
    print("elementary checks passed")
