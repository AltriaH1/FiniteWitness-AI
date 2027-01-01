"""Second check of the finite testing bracket by quadrature and Taylor bounds.

This program also evaluates the 201 localizing polynomials directly at
each of 1,025 points. The integer coefficients are proposed as before.
Use standard Python, assertions enabled.
"""

from fractions import Fraction as F
from math import gcd, comb, factorial
from batch_easiest import starts
from batch_visibility_check import quadrature, ys, zs
from batch_visibility import tau
from batch_ceiling import propose
from batch_second import grid_values

n = 1024
m = 948
d = 76


def samples():
    # Compute the alternative weights from the 513-column basis
    # containing the extreme node n, deleting the last zero weight.
    permitted = [i for i in range(77, n + 1) if i % 2 == 0 or i < 510 or i > 590]
    I = [x for a in starts for x in (a, permitted[permitted.index(a) + 1])]
    assert len(set(I)) == len(I) == 512 and I == sorted(I) and n not in I
    x, y = quadrature(I + [n])
    v = F(x[n], y[n])
    assert F(53945, 10**25) < v < tau
    assert all((-1) ** k * (x[j] - v * y[j]) > 0 for k, j in enumerate(I))
    p = F(2 * sum(zs[j] for j in range(1, n, 2) if j not in I), 2**n) * v
    N = 5507 * 10**17
    z = N * F(53472, 10**25)
    assert N * p > z
    bound = sum(z**i / factorial(i) for i in range(26))
    assert F(95001, 100000) / bound + F(N, 2**128) < F(1, 20)


def upper_exp(x):
    assert 0 <= x < 3
    # Beyond order 32 the ratio is below 1/10.
    return sum(x**i / factorial(i) for i in range(32)) + F(10, 9) * x**32 / factorial(32)


def arithmetic():
    # Bound the survival reciprocals in the easier direction for the
    # tester. A slight enlargement of tau avoids powers of long fractions.
    t = F(556874311, 10**29)
    N = 52874 * 10**16
    eps = F(1, 10**7)
    assert t > tau
    w = t * N / (1 - t)
    s = F(10, 13) + F(3, 13) * eps
    assert upper_exp(w) + upper_exp(eps * w) < 20 * (1 - eps)
    assert upper_exp(s * w) < 10 * (1 - eps)
    second = sum(F(z * z, 2**n * y) for z, y in zip(zs, ys))
    assert 64 * N * (t * F(543, 250)) ** 2 * second < (1 - t) * eps**2
    # Lower and upper tails of the absolute kernel envelope.
    assert F(sum(zs[:450]) + sum(zs[651:]) + 2**d, 2**n) * F(543, 250) < eps
    # The kernel of layer j has incidence proportional to
    # binom(i,d) binom(n,i) (i-d)/(i-j). Check both neighbor
    # ratios and absorb possible negative contributions by an
    # independent coarse bound, valid throughout the triple range.
    for i in range(449, 652):
        for j in (1, 2, 76):
            if i > 449:
                left = F((i - 1 - d) * (i - d), n - i + 1) * F(i - j, (i - 1 - j) * (i - d))
                assert F(31, 50) < left < F(8, 5)
        # The adjacent ratio above is monotone in j, so on any
        # central triple both directed ratios lie between .62 and
        # 1/.62. The two-site credit beats a much coarser debit.
        c = comb(n - 2, d - 2)
        assert all(comb(n - j, d - j) >= c for j in (1, 2))
        assert F(i - d, i - 1) > F(4, 5)
        # Bound K_{j,i} by binom(n-j,d-j) Z_i and its neighbor
        # by twice that. Each positive difference is >=.02 K.
        assert (
            2 * sum(2**j * comb(n - j, d - j) for j in range(1, d + 1)) * 27 * 5 * 50
            < 2**74 * 8 * c
        )


def compare_windows():
    # Complementary interpolation on the two endpoint floors.
    # Between them the correction at each node has constant sign,
    # since all the changed evaluations are strictly to its left.
    from batch_second import solve
    from batch_extrema import starts as seed

    sites = [i for j in seed for i in (j, j + 1)] + [n]
    for g in [53, 77]:
        v = solve(sites, lambda i: F(i >= g, 64))
        assert not any(v[:g]) and all(u > F(1, 64) for i, u in enumerate(v) if i in sites)
    # Derive coefficients by successive ratios instead of binomial
    # normalization. Sum the rows once, before testing each cutoff.
    count = 0
    for b in range(53, 78):
        prefix = [[F(0)] * 79]
        for l in range(1, 80 - b):
            row = prefix[-1][:]
            value = F(1)
            row[l] += value
            for gap in range(1, b):
                i = l + gap
                value *= F((b - gap) * (i - 1), gap * (n + 1 - i))
                row[i] += value
            prefix.append(row)
        for a in range(b, 78):
            T = 2**a
            D = F(13, 2) * 2 ** (a - b)
            s = 0
            while T * 3**s < 2**79:
                s += 1
            for j in range(s):
                reach = next(i - 1 for i in range(j, 80) if 2**i > T * 3**j)
                k = reach + 1 - b
                assert k > j
                total = 0
                for i in range(j + 1, reach + 1):
                    price = F(2**i) if i < s else min(F(2**i, 3**j), F(2**79, 3**i))
                    total += price * (prefix[k][i] - prefix[j][i])
                charge = F(8 * s, T) * total
                assert 0 < charge < 1
                for i in range(j + 1, reach + 1):
                    if 2**i <= D * 3**j:
                        assert (prefix[k][i] - prefix[j][i]) * F(2, 3) ** i * (
                            1 - charge
                        ) > charge * D
                count += 1
    assert count == 2212
    print(
        "Window bounds from coefficient ratios and both endpoint tail laws passed.", flush=True
    )


def direct():
    for a, b in [(61, 79)] + [(j - 1, j + 1) for j in range(450, 651)]:
        q = propose(a, b)
        div = gcd(*q)
        vals = grid_values([z // div for z in q])
        score = sum(
            (16 * (i - a + 1) * (b + 1 - i) - 1) * ys[i] * v * v for i, v in enumerate(vals)
        )
        assert score > 0
    print("202 further localizers verified directly on every site.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    compare_windows()
    samples()
    arithmetic()
    print("Alternative support, budget, tails and two testing endpoints passed.", flush=True)
    direct()
