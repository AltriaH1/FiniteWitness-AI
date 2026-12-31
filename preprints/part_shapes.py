"""Cubic bipartite square components. No graph library required.
The only unbounded connected shapes (ladders) are truncated by square count.
"""
from itertools import combinations
from functools import lru_cache
from collections import Counter
from part_small import codegrees


def block(name):
    """Return left row bit masks, number of columns and square count."""
    if name == 't':
        return (7,7), 3, 3
    if name == 'T':
        return (3,3,3), 2, 3
    if name == 'D':
        return (7,7,3), 3, 5
    if name == 'Q':
        return (14,13,11,7), 4, 6
    if name == 'u':
        return (14,13,11), 4, 3
    if name == 'U':
        return (6,5,3,7), 3, 3
    if name == 'V':
        return (12,13,11,7), 4, 4
    k = int(name[1:])
    n = k+1 if name[0]=='p' else k
    return tuple(sum(1<<j for j in range(n) if abs(i-j)<=1 or
                     (n==k and abs(i-j)==n-1)) for i in range(n)), n, k


def put(shapes, R):
    out = []
    col = 0
    for name in shapes:
        rows, width, _ = block(name)
        out.extend(m << col for m in rows)
        col += width
    if col > R or len(out) > R:
        return None
    return tuple(out + [0]*(R-len(out)))


@lru_cache(None)
def parts(s, R):
    names = ['V','u','U']+['p'+str(j) for j in range(1,s+1)]
    names += ['c'+str(j) for j in range(5,s+1)]
    info = [block(n) for n in names]

    def visit(i, left, x, y):
        if not left:
            yield ()
            return
        for r in range(i, len(info)):
            rows, w, count = info[r]
            if count <= left and len(rows) <= x and w <= y:
                for tail in visit(r, left-count, x-len(rows), y-w):
                    yield (names[r],)+tail
    return list(visit(0,s,R,R))


def shapes(R, p, s):
    for cnt in range(p//2+1):  # transposition exchanges the two twin orientations
        for l in parts(s,R):
            names = ('t',)*cnt + ('T',)*(p-cnt) + l
            rows = put(names,R)
            if rows is not None:
                yield names, rows


def fill(initial, budget):
    """Fill ports without creating a new square, leaving <= budget unfilled
    ports per side. A new square would increase some codegree from >=1.
    """
    n = len(initial)
    rows = list(initial)
    need = [3-s.bit_count() for s in rows]
    room = [3-sum(m>>i&1 for m in rows) for i in range(n)]
    assert min([3]+room+need) >= 0
    todo = sorted([i for i in range(n) if need[i]], key=lambda i:need[i])

    def visit(i, spare):
        if i == len(todo):
            return tuple(rows)
        u = todo[i]
        old, k = rows[u], need[u]
        forbidden = old
        for v, m in enumerate(rows):
            if u != v and m & old:
                forbidden |= m
        possible = sorted((j for j in range(n) if room[j] and not forbidden>>j&1),
                          key=lambda j:(-room[j], j))
        for lost in range(max(0, k-len(possible)), min(spare,k)+1):
            for taken in combinations(possible, k-lost):
                add = sum(1<<j for j in taken)
                if any((m & add).bit_count() >= 2 for m in rows):
                    continue
                rows[u] = old | add
                for j in taken:
                    room[j] -= 1
                sol = visit(i+1, spare-lost)
                if sol is not None:
                    return sol
                for j in taken:
                    room[j] += 1
                rows[u] = old
        return None
    return visit(0,budget)


def attach(rows, number):
    """Fill all remaining ports using D chains. If closed, add a separate ring."""
    n = len(rows)
    left = [i for i,m in enumerate(rows) for _ in range(3-m.bit_count())]
    right = [i for i in range(n) for _ in range(3-sum(m>>i&1 for m in rows))]
    assert number >= len(left) == len(right) and (left or number != 1)
    out = list(rows)
    for _ in range(number):
        j = len(out)
        out.extend([7<<j,7<<j,3<<j])
        left.append(j+2)
        right.append(j+2)
    if len(left) == number:
        right = right[1:]+right[:1]
        for i,j in zip(left,right):
            out[i] |= 1<<j
    else:
        starts = len(left)-number
        for i in range(starts):
            seq = [i] + list(range(i+starts, len(left), starts)) + [i]
            for u,v in zip(seq,seq[1:]):
                out[left[u]] |= 1<<right[v]
    return tuple(out)


def check(rows, N, S, T, U=0):
    assert len(rows)==N and all(m.bit_count()==3 and m < 1<<N for m in rows)
    assert all(sum(m>>i&1 for m in rows)==3 for i in range(N))
    assert codegrees(rows)==(S,T,U), (rows, N, S, T, U, codegrees(rows))


def regions(e,j,w):
    """List the new t values at successive cutoffs a<=k.
    Below a finite threshold t is stored exactly. The last entry means a tail.
    """
    cap = max(0,w-j-3*e)
    # Every candidate starts by t <= b + max(2,3R).
    bound = 10 + 3*w + 12*cap
    all_t = set(range(bound+1))
    present = set()
    for a in range((w-j-3*e)//2+1):
        old = set(present)
        for b in range(min(6*a+j,w-2*a-j-3*e)+1):
            R = w+4*a+3*b
            assert b + max(2,3*R) < bound
            target = all_t - present
            if not any(t>=b for t in target):
                break
            for names, rows in shapes(R, 2*b+e, 6*a+j-b):
                slots = 3*R-sum(m.bit_count() for m in rows)
                choices = sorted(t for t in all_t-present if t>=b)
                if not choices:
                    break
                if slots == 0:
                    options = [t for t in choices if t-b != 1]
                    if options:
                        verify = attach(rows,options[0]-b)
                        t = options[0]
                        check(verify,w+4*a+3*t,6*a+5*t+3*e+j,2*t+e)
                        present.update(options)
                    continue
                for t in choices:
                    d = t-b
                    assert d <= bound
                    ans = fill(rows,d)
                    if ans is not None:
                        if d==1 and sum(m.bit_count() for m in ans)==3*R:
                            # Omit the last newly added edge; it is on no square.
                            z = list(ans)
                            i = next(i for i in range(R) if rows[i] != z[i])
                            extra = z[i] ^ rows[i]
                            z[i] ^= extra & -extra
                            ans = tuple(z)
                        check(attach(ans,d),w+4*a+3*t,6*a+5*t+3*e+j,2*t+e)
                        present.update(range(t,bound+1))
                        break
        if present != old:
            new = sorted(present-old)
            assert max(new)==bound or max(new)<bound-1
            start = prev = new[0]
            for x in new[1:]+[bound+9]:
                if x != prev+1:
                    yield a,start,prev if prev < bound else None
                    start = x
                prev = x
        if present == all_t:
            return


if __name__=='__main__':
    for e in range(2):
        for j in range(6):
            for w in range(j+3*e,9):
                print(e,j,w,list(regions(e,j,w)),flush=True)
