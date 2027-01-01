"""Check every local Boolean recoding of the three fluorescence images.

Counts and outward bounds use Python integers. A sign for word 000 can be
fixed on each side independently, since both signs disappear in the norm.
Word bits are images 2, 3, 4 in that order, the last image least significant.
"""

import json, sys
from clock_interval import I, PI, trig
from clock_array import read_arrays


def counts(raw, with_loading):
    T = [[[0] * 64 for k in range(14)] for j in range(3)]
    for j in range(3):
        for k in range(14):
            for row in raw[3 * k + j]:

                def word(i):
                    return sum(int(row[u, i]) << (4 - u) for u in (2, 3, 4))

                for i in range(12):
                    if with_loading and not (row[1, i] and row[1, i + 12]):
                        continue
                    T[j][k][8 * word(i) + word(i + 12)] += 1
    return T


def lookup(m):
    return [1] + [1 - 2 * ((m >> b) & 1) for b in range(7)]


def code_bounds(T):
    basis = [trig(2 * k * PI / 7) for k in range(14)]
    cols = [i for i in range(64) if any(r[i] for opt in T for r in opt)]
    freq = [sum(r[i] for opt in T for r in opt) for i in range(64)]
    c1 = [sum(freq[i : i + 8]) for i in range(0, 64, 8)]
    c2 = [sum(freq[i::8]) for i in range(8)]
    # Midpoint on the fixed integer lattice, with total error covered even
    # if all per-cell signs change from one encoding to another.
    coeff = []
    for opt in T:
        for q in range(2):
            row = [sum((h[q] * r[i]) / (7 * sum(r)) for r, h in zip(opt, basis)) for i in cols]
            mid = [(a.l + a.u) // 2 for a in row]
            err = sum(max(a.u - b, b - a.l) for a, b in zip(row, mid))
            coeff.append((mid, err))
    signs = [lookup(m) for m in range(128)]

    def value(m, n):
        z = [I(0), I(0), I(0)]
        weight = [signs[m][i // 8] * signs[n][i % 8] for i in cols]
        terms = []
        for mid, err in coeff:
            x = sum(v * b for v, b in zip(mid, weight))
            terms.append(I(x - err, x + err))
        for j in range(3):
            a, b = terms[2 * j : 2 * j + 2]
            normsq = a * a + b * b
            z[j] = I(max(0, normsq.l), normsq.u).sqrt()
        return sum(z)

    scores = {(i, j): value(i, j) for i in range(128) for j in range(128)}

    def rank(shared):
        s = {p: q for p, q in scores.items() if not shared or p[0] == p[1]}
        mm = max(z.l for z in s.values())
        top = [p for p in s if s[p].u >= mm]
        assert all(
            sum(
                freq[h]
                for h in cols
                if signs[i][h // 8] * signs[j][h % 8]
                != signs[top[0][0]][h // 8] * signs[top[0][1]][h % 8]
            )
            == 0
            for i, j in top
        )
        runner = max((z.u, p) for p, z in s.items() if p not in top)[1]
        champion = s[top[0]]
        assert champion.l > s[runner].u
        return dict(
            tests=len(s),
            top=top,
            peak=champion.report(),
            runner=runner,
            second=s[runner].report(),
            gap=(champion - s[runner]).report(),
            final_among_top=(85, 85) in top,
        )

    return dict(
        first=c1,
        second=c2,
        occupied_cells=len(cols),
        same=rank(True),
        independent=rank(False),
        images=[scores[p].report() for p in [(120, 120), (102, 102), (85, 85)]],
    )


def check(path=None):
    raw = read_arrays(path)[0]
    a, b = [code_bounds(counts(raw, ok)) for ok in (True, False)]
    assert a["independent"]["top"] == [(21, 21), (21, 85), (85, 21), (85, 85)]
    assert a["first"][7] == a["second"][7] == 0
    assert b["same"]["final_among_top"] and not b["independent"]["final_among_top"]
    return dict(loaded=a, all_slots=b)


if __name__ == "__main__":
    print(json.dumps(check(sys.argv[1] if len(sys.argv) > 1 else None), indent=2))
