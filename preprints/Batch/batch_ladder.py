"""Exact checks for 24 successive near halvings at n=1024.

The ratio is maximized over all pairs that each look fair on 512 bits,
agree on m bits, have identical top mass and have full support.
The finite arguments in the article use only integers and rationals.
Here b is the number of omitted bits, 53 through 77. A power T=2^a
is the intended normalized upper dimension for the expensive law.
"""

from fractions import Fraction as F
from math import comb, lcm
from batch_ceiling import upper, envelope, L, propose, verify
from batch_extrema import n, starts, Y, check_marginals, interpolate
from batch_replay import packet, upper as product_upper, certify_upper
from batch_records import difference
from batch_steps import A

r = F(2, 3)
M = 2**n
low = 53
high = 77
powers = [3**j for j in range(n + 1)]
bins = [comb(n - 1, i - 1) if i else 0 for i in range(n + 1)]
assert all(i * Y[i] == n * bins[i] for i in range(n + 1))


def first(a):
    return next(i for i in range(20) if powers[i] * 2**a >= 2**79)


def end(a, j):
    return a + powers[j].bit_length() - 1


def windows():
    # Store the coefficient of P_i times binom(n-1,i-1). Every
    # division in the vector comparisons below clears exactly.
    common = lcm(*bins[1:79])
    weight = [0] + [common // c for c in bins[1:79]]
    smallest = F(1)
    count = 0
    for b in range(low, high + 1):
        beta = [comb(b - 1, i) for i in range(b)]
        assert all(
            sum((-1) ** i * beta[i] * comb(i, u) for i in range(b)) == 0 for u in range(b - 1)
        )
        for a in range(b, 78):
            s = first(a)
            assert 2 <= s <= 17 and 16 * s * 2**s < 2**a
            w = a - b
            for j in range(s):
                # w_{k,i} <= w_{k+1,i} for k<=j, i>k. Therefore
                # w_{k,i} <= 1 up to j, then <= w_{j+1,i}.
                assert b * j <= n
                J = end(a, j)
                t = J - b + 1
                e = w + (13 * powers[j]).bit_length() - 2
                dmax = F(13 * 2**w, 2)
                assert j + 1 <= t <= e <= J < 79 and e <= t + 2
                assert 2**e <= dmax * powers[j] < 2 ** (e + 1)
                assert dmax < A
                lam = [0] * (J + 1)
                for k in range(j + 1, t + 1):
                    for l, c in enumerate(beta):
                        lam[k + l] += c * bins[k]
                # lam[i]/bins[i] is the coefficient of P_i in the
                # sum of windows starting at j+1,...,t.
                mu = (
                    min(F(lam[i] * 2**i, bins[i] * powers[i]) for i in range(j + 1, e + 1))
                    / dmax
                )
                # Charge a receiver before s by 2^i and a later one
                # by the smaller of its backward and forward prices.
                total = 0
                for i in range(j + 1, J + 1):
                    price = (
                        2**i * powers[J]
                        if i < s
                        else min(2**i * powers[J - j], 2**79 * powers[J - i])
                    )
                    total += lam[i] * weight[i] * price
                cost = F(total * 8 * s, common * powers[J] * 2**a)
                assert 0 < cost * (1 + mu) < mu
                smallest = min(smallest, 1 - cost * (1 + mu) / mu)
                count += 1
    print("Window tests", count, "minimum fractional slack", float(smallest))


def bundle(a, j, i, H):
    # Start k<=j. If j is a second site, undo the remaining weight
    # from j to k only after choosing the course through i. Verify
    # that every k<=j then gets at least one quarter of T.
    T = 2**a
    s = first(a)
    assert 0 <= j < s <= i <= end(a, j) and 61 <= H <= 79
    cut = min(H, i)
    direct = F(2**cut, 3**j)
    assert direct <= T
    if i >= H:
        z = T // direct
        c = 0
    elif 2**i * 3**i <= 2**79 * 3**j:
        # Backward division from H. Remainder at i is < 3^(i-j).
        z, c = divmod((T * 3**i // 2**H) * 2 ** (H - i), 3 ** (i - j))
    else:
        # Forward division. For the last possible jump allow the
        # small absolute rounding tolerance in the statement.
        cap = T - F(2**79, 3**i) if i < a else T
        z = cap // direct
        c = (-z * 3 ** (i - j)) % (2 ** (H - i))
    assert z >= 1 and c >= 0
    head = direct * z
    extra = c * r**i
    total = head + extra
    assert extra <= min(F(2**i, 3**j), F(2**79, 3**i))
    assert head - 2**j >= F(T, 4)
    assert total <= T + F(2**79, 3**low)
    assert (total / r**H).denominator == 1
    # We need the exact residue at j for each k, not a fractional
    # choice of blocks. Rescale head=(2**cut/3**j)*z.
    for k in range(j + 1):
        q, u = divmod(2 ** (cut - j) * z, powers[j - k])
        copies = q * 2 ** (j - k)
        assert copies * 4 * 2**k >= T * powers[k]
        assert copies * 2**k * powers[j - k] + u * 2**j == z * 2**cut
        assert 0 <= u < powers[j - k] and (k < j or u == 0)


def bundles():
    count = 0
    for a in range(low, 78):
        s = first(a)
        for j in range(s):
            for i in range(s, end(a, j) + 1):
                for H in range(61, 80):
                    bundle(a, j, i, H)
                    count += 1
    print("Packet tests before final division to each possible start", count)


def next_cost(h):
    # H -> R_0 -> R_1, skipping R_0 when it coincides with H.
    return 2 ** max(85 - h, 13)


def finish_charges(E):
    assert verify(61, 79, propose(61, 79)) > F(1, 16)
    # In these sums divide mean counts by the normalized dimension.
    B = [2 * x for x in E]
    S = first(low)
    charges = []
    for i in range(61, 352):
        load = F(0)
        if i <= 79:
            # All special starts k<s have at least one copy at k.
            # Ordinary starts s<=k<45 jump to i in 2^(i-k) copies.
            load += next_cost(i) * (
                sum(B[:S]) + sum(B[k] * F(2) ** (k - i) for k in range(45))
            )
        if i >= 79:
            load += 2**13 * sum(B[:45])
            load += 2 ** (13) * sum(B[45 : max(45, i - 65)]) / 2**66
        charges.append(load * L / E[i])
    assert max(charges) < F(1, 2)
    assert 2 * A * sum(E[:78]) < 1
    # All dimensions at and above the smallest scale obey the room
    # test. Above the last tested scale use the original universal cap.
    more = 2**13 * sum(r**i for i in range(79, 352, 7))
    peak = F(2**79, 3**low) + max(next_cost(i) * r**i for i in range(61, 80)) + more
    assert peak + F(1, 2**32) < F(1, 24)
    assert A * r**45 + more < 2**low
    G = 2**358 * 3**315
    for a in range(low, 78):
        T = 2**a
        d = -(-((T + F(1, 24)) * 3**n) // G) * G
        assert T + F(1, 24) <= F(d, 3**n) < T + F(1, 16)
    assert 2 * A * sum(E[:140]) < F(1, 8)
    assert min(E[352:716]) > L * (2**13 + 3**13) * 2**32
    bad = sum(B[i] * r**i for i in range(352, 716)) / L
    tails = F(256, 154**2)
    edge = sum(3 ** (i - 709) * r**i for i in range(710, n + 1))
    middle = sum(r**i for i in range(352, 716))
    left = (A + 2**14) * sum(r**i for i in range(140, 358))
    assert F(8, 7) * (bad + tails) + (edge + middle + left) / 2**low < F(1, 2)
    print(
        "Largest ordinary incoming fraction",
        float(max(charges)),
        "additive extra",
        float(peak),
    )
    return bad + tails, edge + middle


def cheap(E, tail, edge):
    # Common upper cost for each of the 25 tail laws plus the product.
    H = 2**448 * 3**315
    d = -(-product_upper(n, 1, [(Y, 1)]) // H) * H
    certify_upper(n, 1, d, Y, 448, 768)
    D = F(d, 3**n)
    B = [2 * x for x in E]
    Y64 = [F(Y[i], 64 * M) / r**i for i in range(77)]
    # The V_b laws have at most y_i/64 at all sites below 77.
    for i in range(77):
        assert Y64[i] < B[i]
        B[i] = Y64[i]
    # For k=53,54 jump to H. For 55..70 go to R_0.
    # For 71 and later choose the last window ending <=k+36.
    left = [(u, u + 6) for u in range(79, 353, 7)]
    for k in range(71, 358):
        lo, hi = max(pair for pair in left if pair[1] <= k + 36)
        assert hi == 358 or 24 <= lo - k <= hi - k <= 36
    charges = []
    for i in range(61, 352):
        load = F(0)
        if i <= 79:
            load += next_cost(i) * sum(B[k] * F(2) ** (k - i) for k in (53, 54))
        if i >= 79:
            load += 2**13 * sum(B[53:55])
            load += 2**13 * sum(B[k] * F(2) ** (k - 79) for k in range(55, 71))
            load += 2**13 * sum(B[71 : max(71, i - 23)]) / 2**24
        charges.append(load * L / E[i])
    assert max(charges) < 1
    extra = max(next_cost(i) * r**i for i in range(61, 80))
    more = 2**13 * sum(r**i for i in range(79, 352, 7))
    small = sum(F(2**79, 3**k) + extra + more for k in [53, 54])
    small += sum(F(2**85, 3**k) + more for k in range(55, 71))
    small += (2**36 + 2**14) * sum(r**k for k in range(71, 358))
    assert D * tail + edge + small < D / 2
    assert D * min(E[352:716]) / (2 * L) > 2**13 + 3**13
    print(
        "Cheap incoming fraction", float(max(charges)), "left rounding allowance", float(small)
    )
    return D


def tails():
    # Residual on 513 nodes for b=77. Add one further floor y_i/64
    # at a time by a rank-one Lagrange update, preserving every moment.
    nodes = [n] + [i for a in starts for i in (a, a + 1)]
    W = interpolate(nodes, [y * (64 - int(i >= high)) for i, y in enumerate(Y)])
    from math import prod

    den = {i: prod(i - k for k in nodes if i != k) for i in nodes}
    z = difference()
    eta = F(1, 8**n)
    delta = F(1, 2**512)
    for b in reversed(range(low, high + 1)):
        if b < high:
            a = Y[b] * prod(b - i for i in nodes)
            for i in nodes:
                W[i] -= F(a, (b - i) * den[i])
            z = [u - (-1) ** i * ((-2) ** b - (-1) ** b) * comb(i, b) for i, u in enumerate(z)]
        V = [(x + y * int(i >= b)) / 64 for i, (x, y) in enumerate(zip(W, Y))]
        assert not any(V[:b]) and min(W[i] for i in nodes) > 0
        assert all(64 * V[i] == Y[i] for i in range(b, 77))
        assert all(64 * V[i] >= Y[i] for i in range(b, n + 1))
        assert sum(V) == M
        check_marginals(V)
        assert z[:b] == [0] + [1] * (b - 1) and max(map(abs, z)) < 2**463
        signs = z[:]
        for u in range(b - 1):
            signs = [x + y for x, y in zip(signs, signs[1:])]
        assert signs[0] and all(x == -y for x, y in zip(signs, signs[1:]))
        # Strict positivity in the tail by the uniform floor. At 0
        # the shared mass is delta/M, in the gap it is scaled by eta.
        assert delta * (1 - eta) * 2**463 < (1 - delta) / 64
        assert 2**b * eta * sum(Y[i] / r**i for i in range(1, b)) < 1
        assert 2**b * delta * 2 < M
    print(
        "All 25 tail laws, marginal identities, forbidden gaps and first distinct records passed."
    )


def floors(D):
    c = F(packet(n, 256, 1), 3**n)
    assert 3 < c <= D < F(13, 4)
    first_floor = 46575379131627673665959
    for b in reversed(range(low, high + 1)):
        lo = 2**b / D
        hi = (2**b + F(1, 16)) / c
        assert lo <= hi and (hi - lo) * 2 ** (b + 3) < lo
        assert int(hi) == int(lo) == first_floor // (2 ** (77 - b))
        print(n - b, int(lo))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    windows()
    bundles()
    E = envelope(upper())
    cuts, edge = finish_charges(E)
    D = cheap(E, cuts, edge)
    tails()
    floors(D)


if __name__ == "__main__":
    main()
