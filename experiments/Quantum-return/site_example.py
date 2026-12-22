"""Why homogeneous control errors in Methods.md cannot just be relabelled
as site-dependent errors. Rational enclosures, no experimental data.
"""
from fractions import Fraction as Q
from math import isqrt, factorial
from itertools import combinations

def certify(fields,jumps):
    # Signed onsite and hopping frequencies, in hundredths of MHz.
    assert all(760<=(-1)**(i+1)*x<=840 for i,x in enumerate(fields))
    assert all(-210<=x<=-190 for x in jumps)
    states=[set(q) for q in combinations(range(6),3)]
    a,b,k=(states.index(u) for u in ({0,2,4},{1,3,5},{0,3,4}))
    def entry(x,y):
        if x==y:return sum(fields[i] for i in x)
        s=x^y
        if len(s)==2 and max(s)==min(s)+1:return jumps[min(s)]
        return 0
    M=[[entry(x,y) for y in states] for x in states]
    norm=max(sum(map(abs,r)) for r in M)
    assert norm<=3570
    n=42
    v=[int(i==k) for i in range(20)]
    powers=[]
    for j in range(n+1):
        powers.append((v[a],v[b]))
        v=[sum(x*y for x,y in zip(r,v)) for r in M]
    # pi within 1e-18 (Machin's formula), sqrt(3) within 1e-18.
    pi=Q(3141592653589793238,10**18)
    rt=Q(1732050807568877293,10**18)
    def atan(a,n):
        return sum(Q((-1)**j,(2*j+1)*a**(2*j+1)) for j in range(n))
    e=Q(1,10**18)
    assert pi<16*atan(5,18)-4*atan(239,7)<=16*atan(5,19)-4*atan(239,6)<pi+e
    assert rt**2<3<(rt+e)**2
    def square(t):
        f=Q(2*t,100000)*pi
        # Operator-norm Taylor error for imaginary-time factor -i,
        # phase Lipschitz bound, then error in the target coefficient.
        q=(f*norm)**(n+1)/factorial(n+1)+Q(2*t,100000)*e*norm+e/2
        assert q<Q(1,10**16)
        z=[Q(0),Q(0)]
        for j,(x,y) in enumerate(powers):
            z[j%2]+=(-1)**(j//2)*(x+y*rt)*f**j/(2*factorial(j))
        p=sum(x**2 for x in z)
        # The true amplitude has modulus at most 1.
        return p-3*q,p+3*q
    lo,mid,hi=[square(t) for t in [12,20,28]]
    assert all(0<x<y<1 for x,y in [lo,mid,hi])
    assert mid[0]**2>Q(9,4)**2*lo[1]*hi[1]
    R=(float(mid[0]**2/(lo[1]*hi[1])))**.5
    return dict(ratio=R,probabilities=[float(x[0]) for x in (lo,mid,hi)])

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    print(certify((-802,810,-837,840,-771,765),(-209,-203,-191,-207,-209)))
