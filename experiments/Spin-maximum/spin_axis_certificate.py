"""Integer certificate over every magnetic axis for five archived spin scores.

Python 3.10+ standard library. See Spin-axis.md. No optimization or measured
data are needed. The rounded weights are the defining input to the theorems.
"""
import csv
import hashlib
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb,factorial,lcm
from pathlib import Path
import sys

TABLE=Path(__file__).with_name("Spin-axis-weights.csv")
S=10**14
# Target scores in units of 1 / 10000.
TARGET={(4,2):6090,(3,2):7150,(4,1):6040,(3,1):6160,(2,1):5925}
PARTS=8


def read(path=TABLE):
    data={s:[]for s in TARGET}
    with path.open('r',encoding='ascii',newline='')as f:
        rows=csv.reader(f)
        next(rows)
        for items in rows:
            L,k,i,*v=map(int,items)
            assert len(v)==2*L and 0<=min(v)<=max(v)<=10000
            assert i==len(data[L,k])
            data[L,k].append(v)
    assert all(len(v)==90 for v in data.values())
    return data


def pi_fixed():
    # Machin's identity and the alternating series.
    def atan(q):
        t=sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(20))
        return t,t+F(1,41*q**41)
    a,b=atan(5)
    c,d=atan(239)
    lo,hi=16*a-4*d,16*b-4*c
    v=lo*10**20//1
    assert hi*10**20<v+1 and hi< F(22,7)
    return v

PI=pi_fixed()


