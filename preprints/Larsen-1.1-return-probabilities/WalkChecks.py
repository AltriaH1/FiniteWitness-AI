"""Exact checks for Hearing a finite random walk on the integers.

Python 3.12, standard library. Assertions must be enabled.
All the checks are finite. The accompanying proofs are uniform in size.
"""
from fractions import Fraction as F
from math import factorial, comb, gcd
from itertools import product
from collections import defaultdict


def conv(a, b):
    c = defaultdict(int)
    for i, x in a.items():
        for k, y in b.items():
            c[i+k] += x*y
    return dict(c)


def returns(law, end):
    p = {0: 1}
    for n in range(1, end+1):
        p = conv(p, law)
        yield p.get(0, 0)


def Lcoeff(law, j):
    # Lagrange inversion for the two inverse log branches.
    a = F(sum(x*i*i for i, x in law.items()), 2)
    assert a > 0 and sum(i*x for i,x in law.items()) == 0
    assert sum(law.values()) == 1
    m = [sum(x*i**k for i, x in law.items()) / (a*factorial(k))
         for k in range(2, 2*j+3)]
    assert m[0] == 1
    # If g = m^b with m[0] = 1 then m*g' = b*g*m'.
    b = -F(2*j+1, 2)
    g = [F(1)]
    for k in range(1, 2*j+1):
        g.append(sum(((b+1)*i-k)*m[i]*g[k-i] for i in range(1, k+1)) / k)
    return g[-1]/a**j


def identify(laws, measure, cutoff):
    result = {law: [] for law in laws}
    blocks = [laws]
    j = 0
    while blocks:
        j += 1
        assert j <= cutoff
        remaining = []
        for block in blocks:
            buckets = defaultdict(list)
            for law in block:
                x = measure(law, j)
                result[law].append(x)
                buckets[x].append(law)
            remaining.extend(b for b in buckets.values() if len(b)>1)
        blocks = remaining
    return result, j


def finite_checks(radius=3, mass=11):
    L = sorted({tuple(F(x, sum(p)) for x in p)
                for p in balanced(radius, mass)})
    at = range(-radius, radius+1)
    w = {z: {i:p for i,p in zip(at,z) if p} for z in L}
    cutoff = comb(4*radius-1, 2)-2
    meas = {z:returns(law, cutoff) for z,law in w.items()}
    cold, j = identify(L, lambda z,t:Lcoeff(w[z],t), cutoff)
    hot, k = identify(L, lambda z,t:next(meas[z]), cutoff)
    def first(u, v):
        return next(i for i,(x,y) in enumerate(zip(u,v),1) if x != y)
    tight, pairs = 0, 0
    for i, z in enumerate(L):
        for zz in L[:i]:
            a = first(cold[z], cold[zz])
            b = first(hot[z], hot[zz])
            n = sum(max(t)-min(t) for t in (w[z],w[zz]))
            gap = comb(n-1, 2)-1-a-b
            assert gap >= 0
            tight += (gap == 0)
            pairs += 1
    assert tight > 0
    print("centered reduced laws, pairs, max K, max j, tight",len(L),pairs,k,j,tight)


def balanced(r, mass):
    # Integer masses on [-r,r], total at most mass. Mean zero fixes +1.
    def weak(n, budget):
        if n == 0:
            yield ()
        else:
            for i in range(budget+1):
                for p in weak(n-1, budget-i):
                    yield (i,)+p
    indices = [i for i in range(-r, r+1) if i != 1]
    for s in weak(2*r, mass):
        x = -sum(j*k for j,k in zip(indices, s))
        if x < 0 or sum(s)+x > mass:
            continue
        row = s[:r+1]+(x,)+s[r+1:]
        if row <= row[::-1] and gcd(*(i-r for i,k in enumerate(row) if k)) == 1:
            yield row


def joint():
    v = {-1:F(8,27), 0:F(12,27), 1:F(6,27), 2:F(1,27)}
    count = 0
    for j, k in product(range(1, 7), range(1, 11)):
        r = 2*j+1
        u = {r-2*i:F((2+(-1)**i)*comb(r,i),4*2**r) for i in range(r+1)}
        u[0] = F(1,2)
        m = r*k
        a,b = (conv(u, {i*m*sgn:x for i,x in v.items()}) for sgn in [1,-1])
        assert all((x == y) == (n < k)
                   for n,(x,y) in enumerate(zip(returns(a,k),returns(b,k)),1))
        for i in range(j+1):
            assert (Lcoeff(a,i) == Lcoeff(b,i)) == (i < j)
        count += 1
    print("prescribed (K,j) pairs verified", count)


