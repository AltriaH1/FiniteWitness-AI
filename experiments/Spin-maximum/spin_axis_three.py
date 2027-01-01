"""Construct two-axis, at-most-three-level mixtures from integers.
Use this after spin_axis_distances.py, which checks the separating scores.
This checker needs the Python standard library and its sibling modules only.
"""
from math import comb
from fractions import Fraction as F
from pathlib import Path
import csv
import json
import sys
from spin_axis_distances import distances,sp,CAP,NAMES


def density(L,data):
    """Input mass multipliers need not sum to one. Normalize after summing."""
    N=2*L-1
    C=[comb(N,i)for i in range(N+1)]
    A,B=data['axis']
    assert type(A)==type(B)==int and A*A+B*B>0
    R=[[0]*len(C)for _ in C]
    terms=data['terms']
    for mass,side,sites,coeff in terms:
        assert type(mass)==int and mass>0 and side in (-1,0,1)
        assert len(set(sites))==len(sites)==len(coeff)<=3
        assert all(type(i)==int and 0<=i<=N for i in sites)
        assert all(type(i)==int for i in coeff)and any(coeff)
        # R_y(t) for tan(t/2)=B/A. The other two choices t +/- pi/2
        # are the same measurement axis with opposite orderings.
        a,b=A-side*B,B+side*A
        pp=[b**h*a**(N-h)for h in range(N+1)]
        M=sp.basis(N)
        v=[sum(c*sum(d*pp[h]for h,d in M[r,i])for i,c in zip(sites,coeff))for r in range(N+1)]
        # State v_r/sqrt(C_r) before normalization. Use an integer
        # multiplier to avoid large denominators. It defines the example.
        scale=mass*10**160//sum(F(x*x,u)for x,u in zip(v,C))
        assert scale>0
        for i,x in enumerate(v):
            for j,y in enumerate(v):
                R[i][j]+=scale*x*y
    return R


def main(path,save=False):
    if not __debug__:raise RuntimeError('Enable assertions')
    fits=json.loads(Path(__file__).with_name('Spin-axis-fit.json').read_bytes())
    trials=json.loads(Path(__file__).with_name('Spin-axis-three.json').read_bytes())
    with path.open(encoding='ascii',newline='')as f:
        src=list(csv.reader(f))[1:]
    results=[]
    for tag,L in (('full8',4),('full6',3),('flag6',3)):
        data=trials[tag]
        R=density(L,data)
        T=fits[str(L)]['operator_weights']
        obs=[z for z in src if z[0]==NAMES[L]]
        assert [int(z[1])for z in obs]==list(range(90))
        b=[list(map(int,z[2:10]))for z in obs]
        v=distances(T,R,L,b)
        u,h,g=(v[5],v[1],v[6])if tag=='flag6'else(v[0],v[2],v[4])
        cap=CAP[L]
        if tag=='flag6':
            # For each row, matching the observed mass on the active bins
            # minimizes TV over allowed erasures. It is at most
            # 1 - (b[0]+b[7])/256. Round the scaled score weights up.
            cap=6126
            scaled=[[(w*(256-c[0]-c[7])+255)//256 for w in a]for a,c in zip(T,b)]
            assert all(0<=w<=10000 for row in scaled for w in row)
            old=sp.TARGET[L,2]
            try:
                sp.TARGET[L,2]=cap
                sp.check(L,2,scaled)
            finally:sp.TARGET[L,2]=old
            h+=F(CAP[L]-cap,10000)
            g+=F(CAP[L]-cap,10000)
        assert g>0 and h>u
        print(tag,len(data['terms']),*[format(float(q),'.10f')for q in (u,h,g)])
        results.append([NAMES[L],tag,len(data['terms']),cap,u,h,g])
    if save:
        with open('Spin-axis-three.csv','w',newline='',encoding='ascii')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('panel model terms cap_ten_thousandths three_upper two_lower paired_gap'.split())
            w.writerows(results)


if __name__=='__main__':
    a=[n for n in sys.argv[1:]if n!='--save']
    main(Path(a[0]if a else 'Equator-bins.csv'),'--save'in sys.argv)
