"""Exact rational bounds on the allowed six-site readout projectors.
No user input, numerical libraries, floating point decisions or data access.
Printed decimal summaries are rounded for display. Use python -B walk_bounds.py.
"""
from fractions import Fraction as Q
from math import factorial
from itertools import combinations
import json
nsite=6
S=list(combinations(range(nsite),3))
A,B=(0,2,4),(1,3,5)
ix,iy=S.index(A),S.index(B)
root3lo,root3hi=Q(1732,1000),Q(17321,10000)


def exact_graph():
    G=[]
    for u in S:
        row=[]
        for v in S:
            diff=sorted(set(u)^set(v))
            row.append({1:21,2:6}.get(diff[1]-diff[0],0) if len(diff)==2 else 0)
        G.append(row)
    assert G==list(map(list,zip(*G)))
    assert max(map(sum,G))<=129
    assert sum(t*t for t in G[iy])==5*21**2
    return G


def exp_row(G,i,t):
    # Entrywise upper bound via pi < 22/7. The graph entries are in tenths of MHz.
    tau=Q(44*t,7*10000)
    r=max(map(sum,G))*tau
    n=20
    assert r<3
    e=Q(3**(n+1),factorial(n+1))/(1-Q(3,n+2))
    rows=[Q(0)]*20
    v=[int(j==i) for j in range(20)]
    for k in range(n+1):
        c=tau**k/factorial(k)
        rows=[p+c*b for p,b in zip(rows,v)]
        v=[sum(a*b for a,b in zip(line,v)) for line in G]
    return [x+e for x in rows]


def survival(t):
    z=Q(44*t*21,7*10000)**2*5
    assert z<1
    return 1-z/2+z*z/24-z**3/720


def encode(x):return ''.join('1' if j in x else '0' for j in range(6))
def check():
    if not __debug__:raise RuntimeError('Assertions required')
    assert root3lo**2<3<root3hi**2
    G=exact_graph()
    ans={}
    for t,bound in [(12,Q('0.0044')),(20,Q('0.022')),(28,Q('0.066'))]:
        X,Y=exp_row(G,ix,t),exp_row(G,iy,t)
        assert X[iy]==Y[ix]<bound
        d=dict(cross_upper=float(X[iy]),cross_threshold=float(bound))
        if t==20:
            vals=[(x+root3hi*y)/2 if j not in (ix,iy) else Q(0) for j,(x,y) in enumerate(zip(X,Y))]
            assert max(vals)<Q('.32')
            p=(1+root3hi*bound)**2/4
            q=(root3hi+bound)**2/4
            assert p<Q('.27') and q<Q('.77') and Q('.32')**2<Q('.27')
            d.update(max_other_amplitude_bound=float(max(vals)),max_other_basis=encode(S[vals.index(max(vals))]),
                     A_squared_upper=float(p),B_squared_upper=float(q))
        else:
            a=(root3lo*survival(t)-bound)/2
            assert a>0 and a*a>(Q('.65') if t==12 else Q('.30'))
            d.update(stay_amplitude_lower=float(survival(t)),B_squared_lower=float(a*a))
        ans[t]=d
    return ans


if __name__=='__main__':
    print(json.dumps(check(),indent=2))
