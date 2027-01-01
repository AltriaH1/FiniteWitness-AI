"""Check the real, complex and finite-group designs for the six-path test.

Python 3.10+, standard library, assertions enabled. No search for a best
quantum operation is used. This checks the finite identities in Probe-designs.md.
"""

import sys, csv
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path

C = (
    (0, -1, 1, 1, 1, -1),
    (-1, 0, -1, -1, 1, -1),
    (1, -1, 0, -1, 1, 1),
    (1, -1, -1, 0, -1, -1),
    (1, 1, 1, -1, 0, -1),
    (-1, -1, 1, -1, -1, 0),
)
PRECISE = (0, 1, 3, 4, 9, 5)
BAD_TEN = (0, 1, 2, 8, 6, 4)
N = range(6)
I0 = (0, 1, 2, 3)
J2 = (1, 0, 3, 4)
J4 = (1, 0, 4, 5)


def perms():
    for q in permutations(N):
        s = (1,) + tuple(C[0][i] * C[q[0]][q[i]] for i in range(1, 6))
        if all(C[q[i]][q[j]] == s[i] * s[j] * C[i][j] for i, j in combinations(N, 2)):
            yield q


def prod_sign(t):
    i, j, k = t
    return C[i][j] * C[i][k] * C[j][k]


def wrong(e):
    return sum(prod_sign(i) != prod_sign(j) for i, j in (zip(*z) for z in combinations(e, 3)))


def classes(group):
    for n in [2, 3, 4]:
        assert len({tuple(sorted(q[:n])) for q in group}) == ({2: 15, 3: 10, 4: 15}[n])
    assert len({(q[0], q[2]) for q in group}) == 30
    assert len({tuple(sorted(q[i] for i in [0, 1, 2, 4])) for q in group}) == 15
    sizes = Counter()
    orbits = {}
    # Rows and columns can be relabeled independently in the two-level calculation.
    for j in (I0, J2, J4):
        k = wrong(tuple(zip(I0, j)))
        orbit = {
            tuple(sorted((q[i], v[u]) for i, u in zip(I0, j))) for q in group for v in group
        }
        assert all(wrong(e) == k for e in orbit)
        orbits[k] = orbit
    for i in combinations(N, 4):
        for j in permutations(N, 4):
            e = tuple(zip(i, j))
            m = wrong(e)
            assert e in orbits[m]
            sizes[m] += 1
    assert sum(sizes.values()) == 5400 and set(sizes) == {0, 2, 4}
    print("ordered four-point matches up to simultaneous reordering", sorted(sizes.items()))


def even():
    # The first sign is fixed, so the functions are on the 32 sign rays.
    words = list(product((1, -1), repeat=5))
    signs = [(1, *v) for v in words]
    functions = [i for k in range(0, 7, 2) for i in combinations(N, k)]
    from math import prod

    def char(w, T):
        return prod(w[k] for k in T)

    for i, a in enumerate(functions):
        for j, b in enumerate(functions):
            assert sum(char(w, a) * char(w, b) for w in signs) == 32 * (i == j)
    for parity in [1, -1]:
        S = [s for s in signs if prod(s) == parity]
        assert len(S) == 16
        assert all(sum(char(w, T) for w in S) == 0 for T in functions if len(T) in (2, 4))
    # Check the trace formula for the Gram of the constant and pair characters.
    delta = Counter(
        tuple(sorted(set(x) ^ set(y))) for x in functions[:16] for y in functions[:16]
    )
    assert delta.pop(()) == 16 and len(delta) == 30
    assert all(count == (10 if len(t) == 2 else 6) for t, count in delta.items())
    assert sum(delta.values()) == 240 and (16 * 225 + 240) * 15 == 256 * 225
    # Explicit F_2^4 implementation and the 15 unordered differences.
    a = [0, 1, 2, 4, 8, 15]
    masks = [tuple((-1) ** ((x & t).bit_count()) for x in a) for t in range(16)]
    assert set(masks) == set(s for s in signs if prod(s) == 1)
    assert {x ^ y for x, y in combinations(a, 2)} == set(range(1, 16))
    # A direct leakage bound on all complex covariance matrices certifies m>=11.
    # 30 sqrt(5) < 70 = 900/(10-1) - 30.
    assert 30**2 * 5 < 70**2 and (30 + 70) * 9 == 900
    print("sign rays", len(signs), "Walsh basis", len(functions), "coset settings", len(masks))


