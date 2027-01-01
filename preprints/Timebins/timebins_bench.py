"""Two-source, two-setting bench prediction. No acquired or simulated observations.
All probabilities below are calculated by propagating the optical state.
Requires timebins_optics.py, NumPy and SymPy. Run with assertions enabled.
"""

from pathlib import Path
import sys, os

for name in ("MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from math import sqrt, exp
from timebins_optics import ket, near, tet, adj, basis, amp, state, kernel, scalars, raybasis
import numpy as np
import sympy as S

if not __debug__:
    raise RuntimeError("Enable assertions")


def exact():
    c = 1 / S.sqrt(3)
    s, h = S.symbols("s h", positive=True)
    r = 1 / (2 * c * (1 + c) ** 2)
    assert (
        S.simplify(
            r * (c * c * (1 + 2 * c) + (1 + 2 * c + 3 * c * c) * s * s - s**4)
            - s
            - r * (1 - s) * (s - c) ** 2 * (s + 1 + 2 * c)
        )
        == 0
    )
    v = h / (1 + h)
    A = 1 / (1 - v * v)
    T = A / 3 + S.Rational(1, 2) / (1 - 3 * v * v / 4)
    C = 2 * A / 3
    rel = (1 + 2 * h - h * h / 2) / (4 * (1 + 2 * h + h * h / 4))
    assert S.cancel(T / C - 1 - rel) == 0
    assert S.simplify(rel.subs(h, 1) - S.Rational(5, 26)) == 0
    assert S.simplify(rel.subs(h, 0) - S.Rational(1, 4)) == 0
    assert S.cancel(S.diff(rel, h) + 6 * h * (h + 1) / (h * h + 8 * h + 4) ** 2) == 0
    for u, goal in [(0, 0), (6 - 3 * S.sqrt(3), S.Rational(2, 5))]:
        h = 4 * u / (3 - u) ** 2 if u else S.Rational(0)
        assert S.simplify(h / (1 + h) - goal) == 0
    assert (
        S.simplify(4 * S.Rational(1, 3) * (S.Rational(1, 4) + 3 * c / 4) - (1 + S.sqrt(3)) / 3)
        == 0
    )


I = np.eye(2)


def optical_table():
    # Each of seven projective bases for the single photon gives two rows.
    # Fix the positive output (index 0) by the labeled port or port-pair.
    W = tet()
    K = amp(W, 2)
    pairs = list(basis(4, 2))

    def pointer(nums):
        return adj(np.linalg.eigh(sum(n * ket(w.conj()) for n, w in zip(nums, W)))[1])[[1, 0]]

    settings = [pointer([2 * int(i == j) for j in range(4)]) for i in range(4)]
    settings.extend(pointer([int(k in [0, i]) for k in range(4)]) for i in range(1, 4))
    B = np.vstack(settings) / sqrt(7)
    near(adj(B) @ B, I)
    table = []
    for i, (pair, row) in enumerate(zip(pairs, K)):
        desired = pointer(pair)
        options = []
        for j, Z in enumerate(settings):
            T = np.abs(desired @ adj(Z)) ** 2
            if T[0].max() > 1 - 1e-9:
                options.append((j, T[0].argmax()))
        assert len(options) == 1
        j, high = options[0]
        table.append((pair, j, high))
    return K, B, table


def sector(u, d=0.5, verbose=False):
    # Generate every possible two-at-A and one-at-B record, including mismatches.
    K, B, table = optical_table()
    rho, L = state(2, 2, 1, d, u)
    near(rho, kernel(2, 2, 1, d, u))
    z, h, hp, w, R = scalars(2, 3, d, u)
    v = h / (1 + h)
    T = np.kron(K, B)
    mass = rho.trace().real
    near(mass, 6 * w * (1 + h))
    dp = L.trace().real
    near(adj(T) @ T, np.eye(6))

    def probs(M):
        p = np.diag(M @ rho @ adj(M)).real / mass
        der = (np.diag(M @ L @ adj(M)).real - p * dp) / mass
        near(p.sum(), 1)
        near(der.sum(), 0)
        return p, der

    p, der = probs(T)
    pc, dc = probs(np.eye(6))
    q = np.array([1, -1, 0, 0, -1, 1])
    near(pc, (1 + v * q) / 6)
    near(dc, q * hp / (6 * (1 + h) ** 2))
    prob = 0
    pairs = []
    ders = []
    for i, (pair, j, high) in enumerate(table):
        index = np.array([i * 14 + 2 * j + high, i * 14 + 2 * j + 1 - high])
        # Exactly one matched axis for each first record.
        near(p[index].sum() * 7, p[i * 14 : (i + 1) * 14].sum())
        radial = 1 if 2 in pair else sqrt(3) / 2
        score = radial * np.array([1, -1])
        rowmass = 1 / 12 if 2 in pair else 1 / 9
        near(7 * p[index], rowmass * (1 + v * score) / 2)
        near(7 * der[index], rowmass * score * hp / (2 * (1 + h) ** 2))
        prob += p[index].sum()
        pairs.extend(p[index] * 7)
        ders.extend(der[index] * 7)
    near(prob, 1 / 7)
    pairs, ders = np.array(pairs), np.array(ders)
    condFI = lambda X, Y: sum(Y**2 / X)
    rel = condFI(pairs, ders) / condFI(pc, dc) - 1
    near(rel, (1 + 2 * h - h * h / 2) / (4 * (1 + 2 * h + h * h / 4)))
    if verbose:
        print("u, v, sector mass, conditional improvement", u, v, mass, rel)
    return mass, pc, pairs


def planning():
    n = 24000
    m0, c0, t0 = sector(0, verbose=True)
    m1, c1, t1 = sector(6 - 3 * sqrt(3), verbose=True)
    count = 0.5 + 0.25 * sum(abs(c1 - c0))
    tet = 0.5 + 0.25 * sum(abs(t1 - t0))
    near(count, 0.5 + 1 / 15)
    near(tet, 0.5 + (1 + sqrt(3)) / 30)
    gap = tet - count
    print("conditional accuracy", count, tet, "difference", gap)
    expected = (n / 2) * (1 / m0 + 1 / m1)
    print("mean exposures with no cap", expected, 7 * expected)
    # Independent optical blocks. Stop per source and receiver. A shortfall is inconclusive.
    mean = min(m0, m1) * 300000
    caploss = 4 * exp(-((mean - n / 2) ** 2) / (2 * mean))
    print("Chernoff bound for any shortfall", caploss)
    assert caploss < 2e-22
    cutoff = 270 / n
    size = exp(-n * cutoff**2)
    miss = exp(-n * (gap - cutoff) ** 2)
    print("Hoeffding false positive and miss bounds", size, miss)
    assert size < 0.048 and miss + caploss < 0.016
    # Additional exact rational check avoiding exp and sqrt rounding in these guarantees.
    from fractions import Fraction as F
    from math import factorial

    def lower(q):
        return sum(q**k / factorial(k) for k in range(30))

    assert lower(F(270 * 270, n)) > F(1000, 48)
    root = F(173205, 100000)
    assert root**2 < 3
    assert lower(n * ((root - 1) / 30 - F(270, n)) ** 2) > F(10000, 159)
    assert F(32, 729) > F(4389, 100000)
    assert F(2, 10**22) + F(159, 10000) < F(16, 1000)


if __name__ == "__main__":
    exact()
    print("A port counts, B axis 0 to 6, positive q output 0 or 1")
    for q in optical_table()[2]:
        print(q)
    planning()
    for d in [0.001, 0.1, 0.5, 1, 3]:
        for u in np.linspace(0, 0.999, 11):
            sector(u, d)
    print(
        "57 evaluations across all 140 raw optical patterns and six counting patterns passed"
    )
