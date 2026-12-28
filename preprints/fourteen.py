"""An exact 14-probe certificate and an independent ODE jet check.
Python 3.10+ standard library only.
"""
from itertools import combinations, combinations_with_replacement
from math import gcd, prod
import json

V = [
    (-6, 2, 0),
    (0, 1, -5),
    (-2, -4, -3),
    (5, 0, 4),
    (3, -2, -4),
    (-4, 4, -5),
    (-3, -6, 0),
    (-2, -5, 4),
    (-3, 0, 7),
    (-7, -1, 0),
    (-2, 2, -2),
    (-1, 6, 2),
    (1, -6, -5),
    (-3, -2, 1),
]
MON = list(combinations_with_replacement(range(3), 3))
def require(test, reason):
    if not test:
        raise ValueError(reason)
def row(x):
    return list(x) + [prod(x[i] for i in m) for m in MON]
def det(A):
    """Fraction-free elimination, with every exact division checked."""
    B = [list(r) for r in A]
    n = len(B)
    require(all(len(r) == n for r in B), 'non-square')
    s, d = 1, 1
    for j in range(n-1):
        i = next((i for i in range(j,n) if B[i][j]), None)
        if i is None:
            return 0
        if i != j:
            B[i], B[j] = B[j], B[i]
            s = -s
        a = B[j][j]
        for i in range(j+1,n):
            for k in range(j+1,n):
                new, r = divmod(a*B[i][k]-B[i][j]*B[j][k], d)
                require(r == 0, 'inexact division')
                B[i][k] = new
            B[i][j] = 0
        d = a
    return s * B[-1][-1]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))
def plus(x,y):
    return tuple(a+b for a,b in zip(x,y,strict=True))
def scaled(a,x):
    return tuple(a*v for v in x)
def para(x,y):
    return all(x[i]*y[j] == x[j]*y[i] for i,j in combinations(range(3),2))
def vanish(A):
    """An integral linear-plus-cubic polynomial for 12 specified rows."""
    b = [(-1)**i * det([r[:i]+r[i+1:] for r in A]) for i in range(13)]
    g = gcd(*b)
    require(g > 0, 'dependent rows')
    ans = [(z//g)*6 for z in b]
    require(all(dot(ans,r)==0 for r in A), 'wrong polynomial')
    return ans
def equations(poly,F):
    """Return vector-valued quadratic maps B and C, plus the tangential form."""
    def grad6(x):
        a = [0,0,0]
        for coeff,mon in zip(poly[3:],MON,strict=True):
            require(coeff%6==0, 'gradient division')
            for j,i in enumerate(mon):
                a[i] += (coeff//6)*x[mon[(j+1)%3]]*x[mon[(j+2)%3]]
        return tuple(a)
    def delta(x):
        return dot(poly[:3],x)//2 - dot(F,x)
    def B(x):
        return plus(grad6(x),scaled(-delta(x),x))
    def C(x):
        return plus(grad6(x),scaled(-dot(x,x),F))
    return B,C,delta
def derivative(B,x,y):
    # For a homogeneous quadratic this is the exact directional derivative.
    return plus(B(plus(x,y)),scaled(-1,plus(B(x),B(y))))
def jet(F,B,C,delta,v):
    """Compare Cartesian accelerations and jerks. No use of the obstruction formula."""
    h = 1+dot(v,v)  # 1/alpha^2
    a = plus(F,B(v))
    a2 = plus(scaled(h,F),C(v))  # h * second acceleration
    require(a2 == plus(a,scaled(delta(v),v)), 'acceleration mismatch')
    j = derivative(B,v,a)
    j2 = derivative(C,v,a2)  # second jerk / alpha^3
    residual = plus(j2,scaled(-1,plus(j,scaled(3*delta(v),a))))
    return para(v,residual)
def verify():
    require(len(V)==14 and all(not para(a,b) for a,b in combinations(V,2)), 'rays')
    A = [row(x) for x in V]
    ds = [det(A[:i]+A[i+1:]) for i in range(14)]
    require(all(ds),'deletion failed')
    # The alternating vector of maximal minors is a left null vector.
    for j in range(13):
        require(sum((-1)**i*d*A[i][j] for i,d in enumerate(ds))==0,'cofactor')
    counts = dict(laws=0, matches=0, mismatches=0)
    for i,j in combinations(range(14),2):
        pol = vanish([r for k,r in enumerate(A) if k not in (i,j)])
        for hidden,pivot in [(i,j),(j,i)]:
            require(dot(pol,A[hidden]) and dot(pol,A[pivot]), 'unexpected zero')
            F = V[pivot]
            B,C,delta = equations(pol,F)
            counts['laws'] += 1
            for k,v in enumerate(V):
                ok = jet(F,B,C,delta,v)
                require(ok == (k!=hidden), (i,j,pivot,k))
                counts['matches' if ok else 'mismatches'] += 1
    return dict(velocities=V, triples=MON, omitted_row_determinants=ds, **counts)
if __name__ == '__main__':
    print(json.dumps(verify(),indent=2))
