"""Mode count, finite receivers and an amplifier comparison.
Use 'exact' for the standard-library-only rational comparisons.
For optical checks run beside replies_diffusion.py and replies_tangent.py.
"""

import os, sys

for name in ("MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

from fractions import Fraction as Q
from math import comb, sqrt, ceil
from functools import lru_cache

if not __debug__:
    raise RuntimeError("enable assertions")


def certificate(n, M, u, v, scale=10**24):
    # Lower bound by rounding each dimension correction down and using
    # exact binomial numerators. No tail truncation.
    assert M >= 2 and 0 < u < v
    k = n // 2 + 1
    a = comb(n, k) * u**k * (v - u) ** (n - k)
    A = comb(M + k - 1, k)
    C = comb(M + n - k - 1, n - k)
    h = 0
    for j in range(k, n + 1):
        h += a * ((A - C) ** 2 * scale // (A * A))
        a = a * (n - j) * u // ((j + 1) * (v - u))
        A = A * (M + j) // (j + 1)
        C = C * (n - j) // (M + n - j - 1)
    return Q(h, scale * v**n)


def reference():
    n = 464
    q = sum(comb(n, j) * 51**j * 49 ** (n - j) for j in range(232, n + 1))
    r = q - comb(n, 232) * 51**232 * 49**232
    z = Q(1025634, 1000000)
    W = Q(3, 8) * ((3 - 1 / z) * q + (3 - z) * r) / 100**n
    u = Q(1, 60000)
    gain = u / 2 * (W / ((1 + u) * (1 + 2 * u)) - 1)
    assert gain > Q(448, 10**12)
    print("464 photon evaluation receiver", float(gain))
    assert n * 512 == 237568
    for n, M, d, e, den, num in [
        (31, 8, 13, 20, 30, 1670),
        (101, 8, 13, 20, 18, 5000),
        (2001, 100, 51, 100, 120, 102),
        (5001, 200, 51, 100, 22, 3190),
    ]:
        T = certificate(n, M, d, e)
        u = Q(1, den)
        gain = u / 2 * (Q(3, 2) * T / ((1 + u) * (1 + 2 * u)) - 1)
        assert gain > Q(num, 10**6)
        print("finite lower bound", n, M, float(T), float(gain))
    for n in range(1, 20):
        for M in range(2, 7):
            true = sum(
                Q(comb(n, j) * 3**j * 2 ** (n - j), 5**n)
                * (1 - Q(comb(n - j + M - 1, n - j), comb(j + M - 1, j))) ** 2
                for j in range(n // 2 + 1, n + 1)
            )
            assert 0 <= true - certificate(n, M, 3, 5) < Q(1, 10**24)
    print("95 finite sum checks OK")


def odds():
    # Two-rail nested-code additive overhead, auxiliary note.
    for q in [2, 4, 8]:
        R = Q(51, 49)
        cost = ceil(4 * (q + 1) / (q * q + 1 - q * (R + 1 / R)))
        n = 34573 + 2 * cost
        print("nested-code proof at b=0.0001", q, n, n * q)
        assert cost == {2: 13, 4: 3, 8: 1}[q]
    assert Q(12, 1) / (5 - 2 * (Q(27, 23) + Q(23, 27))) == Q(7452, 589)

    # For a full-column-rank random field matrix, enumerate projections
    # by the rank of the surviving j rows.
    def inj(b, a, q):
        p = 1
        for i in range(a):
            p *= q**b - q**i
        return p

    @lru_cache(None)
    def profile(q, n):
        k = (n + 1) // 2
        total = inj(n, k, q)
        out = []
        for j in range(n + 1):
            nums = den = 0
            for r in range(max(0, k - n + j), min(j, k) + 1):
                number = (
                    inj(j, r, q)
                    * inj(k, r, q)
                    // inj(r, r, q)
                    * q ** (r * (n - j))
                    * inj(n - j, k - r, q)
                )
                den += number
                nums += number * (q**r - 1)
            assert den == total
            out.append(Q(nums, total * (q**k - 1)))
            if j >= k:
                assert 1 - out[-1] <= Q(1, q ** (j - k + 1))
        for j in range(n + 1):
            assert out[j] + out[n - j] == 1
        return out

    checks = 0
    for q in [2, 4, 8]:
        for m in range(1, 17):
            n = 2 * m + 1
            z = profile(q, n)
            for delta in [Q(51, 100), Q(27, 50), Q(3, 5), Q(3, 4)]:
                R = delta / (1 - delta)
                if R >= q:
                    continue
                p = [comb(n, j) * delta**j * (1 - delta) ** (n - j) for j in range(n + 1)]
                loss = sum((p[n - j] - p[j]) * (1 - z[n - j] + z[j]) for j in range(m + 1))
                upper = 2 * p[m] * (R - 1) * (q + 1) / (q * q + 1 - q * (R + 1 / R))
                assert 0 <= loss <= upper
                earlier = sum(
                    comb(n - 2, j) * delta**j * (1 - delta) ** (n - 2 - j)
                    for j in range(m, n - 1)
                )
                assert 2 * (sum(p[m + 1 :]) - earlier) == 2 * p[m] * (R - 1) / (
                    4 - Q(2, m + 1)
                )
                checks += 1
    print(checks, "rank-averaged comparisons OK")


def amplifier():
    # Compare the Choi blocks of erased light plus an amplifier with
    # the retained pure loss contribution. Truncation on the output only.
    import numpy as np
    from replies_tangent import adj

    floor = 0
    for size in (2, 4, 7):
        for delta in [0.5001, 0.51, 0.55, 0.65, 0.8, 0.95]:
            g = delta / (1 - delta)
            out = 3 * size

            def split(d, t):
                K = np.zeros((size, size))
                for i in range(t, size):
                    K[i - t, i] = sqrt(comb(i, t) * d ** (i - t) * (1 - d) ** t)
                return K

            def add(t):
                K = np.zeros((out, size))
                for i in range(min(size, out - t)):
                    K[i + t, i] = sqrt(comb(i + t, t) * (1 - 1 / g) ** t / g ** (i + 1))
                return K

            def choi(ops):
                Z = np.asarray([a.ravel() for a in ops])
                return adj(Z) @ Z

            C = choi(add(t) @ split(1 - delta, s) for t in range(out) for s in range(size))
            D = choi(np.pad(split(delta, s), [(0, out - size), (0, 0)]) for s in range(size))
            floor = min(floor, np.linalg.eigvalsh(C - D / g**2)[0])
    print("18 cut Choi matrices for amplifier dominance, min", floor)
    assert floor > -1e-11


def haar():
    import numpy as np
    from replies_diffusion import loss
    from replies_tangent import adj

    rng = np.random.default_rng(901572)
    total = 0
    for M, n in [(2, 2), (2, 6), (3, 3), (3, 4), (4, 2)]:
        L, counts = loss(M, n, 0.5)
        all_inputs = L[:, :, counts == n]
        D = all_inputs.shape[2]
        d = 2
        for j in range(n + 1):
            S = all_inputs[counts == j][:, counts == n - j, :] / sqrt(comb(n, j) / 2**n)
            a, b, _ = S.shape
            assert a == comb(j + M - 1, j) and b == comb(n - j + M - 1, n - j)
            np.testing.assert_allclose(
                np.einsum("abe,cbe->ac", S, S), D / a * np.eye(a), atol=1e-11
            )
            np.testing.assert_allclose(
                np.einsum("abe,ace->bc", S, S), D / b * np.eye(b), atol=1e-11
            )
            np.testing.assert_allclose(
                adj(S.reshape(-1, D)) @ S.reshape(-1, D), np.eye(D), atol=1e-11
            )
            errors = []
            for run in range(100):
                V, R = np.linalg.qr(rng.normal(size=(D, d)) + 1j * rng.normal(size=(D, d)))
                V = V @ np.diag(np.sign(np.diag(R).real))
                A = S @ V
                mat = A.reshape(a, b * d)
                rho = adj(mat) @ mat / d
                gap = rho - np.eye(b * d) / (b * d)
                errors.append(float(np.linalg.norm(gap) ** 2))
                if a > b:
                    B = A[:, :, 0]
                    U = np.linalg.svd(B, full_matrices=False)[0]
                    P = U @ adj(U)
                    rest = np.eye(D) - np.outer(V[:, 0], V[:, 0].conj())
                    false = np.trace(P @ np.einsum("abi,ik,cbk->ac", S, rest, S)) / (D - 1)
                    assert abs(false - (D * b / a - 1) / (D - 1)) < 1e-10
                    assert false.real <= b / a + 1e-12
                total += 1
            diag = D / (D + 1) * (1 / a + 1 / b)
            off = (D / a - diag) / (D - 1)
            predicted = (diag - 1 / b + (d - 1) * off) / d
            assert predicted <= 2 / a + 1.0e-10
            delta = abs(np.mean(errors) - predicted)
            assert delta <= 7 * np.std(errors) / 10 + 1e-11
    print(total, "Haar tests, flat marginals, conditional readout and second moments OK")


if __name__ == "__main__":
    reference()
    odds()
    if sys.argv[1:] != ["exact"]:
        amplifier()
        haar()
