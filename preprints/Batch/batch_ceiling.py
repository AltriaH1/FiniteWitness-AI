"""Universal dimension ceiling for n=1024, t=512. Standard library only.

Each of 93 proposed localizing polynomials is checked by its exact
quadratic moment. Numerical root finding and convex solvers play no
role. The remaining inequalities certify the routing proof in the text.
All widths and dimensions in the estimates are divided by 3**1024.
"""

from fractions import Fraction as F
from math import comb, lcm

n = 1024
m = 256
L = 1 << 20


# The coefficient search is disposable. Bareiss elimination on a
# pentadiagonal form for E[(1-16*h(X))*q(X)**2], diagonally rescaled,
# gives a direction when a pivot changes sign. The test below certifies
# this direction anew, without using any fact about the pivots.
def propose(a, b):
    left = n - 2 * (a - 1)
    right = n - 2 * (b + 1)
    sigma = -4 * (left + right)

    def diag(i):
        return 1 + 4 * (left * right + i * (n - i + 1) + (i + 1) * (n - i))

    def upper(i):
        return sigma * (n - i)

    def lower(i):
        return sigma * (i + 1)

    upper_rows = []
    prev = 1
    x = diag(0)
    y = diag(1)
    u, v = upper(0), lower(0)
    for i in range(m):
        if x <= 0:
            z = [0] * (i + 3)
            z[i] = prev
            for j in reversed(range(i)):
                p, r, s = upper_rows[j]
                z[j], rem = divmod(-r * z[j + 1] - s * z[j + 2], p)
                assert not rem
            return z[: i + 1] + [0] * (m - i - 1)
        c = 4 * (n - i) * (n - i - 1)
        upper_rows.append((x, u, prev * c))
        d = 4 * (i + 1) * (i + 2)
        f, rem = divmod(x * y - u * v, prev)
        assert rem == 0
        prev, x, y, u, v = (
            x,
            f,
            x * diag(i + 2) - prev * c * d,
            x * upper(i + 1) - v * c,
            x * lower(i + 1) - u * d,
        )
    return None


windows = [(24, 78), (53, 79)] + [(a, a + 6) for a in range(79, 710, 7)]


# q=sum z_j K_j, K_j the unnormalized sign sum of order j.
# y gives the coefficients of 2 X q, including its term of degree 256.
def verify(a, b, z):
    assert len(z) == m and any(z)
    z = z + [0]
    q = z + [0]
    y = [n * q[j] - (n - j) * q[j + 1] - j * q[j - 1] for j in range(m + 1)]
    H = sum(
        comb(n, j) * (y[j] - 2 * (a - 1) * z[j]) * (2 * (b + 1) * z[j] - y[j])
        for j in range(m + 1)
    )
    D = sum(comb(n, j) * x * x for j, x in enumerate(z))
    assert 4 * H > D
    assert 16 * sum((i - a + 1) * (b + 1 - i) for i in range(a, b + 1)) < L
    return F(H, 4 * D)


