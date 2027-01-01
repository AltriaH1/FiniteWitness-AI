"""Certified intervals for optimal harmonic-oscillator precession scores.

Only Python standard library integers. The trial vectors can be replaced
by ANY real numbers. Every tail is charged via the orthogonal Hermite
sign operator. See the paper for the dual comparison and the assumptions.
Run from the directory containing Spin-trials.csv. No network.
"""
import csv
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
import sys

BITS=114
Q=1<<BITS


class I:
    __slots__=('l','r')
    def __init__(self,l,r=None):
        assert type(l)is int and (r is None or type(r)is int)
        self.l=l
        self.r=l if r is None else r
        assert self.l<=self.r

    def __add__(x,y):
        if type(y)is int:return I(x.l+y*Q,x.r+y*Q)
        return I(x.l+y.l,x.r+y.r)

    __radd__=__add__

    def __neg__(x):return I(-x.r,-x.l)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return -x+y

    def __mul__(x,y):
        if type(y)is int:
            return I(x.l*y,x.r*y)if y>=0 else I(x.r*y,x.l*y)
        v=(x.l*y.l,x.l*y.r,x.r*y.l,x.r*y.r)
        return I(min(v)//Q,-(-max(v)//Q))

    __rmul__=__mul__

    def reciprocal(x):
        assert x.l>0
        return I(Q*Q//x.r,-((-Q*Q)//x.l))

    def __truediv__(x,y):
        if type(y)is int:
            assert y>0
            return I(x.l//y,-(-x.r//y))
        return x*y.reciprocal()

    def __rtruediv__(x,y):return x.reciprocal()*y

    def sq(x):return x*x
    def mid(x):return (x.l+x.r)//2

    def show(x,places=16):
        def show(n):return str(n//10**places)+'.'+str(n%10**places).zfill(places)
        assert x.l>=0
        return '['+show(x.l*10**places//Q)+', '+show(-(-x.r*10**places//Q))+']'


def rat(x):
    a=F(x)*Q
    return I(a//1,-(-a//1))


def ataninv(n):
    s=F(0)
    for k in range(201):
        v=F((-1)**k,(2*k+1)*n**(2*k+1))
        if abs(v)*Q<1:return I(rat(min(s,s+v)).l,rat(max(s,s+v)).r)
        s+=v
    raise ArithmeticError()


def constants(K):
    pi=16*ataninv(5)-4*ataninv(239)
    assert 3*Q<pi.l and 7*pi.r<22*Q
    a=isqrt(K*Q*Q)
    return 2/pi,I(a,a+1)


def data(K,m,M):
    # B_r is central binomial / 4^r. Only keep one entry per step.
    s=K//2
    maximum=max(K*(m+1),K*M+s)
    b=I(Q)
    lower=[]
    aa=[]
    cc=[]
    for i in range(maximum+1):
        if i:b=b*(2*i-1)/(2*i)
        if i<=max(m+1,M):lower.append(b)
        if i%K==0 and i//K<=m+1:aa.append(b/lower[i//K])
        if i%K==s and i//K<=M:
            cc.append((b*(2*i+1))/(lower[i//K]*(2*(i//K)+1)))
    assert len(aa)==m+2 and len(cc)==M+1
    return lower,aa,cc


def weights(K,t,A,cc,p):
    mu=((2*rat(p)-1)*K).sq()
    b=mu/t
    assert (cc[0]/t).r<=b.l and b.r<Q
    w=1/(mu-1)
    G=[I(0)]+[x/(b-x)-w for x in A[1:]]
    alpha=[1-x/t for x in cc]
    V=[x/(1+w*x)for x in alpha]
    assert G[-1].l>0 and V[-1].l>0
    return G,V,(1-b)/(1+w*(1-b))


def cauchy(c,first,step,count,kernel):
    # For input integers c_i/Q and kernel floor(Q/(2z+1)),
    # enclose sum_i (c_i/Q)/(2(first+step*i)+1).
    assert step in (-1,1)
    if step==-1:
        c=c[::-1]
        first-=len(c)-1
    assert 0<=first and first+len(c)<=len(kernel)
    a=sum(x*y for x,y in zip(c,kernel[first:first+len(c)]))
    return I((a-count)//Q,-(-(a+count)//Q))


def test(K,m,M,low,high,x0):
    assert K%2 and K>=3 and m>0 and M>m
    assert len(x0)==m and F(low)<F(high)
    k,t=constants(K)
    B,A,cc=data(K,m,M)
    G,V,chi=weights(K,t,A,cc,low)
    T,S,psi=weights(K,t,A,cc,high)
    # X_i = sqrt(B_i) x_i, with X_0 set to 1 for the residual.
    X=[Q]+[-a for a in x0]
    Y=[]
    E=sum(map(abs,X))
    ker=[Q//(2*j+1)for j in range(-m,M)]
    xa=sum(I(X[i]).sq()/B[i]for i in range(1,m+1))
    xc=sum(I(X[i]).sq()/(B[i]*G[i])for i in range(1,m+1))
    rr=up=yy=cost=I(0)
    for j in range(M):
        f=k*B[j]*(2*j+1)
        u=cauchy(X,m+j,-1,E,ker)
        R=f*u.sq()
        rr=rr+R
        up=up+V[j]*R
        # A finite dual vector, Y_j=sqrt(2 C_j / pi) y_j.
        Y.append((S[j]*u*f).mid())
        c=I(Y[-1]).sq()/f
        yy=yy+c
        cost=cost+c/S[j]
    rem=1+xa-rr
    assert rem.l>0
    upper=xc+up+V[M]*rem
    E=sum(map(abs,Y))
    hy=term=I(0)
    for i in range(m+1):
        r=cauchy(Y,m-i,1,E,ker)
        if i==0:linear=2*r
        h=B[i]*r.sq()
        hy=hy+h
        term=term+T[i]*h
    assert (yy-hy).l>0
    lower=linear-cost-term-T[m+1]*(yy-hy)
    assert upper.r<chi.l and psi.r<lower.l, (K,upper.show(),chi.show(),psi.show(),lower.show())
    return [K,m,M,low,high,upper.show(),chi.show(),psi.show(),lower.show(),
            (V[M]*rem).show(),(T[m+1]*(yy-hy)).show()]

def main(save,only):
    rows=[]
    with open('Spin-trials.csv',encoding='utf8',newline='')as g:
        for z in list(csv.reader(g))[1:]:
            key,m,M,lo,hi=z[:5]
            if only and key not in only:continue
            w=test(int(key),int(m),int(M),lo,hi,[rat(F(c,10**19)).mid()for c in map(int,z[5:])])
            rows.append(w)
            print(*w,flush=True)
    assert len(rows)==(len(only)if only else 3)
    if save and not only:
        with open('Spin-enclosures.csv','w',encoding='utf8',newline='')as g:
            out=csv.writer(g,lineterminator='\n')
            out.writerow('K m M lower upper dual_upper chi_lower chi_upper dual_lower tail_Gupper tail_Glower'.split())
            out.writerows(rows)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main('--save'in sys.argv,[x for x in sys.argv[1:]if x.isdigit()])
