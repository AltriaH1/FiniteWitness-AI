"""A direct two-mode check and a rational interval for the tiny gain.
The enclosure() proof is integer arithmetic, independent of the floating
point checks. Run with 'exact' to use only the standard library.
"""

import os, sys

for name in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[name] = "1"
from fractions import Fraction as Q
from math import comb, sqrt, isqrt
from functools import lru_cache

if not __debug__:
    raise RuntimeError("enable assertions")


def numerator(n, t):
    return (2 if t > 0 and n % 2 == 0 else 1) * comb(n // 2, t)


def enclosure():
    n = 464
    scale = 10**36

    # The information multiplier minus one is a nonincreasing convex
    # function of the residual u, even after optimizing over the squeeze.
    # Bound it above at zero and U and below at one rational trial point.
    @lru_cache(None)
    def interval(u):
        x = u / (1 + u)
        q = r = 0
        for t in range(n // 2 + 1):
            c = numerator(n, t)
            d = comb(n, t)
            a = d * 51 ** (n - t) * 49**t
            h = (
                scale
                * a
                * c
                * x.denominator
                // (100**n * (c * x.denominator + d * x.numerator))
            )
            q += h
            if 2 * t < n:
                r += h
        # All summands are positive and individually rounded down.
        # Optimize P/z+R z using AM-GM to bound the multiplier above.
        left = Q(q, scale)
        right = Q(r, scale)
        up = Q(3 * (q + r + n + 1) - 2 * isqrt(q * r), scale) * Q(3, 8) / (1 + u) ** 2 - 1
        z = Q(1025583, 1000000)
        lo = ((3 - 1 / z) * left + (3 - z) * right) * Q(3, 8) / (1 + u) ** 2 - 1
        assert lo <= up
        return lo, up

    U = Q(5, 10**141)
    mid = Q(229, 10**143)
    a = interval(Q(0))[1]
    b = interval(U)[1]
    assert b < 0 < a and 0 < mid < U
    low = mid * interval(mid)[0] / 2
    # For 0<=u<=U use the chord. For u>=U monotonicity rules out a win.
    upper = U * a * a / (8 * (a - b))
    print("signed multiplier upper at 0, U", float(a), float(b))
    print("optimal two-pair two-path relative gain enclosed", float(low), float(upper))
    assert Q(59, 10**147) < low <= upper < Q(6, 10**146)
    return low, upper


def checks():
    import numpy as np
    from replies_tangent import fisher, adj, hs, dual, herm

    def sector(n, j):
        t = n - j
        m = n // 2
        V = np.zeros((j + 1, t + 1), complex)
        for i in range(t + 1):
            if 0 <= m - i <= j:
                V[m - i, i] = sqrt(comb(m, i) * comb(n - m, t - i) / comb(n, t))
        W = np.zeros_like(V)
        W[-1, -1] = 1
        if n % 2 == 0:
            W[0, 0] = 1
            W /= sqrt(2)
        return V, W

    worst = 0
    finite = 0
    cases = 0
    for n in range(1, 31):
        for j in range(n + 1):
            V, W = sector(n, j)
            np.testing.assert_allclose(
                [np.linalg.norm(V), np.linalg.norm(W), np.vdot(V, W)], [1, 1, 0], atol=1e-13
            )
            target = np.diag([int(2 * j >= n), int(2 * j > n)])
            J = fisher(V, W)[0]
            worst = max(worst, np.max(abs(J - target)))
            cases += 1
            # Independently solve for the predictor on the full low-flag
            # marginal at five positive occupations, including the tie.
            for u in [0.8, 0.07, 0.01, 1.0e-5, 1.0e-10]:
                p = 1 / (1 + u)
                q = u / (1 + u) ** 2
                A = p * (V @ adj(V)) + q * (W @ adj(W))
                C = 2 * sqrt(p * q) * (W @ adj(V))
                T = [herm(C), herm(-1j * C)]
                F = [dual(A, L) for L in T]
                K = np.array([[hs(a, b) for a in F] for b in T])
                expected = np.zeros((2, 2))
                if 2 * j >= n:
                    c = numerator(n, n - j) / comb(n, n - j)
                    expected = target * (4 * q * c / (c + q / p))
                finite = max(finite, np.max(abs(K - expected)) / q)
    print("sectors", cases, "max error", worst)
    print("finite tests", 5 * cases, "max discrepancy divided by p1", finite)
    assert worst < 3e-12 and finite < 2e-9


def separate():
    # Check the unconditioned loss outputs, deriving both Fock transforms
    # directly from photon-by-photon splitting without sector normalization.
    import numpy as np
    from replies_diffusion import loss
    from replies_tangent import fisher

    for n in range(1, 10):
        occ = [(i, j) for i in range(n + 1) for j in range(n + 1 - i)]
        m = n // 2
        for d in [0.42, 0.5, 0.51, 0.73, 0.96]:
            A, _ = loss(2, n, d)
            V = A[:, :, occ.index((m, n - m))]
            W = A[:, :, occ.index((n, 0))]
            if n % 2 == 0:
                W = (W + A[:, :, occ.index((0, n))]) / sqrt(2)
            P = [comb(n, j) * d**j * (1 - d) ** (n - j) for j in range(n + 1)]
            J = fisher(V, W)[0]
            np.testing.assert_allclose(
                J, np.diag([sum(P[n - m :]), sum(P[m + 1 :])]), atol=1e-10
            )
    print("45 full optical projections OK")


if __name__ == "__main__":
    enclosure()
    if sys.argv[1:] != ["exact"]:
        checks()
        separate()
