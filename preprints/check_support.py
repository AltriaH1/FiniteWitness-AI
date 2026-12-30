"""Independent support-size certificates. Python 3.10+, stdlib only.
Use next to check_saddle.py. No network or symbolic algebra package.
"""
from check_saddle import I,X,Z,Q,C,trim,add,sub,mul,scale,divide,at
from functools import lru_cache
from math import prod
import sys

def three():
    w=list(map(Q,(5,4,1)))
    b=list(map(Q,(1,-2,3)))
    P=[trim([1,t,-t*t/2])for t in b]
    assert add(*(scale(mul(p,p),u/10)for p,u in zip(P,w)))==trim([1,0,0,0,Q(15,4)])
    assert det([[1]*3,b,[x**3 for x in b]])!=0
    print('Three sites: loss 1 + 15 t^4/4 and unique moment solution')

def det(M):
    if not M:return 1
    return sum((-1)**i*x*det([row[:i]+row[i+1:]for row in M[1:]])
               for i,x in enumerate(M[0]))

def four():
    u=scale(trim([0,13,0,-4]),Q(1,9))
    v=scale(trim([1,0,-1]),Q(4,9))           # B/sqrt(5)
    z=scale(trim([-1,0,4]),Q(1,3))
    xs=[Q(-1),Q(-1,2),Q(1,2),Q(1)]
    w=[Q(i,20)for i in(1,9,9,1)]
    factor=mul(sub(I,mul(X,X)),sub(mul(X,X),C(Q(1,4))),sub(mul(X,X),C(Q(1,4))))
    assert add(mul(u,u),scale(mul(v,v),5),scale(factor,Q(16,81)))==I
    sq=Z
    odd=Z
    M=[[],[],[],[]]
    for x,p in zip(xs,w):
        U,V,H=at(u,x),at(v,x),at(z,x)
        # r=a(t)+sqrt(5) b(t).
        a=trim([3*U/2-H,U,H-U/2])
        b=trim([3*V/2,-V,-V/2])
        sq=add(sq,scale(add(mul(a,a),scale(mul(b,b),5)),p))
        odd=add(odd,scale(mul(a,b),2*p))
        for row,c in zip(M,(1,U*U-5*V*V,U*H,U*V)):row.append(c)
        assert V*H==0
    target=add(C(2),scale(mul(sub(I,mul(X,X)),sub(I,mul(X,X))),Q(7,20)))
    assert sq==target and not odd and det(M)!=0
    print('Four sites: loss 2 + 7 (t^2-1)^2/20, exact dual and moments')

@lru_cache(None)
def cyclo(n):
    p=trim([-1]+[0]*(n-1)+[1])
    for j in range(1,n):
        if n%j==0:
            p,r=divide(p,cyclo(j))
            assert not r
    return p

def regular(h):
    # A primitive 4h-th root w. Form the factor in Q[w][t] modulo Phi_{4h}.
    n=4*h
    def power(i):return trim([0]*(i%n)+[1])
    def red(x):return divide(x,cyclo(n))[1]
    S=[I]
    for j in range(h):
        S=[red(sub(x,mul(y,power(-2*j-1))))for x,y in zip(S+[Z],[Z]+S)]
    # If S=E+i O then R=E+O. Odd coefficients are divided by i=w^h.
    R=[c if i%2==0 else red(mul(c,power(-h)))for i,c in enumerate(S)]
    assert all(R)and R[0]==I
    B=[red(add(*(mul(c,R[k-j])for j,c in enumerate(R)if 0<=k-j<=h)))
       for k in range(2*h+1)]
    assert B[0]==B[-1]==I and not any(B[2:-1:2]) and all(B[1::2])
    b=[Q((-1)**(h-j)*(j+1))for j in range(h+1)]
    w=[1/(x*prod(x*x-y*y for y in b if x!=y))for x in b]
    w=[x/sum(w)for x in w]
    assert min(w)>0 and sum(w)==1
    assert all(sum(v*x**k for x,v in zip(b,w))==0 for k in range(1,2*h,2))
    assert sum(v*x**(2*h)for x,v in zip(b,w))>0
    return w

def main():
    if not __debug__:raise RuntimeError('Assertions must be on')
    three()
    four()
    n=int(sys.argv[1])if len(sys.argv)>1 else 16
    assert 1<=n<=40
    for h in range(1,n+1):
        w=regular(h)
        print('degree',h,'sites',len(w),'min mass',w[-1])
if __name__=='__main__':main()