@lru_cache(None)
def trig(r,g):
    # Half the rotation angle is pi*r*(1/90+g/(8010*PARTS)).
    # Argument on a grid of 10^-18. Return cos and sin on the grid 1/S.
    rate=F(1,90)+F(g,8010*PARTS)
    a=10**18
    x=PI*r*rate*a//(10**20)
    assert 0<=x<=4*a and F(2,10**18)+F(4**52,factorial(52))<F(1,2*S)
    # Taylor through degree 51, using one common denominator.
    den=factorial(51)*a**51
    v=[0,0]
    for i in range(52):
        v[i%2]+=(-1)**(i//2)*x**i*a**(51-i)*(factorial(51)//factorial(i))
    return tuple(t*S//den for t in v)


@lru_cache(None)
def basis(N):
    # Column i, row r of (a+b t)^(N-i) (-b+a t)^i.
    # Each pair (h,c) denotes c * b^h * a^(N-h) with t^r.
    out={}
    for r in range(N+1):
        for i in range(N+1):
            out[r,i]=[(r+i-2*j,comb(N-i,r-j)*comb(i,j)*(-1)**(i-j))
                      for j in range(i+1)if 0<=r-j<=N-i]
    return out


@lru_cache(None)
def integers(N,r,g):
    a,b=trig(r,g)
    powers=[b**h*a**(N-h)for h in range(N+1)]
    basis0=basis(N)
    return [[sum(c*powers[h]for h,c in basis0[u,i]) for i in range(N+1)]
            for u in range(N+1)]


def operator(N,rows,g):
    # The score matrix element W_ij is sqrt(C_i C_j) * Q_ij/S, up to
    # the rotation and final rounding errors. C_i = binomial(N,i).
    C=[comb(N,i)for i in range(N+1)]
    h=lcm(*C)
    A=[[0]*(N+1)for i in C]
    for r,w in enumerate(rows):
        Y=integers(N,r,g)
        for u in range(N+1):
            if w[u]:
                v=w[u]*(h//C[u])
                for i,yi in enumerate(Y[u]):
                    b=v*yi
                    for j in range(i+1):A[i][j]+=b*Y[u][j]
    den=90*10000*h*S**(2*N-1)
    Q=[[A[max(i,j)][min(i,j)]//den for j in range(N+1)] for i in range(N+1)]
    return Q


def errors(N):
    # A tensor product of 2 by 2 matrices. Each trig entry is within 2/S,
    # so the one-particle matrix error is below 3/S.
    op=(1+F(3,S))**(2*N)-1+F(2**N,S)
    # Interpolate in reciprocal period, not in period.
    interp=F(N*N,16)*(F(44,7)/(8010*PARTS))**2*F(sum(r*r for r in range(90)),90)
    assert op<F(1,10**10) and op+interp<F(2,10000)
    return op,interp


@lru_cache(None)
def products(N,i,j):
    b=basis(N)
    # Sparse expansion in q=tan(theta/2) and z=exp(i*phi).
    return [(h+g,s-r,r,s,u*v) for r in range(N+1)for s in range(N+1)
            for h,u in b[r,i] for g,v in b[s,j]]


def elem(Q,i,j):
    N=len(Q)-1
    p={}
    for a,b,r,s,v in products(N,i,j):
        p[a,b]=p.get((a,b),0)+Q[r][s]*v
    return {k:v for k,v in p.items()if v}


def one(Q,i,threshold):
    N=len(Q)-1
    A=elem(Q,i,i)
    p={k:-comb(N,i)*v for k,v in A.items()}
    for j in range(N+1):
        p[2*j,0]=p.get((2*j,0),0)+threshold*comb(N,j)
    return p


def two(Q,i,j,U,V):
    N=len(Q)-1
    c=comb(N,i)*comb(N,j)
    H=elem(Q,i,j)
    p={}
    for (r,s),u in U.items():
        for (a,b),v in V.items():
            p[r+a,s+b]=p.get((r+a,s+b),0)+u*v
    for (r,s),u in H.items():
        for (a,b),v in H.items():
            p[r+a,s-b]=p.get((r+a,s-b),0)-c*u*v
    return p

@lru_cache(None)
def phase_matrix(d):
    # Unnormalized Bernstein coefficients of cos(k phi) on
    # u=(1+cos(phi))/2, elevated to degree d.
    return [[sum((-1)**(k-m)*comb(2*k,2*m)*comb(d-k,j-m)
                 for m in range(k+1)if 0<=j-m<=d-k)for j in range(d+1)]
            for k in range(d+1)]


def patch(p):
    a=max(i for i,j in p)
    b=max(abs(j) for i,j in p)
    C=phase_matrix(b)
    A=[[0]*(b+1)for _ in range(a+1)]
    for (i,j),v in p.items():
        assert p.get((i,-j),0)==v
        if not v or j<0:continue
        c=2*v if j else v
        A[i]=[x+c*y for x,y in zip(A[i],C[j])]
    B=[[0]*(b+1)for _ in range(a+1)]
    for i,row in enumerate(A):
        for r in range(i,a+1):
            v=comb(a-i,r-i)
            B[r]=[x+v*y for x,y in zip(B[r],row)]
    return B


@lru_cache(None)
def leftmap(n):
    return [[(comb(n-i,j-i)<<(n-j)) for i in range(j+1)]for j in range(n+1)]


def left(B):
    # Substitute x=y/2 in unnormalized Bernstein form, multiply by 2^n.
    C=leftmap(len(B)-1)
    Z=[]
    for row in C:
        t=[0]*len(B[0])
        for v,r in zip(row,B):
            t=[x+v*y for x,y in zip(t,r)]
        Z.append(t)
    return Z


def certify(B,d=0):
    if min(map(min,B))>0:return 1,d
    assert d<48 and min(B[0][0],B[0][-1],B[-1][0],B[-1][-1])>0,d
    Z=list(zip(*B))
    na,da=certify(left(Z),d+1)
    nb,db=certify(left(Z[::-1])[::-1],d+1)
    return na+nb,max(da,db)


def check(L,k,rows,verbose=False):
    N=2*L-1
    op,interp=errors(N)
    threshold=(TARGET[L,k]-2)*(S//10000)
    total=boxes=depth=0
    for g in range(PARTS+1):
        Q=operator(N,rows,g)
        v=[one(Q,i,threshold) for i in range(N+1)]
        def polynomials():
            yield from v
            if k==2:
                for i,j in combinations(range(N+1),2):
                    yield two(Q,i,j,v[i],v[j])
        for p in polynomials():
            count,level=certify(patch(p))
            total+=1
            boxes+=count
            depth=max(depth,level)
        if verbose:print('node',g,'polynomials',total,'rectangles',boxes,'depth',depth,flush=True)
    assert total==(PARTS+1)*((N+1)+(k-1)*comb(N+1,2))
    print('L',L,'k',k,'strict upper bound',TARGET[L,k],'/10000.',
          'polynomials',total,'rectangles',boxes,'max depth',depth,flush=True)
    return [L,k,TARGET[L,k],total,boxes,depth,op,interp]


def main(save=False):
    if not __debug__:raise RuntimeError('Enable assertions')
    print('weights',hashlib.sha256(TABLE.read_bytes()).hexdigest())
    data=read()
    res=[check(*s,data[s]) for s in TARGET]
    print(sum(a[3] for a in res),'polynomials.',sum(a[4]for a in res),'positive rectangles.')
    if save:
        with open('Spin-axis-proof.csv','w',encoding='ascii',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('L k upper_ten_thousandths polynomials leaves depth operator_error_bound interpolation_error_bound'.split())
            w.writerows(res)

if __name__=='__main__':main('--save' in sys.argv)
