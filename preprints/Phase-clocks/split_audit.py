"""Independent tests of both bounded interpolants and the supporting
inequalities. Algebraic half angles followed by certified rotations,
nearest-sample tests for a putative maximum, exact rational matrix LDL.
The correction is rechecked in the sum norm. Run without -O.
"""
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
import json
from functools import lru_cache
from coherent_audit import roots,mat,S

T=10**14
per=512
N=41*per
d=21
EPS=10**10

@lru_cache(None)
def table():
    x=roots(41)[0][1]
    a,b=x,x+1
    for _ in range(9):
        lo,hi=(S+a)*S//2,(S+b)*S//2
        a=isqrt(lo);b=isqrt(hi)+1
    p=isqrt(S*S-b*b)
    h=isqrt(S*S-a*a)+1
    assert 0<=a<=b<=S and b-a+h-p<10**4
    # One multiplication of the exact root by a current vector
    # preserves Euclidean error. Replacing that root costs at most
    # 2*10^4/S in norm, rounding costs 2/S.
    assert (2*10**4+2)*N<EPS
    t=[(S,0)]
    for _ in range(N):
        x,y=t[-1]
        assert x*x+y*y<4*S*S
        t.append(((x*a-y*p)//S,(x*p+y*a)//S))
    assert abs(t[-1][0]-S)+abs(t[-1][1])<EPS
    return t[:-1]

def sample(i,derivative=0):
    t=table()
    vals=[t[(i*k)%N] for k in range(1,22)]
    if derivative:vals=[(-k*b,k*a) for k,(a,b) in enumerate(vals,1)]
    return [S*(1-derivative)]+[p[j] for j in [0,1] for p in vals]

def check_card(card):
    A,B,z,V=card
    # Compare columns one at a time in d*S units.
    data=[]
    for k,t in V:data.append((-d*t,sample(k*(per//8))))
    for i,k in enumerate(A+B):
        data.append((d*z[i],sample(per*k)))
        data.append((z[len(A+B)+i],sample(per*k,1)))
    bound=sum(abs(sum(w*row[j] for w,row in data)) for j in range(43))
    bound+=43*d*EPS*sum(abs(w) for w,_ in data)
    gap=sum(z[:len(A)])-sum(z[len(A):len(A)+len(B)])-sum(abs(w) for k,w in V)
    assert d*S*gap>2*bound

def putative(doc):
    A=doc['A'];B=doc['B'];z=doc['g']
    R,J=doc['R'],doc['col']
    # Each row in the linear system has denominator d*S.
    C=[[x*d for x in sample(per*j)] for j in A+B]+[sample(per*j,1) for j in A+B]
    b=[1]*len(A)+[-1]*len(B)+[0]*len(A+B)
    unit=d*S*T
    inverse_error=0
    for k,r in enumerate(zip(*R)):
        budget=0
        for j,v in enumerate(C):
            budget+=abs((k==j)*unit-sum(v[a]*w for a,w in zip(J,r)))+EPS*d*sum(map(abs,r))
        inverse_error=max(budget,inverse_error)
    assert inverse_error<unit
    residual=sum(abs(sum(x*w for x,w in zip(v,z))-goal*unit)+d*EPS*sum(map(abs,z))
                for v,goal in zip(C,b))
    norm=max(sum(map(abs,r)) for r in zip(*R))
    err=F(residual*norm,T*(unit-inverse_error))
    assert err<F(1,10**9)
    def derivative_bound(h):
        return d**h*err+F(sum(k**h*abs(w) for k,w in zip(list(range(1,22))*2,z[1:])),T)
    M2,M3=derivative_bound(2),derivative_bound(3)
    # At a stationary maximum the nearest sample differs by at most
    # M2 times half the square of the distance to that sample.
    h=F(22,7*N)
    tol=M2*h*h/2+err+F(EPS*sum(map(abs,z)),S*T)
    cutoff=(1-tol)*S*T
    allowed=cutoff.numerator//cutoff.denominator
    near=[]
    for i in range(N):
        val=sum(x*w for x,w in zip(sample(i),z))
        if abs(val)>allowed:near.append(i)
    assert near
    for i in near:
        dist,k=min((min((i-per*k)%N,(per*k-i)%N),k) for k in A+B)
        sign=1 if k in A else -1
        v=sample(per*k)
        acc=F(sum(x*w*l*l for x,w,l in zip(v[1:],z[1:],list(range(1,22))*2)),S*T)
        radius=h*(2*dist+1)
        # The nearby contact is a stationary extremum. Its curvature
        # sign persists out to this radius. The value cannot reach the
        # opposite extreme either.
        assert sign*acc>d*d*(err+F(EPS*sum(map(abs,z)),S*T))+M3*radius
        assert M2*radius**2<4
    print('maximum check',N,'samples, near-contact tests',len(near))

def psd(H):
    # LDL with exact rational entries and reverse elimination.
    Z=[[F(x) for x in row] for row in H]
    for i in reversed(range(len(Z))):
        a=Z[i][i]
        assert a>0
        for j in range(i):
            u=Z[i][j]/a
            for k in range(j+1):
                Z[j][k]-=u*Z[i][k]

def upper(doc):
    y=doc['y']
    n,eq=mat(dict(q=41,d=21,yes=doc['A'],no=doc['B']))
    assert len(eq)==len(y)
    a=[sum(w*k for w,k in zip(y,col)) for col in zip(*(z[0] for z in eq))]
    left=sum(w*b for w,(_,b) in zip(y,eq))
    m=sum(map(abs,y))*100*41
    X=[[0]*n for _ in range(n)]
    Y=[[0]*n for _ in range(n)]
    ix=0
    for i in range(n):
        for j in range(i,n):
            X[i][j]=X[j][i]=doc['Z'][ix]*S
            Y[i][j]=Y[j][i]=2*X[i][j]-(1+(i==j))*a[ix]-4*m*n*(i==j)
            ix+=1
    assert left-len(doc['A'])*m>sum(x[i] for i,x in enumerate(X))
    psd(X);psd(Y)

def audit():
    if not __debug__:raise RuntimeError('Assertions required')
    for v in json.loads(Path('clock_forbid.json').read_bytes()):check_card(v)
    for obj in json.loads(Path('clock_split.json').read_bytes()):
        putative(obj)
        upper(obj)
    print('Alternative boundedness and exclusion tests passed.')
if __name__=='__main__':audit()