def cyclic():
    rows = [
        [
            "difference",
            "output_rows_zero_based",
            "input_columns_zero_based",
            "sign_product",
            "largest_eigenvalue",
        ]
    ]
    triples = set()
    for d in range(1, 11):
        pairs = [(i, j) for i, j in permutations(N, 2) if (PRECISE[j] - PRECISE[i]) % 11 == d]
        i, j = zip(*pairs)
        assert len(i) == len(set(j)) == 3
        assert prod_sign(i) == -1
        s = [1, -C[i[0]][i[1]], -C[i[0]][i[2]]]
        assert all(
            C[x][y] == (x == y) - s[a] * s[b] for a, x in enumerate(i) for b, y in enumerate(i)
        )
        rows.append([str(d), "-".join(map(str, i)), "-".join(map(str, j)), "-1", "1"])
        triples.add(i)
    assert triples == {i for i in combinations(N, 3) if prod_sign(i) < 0}
    print("Z/11 negative row triples", len(triples))
    return rows


def differences(shape):
    # Mixed-radix labels with the first coordinate changing fastest.
    def sub(x, y):
        out = 0
        p = 1
        for r in shape:
            out += p * ((x // p - y // p) % r)
            p *= r
        return out

    from math import prod

    return [[sub(i, j) for j in range(prod(shape))] for i in range(prod(shape))]


def survives(a, sub):
    groups = defaultdict(list)
    for i, j in permutations(N, 2):
        groups[sub[a[j]][a[i]]].append((i, j))
    return all(not wrong(e) for e in groups.values() if len(e) >= 4)


def abelian(group):
    rows = [
        [
            "group",
            "injections_after_translation",
            "survive_four_point_test",
            "equivalent_to_excluded_ten_seed",
            "remain",
        ]
    ]
    for shape in [(6,), (7,), (8,), (4, 2), (2, 2, 2), (9,), (3, 3), (10,)]:
        sub = differences(shape)
        total = 0
        left = set()
        for t in permutations(range(1, len(sub)), 5):
            total += 1
            a = (0, *t)
            if survives(a, sub):
                left.add(a)
        equiv = set()
        if shape == (10,):
            for q in group:
                for r in [1, 3, 7, 9]:
                    equiv.add(tuple((r * (BAD_TEN[i] - BAD_TEN[q[0]])) % 10 for i in q))
            assert left == equiv
        assert len(left) == {(9,): 120, (3, 3): 2400, (10,): 120}.get(shape, 0)
        rows.append(
            [
                "x".join("Z" + str(v) for v in shape),
                str(total),
                str(len(left)),
                str(len(equiv)),
                str(len(left - equiv)),
            ]
        )
        assert total == comb(len(sub) - 1, 5) * 120
    print(
        "abelian labels",
        sum(int(z[1]) for z in rows[1:]),
        "unresolved at order nine",
        sum(int(z[-1]) for z in rows[1:]),
    )
    return rows


def table(name, rows):
    path = Path(__file__).with_name(name)
    if "--save" in sys.argv:
        with path.open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(rows)
    with path.open("r", encoding="utf-8", newline="") as f:
        assert list(csv.reader(f)) == rows


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    group = list(perms())
    assert len(group) == 60
    assert all(sum(C[i][k] * C[k][j] for k in N) == 5 * (i == j) for i in N for j in N)
    classes(group)
    even()
    table("Probe-eleven.csv", cyclic())
    table("Probe-groups.csv", abelian(group))
