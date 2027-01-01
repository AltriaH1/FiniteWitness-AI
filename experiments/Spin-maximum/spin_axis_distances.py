"""Exact distance comparisons to an unrestricted spin and to two-level mixtures.

The supplied weights and fitted matrices were selected after looking at
the observations. This verifies bounds for those fixed arrays. It needs
only the standard library and the companion proof and score modules.
"""
from fractions import Fraction as F
from math import comb
from itertools import combinations
import json
import csv
import sys
from pathlib import Path

import spin_axis_certificate as sp
from spin_axis_score import NAMES

CAP={4:6208,3:6145}
FREE={(4,2):7130,(3,2):7870,(4,1):7890,(3,1):7860,(2,1):7270}


def positive(A):
    # Leading principal minors via fraction-free symmetric elimination.
    A=[r.copy() for r in A]
    assert all(A[i][j]==A[j][i] for i in range(len(A)) for j in range(len(A)))
    last=1
    for k in range(len(A)):
        x=A[k][k]
        assert x>0
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                y,r=divmod(x*A[i][j]-A[i][k]*A[k][j],last)
                assert r==0
                A[i][j]=y
        last=x


def free():
    tables=sp.read()
    for (L,k),top in FREE.items():
        N=2*L-1
        sp.errors(N)
        C=[comb(N,i)for i in range(N+1)]
        # Diagonal congruence by sqrt(C_i) in the basis with W_ij
        # approximated by sqrt(C_i C_j) * Q_ij / S.
        u=(top-2)*(sp.S//10000)
        for g in range(sp.PARTS+1):
            Q=sp.operator(N,tables[L,k],g)
            V=[[((u if i==j else 0)-C[j]*Q[i][j])*C[i]for j in range(N+1)]for i in range(N+1)]
            positive(V)
        print('unrestricted cap',L,k,top,'/ 10000')


def probabilities(R,L,r):
    # R = D rho D up to normalization, D_ii = sqrt(binomial(N,i)).
    N=2*L-1
    C=[comb(N,i)for i in range(N+1)]
    z=sum(F(R[i][i],C[i])for i in range(N+1))
    # The free example uses period 89. This is an allowed period.
    Y=sp.integers(N,r,sp.PARTS)
    out=[]
    for c,u in zip(C,Y):
        num=sum(sum(a*v for a,v in zip(t,u))*b for t,b in zip(R,u))
        out.append(F(num,c*sp.S**(2*N))/z)
    assert abs(sum(out)-1)<F(1,10**10) and min(out)>=0
    return [F(0)]*(4-L)+out+[F(0)]*(4-L)


def vertices(b):
    # All normalized probabilities in eight equal-width bins form
    # a translated and scaled hypersimplex. Its vertices are integral.
    d=256-sum(b)
    assert 0<=d<=8
    for a in combinations(range(8),d):
        yield [F(v+int(i in a),256)for i,v in enumerate(b)]


def distances(A,R,L,obs):
    assert len(obs)==len(A)==90 and all(len(z)==8 for z in obs)
    assert len(R)==2*L and all(len(t)==2*L for t in R)
    assert all(type(a)==int for t in R for a in t)
    positive(R)
    eps=F(1,10**9)
    cap=F(CAP[L],10000)
    tv=[]
    gap0=[]
    gap1=[]
    clean=[]
    leak=[]
    flagged=[]
    flagged_gap=[]
    for r,(w,b)in enumerate(zip(A,obs)):
        assert len(w)==2*L and all(type(x)==int and 0<=x<=10000 for x in w)
        m=4-L
        v=[0]*m+w+[0]*m
        u=[10000]*m+w+[10000]*m
        q=probabilities(R,L,r)
        values=[]
        for p in vertices(b):
            cost=sum(abs(y-x) for x,y in zip(p,q))/2
            score=lambda a:sum(z*y for z,y in zip(a,p))/10000
            a=score(v)
            c=score(u)
            # Same extra allowance on both sides. Outside probabilities
            # are arbitrary and the in-subspace mass can vary by setting.
            J=range(m,8-m)
            total=sum(p[i]for i in J)
            g=sum(abs(p[i]-total*q[i])for i in J)/2
            values.append((cost,a-cost,c-cost,a,c,g,a-g))
        zz=list(zip(*values))
        tv.append(max(zz[0]))
        gap0.append(min(zz[1]))
        gap1.append(min(zz[2]))
        clean.append(min(zz[3]))
        leak.append(min(zz[4]))
        flagged.append(max(zz[5]))
        flagged_gap.append(min(zz[6]))
    mean=lambda z:sum(z)/90
    return [mean(tv)+eps,mean(clean)-cap,mean(leak)-cap,mean(gap0)-cap-eps,mean(gap1)-cap-eps,mean(flagged)+eps,mean(flagged_gap)-cap-eps]


def main(path,save=False):
    if not __debug__:raise RuntimeError('Enable assertions')
    free()
    fits=json.loads(Path(__file__).with_name('Spin-axis-fit.json').read_bytes())
    with path.open(encoding='ascii',newline='')as f:
        src=list(csv.reader(f))[1:]
    results=[]
    for L in (4,3):
        a=fits[str(L)]
        T=a['operator_weights']
        key=L,2
        # The same exact sphere test as for the primary weights.
        old=sp.TARGET[key]
        try:
            sp.TARGET[key]=CAP[L]
            sp.check(L,2,T)
        finally:sp.TARGET[key]=old
        obs=[z for z in src if z[0]==NAMES[L]]
        assert [int(z[1])for z in obs]==list(range(90))
        b=[list(map(int,z[2:10]))for z in obs]
        r=distances(T,a['state_matrix'],L,b)
        print('fits',L,*[format(float(q),'.10f') for q in r])
        results.append([NAMES[L],L,CAP[L],*r])
    if save:
        with open('Spin-axis-distance.csv','w',newline='',encoding='ascii')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('panel L cap_ten_thousandths free_upper sparse_lo_ignored sparse_lo_counted paired_ignored paired_counted flagged_free_upper flagged_pair_gap'.split())
            w.writerows(results)


if __name__=='__main__':
    a=[n for n in sys.argv[1:]if n!='--save']
    main(Path(a[0]if a else 'Equator-bins.csv'),'--save'in sys.argv)
