"""Rational recurrence test for the optimal phase-drift threshold.
Independent of SymPy. All enclosures and tail bounds are exact.
"""

from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")


def p(x):
    return (4 * x * x + 4 * x - 6) / (5 + 2 * x) ** 2


def q(x):
    return 1 / (5 + 2 * x) ** 2


def box_product(x, y):
    r = [a * b for a in x for b in y]
    return (min(r), max(r))


def step(a, b):
    P = p(a), p(b)
    Q = q(b), q(a)
    assert 0 <= P[0] <= P[1] <= F(1, 6)
    assert 0 <= Q[0] <= Q[1] <= F(1, 48)
    s = [(-2 * P[1], -2 * P[0])]
    total = F(0)
    for i in range(1, 11):
        A = box_product(P, s[-1])
        B = box_product(Q, s[-2]) if i > 1 else (-4 * Q[1], -4 * Q[0])
        s.append((A[0] - B[1], A[1] - B[0]))
        assert max(abs(t) for t in s[-1]) <= F(1, 4) ** i
        total += 4 * i * i * max(s[-1][1] - s[-2][0], F(0))
    print(a, b, "upper bound rounded for display", float(total))
    return total


assert step(F(1), F(131, 100)) < F(1304, 1000)
assert step(F(131, 100), F(81, 50)) < F(1682, 1000)
assert F(4, 6) + F(16, 48) == 1
# At n=11 the term ratio is bounded by 36/121 for all remaining terms.
tail = F(20 * 11**2, 4**11) / (1 - F(36, 121))
assert tail < F(1, 1000)
assert F(1682, 1000) + tail < F(3, 2) * F(8, 7)
print("tail <=", tail, "budget", F(3, 2) * F(8, 7))
print("Both rational intervals passed.")
