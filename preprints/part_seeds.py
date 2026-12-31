"""Builder only. Recreate the short list of positive witnesses for part_period.py.
The witnesses can be checked without trusting this file or the shape search.
"""
import json
from pathlib import Path
from part_shapes import shapes, fill, attach, check
from part_period import spare, flags, cells


def find(e,j,w,k,t,extend):
    for a in range(min(k,(w-j-3*e)//2)+1):
        for b in range(min(t,6*a+j,w-2*a-j-3*e)+1):
            R = w+4*a+3*b
            for names, rows in shapes(R, 2*b+e, 6*a+j-b):
                slots = 3*R - sum(m.bit_count() for m in rows)
                if not slots and (t-b==1 or (not (t-b) and extend)):
                    continue
                v = fill(rows,t-b)
                if v is None:
                    continue
                if t-b==1 and sum(m.bit_count() for m in v)==3*R:
                    trial = list(v)
                    i = next(i for i in range(R) if rows[i] != trial[i])
                    extra = trial[i]^rows[i]
                    trial[i] ^= extra & -extra
                    v = tuple(trial)
                v = attach(v,t-b)
                for _ in range(k-a):
                    r = len(v)
                    v += tuple(x<<r for x in (14,13,11,7))
                check(v,w+4*k+3*t,5*t+3*e+6*k+j,2*t+e)
                if not extend or spare(v):
                    return v
    raise ValueError((e,j,w,k,t,extend))


if __name__=='__main__':
    out = []
    for e,j,w in cells(15):
        for a,lo,hi in flags(e,j,w):
            for t in range(lo,(hi if hi is not None else lo)+1):
                v = find(e,j,w,a,t,hi is None)
                out.append([e,j,w,a,t,list(v)])
        if w==15:
            print(e,j,len(out),flush=True)
    Path('Partitions-seeds.json').write_bytes((json.dumps(out,separators=(',',':'))+'\n').encode())
