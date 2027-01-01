"""Finite part of the proof in Spin-order.md. Python 3.10+ and NumPy.

Integer intervals for each matrix product. The numerical proposal can be
replaced by any positive integer vector. Every test is a strict inequality.
"""
from fractions import Fraction as F
from math import isqrt
import os
import sys
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np

# First and last odd K (None for infinity), lower f, upper H, lower mu
# in thousandths, and the first analytically covered l.
GROUPS = [(3,3,923,1155,884,300),
          (5,5,900,1193,858,144),
          (7,7,886,1254,827,100),
          (9,13,886,1254,827,84),
          (15,29,886,1254,827,50),
          (31,63,886,1254,827,26),
          (65,127,886,1254,827,15),
          (129,255,886,1254,827,11),
          (257,None,886,1254,827,7)]


def root(a,up=True):
    a=F(a)
    assert a>=0
    d=10**12
    return F(isqrt(a.numerator*d*d//a.denominator)+int(up), d)


def group(low,high,f,H,mu,n):
    f,H,mu=[F(u,1000) for u in (f,H,mu)]
    h=root(F(1,low))
    b=F(0) if high is None else root(F(1,high),False)
    c=(1-b*b)/8
    A=1-12*h/11
    assert A>0 and f*f*mu>h
    R=h*(1-mu*h)/(mu-h)
    T=h*(1-mu*h)/(f*f*mu-h)
    P=root(h/mu)*(mu-h)*(1-mu*b)/(f*f*mu-h)
    r=root((1-b)**2+(H-1)**2*T)
    Z=1-b+c*root(T)
    Y=F(251,100)*c*H*root(R)
    assert A*h>H*(H-1)*R
    a0=c
    a1=4*c*P
    a2=F(112,100)*Z*Y
    a3=F(274,10)*c*c*H*H*R
    a4=2*c*r*root(T)
    X=4*(a0+a1+a2+a4)/(A*A)
    Y0=4*a3/(A*A)
    tail=X*root(F(1,n))+Y0/n
    assert tail<1
    early=[]
    if high is None:
        for j in range(1,n):
            L=j+F(1,2)
            loss=(a0/(L*(L+1))+a1/((j+1)*(j+3))
                  +a2/((L+1)*(L+2))+a3*root(1/L)/(L*(L+2))
                  +a4/((j+1)*(j+2)))
            ratio=4*root(j)*(j+1)*loss/A**2
            assert ratio<1
            early.append(ratio)
    print(low,high,'tail from',n,'ratio below',
          (tail*10**6).__floor__()+1,'/ 1e6',
          'early below',(max(early,default=0)*10**6).__floor__()+1,
          '/ 1e6',flush=True)


D=1<<96
GRID=10**10


def apply(W,C,pairs):
    # W_i encloses D^2 q_i and C[k] is floor(D/(2l+1-2k)).
    # Downward integer division works also at a negative denominator.
    x=[(a+b)//2 for a,b in pairs]
    err=sum(abs(v)+D*max(v-a,b-v) for v,(a,b) in zip(x,pairs))
    out=[]
    for i,(a,b) in enumerate(W):
        t=sum(v*z for v,z in zip(x,C[i:i+len(x)]))
        lo=min(a*(t-err),b*(t-err))
        hi=max(a*(t+err),b*(t+err))
        out.append((lo//D**3,-((-hi)//D**3)))
    return out


def enclose(K,l,B):
    s=K//2
    W=[]
    for i in range(l+1):
        a,b=K*i,K*(l-i)+s
        W.append((B[a]*B[b]*(2*b+1),(B[a]+a)*(B[b]+b)*(2*b+1)))
    # Only the choice of a trial vector uses floating point.
    q=np.sqrt([v/D**2 for v,_ in W])
    z=np.arange(l+1)
    M=q[:,None]*q[None,:]/(2*l+1-2*z[:,None]-2*z[None,:])
    _,V=np.linalg.eigh(M)
    x=[round(D*float(v)) for v in np.abs(V[:,-1])*q]
    assert min(x)>0
    C=[D//(2*l+1-2*k) for k in range(2*l+1)]
    y=apply(W,C,[(v,v) for v in x])
    w=apply(W,C,y)
    assert len(x)==len(w)
    lo=min(a*GRID//v for (a,_),v in zip(w,x))
    hi=max(-((-b*GRID)//v) for (_,b),v in zip(w,x))
    assert hi>=lo>0
    return lo,hi


def finite(K,n):
    B=[D]
    for i in range(1,K*n+K//2+1):
        B.append(B[-1]*(2*i-1)//(2*i))
    vals=[enclose(K,l,B) for l in range(n+1)]
    gap=min(lo-hi for (lo,_),(_,hi) in zip(vals,vals[1:]))
    assert gap>0
    return gap


def main():
    start=3
    pairs=0
    least=None
    for row in GROUPS:
        lo,hi,*_,n=row
        assert lo==start and lo%2==1
        group(*row)
        if hi is None:
            assert row==GROUPS[-1]
            start=None
            break
        assert hi>=lo and hi%2==1
        start=hi+2
        gaps=[(finite(k,n),k) for k in range(lo,hi+1,2)]
        if least is None or min(gaps)<least:
            least=min(gaps)
        pairs+=n*len(gaps)
        print('integer products checked',n*len(gaps),'pairs',
              'least gap in group',min(gaps),flush=True)
    assert start is None
    print('PASS',pairs,'strict comparisons. Least gap and K',least,'grid',GRID)


if __name__=='__main__':
    if not __debug__:
        sys.exit('Do not disable assertions')
    main()
