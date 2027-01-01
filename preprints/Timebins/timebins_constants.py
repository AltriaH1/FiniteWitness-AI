"""Exact bounds for the two-time-bin comparison. Standard library only.
Delta is a bound on the mean photon count of each station in each bin.
All assertions below use exact rational arithmetic. No signal data.
"""

from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")
d = Q(1, 2000)
# p <= d, z <= delta, 0 <= h <= 1.
# omega_N <= delta^N since (1-p)^4 <= (1-p^2 u)^2.
# h'=(1-p)^2(1+p u)/(1-p u)^3.
hp = Q(501, 500)
assert (1 + d) / (1 - d) <= hp
# R_N=(N+2)p^2/(1-p^2u)-N*p/(1-pu), negative for N>=1.
assert 3 * d / (1 - d * d) < 1
assert 1 / (1 - d) < 2
assert 2 * d * d / (1 - d * d) < d
# Factor multiplying the crossed minor. 0 <= x1 <= 2 through N=3.
low = -6 * d
high = 6 * d + 2 * hp
assert low >= -Q(1, 100) and high <= Q(202, 100)
# |2 h'+h(2 R_N-s_y-s_t)| <= 2.1
assert 2 * hp + 2 * 6 * d + Q(2, 100) <= Q(21, 10)
assert 2 * (1 - d) ** 2 - 2 * 6 * d - Q(404, 100) >= -Q(21, 10)
cross = Q(21, 10) ** 2 * (1 + 8 * d)
assert cross < Q(9, 2)


# P=sum_j x_j h^j. Use (dP/dh)^2/P <= x1^2 + sum_{j>=2} j^2 x_j.
# In the maximally mixed k,l sector E x_j = C(k,j) C(l,j)/(j+1).
def fourth():
    total = Q(0)
    for k in range(5):
        l = 4 - k
        dim = (k + 1) * (l + 1)
        sq1 = Q((k * l) ** 2, 2)  # x1^2 <= k*l*x1
        high2 = Q(4 * comb(k, 2) * comb(l, 2), 3)
        total += dim * (sq1 + high2)
    assert total == 156
    return total


# Cross term R_N*h'*P' is nonpositive. Remainder R_N^2*P.
n4 = hp * hp * fourth() + 35 * (8 * d) ** 2 * 2**4


# For N>=5, P<=2^N, x1<=N^2/4 and j<=N/2.
# D_N=C(N+3,3). Successive D_N ratios at most 3/2. Each summand
# grows by at most max((6/5)^4, 2*(6/5)^2) before D_N and d.
def bound(N):
    return comb(N + 3, 3) * (
        (2 * N * d) ** 2 * 2**N + hp**2 * (Q(N**4, 16) + Q(N**2, 4) * 2**N)
    )


r = Q(3, 2) * max(Q(6, 5) ** 4, 2 * Q(6, 5) ** 2)
assert r < 5
rest = d * bound(5) / (1 - 5 * d)
assert n4 + rest < 165
assert cross + n4 + rest < 170
print("Uniform two-bin bounds, 0 < delta <= 1/2000 and 0 <= u < 1")
print("Excess coefficients divided by delta^4. Floats for display only.")
for label, x in [
    ("crossed minor", cross),
    ("four-photon sector", n4),
    ("higher", rest),
    ("total", cross + n4 + rest),
]:
    print(label, x, float(x))
# omega_3 / delta^3 >= (1-delta)^10 and h'^2 >= (1-delta)^4.
# Tetrahedral improvement C_t(h) has minimum 5/39,
# the time-Hadamard splitter has minimum 2/21, both at h=1.
# The interpolation identities and monotonicity are checked elsewhere.
for label, c, b in [("tetrahedron", Q(5, 39), Q(1, 8)), ("splitter", Q(2, 21), Q(1, 11))]:
    assert c * (1 - d) ** 14 > b > 170 * d
    print(
        label,
        c * (1 - d) ** 14 > b,
        "lower:",
        b,
        "separate upper:",
        170 * d,
        "in units delta^3",
    )
# Full counting differs from the low reference by at most 165*delta^4.
# Reference F0 exactly at zero squared visibility.
print("Ordinary count information at u=0 and delta=1/2000:", 2 * d * d / (1 + d) ** 2)
