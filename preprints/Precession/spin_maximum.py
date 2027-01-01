"""Independent exact checks for Spin-maximum.md. Standard library only.

Computes the sign projector from all x outcomes by Krawtchouk sums.
Checks a positive definite matrix by integer elimination for every
nontrivial off-target case through N=64. No numerical eigensolver.
The all-spin result uses the inequalities proved in the text.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb

eta=F(999,1000)


@lru_cache(None)
def B(s):return F(comb(2*s,s),4**s) if s>=0 else F(0)


def C(s):return (2*s+1)*B(s)


def scalar():
    rows=[
        (F(1,2),2*B(3),(C(1)**2/C(4))**2),
        (F(1,2),2*B(5),(C(2)*C(1)/C(7))**2),
        (F(3,8),2*B(3),C(1)**2/3),
        (F(3,8),2*B(5),C(2)**2/5),
        (F(1,2),2*B(7),C(3)**2/7),
        (F(1,2),2*B(9),F(5,8))]
    tests=[(t*t,w,R2)for t,w,R2 in rows]+[(F(3,4),F(7,8),F(1))]
    for tsq,w,Rsq in tests:
        xx=eta**2*Rsq
        assert xx>w and (xx-w)**2>(1-w)**2*tsq*xx
    assert F(5,16)*F(22,7)<eta**2
    assert F(4,3)<eta**2*C(1)**2
    assert B(5)/B(2)==F(21,32)
    for j in range(200):
        a,b=F(j),F(j+1)
        q=B(j+1)**2/B(j)**2
        assert (a+F(1,4))/(b+F(1,4))<q<=(a+F(1,3))/(b+F(1,3))
        r=C(j+1)**2/C(j)**2
        assert (b+F(4,5))/(a+F(4,5))<=r<(b+F(3,4))/(a+F(3,4))
    print('Six centered comparisons, one exceptional comparison and auxiliary constants pass')


def kraw(N,x,r):
    return sum((-1)**i*comb(r,i)*comb(N-r,x-i)
               for i in range(max(0,x+r-N),min(x,r)+1))


def sign(N):
    # Sxy = Zxy / (2**N * sqrt(bx*by))
    b=[comb(N,k)for k in range(N+1)]
    g=[[(1 if 2*r<N else -1 if 2*r>N else 0)*b[r],*[kraw(N,x,r)for x in range(N+1)]]for r in range(N+1)]
    Z=[[sum(t[0]*t[x+1]*t[y+1]for t in g) for y in range(N+1)]for x in range(N+1)]
    for x in range(N+1):
        for y in range(N+1):
            if (x-y)%2==0:
                assert Z[x][y]==0
            elif N%2 and x%2==0:
                i,h,m=x//2,(N-y)//2,N//2
                p=B(i)*C(m-i)*B(h)*C(m-h)
                assert (Z[x][y]*(y-x))**2==p*4**N*b[x]*b[y]
                assert Z[x][y]*(y-x)*(-1)**(i+y//2)>0
    return b,Z


def positive(A):
    # Bareiss elimination. All leading principal minors must be positive.
    n=len(A)
    old=1
    for i in range(n):
        pivot=A[i][i]
        assert pivot>0
        for j in range(i+1,n):
            for k in range(i+1,n):
                v,r=divmod(A[j][k]*pivot-A[j][i]*A[i][k],old)
                assert r==0
                A[j][k]=v
        old=pivot


def positions(N,K,r):
    s=K//2
    u=((r*(s+1)+s)%K)-s
    v=(((N-r)*(s+1)+s)%K)-s
    l=(N-2*u-2*v-K)//(2*K)
    assert (2*l+1)*K+2*u+2*v==N
    x=[2*u+2*i*K for i in range(l+1)]
    y=[N-2*v-2*h*K for h in range(l+1)]
    assert sorted(z for z in x+y if 0<=z<=N)==list(range(r,N+1,K))
    for i,X in enumerate(x):
        for h,Y in enumerate(y):
            if X<0 or Y>N:continue
            assert (Y-X)==K*(2*l+1-2*i-2*h)
            for a,b,j,z in [(u,v,i,X),(v,u,h,N-Y)]:
                scale=B(K*j+a)*C(K*(l-j)+s+b)/(B(j)*C(l-j))
                assert scale*B(j)*C(l-j)==B(z//2)*C((N-z)//2)


def check(limit=64):
    scalar()
    pairs=blocks=0
    for N in range(limit+1):
        b,Z=sign(N)
        for K in range(3,limit+1,2):
            pairs+=1
            s=K//2
            if K>N:continue
            lam=eta*B(s)
            p,q=lam.numerator,lam.denominator
            for r in range(K):
                L=range(r,N+1,K)
                if N%2:positions(N,K,r)
                if N==K:
                    if r==0:
                        assert Z[0][K]==2**K*(-1)**s*B(s)
                    else:assert len(L)==1
                    continue
                if len(L)==1:continue
                A=[[(2**N*p*b[x]if x==y else -q*Z[x][y])for y in L]for x in L]
                positive(A)
                blocks+=1
    print('N = 0 to',limit,'K odd = 3 to',limit,'pairs',pairs,'off-target blocks',blocks,'PASS')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()
