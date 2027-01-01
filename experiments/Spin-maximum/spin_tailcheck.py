"""An independent infinite-to-finite reduction using flat tail weights.

No imports from the other checks, no trial files, no floating point.
The infinite sign of position is orthogonal after separating parities.
Replacing the two monotone diagonal tails by constants gives a pair
of comparison operators. Their top spectral tests reduce to finite
positive definiteness. See the accompanying derivation.
"""
from fractions import Fraction as F
from math import isqrt,comb,factorial
import csv
import sys

S=10**26


def floor(x):return x.numerator//x.denominator

def circle():
    # Certify two rational bounds on pi by the signs of sin on [3,4].
    n=314159265358979323846264338
    lo,hi=F(n,S),F(n+1,S)
    def trig(x,m):return sum((-1)**i*x**(2*i+1)/factorial(2*i+1)for i in range(m))
    assert 3<lo<hi<4 and trig(lo,26)>0 and trig(hi,27)<0
    return lo,hi


def central(i):return F(comb(2*i,i),4**i)


def tables(K,M):
    # Exact central coefficients, scaled down only at the last step.
    # All returned entries are rounded DOWN in units of 1/S.
    a=[]
    b=[]
    h=1
    for i in range(K*M+K//2+1):
        if i<=M or i%K==K//2:
            q=(h*(2*i+1)*S)>>(2*i)
            if i<=M:a.append(q)
            if i%K==K//2:b.append(q)
        h=h*(4*i+2)//(i+1)
    assert len(a)==len(b)==M+1
    return a,b


def matrix(K,m,M,p,upper,a,b,pi):
    # G = diag(f) + Y diag(w) Y^t, Y_ij = 1/(2j+1-2i).
    # In an upper-score proof a LOWER bound on G suffices, and vice versa.
    R=isqrt(K*S*S)
    mu=K*K*(2*p-1)**2
    if upper:
        # alpha=a_m, d_tail=sqrt(K).
        lam=mu*central(m)/central(K*m)
        low=high=lam
        c0,c1=F(R,S),F(R+1,S)
    else:
        # alpha=1/sqrt(K), d_tail=C_(K M+s)/C_M.
        low,high=mu*F(R,S),mu*F(R+1,S)
        c0,c1=F(b[M],a[M]+1),F(b[M]+1,a[M])
    assert low>c1
    f=[]
    for i in range(m):
        z=central(i)
        h=mu*z/central(K*i)
        assert h<low
        g=(((low-c1)/(high-h)-1)if upper else ((high-c0)/(low-h)-1))/z
        f.append(floor(S*g)+(0 if upper else 1))
    w=[]
    for j in range(M):
        if upper:
            t=F(b[j]+1,a[j])
            v=F(2*a[j],1)/pi[1]*(c0-t)/(high-t)
            w.append(floor(v))
        else:
            t=F(b[j],a[j]+1)
            v=F(2*(a[j]+1),1)/pi[0]*(c1-t)/(low-t)
            w.append(floor(v)+1)
    assert min(w)>=0
    # Rounding the weights preserves quadratic-form order. For the
    # rounded finite Gram sum, use partial fractions and diagonal padding.
    d=[]
    r=[]
    for i in range(m):
        v=u=0
        for j,W in enumerate(w):
            t=2*(j-i)+1
            v+=W//t
            u+=W//(t*t)
        r.append(v)
        d.append(u)
    # Each entry error is bounded by M+1 in these integer units.
    pad=m*(M+1)
    assert min(f[1:])>2*pad
    shift=-pad if upper else pad
    H=[[((r[i]-r[j])//(2*(i-j))if j!=i else f[i]+d[i]+shift)
        for j in range(m)]for i in range(m)]
    assert all(H[i][j]==H[j][i]for i in range(m)for j in range(m))
    return H,min(f[1:])-2*pad


def compare(H,lb,upper):
    # A trial obtained by integer iteration. x_0 is fixed to S.
    m=len(H)
    x=[S]+[0]*(m-1)
    for _ in range(16):
        x=[S]+[x[i]-sum(v*z for v,z in zip(H[i],x))//H[i][i]for i in range(1,m)]
    y=[sum(v*z for v,z in zip(r,x))for r in H]
    E=sum(v*z for v,z in zip(y,x))
    r=sum(z*z for z in y[1:])
    if upper:assert E*lb>r
    else:assert E<0
    return E,r,lb


def main(save):
    pi=circle()
    results=[]
    m,M=128,8192
    for k,lo,hi in [(3,'0.709364171','0.709364179'),
                    (5,'0.641148621','0.641148627'),
                    (7,'0.609120293','0.609120298')]:
        a,b=tables(k,M)
        for u,p in [(False,lo),(True,hi)]:
            H,lb=matrix(k,m,M,F(p),u,a,b,pi)
            v,r,z=compare(H,lb,u)
            results.append([k,p,'upper'if u else 'lower',m,M,v,r,z])
        print(k,lo,hi,'flat infinite tails checked',flush=True)
    if save:
        with open('Spin-flat.csv','w',encoding='utf8',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('K value direction m M energy squared_residual minimum'.split())
            w.writerows(results)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main('--save'in sys.argv)
