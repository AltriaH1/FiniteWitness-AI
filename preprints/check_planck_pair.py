"""Two different surfaces, five temperatures each, exactly equal readings.

Run with Python 3.10+. No files or dependencies. All decisions use integers.
Let z in (0,1) and T_j=-1/((33-j) log z). At frequency a, the occupation
is z^k/(1-z^k), k=a(33-j). Include the constant row to require equal area.

For each test we bracket a singular matrix by opposite determinant signs.
Each of the ten 9x9 minors of the first nine rows stays positive on the
entire bracket. At a singularity their alternating signs give a null vector
by cofactor expansion. Splitting this vector by parity yields two strictly
positive mixtures on disjoint supports. Temperatures and weights printed
below are illustrative and rounded. No general positivity theorem is needed.
"""
from math import factorial,log

S=10**228


def ceil(a,b):
    return -((-a)//b)


def occupation(lo,hi,k):
    a=b=S
    while k:
        if k%2:a,b=a*lo//S,ceil(b*hi,S)
        k//=2
        lo,hi=lo*lo//S,ceil(hi*hi,S)
    assert 0<a<=b and 2*b<S
    return S*a//(S-a),ceil(S*b,S-b)


def matrix(freq,lo,hi):
    return [[occupation(lo,hi,a*j)if a else (S,S)
             for j in range(33,23,-1)] for a in freq]


def determinant(box):
    # Fraction-free elimination at the lower corner, in units of S^n.
    n=len(box)
    A=[[l for l,h in row]for row in box]
    old=1
    for j in range(n-1):
        assert A[j][j]
        for i in range(j+1,n):
            for k in range(j+1,n):
                num=A[j][j]*A[i][k]-A[i][j]*A[j][k]
                A[i][k],rem=divmod(num,old)
                assert rem==0
        old=A[j][j]
    # Each cofactor on the interval box is bounded by (n-1)! S^(n-1).
    err=sum(h-l for row in box for l,h in row)*factorial(n-1)*S**(n-1)
    assert abs(A[-1][-1])>err
    return A[-1][-1]


def demonstrate(freq,left,right):
    lo=S*left//(left+1)
    hi=ceil(S*right,right+1)
    sg=lambda z:determinant(matrix(freq,z,z))>0
    assert sg(lo) and not sg(hi)
    for _ in range(380):
        mid=(lo+hi)//2
        if sg(mid):lo=mid
        else:hi=mid
    assert sg(lo) and not sg(hi) and 0<(hi-lo)*10**114<S
    block=matrix(freq[:-1],lo,hi)
    w=[determinant([r[:j]+r[j+1:]for r in block])for j in range(10)]
    assert min(w)>0
    norm=max(sum(w[::2]),sum(w[1::2]))
    print("Certified. Frequencies",freq,"(0 means total area)")
    print("z in",lo,hi,"in units of 10^-228")
    for j,x in enumerate(w):
        print("I " if j%2==0 else "II",f"T={-1/((33-j)*log(lo/S)):.8f}   w={x/norm:.10f}")


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Run with assertions enabled")
    demonstrate(list(range(5,15)),38,42)
    demonstrate([0]+list(range(24,33)),92,122)
