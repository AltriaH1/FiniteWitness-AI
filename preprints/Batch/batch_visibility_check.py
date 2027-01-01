"""Independent arithmetic for the visibility theorem.

Begin with the earlier 256 pairs for a different moment problem. Discover
a new supporting polynomial by adjacent-pair moves. Validate it with
integer sums on the grid and reconstruct the two limiting laws directly.
No optimizer status or floating-point inequality is input to the proof.
"""

from fractions import Fraction as F
from math import comb, prod
from batch_extrema import starts as initial

n = 1024
d = 76
m = 948
ys = [comb(n, j) for j in range(n + 1)]
zs = [(y * comb(j, d) * 2**d) // comb(n, d) for j, y in enumerate(ys)]
assert sum(zs) == sum(ys) == 2**n
assert all(z * comb(n, d) == y * comb(i, d) * 2**d for i, (y, z) in enumerate(zip(ys, zs)))


def quadrature(nodes):
    # Keep unnormalized integrals of Lagrange numerators.
    ax = {j: 0 for j in nodes}
    bx = dict(ax)
    for i in range(n + 1):
        if i in ax:
            u = prod(i - j for j in nodes if i != j)
            ax[i] += ys[i] * u
            bx[i] += zs[i] * u
        else:
            p = prod(i - j for j in nodes)
            for j in nodes:
                q, w = divmod(p, i - j)
                assert w == 0
                ax[j] += ys[i] * q
                bx[j] += zs[i] * q
    return ax, bx


def step(u, p, q):
    # Divide out (X-p), multiply by (X-q), and update each functional.
    z = {q: u[p]}
    for j, x in u.items():
        if j == p:
            continue
        change, rem = divmod((p - q) * (x - u[p]), j - p)
        assert rem == 0
        z[j] = x + change
    return z


def seek():
    I = [i for a in initial for i in (a, a + 1)] + [n]
    x, y = quadrature(I)
    ratio = F(0)
    for k in range(200):
        assert I[-1] == n and all(a + 1 == b for a, b in zip(I[::2], I[1::2]))
        z, l, p = min((F(x[i], y[i]), l, i) for l, i in enumerate(I) if y[i] * (-1) ** l > 0)
        assert z > ratio
        ratio = z
        if p == n:
            print("Number of exchanges", k)
            break
        direction = 1 if l % 2 == 0 else -1
        q = p + direction
        while q in x:
            q += direction
        assert 77 <= q < n
        x = step(x, p, q)
        y = step(y, p, q)
        I = sorted(x)
    else:
        raise AssertionError("No solution")
    # The last column has zero mass at this rational. Its Lagrange
    # numerator is everywhere nonnegative, certifying the obstruction.
    roots = I[:-1]
    H = [prod((2 * (i - k) - 1) ** 2 - 1 for k in roots[::2]) // 4**256 for i in range(n + 1)]
    assert min(H) == 0
    assert sum(u * v for u, v in zip(ys, H)) == x[n]
    assert sum(u * v for u, v in zip(zs, H)) == y[n]
    mass = [F(0)] * (n + 1)
    for j in roots:
        mass[j] = (x[j] - ratio * y[j]) / prod(j - i for i in I if i != j)
        assert mass[j] > 0
    assert sum(mass) == 2**n * (1 - ratio)
    # Direct polynomial tests in the binomial basis, using the
    # probability of an all-ones pattern for every length <=512.
    from math import lcm

    unit = lcm(ratio.denominator, *(q.denominator for q in mass))
    aa = [int(z * ratio * unit) for z in zs]
    cc = [int(w * unit) for w in mass]
    coeff = [1] * (n + 1)
    for j in range(513):
        goal = unit * comb(n, j) * 2 ** (n - j)
        shared = sum(c * y for c, y in zip(coeff, cc))
        for parity in [0, 1]:
            assert shared + 2 * sum(coeff[i] * aa[i] for i in range(parity, n + 1, 2)) == goal
        coeff = [c * (i - j) // (j + 1) for i, c in enumerate(coeff)]
    return ratio, H, roots, mass


def signed_basis(H, ratio):
    # Propagate the 76 signed count basis vectors. For the
    # first d+1 layers the interpolation data are Kronecker deltas.
    norm = F(2**n, sum(y * f for y, f in zip(ys, H)))
    total = []
    partial = []
    top = []
    for j in range(1, d + 1):
        # Recover each signed count difference from Newton
        # interpolation. The same signed total can be calculated
        # by summing the binomial inclusion-exclusion coefficients.
        v = [0] * j + [1] + [0] * (d - j)
        t = 1
        for i in range(d + 1, n + 1):
            k = comb(n - j, i - j) * t
            v.append((-1) ** (i - d) * k)
            t = t * (i - j) // (i - d)
        assert len(v) == n + 1
        assert sum(v) == sum(a * b for a, b in zip(v, H)) == 0
        assert sum(a * (i ** (m - 1)) for i, a in enumerate(v)) == 0
        # Record the endpoint count and one lower-degree moment.
        assert v[j] == 1 and not any(v[:j])
        t = sum(map(abs, v))
        h = norm * sum(abs(a) * b for a, b in zip(v, H))
        assert h * ratio >= t
        total.append((h * ratio - t, h * ratio + t))
        every = comb(n - j, m) * 2**m
        partial.append((F(543, 500) * ratio * h - every, F(543, 500) * ratio * h + every))
        top.append((h, h))
    for c in (total, partial, top):
        # The known supply at 1,2 exceeds 1/16 of the top. The
        # weaker 1/16 would lose a little precision on the top atom.
        assert min(a for a, b in c) >= 0
        p = F(2, 27) * min(c[0][0], c[1][0])
        q = sum(b * F(2) ** (i - 74) for i, (a, b) in enumerate(c, 1))
        assert p > q
        if c is top:
            assert (p - q) > 2**1390
    print("Independent absolute and signed tests, partial projections and top atom passed.")


def faces():
    # Small-cube exhaustive checks of the extension from low layers
    # to arbitrary words. These never assume symmetry of a direction.
    for size in range(3, 10):
        for degree in range(1, min(4, size - 1) + 1):
            for j in range(0, degree + 1):
                # All choices of a single j-subset are relabelings.
                B = (1 << j) - 1
                # The low datum is 1 at B and 0 at all other words of
                # weight at most degree. Sum monomials on each word.
                v = [0] * (1 << size)
                for mask in range(1 << size):
                    if mask & B != B or mask.bit_count() > degree:
                        continue
                    for a in range(1 << size):
                        if a & mask == mask:
                            v[a] += (-1) ** (a.bit_count() + mask.bit_count())
                for a, x in enumerate(v):
                    i = a.bit_count()
                    if i <= degree:
                        assert x == int(a == B)
                    else:
                        assert x == int(a & B == B) * (-1) ** (i - degree) * comb(
                            i - j - 1, degree - j
                        )
                # Every possible erasure mask and every observed word.
                for E in range(1 << size):
                    h = E.bit_count()
                    p = {}
                    for a, x in enumerate(v):
                        word = a & ~E
                        p[word] = p.get(word, 0) + x
                    if h > degree or (B | E).bit_count() > degree:
                        assert not any(p.values())
                    else:
                        b = (B | E).bit_count()
                        assert sum(map(abs, p.values())) <= 2 ** (size - degree) * comb(
                            size - b, degree - b
                        )
                        if j == degree:
                            assert sum(map(abs, p.values())) == 2 ** (size - degree)
    print("All small-cube masks passed.")


def powers(tau, W):
    unit = 1 << 1024

    def probability(p, N, bias):
        num = (p.numerator * unit + bias * (p.denominator - 1)) // p.denominator
        ans = unit
        while N:
            if N % 2:
                ans = (ans * num + bias * (unit - 1)) // unit
            num = (num * num + bias * (unit - 1)) // unit
            N //= 2
        return ans

    # Directed dyadic powering handles a survival chance very close
    # to one. Do not use 1.0-p or take its ordinary floating logarithm.
    for tv, N in [
        (tau, 41348 * 10**16),
        (F(543, 500) * tau / comb(n, m), 70537 * 10**132),
        (F(543, 500) * tau * F(49, 50) ** m, 79124 * 10**24),
    ]:
        assert 10 * probability(1 - tv, N, 0) > unit
    N = 124046 * 10**16
    for j in [0, 1]:
        p = tau * sum(z for i, z in enumerate(zs) if not W[i] and i % 2 == j) / 2 ** (n - 1)
        assert F(probability(1 - p, N, 1), 2 * unit) + F(N, 2**128) < F(1, 20)
    print("Lower and upper testing brackets passed by directed powers.")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    faces()
    tau, H, roots, W = seek()
    signed_basis(H, tau)
    powers(tau, W)
    from batch_visibility import roots as proposed, tau as value

    assert proposed == roots and tau == value
    print("Matched all supporting nodes and the full rational optimal value.")


if __name__ == "__main__":
    main()