def upper():
    C = [comb(n, j) for j in range(m)]
    z = lcm(*C)
    weights = [z // x for x in C]
    values = []
    for i in range(n + 1):
        prev, curr = 0, 1
        s = 0
        for j, v in enumerate(weights):
            s += curr * curr * v
            t, r = divmod((n - 2 * i) * curr - (n - j + 1) * prev, j + 1)
            assert r == 0
            prev, curr = curr, t
        values.append(F(z, s))
    assert values == values[::-1]
    return values


def envelope(values):
    # Y_i = U_i*(3/2)**i. We round Y_i down to a power of two.
    # The upper endpoint used below is twice that power.
    e = []
    for i, u in enumerate(values):
        z = u * F(3, 2) ** i
        t = z.numerator.bit_length() - z.denominator.bit_length()
        if F(2) ** t > z:
            t -= 1
        lo = F(2) ** t
        assert lo <= z < 2 * lo
        e.append(lo)
    return e


def demand(Y):
    # Use upper endpoints 2Y for potential starts and lower endpoints
    # Y/L for receivers. Starts are bounded by their unadjusted means.
    high = [2 * y for y in Y]
    five = sum(high[2:7])
    worst = F(0)
    for i in range(24, 352):
        load = F(0)
        if i <= 78:
            # Ordinary start at zero or one. Pay both even when absent.
            load += (high[0] + 2 * high[1]) * F(2) ** (85 - 2 * i)
        if i == 78:
            # Also cover the optional two-size starts. Each has at least
            # one copy at zero. Upon reaching 78 it needs at most 127
            # copies at 78, and moves to the interval beginning at 79.
            load += high[0] * 2**7
        if 53 <= i <= 79:
            load += five * F(2) ** (92 + 6 - 2 * i)
        if i >= 79:
            # Normal or split starts at zero, and normal starts at one.
            load += (high[0] + high[1]) * 2**13
        if i >= 86:
            load += five * F(2) ** (13 - (53 - 6))
        if i >= 79:
            load += sum(high[7 : max(7, i - 65)]) * F(2) ** (13 - 66)
        # Any of the counts at 2,...,77 can already be half committed.
        assert 2 * load * L < Y[i]
        worst = max(worst, load * L / Y[i])
    return worst


def routing():
    intervals = windows[2:]
    left = intervals[:40]
    assert left[0] == (79, 85) and left[1] == (86, 92)
    assert left[-1] == (352, 358) and intervals[-1] == (709, 715)
    assert max(v[1] - u[0] for u, v in zip(intervals, intervals[1:])) == 13
    for k in range(7, 358):
        pos = max(j for j, (a, b) in enumerate(left) if b <= k + 78)
        if pos == len(left) - 1:
            # The last site is the terminal anchor and receives no filler.
            assert 358 - k <= 78
        else:
            a, b = left[pos]
            assert 66 <= a - k <= b - k <= 78


def budgets(U, Y):
    r = F(2, 3)
    G = 2**358 * 3 ** (n - 709)
    A = 2**78
    ordinary_tail = 2**13 * sum(r**j for j in range(79, 352, 7))
    peak1 = max(2 ** (i - 1) * r + 2 ** (85 - i) * r**i + ordinary_tail for i in range(24, 79))
    peak6 = 2**77 * r**2 + 2 ** (92 - 53) * r**53 + ordinary_tail
    peak7 = A * r**7 + ordinary_tail
    left = sum((A + 2**13 * r / (1 - r)) * r**i for i in range(140, 358))
    right = sum(3 ** (i - 709) * r**i for i in range(710, n + 1))
    middle = sum(r**i for i in range(352, 716))
    bad = sum(2 * Y[i] * r**i for i in range(352, 716)) / L
    assert all(U[i] / L <= 2 * Y[i] * r**i / L for i in range(352, 716))
    tail = F(n, 4 * (n // 2 - 358) ** 2)
    assert bad < F(1, 100)
    slack = F(1, 2**32)
    assert slack * min(Y[352:716]) / L > 2**13 + 3**13
    for scale in [F(A, 3), F(A, 2), F(2 * A, 3), F(A)]:
        d = -(-((scale + F(1, 2**31)) * 3**n) // G) * G
        D = F(d, 3**n)
        assert scale + F(1, 2**31) <= D < scale + F(1, 2**30)
        assert (D - scale) * 2**107 < scale
        assert 2 * D * sum(Y[:140]) < F(1, 8)
        # In particular every packing mixture below A*3^n admits
        # a configuration missing the first 78 sizes.
        assert 2 * A * sum(Y[:78]) < 1
        peak0 = F(0)
        if scale > F(A, 3):
            end = 78 if scale == A else 77
            peak0 = max(
                2**i + 2 ** (85 - i) * r**i + ordinary_tail for i in range(24, end + 1)
            )
            if scale != A:
                special = scale + F(1, 2**40) + 2**7 * r**78 + ordinary_tail
                peak0 = max(peak0, special)
        assert max(peak0, peak1, peak6, peak7) <= D - slack
        assert F(8, 7) * (bad + tail) * D + left + right + middle < D / 2
        print(
            "Scale",
            scale,
            "residual times 2^32 at least",
            int((D - max(peak0, peak1, peak6, peak7)) * 2**32),
        )
    print("Four upper certificates within relative 2^-107. Top scale within 2^-108.")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ratios = [verify(a, b, propose(a, b)) for a, b in windows]
    assert len(ratios) == 93
    print("Intervals", len(ratios), "smallest moment quotient", float(min(ratios)))
    U = upper()
    Y = envelope(U)
    routing()
    print("Maximal filler fraction bound", float(demand(Y)))
    budgets(U, Y)


if __name__ == "__main__":
    main()
