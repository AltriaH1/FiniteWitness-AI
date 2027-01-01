"""Rational checks for section 6 of Spin-order.md, including its correction.

The continuum step is in the text. For i>=1 the square of the B ratio is
bounded by (3i+1)/(3Ki+3u+1), between its value at 1 and its limit.
"""
from fractions import Fraction as R
from math import comb


def B(n):
    return R(comb(2*n,n),4**n)


def C(n):
    return (2*n+1)*B(n)


def target(k):
    return C(k//2)**2/k


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    # Why both endpoints of the rational envelope are needed.
    old=max(B(2)**2,R(4,22))
    witness=(B(12)/B(2))**2
    assert old<witness<R(1,5)
    print("K = 5, u = 2, i = 2. Old cap, attained square, new cap",old,witness,R(1,5))
    # K = 3. E is bounded using the maximum of j=0 and the tail j>=1.
    E2=max(C(2)**2,R(23,7))/3
    assert R(1,3)*E2*(B(2)/B(3))**2 == target(3)**2
    # K>=5, u=1. B(1)^2=1/4 and the other two endpoints are smaller.
    assert max(B(1)**2,R(4,19),R(1,5))==R(1,4)
    assert R(1,4)*R(10,9)**2 < R(5,8)**2
    # K=5 and u=2.
    D2=max(B(2)**2,R(4,22),R(1,5))
    assert D2==R(1,5)
    bound=D2*R(19,15)*R(21,13)
    assert target(5)==R(45,64) and bound<target(5)**2
    print("K = 5, u = 2. Product square <=",bound,"<",target(5)**2)
    # K>=7 and u>=2. Maximize each nonnegative factor separately.
    D2=max(B(2)**2,R(4,28),R(1,7))
    assert D2==R(1,7)
    assert D2*R(4,3)*2<R(5,8)**2
    print("K >= 7, u >= 2. Product square <=",D2*R(4,3)*2,"<",R(5,8)**2)
    print("All four residue classes of estimates checked.")


if __name__=="__main__":
    main()
