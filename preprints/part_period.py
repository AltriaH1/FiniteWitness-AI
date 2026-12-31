"""An exact rational series at bipartite deficiency three. Python 3.10+.
Verify finite witnesses and the numerator. With --fresh enumerate all
matrices needed for exclusions, without using part_shapes.py. The table
files are used only for cross-checks or fast mode.
"""
import csv
from itertools import combinations
import json
from pathlib import Path
import sys
from part_small import codegrees, columns

DATA = Path(__file__).resolve().parent
TABLE = [
    'dd cc d8 f8 f8 f8 fc ff ff',
    '00 ee dc ee fe fe fe ff',
    '00 cc fe fe fe ff ff',
    '00 cc fe ff ff ff',
    'ee ee ff ff ff',
    'dd ee ff ff',
    'cc cc cc fc fc fe',
    '00 ee fe fe fe',
    '00 ee fe ff',
    'ff ff ff',
    'ee ff',
    'cc',
]
# Low nibble k=0, high nibble k>=1. Bits t=0,1,2,>=3, low first.
NUMERATOR = [1,-1,0,-1,1,2,3,7,3,8,-1,-2,-5,-4,0,-2,0,1,1,1]
CONSTANTS = [432,255,472,459,336,391,432,363,472,351,336,499]


def cells(top=8):
    for e in range(2):
        for j in range(6):
            for w in range(j+3*e,top+1):
                yield e,j,w


def mask(e,j,w):
    i = w-j-3*e
    return 0 if i<0 else 255 if w>=9 else int(TABLE[6*e+j].split()[i],16)


def accepts(e,j,w,k,t):
    return mask(e,j,w) >> (4*int(k>0)+min(t,3)) & 1


def flags(e,j,w):
    """Disjoint rectangles k >= a, lo <= t <= hi. None means no upper limit."""
    for a in (0,1):
        start = None
        for t in range(5):
            new = t < 4 and accepts(e,j,w,a,t) and (not a or not accepts(e,j,w,0,t))
            if new and start is None:
                start = t
            if not new and start is not None:
                yield a,start,t-1 if t<4 else None
                start = None


def spare(rows):
    """An edge on no square."""
    for i,r in enumerate(rows):
        m = r
        for j,s in enumerate(rows):
            if i!=j and (r&s).bit_count() >= 2:
                m &= ~s
        if m:
            return True
    return False


def positive():
    seeds = json.loads((DATA/'Partitions-seeds.json').read_text('ascii'))
    expected = {}
    for e,j,w in cells(15):
        rect = list(flags(e,j,w))
        for k in range(3):
            for t in range(6):
                assert accepts(e,j,w,k,t) == sum(k>=a and t>=lo and (hi is None or t<=hi)
                                                    for a,lo,hi in rect)
        for a,lo,hi in rect:
            for t in range(lo,(hi if hi is not None else lo)+1):
                expected[e,j,w,a,t] = hi is None
    for e,j,w,k,t,rows in seeds:
        n = w+3*t+4*k
        assert len(rows)==n
        assert all(type(m) is int and 0<=m<1<<n and m.bit_count()==3 for m in rows)
        assert all(sum((m>>i)&1 for m in rows)==3 for i in range(n))
        # Count the three types directly by pairs of rows and columns.
        assert codegrees(rows)==(6*k+j+5*t+3*e,2*t+e,0)
        if expected.pop((e,j,w,k,t)):
            assert spare(rows)
    assert not expected
    print(len(seeds), 'cubic witnesses verified')


def negative(fresh):
    available = {0:{(0,0,0)},1:set(),2:set()}
    for n in range(3,12):
        available[n] = set()
    with (DATA/'Partitions-vertices.csv').open(encoding='ascii') as f:
        for row in list(csv.reader(f))[1:]:
            n,s,t,u = map(int,row)
            available[n].add((s,t,u))
    if fresh:
        for n in range(3,12):
            direct = {codegrees(r) for r in columns(n)}
            assert direct == available[n]
            available[n] = direct
            print(n,len(direct),'distinct triples',flush=True)
        # The only remaining exclusion on 12 per part has twins.
        # Transpose to put a twin pair in the rows, and put that pair first.
        ct = 0
        available[12] = set()
        for r in columns(12, twins_first=True):
            ct += 1
            available[12].add(codegrees(r))
        assert ct==56564 and len(available[12])==82
        print(ct, 'order-12 matrices checked with initial twin pair')
    else:
        available[12] = set()
        print('Using saved small-order triples. Run --fresh to prove the exclusions.')
    empty = set()
    for e,j,w in cells():
        if not mask(e,j,w):
            # Local obstruction in the paper, checked by 3 x 3 submatrices.
            assert w==j+3*e
            empty.add((e,j))
            m,n = w-2*e,w-3*e
            assert 0<=n<=m<=3
            for code in range(1<<(n*m)):
                mat = tuple(code>>(i*n)&((1<<n)-1) for i in range(m))
                col = tuple(sum((r>>i&1)<<a for a,r in enumerate(mat)) for i in range(n))
                if any(x.bit_count()==3 and y.count(x)>1 for y in (mat,col) for x in y):
                    continue
                assert sum((x&y).bit_count()==2 for x,y in combinations(mat,2)) < j
            continue
        # Remove all cube components. This decreases k only, preserving w.
        # The square bound leaves at most floor((w-j-3e)/2) values beyond zero.
        assert accepts(e,j,w,0,3) and accepts(e,j,w,1,3)
        for a in range((w-j-3*e)//2+1):
            for t in range(3):
                if accepts(e,j,w,a,t):
                    continue
                n = w+3*t+4*a
                triple = (6*a+j+5*t+3*e,2*t+e,0)
                assert n<=11 or (n,triple)==(12,(14,3,0))
                assert triple not in available[n], (e,j,w,a,t)
    assert len(empty)==5


def count(N):
    if N < 9:
        return (1,0,0,1,1,2,6,13,20)[N]
    r = 4*N**3+13*N**2-(114+8*(N%3))*N-CONSTANTS[N%12]
    assert r>=0 and r%72==0
    return r//72


def series():
    # A fourth variable U adds arbitrary K33 components, independent of k,t.
    a = [0]*64
    a[9] = 12
    for e,j,w in cells():
        for p,lo,hi in flags(e,j,w):
            for x,y in [(lo,1)]+([] if hi is None else [(hi+1,-1)]):
                i = w+4*p+3*x
                a[i] += y
                a[i+1] -= y
    assert a == NUMERATOR+[0]*(len(a)-len(NUMERATOR))
    # Check the closed form by multiplying it by the exact denominator.
    # Beyond degree 19 the convolution is cubic on every residue class.
    b = list(map(count,range(80)))
    for lag in (1,4,3,3):
        for i in reversed(range(lag,len(b))):
            b[i] -= b[i-lag]
    assert b == NUMERATOR+[0]*(len(b)-len(NUMERATOR))
    print('exact series and cubic formula agree')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    positive()
    negative('--fresh' in sys.argv)
    series()
    print('N = 1000:',count(1000))
