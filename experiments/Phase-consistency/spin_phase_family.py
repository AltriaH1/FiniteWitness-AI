"""Construct and test phase obstructions of every order n=m+4, m>=1.

See Phase-consistency.md. Finite checks illustrate closed forms proved there.
Python 3.10+, NumPy. No data access.
"""
import csv
from fractions import Fraction as F
from itertools import permutations,product
from math import sqrt,factorial
import sys
import numpy as np

a=2/5
b=sqrt(17)/5
c=3/5


def params(m):
    assert type(m)==int and m>0
    eps=F(1,262144*m**4)
    if m==1:
        return F(41,50),F(1),F(0),eps
    beta=F(41,50)-F(1,25*m*m)
    return F(37,50),beta,(m*beta-1)/(m-1),eps


def checks(m):
    d,beta,r,eps=params(m)
    assert 0<=r<=1 and beta==r+(1-r)/m
    assert d*d<F(17,25)*beta
    if m>1:assert r+(1-r)/(m-1)>=F(41,50)
    s=m*m
    def separation(x):
        # Worst-case bound using beta after shrinking, and fixed h=256*s.
        h=256*s
        return (2*d*(1-x)-F(3,4)*beta-F(5,8)-F(82,75)+F(64,75)*(1-x)
                -F(7,3)*(2*h*x+F(1,h)))
    assert separation(eps)>F(1,100*s)
    return separation(0),separation(eps)


def gram(m):
    d,beta,r,eps=map(float,params(m))
    H=np.eye(4+m,dtype=complex)
    H[2,:2]=[1/sqrt(2),1j/sqrt(2)]
    H[3,:3]=[a,a,a*(1-1j)/sqrt(2)]
    H[4:,3]=d
    H=H+H.conj().T-np.eye(len(H))
    H[4:,4:]=(1-r)*np.eye(m)+r
    return H


def atoms(m,drop):
    # Each yield gives a weight, ordered surviving anchor phases and an
    # optional conditional mean of the average over the tail.
    d=float(params(m)[0])
    for s,t in product([1,-1],repeat=2):
        p=.25
        if drop>=4:
            A,B,T=1,s,(1+1j*s)/sqrt(2)
            if s==1:
                V=2*a+1j*t*c
                u=.8j*t
            else:
                V=t
                u=t
            anchors=[A,B,T,V]
        elif drop==3:
            anchors=[1,s,(1+1j*s)/sqrt(2)]
            u=t*sqrt(float(params(m)[1]))
        else:
            if drop==2:
                G=1+1j*s
                anchors=[1,1j*s]
            else:
                T=(1-1j+s*sqrt(3)*(1+1j))/(2*sqrt(2))
                p*=(1+s/sqrt(3))
                G=(1+1j)-1j*sqrt(2)*T
                anchors=[1,T]
            W=1j*t*G/sqrt(2)
            V=a*G+b*W
            u=d/b*W
            anchors.append(V)
            if drop==0:
                anchors=list(np.conj(anchors))
                anchors[1]*=1j
                u=u.conjugate()
        assert max(abs(abs(x)-1)for x in anchors)<1e-13
        assert abs(u)<=1+1e-12
        yield p,np.array(anchors),u


def raise_variance(law,target):
    # Replace a disk value by a random phase of the same mean.
    low=sum(p*abs(u)**2 for p,v,u in law)
    assert low<=target+1e-12 and target<=1+1e-12
    if 1-low<1e-13:
        yield from law
        return
    t=min(1.,max(0.,(target-low)/(1-low)))
    for p,v,u in law:
        if 1-t>1e-13:yield p*(1-t),v,u
        if t>1e-13:
            e=u/abs(u) if abs(u) else 1
            for s in [1,-1]:
                yield p*t*.5*(1+s*abs(u)),v,s*e


def disk(u,k):
    # A list of k phases with mean u.
    if not k:return []
    if k==1:
        assert abs(abs(u)-1)<1e-12
        return [u]
    e=u/abs(u) if abs(u) else 1
    a=k%2
    x=(k*abs(u)-a)/(k-a)
    z=x+1j*sqrt(max(0,1-x*x))
    return [e]*a+[z*e,z.conjugate()*e]*((k-a)//2)

def mixture(m,drop,exhaustive):
    k=m-int(drop>=4)
    r=float(params(m)[2])
    nodes=list(atoms(m,drop))
    target=r+(1-r)/k if k else 0
    if k:nodes=list(raise_variance(nodes,target))
    result=np.zeros((m+3,m+3),complex)
    for p,anchors,u in nodes:
        h=disk(u,k)
        assert abs(sum(h)-k*u)<1e-12
        if k:assert np.max(abs(abs(np.array(h))-1))<2e-13
        assert p>=-1e-14
        if exhaustive:
            for tail in permutations(h):
                a=np.r_[anchors,tail]
                result+=p/factorial(k)*np.outer(a,a.conj())
        else:
            # Uniform permutation average, conditioning on the tail mean.
            a=np.r_[anchors,np.full(k,u)]
            H=np.outer(a,a.conj())
            if k:
                pair=(k*abs(u)**2-1)/(k-1)if k>1 else 0
                H[-k:,-k:]=pair+(1-pair)*np.eye(k)
            result+=p*H
    return result


def test(m):
    s0,s1=checks(m)
    Y=gram(m)
    assert np.linalg.eigvalsh(Y)[0]>-1e-12
    assert np.linalg.matrix_rank(Y,tol=1e-10)==m+3
    errors=[]
    for drop in range(m+4):
        small=np.delete(np.delete(Y,drop,0),drop,1)
        H=mixture(m,drop,m<=5)
        errors.append(np.max(abs(H-small)))
    assert max(errors)<1e-11
    print(m+4,'labels',len(errors),'deletions',round(float(s1*m*m),7),
          'scaled lower bound, residual',format(max(errors),'.3g'))
    return [m+4,m+4,'explicit' if m<=5 else 'permutation formula',
            *[str(x)for x in params(m)],str(s0),str(s1)]


def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    out=[test(m)for m in list(range(1,17))+[32,64,96]]
    for m in (1000,10**9,10**50):checks(m)
    if '--save' in sys.argv:
        with open('Phase-family.csv','w',encoding='ascii',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('dimension deletions method d beta r epsilon gap_zero gap_noise'.split())
            w.writerows(out)


if __name__=='__main__':main()