def colliding():
    s = {-1:F(2,5),-2:F(1,5),2:F(2,5)}
    w = {0:F(7,16)}
    for a, b in [(3,s),(5,conv(s,s)),(1,conv(s,conv(s,s)))]:
        for i,x in b.items():
            w[i] = w.get(i,0)+a*x/16
    x = conv({0:-1,**s}, conv({0:3,**s},{0:3,**s}))
    assert {i:(p-int(i==0))*16 for i,p in w.items()} == x
    assert Lcoeff(w,0) == 1
    assert sum(1 for k in w if w[k]>0) > 5
    print("imprimitive example with a second critical fiber component",Lcoeff(w,1))


class Q5:
    """Exact real field Q(sqrt(5)), for the second residue computation."""
    __slots__ = ('a','b')
    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)
    @staticmethod
    def lift(x):
        return x if isinstance(x, Q5) else Q5(x)
    def __add__(self, x):
        x = Q5.lift(x)
        return Q5(self.a+x.a, self.b+x.b)
    __radd__ = __add__
    def __neg__(self):
        return Q5(-self.a, -self.b)
    def __sub__(self, x):
        return self + (-x)
    def __rsub__(self, x):
        return (-self) + x
    def __mul__(self, x):
        x = Q5.lift(x)
        return Q5(self.a*x.a+5*self.b*x.b, self.b*x.a+self.a*x.b)
    __rmul__ = __mul__
    def inv(self):
        n = self.a*self.a-5*self.b*self.b
        return Q5(self.a/n, -self.b/n)
    def __truediv__(self, x):
        return self * Q5.lift(x).inv()
    def __rtruediv__(self, x):
        return self.inv()*x
    def __eq__(self, x):
        x = Q5.lift(x)
        return (self.a,self.b) == (x.a,x.b)


def prod(a,b,last):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(last+1)]


def quotient(num,den,last):
    q = []
    for i in range(last+1):
        q.append((num[i]-sum(q[i-l]*den[l] for l in range(1,i+1)))/den[0])
    return q


def shear(e,N):
    # In the t-plane take residues at zero and at the interior pole.
    # Direct computation, without deforming to f(the unit circle).
    if e == 1:
        # Q_1 = xi/t, xi^2 - 3 xi + 1 + t = 0.
        x = [(3-Q5(0,1))/2]
        for i in range(1,N+1):
            x.append(((i == 1)+sum(x[l]*x[i-l] for l in range(1,i))) / Q5(0,1))
        y = [Q5(1)]+[Q5()] * N
        for n in range(1,N+1):
            y = prod(y,x,N)
            yield y[n]
        return
    # s=t-a, s*Q = xi / ((3*xi - xi^2 - 1)/s), xi(a)=lambda.
    x = [(3-Q5(0,1))/2]
    a = (1-e)*x[0]
    for i in range(1,N+1):
        x.append(((i == 1)+e*sum(x[l]*x[i-l] for l in range(1,i))) / (1+2*e-2*e*x[0]))
    x2 = prod(x, x, N)
    den = [3*x[i]-x2[i] for i in range(1,N+1)]
    w = quotient(x,den,N-1)
    # Start with 1/(a+s).
    y = [1/a]
    for i in range(1, N):
        y.append(-y[-1]/a)
    for n in range(1,N+1):
        y = prod(y,w,N-1)
        yield y[n-1]+(-e/(1-e))**n


def exponential(N=24):
    # The independent reference series is 1+z/sqrt(5-6z+z^2).
    a = [1/Q5(0,1)]
    for k in range(N-1):
        a.append(((6*k+3)*a[k]-k*a[k-1])/(5*(k+1)))
    E = (F(0),F(1,10),F(1,3),F(1,2),F(2,3),F(9,10),F(1))
    for e in E:
        assert list(shear(e,N)) == a
    print("exponential-tail family, exact coefficients",len(E)*N)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    colliding()
    exponential()
    finite_checks()
    joint()
