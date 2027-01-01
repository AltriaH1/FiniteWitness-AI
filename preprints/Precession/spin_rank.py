"""Exact certificates for the uniform precession runner-up theorem.

Uses rational arithmetic only. Inputs s=1..47 are individual cases,
and index 48 represents the complete infinite tail via analytic envelopes.
"""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
import csv
import sys


@lru_cache(None)
def B(j):
    return F(comb(2*j,j),4**j)


def C(j):
    return (2*j+1)*B(j)


def peak_above(e,d,x):
    # Is the positive root of r^2-(e-d)r/2-ed=0 greater than sqrt(x)?
    assert e>d>0 and x>0
    gap=x-e*d
    if gap<=0:return True
    v=4*gap*gap-x*(e-d)**2
    assert v!=0
    return v<0


def peak_interval(e,d,precision=10**12):
    lo,hi=0,precision*2
    assert not peak_above(e,d,F(hi,precision)**2)
    while lo+1<hi:
        mid=(lo+hi)//2
        # Special exact roots, e.g. K=5, may be on the grid.
        q=F(mid,precision)
        v=q*q-(e-d)*q/2-e*d
        if not v:return q,q
        if v<0:lo=mid
        else:hi=mid
    return F(lo,precision),F(hi,precision)


def small(a,b,c,d,t2,X):
    # Squared singular value of diag(sqrt(a),sqrt(b)) U
    # diag(sqrt(c),sqrt(d)), tested against X. U_00^2 <= t2.
    assert a>=b>=0 and c>=d>=0 and 0<=t2<=1
    return min(X-a*d,X-b*c)>0 and (X-a*d)*(X-b*c)>X*(a-b)*(c-d)*t2


def definite(H):
    pivots=[]
    while H:
        t=H[0][0]
        assert t>0
        pivots.append(t)
        H=[[a-b[0]*c/t for a,c in zip(b[1:],H[0][1:])]for b in H[1:]]
    return min(pivots)


def center(K,l,X):
    s=K//2
    I=range(l+1)
    v=[B(K*i)*C(K*(l-i)+s)for i in I]
    Y=[[F(1,2*l+1-2*i-2*j)for j in I]for i in I]
    M=[[(K*X/v[i]if i==j else 0)-sum(Y[i][h]*v[h]*Y[j][h] for h in I)
        for j in I]for i in I]
    return definite(M)


def threshold(s):
    K=2*s+1
    r=C(s)**2/K
    if s>=48:
        # In the tail e < 2/sqrt(3) < 1.15471 and d <= 2B_97.
        E=F(115471,100000)
        assert 3*E*E>4 and not peak_above(E,2*B(97),F(1,2))
        return F(5,16),'all','all','adjacent'
    e=C(3*s+1)/C(1)/C(s)
    d=2*B(K)
    lo,hi=peak_interval(e,d)
    adj=F(K+2,2*K+2)
    first=peak_above(e,d,adj)
    assert first==(s<=43)
    if s==1:
        assert e==F(35,32)and d==F(5,8)
        assert lo>F(95,100)
    else:assert max(hi**2,adj)<F(92,100)**2
    if first:
        assert lo**2>adj
    else:assert hi**2<adj
    return r*max(lo**2,adj),lo,hi,'triple'if first else 'adjacent'


def checks(s):
    K=2*s+1
    X,lo,hi,who=threshold(s)
    w=2*B(K)
    r=2*B(s+1)
    v=B(3*s+2)/B(2)
    A,H=F(107,100),F(116,100)
    assert A*A>F(8,7)and H*H>F(4,3)
    # Both shifts positive. Both negative. Opposite nonzero signs.
    assert max(A/2,H*w)**2<X
    assert r*r<X
    assert H*r*max(F(1,2),w)<X
    # One positive, one zero. Raise a or c as necessary.
    assert small(max(F(1,2),w),w,max(A,H*w),H*w,F(1,4),X)
    # One negative, one zero. Split off l=1 (a single surviving row).
    assert r*(3+w)/4<X
    assert small(r,v,F(1),w,F(5,32),X)
    # Centered blocks with l>=2. Stop once all larger sizes follow.
    j=2
    while not small(F(1),w,F(1),w,B(j)**2,X):
        assert j<11 and s<48
        center(K,j,X)
        j+=1
    return [s if s<48 else '>=48',K if s<48 else '>=97',who,str(lo),str(hi),str(X),j]


def main(save):
    table=[checks(s)for s in range(1,49)]
    print('Checks complete. Tail starts at K=97.')
    print('Small centered matrices tested:',sum(row[-1]-2 for row in table))
    print('Largest centered matrix dimension:',max(row[-1] for row in table))
    print('K=87,89 winners:',table[42][2],table[43][2])
    if save:
        with open('Spin-rank.csv','w',encoding='utf8',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('s K second R3_lo R3_hi X first_l_covered_by_overlap'.split())
            w.writerows(table)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main('--save'in sys.argv)
