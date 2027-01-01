"""Enclosures for optimal bilateral-chain scores at two fixed angles.
Proof by commutators and exact positivity. Standard library only.
"""
from fractions import Fraction as F
from math import factorial
from spin_three_upper import series,unitbox,positive


def edge(x,lo,hi,d=32):
    # A direct commutator calculation for the infinite chain. Every link
    # is 1 in twice the generator A. [A,S] crosses exactly one edge.
    p={(-1,0):-2,(0,-1):-2}
    t={(i,i):F(1 if i>=0 else -1)for i in range(-d,d)}
    for n in range(2,d+1):
        q={}
        for (i,j),u in p.items():
            for s in (1,-1):
                for k in ((i+s,j),(i,j+s)):
                    q[k]=q.get(k,0)+s*u
        p={k:u for k,u in q.items()if u}
        if n%2==0:
            for k,u in p.items():
                t[k]=t.get(k,F(0))+2*(x/2)**n*u/factorial(n)
    radius=2*(2*x)**(d+2)/factorial(d+2)
    other,e=series(x,d)
    assert e==radius
    assert all(v[0]==t.get(k,0)for k,v in other.items())
    assert all(v==other.get(k,[0])[0]for k,v in t.items())
    assert all(t[j,i]==u and -d<=i<d and (i-j)%2==0 for (i,j),u in t.items())
    def test(h,r,remove=None):
        I=[i for i in range(-d+r,d,2)if i!=remove]
        A=unitbox([[(h if i==j else 0)-t.get((i,j),0)for j in I]for i in I])
        return positive(A)
    a=F(lo,10**14)
    b=F(hi,10**14)
    assert b-a==F(1,10**14)
    # Failure of strict positivity gives an eigenvalue at or above
    # the lower threshold. The extra radius makes the final bound strict.
    assert not test(6*a-3+2*radius,1)
    assert all(test(6*b-3-radius,r)for r in (0,1))
    # Delete one site. Interlacing puts the rest of the spectrum below .67.
    h=6*F(67,100)-3-radius
    assert h>1 and test(h,0) and test(h,1,-1)
    print('x',x,'score in',f'({float(a):.14f}, {float(b):.14f})','next score < .67')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    edge(F(43,20),74314884422354,74314884422355)
    edge(F(215123,100000),74314895118613,74314895118614)
