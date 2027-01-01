"""Second arithmetic route for the extremal and matched-record claims.

Uses the node lists and integer proposal polynomials as inputs. The
checks reconstruct distributions on the complementary nodes, evaluate
the localizers directly, use the transposed polynomial system for the
evaluation bounds, and re-evaluate the packet estimates independently.
This is an additional check by the same project, not an external review.
"""

from fractions import Fraction as F
from math import comb, gcd, lcm, prod
from batch_extrema import starts
from batch_steps import adjacent, steps
from batch_ceiling import propose

n = 1024
A = 2**78
r = F(2, 3)
H = 2**n
Y = [comb(n, k) for k in range(n + 1)]
M = 2**20


def solve(nodes, default=lambda i: F(0)):
    # Relative densities 1 + (-1)^i f(i). Fit f, not the masses.
    missing = sorted(set(range(n + 1)) - set(nodes))
    assert len(missing) == 512
    b = [
        (-1) ** i * (default(i) - 1) / prod(i - j for j in missing if j != i) for i in missing
    ]
    den = lcm(*(x.denominator for x in b))
    coef = [x.numerator * (den // x.denominator) for x in b]
    vals = [default(i) for i in range(n + 1)]
    for j in nodes:
        p = prod(j - i for i in missing)
        a = sum(c * (p // (j - i)) for c, i in zip(coef, missing))
        vals[j] = 1 + F((-1) ** j * a, den)
        assert vals[j] > 0
    # Check by expressing all finite differences of degree 512 as zero.
    mult = lcm(*(v.denominator for v in vals))
    w = [v.numerator * (mult // v.denominator) for v in vals]
    assert min(w) >= 0 and sum(x * y for x, y in zip(w, Y)) == mult * H
    f = [(-1) ** i * (x - mult) for i, x in enumerate(w)]
    for _ in range(512):
        f = [y - x for x, y in zip(f, f[1:])]
    assert not any(f)
    return vals


def lifts():
    Z = sorted([78, n] + [v for j in adjacent for v in [j, j + 1]])
    I = [v for j in starts for v in [j, j + 1]]
    W = solve(I + [n])
    Wmax = solve([0] + [i + 1 for i in I])
    assert Wmax == W[::-1]
    Wpin = solve(I + [n], lambda i: F(i == 0))
    assert Wpin[0] == 1 and Wpin[77] > 0 and sum(Wpin[1:77]) == 0
    Wmin = solve([0] + Z)
    G1 = F(prod(j - 1 for j in Z), prod(Z))
    critical = Wmin[0] / H
    a = critical / (1 + 4 * G1 / (A - 4))
    b = critical / (1 + G1 / (A - 1))
    edge = solve([0] + Z, lambda i: (4 * a * H / ((A - 4) * n)) if i == 1 else F(0))
    assert edge[0] == a * H and edge[1] * n == 4 * edge[0] / (A - 4)
    assert edge[0] < b * H < Wmin[0] < Wmax[0]
    J = sorted(set(Z + [1, 286]) - {288})
    Wgone = solve(J)
    assert Wgone[0] == 0 and Wgone[1] > 0 and sum(Wgone[2:78]) == 0
    V = solve(I + [n], lambda i: F(i >= 77, 64))
    assert all(v >= F(1, 64) for v in V[77:])
    # Direct evaluation of the signed interpolant, using the values
    # at 0..76 and its Newton interpolation formula in product form.
    z = [0] + [1] * 76
    d = [prod(j - k for k in range(77) if j != k) for j in range(77)]
    for i in range(77, n + 1):
        p = prod(i - j for j in range(77))
        x = sum(F((-1) ** (i + j) * p, d[j] * (i - j)) for j in range(1, 77))
        assert x.denominator == 1
        z.append(int(x))
    assert max(map(abs, z)) < 2**463
    for j in range(947 + 1):
        assert sum(z[j + i] * comb(77, i) for i in range(78)) == 0
    assert sum(z[i] * comb(76, i) for i in range(77)) != 0
    assert sum(x * y for x, y in zip(z, Y)) == 0
    print(
        "Seven measures via complementary interpolation, with exact marginals 512 and 947.",
        flush=True,
    )
    return a, b, V, z


def grid_values(q):
    # Convert to Newton basis directly from the sign representation.
    diff = []
    for j in range(len(q)):
        c = 1
        v = 0
        for k in range(j, len(q)):
            v += q[k] * c
            c = c * (n - k) // (k - j + 1)
        diff.append(v * (-2) ** j)
    for x in range(n + 1):
        yield diff[0]
        diff = [a + b for a, b in zip(diff, diff[1:])] + [diff[-1]]


def interval_proofs():
    windows = [(24, 78), (53, 79)] + [(79 + 7 * k, 85 + 7 * k) for k in range(91)]
    for a, b in windows:
        q = propose(a, b)
        assert len(q) == 256 and all(type(x) is int for x in q)
        div = gcd(*q)
        assert div > 0
        h = [(x - a + 1) * (b + 1 - x) for x in range(n + 1)]
        vals = list(grid_values([x // div for x in q]))
        assert sum((16 * z - 1) * p * v * v for z, p, v in zip(h, Y, vals)) > 0
        assert 16 * sum(max(z, 0) for z in h) < M
    print(
        len(windows), "polynomial directions checked by summing on all 1025 sites.", flush=True
    )


def dual():
    # B_ji = coefficient of x^i in (1-x)^j (1+x)^(n-j).
    # Transposition uses B_ij*Y_i = B_ji*Y_j (with B indexed by site first).
    a = Y[:]
    s = [0] * (n + 1)
    for j in range(256):
        assert sum(a) == (H if j == 0 else 0)
        s = [d + Y[j] * u * u for d, u in zip(s, a)]
        b = [1]
        for k in range(1, n + 1):
            b.append(a[k] - a[k - 1] - b[-1])
        assert b[-1] == -a[-1]
        a = b
    return [F(x * x, y) for x, y in zip(Y, s)]


def evaluator(U, a):
    # Generate nodes by nearest-integer Chebyshev spacing with
    # saturation to avoid repeated integers. Check the final inequality
    # by exact rational arithmetic. A different proposal may also work.
    from math import cos, pi

    half = []
    for j in range(127):
        half.append(
            max(29 if j == 0 else half[-1] + 1, int(512 - 483 * cos(pi * j / 254) + 0.5))
        )
    all_sites = [0] + half + [512] + [1024 - x for x in reversed(half)]
    assert len(set(all_sites)) == 256
    err = F(0)
    for j in [1, 2]:
        for i in all_sites[1:]:
            l = F(
                prod(abs(j - v) for v in all_sites if v != i),
                prod(abs(i - v) for v in all_sites if v != i),
            )
            h = U[i] * l * Y[j] / Y[i]
            err += F(1 + int(h * H), H)
    assert err < a / 100
    print("Interpolation bound", float(err / a), flush=True)


def two_size_checks():
    roots = [78, n] + [v for j in adjacent for v in (j, j + 1)]
    g = lambda i: F(prod(v - i for v in roots), prod(roots))
    for idx, goal in enumerate([F(A, 2), F(2 * A, 3)]):
        pay = F(4, A - 4) if idx == 0 else F(1, A - 1)
        for i in range(1, 78):
            z = steps[i - 1] if i <= 22 else (3**i + 3) // 4
            if i == 77:
                z = (3**i + 1) // 2
            if i == 1:
                z = idx + 1
            w = F(z * A, 3**i)
            assert w < goal + F(1, 2**40)
            top = int(w) // 2**i * 2**i
            copies = (w - top) / r**i
            assert top > 0 and copies > 0 and copies.denominator == 1
            assert (w * 3**n / (2**78 * 3 ** (n - 78))).denominator == 1
            if i == 1:
                assert (w - top) == top * pay
            else:
                assert 2 * g(i) * (w - top) < top * pay * g(1)
            if i in [1, 2]:
                assert 80 * (w - top) < top
    print("154 two-size proposals rechecked from normalized weights.", flush=True)


def first_jumps(k, limit):
    # Enumerate every admissible site of every intermediate interval.
    # If end is the last window, no filler is needed there.
    last = min(39, (limit + k - 85) // 7)
    assert last >= 0
    return [list(range(79 + 7 * j, 86 + 7 * j)) for j in range(last, 40)]


def check_demands(U):
    # Use exact U for pointwise bounds, rounded OUTWARD with absolute
    # error below 2^-1200 for adding many unrelated denominators.
    unit = 2**1200
    Y0 = [u / r**i for i, u in enumerate(U)]
    hi = [F(int(u * unit) + 1, unit) for u in Y0]
    for limit in [42, 78]:
        start = 77 if limit == 42 else 7
        loads = [F(0)] * 352

        def route(k, path):
            # For this start, charge every receiver it could reach.
            # The first jump determines a divisor for the expected
            # starter count. Use the actual site for the first step.
            for j in range(len(path) - 1):
                for i in path[j]:
                    b = (i if j == 0 else path[0][0]) - k
                    assert b > 0
                    l = path[j + 1][-1] - i
                    assert l > 0
                    loads[i] += hi[k] * (2**l - 1) / 2**b

        for k in range(start, 358):
            route(k, first_jumps(k, limit))
        if limit == 78:
            regular = [list(range(79 + j * 7, 86 + j * 7)) for j in range(40)]
            for k in [0, 1]:
                route(k, [list(range(24, 79))] + regular)
            for k in range(2, 7):
                route(k, [list(range(53, 80))] + regular[1:])
            loads[78] += hi[0] * 127
            for i in range(79, 352):
                loads[i] += hi[0] * 8191
        margin = min((Y0[i] / M) / x for i, x in enumerate(loads) if x)
        assert margin > 2
        print(
            "First jump cap",
            limit,
            "receiver headroom better than",
            int(margin),
            "times",
            flush=True,
        )
    assert sum(hi[:256]) * 8 < 1
    assert sum(hi[:140]) * (A + 1) < F(1, 1000)
    assert sum(hi[i] * r**i for i in range(352, 716)) < M / 100
    assert min(Y0[352:716]) / (M * 2**32) > 2**13 + 3**13


def check_widths():
    # Use a bound on all downstream fillers from a second set of
    # geometric sums, including the unused terminal interval.
    downstream = (2**13 - 1) * r**79 / (1 - r**7)
    assert downstream + 2**7 * r**78 + F(1, 2**40) < F(1, 2**32)
    for k in [0, 1]:
        for j in range(24, 79):
            w = 2 ** (j - k) * r**k + (2 ** (85 - j) - 1) * r**j + downstream
            goal = F(A, 3) if k == 1 else (A if j == 78 else F(A, 2))
            assert w < goal + F(1, 2**32)
    for k in range(2, 7):
        assert 2 ** (79 - k) * r**k + 2**39 * r**53 + downstream < F(A, 3)
    assert A * r**7 + downstream < F(A, 3)
    for limit, start, d in [(42, 77, 3), (78, 140, F(A, 3))]:
        extra = (2**limit + 2 * 8192) * r**start / (1 - r)
        extra += 2**1025 / 3**709 + 3 * r**352
        # Less than a sixteenth in scaled mean, including 8/7.
        assert F(8, 7) * (F(256, 154**2) + F(1, 100)) < F(1, 16)
        assert extra < d * F(7, 16)
    for cost in [F(A, 3), F(A, 2), F(2 * A, 3), F(A)]:
        step = F(2**358, 3**709)
        assert step < F(1, 2**32)
        assert (F(1, 2**31) + step) * 2**107 < cost
    print("Reservation loads, packing room and grid rounding passed.", flush=True)


def carry(length):
    # Two copies at the initial site and then the smallest object
    # needed for parity. Express the accumulation in normalized units.
    w = F(2)
    for i in range(1, length):
        blocks = w / r**i
        assert blocks.denominator == 1
        if blocks.numerator % 2:
            w += r**i
    return w


def ratio():
    c = carry(256)
    peak = carry(448)
    upper = c + F(1, 2**118)
    grid = F(2**448, 3**709)
    d = (-(-upper // grid)) * grid
    assert 3 < c <= peak < d < F(13, 4)
    assert d - peak > F(1, 2**119)
    y = [F(t, H) for t in Y]
    m = [p / r**i for i, p in enumerate(y)]
    for i in range(1, 448):
        assert sum(m[:i]) < 2 * m[i]
    assert d * sum(m[:6]) < F(1, 4)
    assert all(r**i * carry(448 - i) <= peak for i in range(1, 6))
    extra = 12 * r**6 + F(2**1025, 3**768)
    assert d * F(4, 3) * (sum(y[:448]) + sum(y[769:])) + extra < d / 2
    assert (d - peak) * min(m[448:769]) > 6
    lo, hi = F(A, 2) / d, (F(A, 2) + F(1, 2**30)) / c
    assert hi - lo < lo / 2**106
    assert int(lo) == int(hi) == 46575379131627673665959
    print("Same integer part and width < 2^-106 from a separate product upper.", flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    U = dual()
    check_demands(U)
    check_widths()
    two_size_checks()
    ratio()
    a, b, V, z = lifts()
    evaluator(U, a)
    interval_proofs()
    print("All second-route checks passed.")


if __name__ == "__main__":
    main()
