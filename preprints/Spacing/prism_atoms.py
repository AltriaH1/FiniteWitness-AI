"""Integer checks and retrospective analysis for Prism-atoms.md.

Source: Quensen et al., https://doi.org/10.25835/b77m3ufp (CC0).
Reads the supplied four-column extraction or the authors' original
CCD table. Assertions required. Python 3.10+ standard library.
"""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import comb,log,sqrt
from pathlib import Path
import csv
import sys

SIZES=(8,10,12)
SHA="5b15e898e87a2a7d69f3e6abbe63afebe07427377d5babe386db035a1a839a76"


def cost(n,r):
    return 0 if 2*r==n else 18 if abs(2*r-n)==2 else 55


def rotation(n,j):
    # Integer coefficients only. To get U(r,j), multiply entry r by
    # sqrt(bin(n,j)/(2^n bin(n,r))).
    v=[1]
    for s in range(n):
        sign=-1 if s<j else 1
        v=[a+b*sign for a,b in zip(v+[0],[0]+v)]
    return v


def pivots(M):
    # LDL^T elimination over the rationals. No pivoting required.
    n=len(M)
    assert all(M[i][j]==M[j][i] for i in range(n) for j in range(n))
    for i in range(n):
        a=M[i][i]
        assert a>0
        yield a
        for j in range(i+1,n):
            for k in range(i+1,n):
                M[j][k]-=M[j][i]*M[i][k]/a


def verify(n):
    B=[comb(n,i) for i in range(n+1)]
    A=[rotation(n,i) for i in range(n+1)]
    assert not any(A[n//2][1::2])
    assert all(sum(F(x*y,b) for x,y,b in zip(A[i],A[j],B))==
               (F(1<<n,B[j]) if i==j else 0)
               for i in range(n+1) for j in range(n+1))
    for h,sgn,base in ((4,1,9),(2,-1,15)):
        def matrix(i,j):
            # Congruence by diag(1/sqrt(B[i])). Output radicals cancel.
            m=sum(F(A[i][r]*A[j][r+h]+A[i][r+h]*A[j][r],2*(B[r]+B[r+h]))
                  for r in range(n+1-h))
            return sgn*m/(1<<n)-(F(base-cost(n,i),100*B[i]) if i==j else 0)
        mat=[[matrix(i,j) for j in range(n+1)]for i in range(n+1)]
        p=list(pivots(mat))
        assert len(p)==n+1
        print("N",n,"gap",h,"positive rational pivots",len(p),"minimum %.8g"%float(min(p)))
        for i,x in enumerate(p):yield [n,h,i,str(x)]


def read(path):
    raw=path.read_bytes()
    original=sha256(raw).hexdigest()==SHA
    if not original:
        assert sha256(raw).hexdigest()=="41c4ed419d8c9de1b1112dfabe358d5f2a33ffc0695cf29f9a38169a7a54cc8d"
    keys=("img number","scenario","N_+","N_-") if original else (
        "image","scenario","plus","minus")
    seen=set()
    by=defaultdict(list)
    with path.open(encoding="utf-8-sig",newline="") as f:
        for row in csv.DictReader(f):
            idx,s,a,b=map(int,(row[k]for k in keys))
            assert idx not in seen and min(a,b)>=0 and 1<=s<=7
            seen.add(idx)
            by[s].append((idx,a,b))
    assert len(by)==7 and all(len(v)==3816 for v in by.values())
    rows=[]
    for s,v in sorted(by.items()):
        for k,(idx,a,b) in enumerate(sorted(v)):
            n=a+b
            if s in (1,2,7) and n in SIZES:
                rows.append((s,idx,n,a,8*k//len(v),cost(n,a)))
    return rows


def upper(a,n):
    # Upper 99.5% limit for the expected average of independent [0,1]
    # variables with empirical mean a/(55*n). The test is
    # exp(-n*KL(emp||p))<=1/200. Raise both sides to power 55.
    m=55*n
    one=10**8
    assert 0<=a<=m
    if a==m:return F(1)
    lo,hi=a*one//m,one
    c=a**a*(m-a)**(m-a)*one**m
    t=200**55*m**m
    while hi-lo>1:
        mid=(lo+hi)//2
        if t*mid**a*(one-mid)**(m-a)<=c:hi=mid
        else:lo=mid
    return F(hi,one)

def estimate(rows,s,which,omit=None,conf=True):
    v=[x[-1]for x in rows if x[0]==s and x[2]in which and x[-2]!=omit]
    n=len(v)
    q=F(sum(v),55*n)
    label="pool" if len(which)>1 else str(which[0])
    p0=F(9,100)-F(55,100)*q
    t=[s,label,"all" if omit is None else omit+1,n,v.count(0),v.count(18),
       v.count(55),float(q),float(p0),float(p0+F(6,100))]
    if not conf:return t+[""]*6
    p=upper(sum(v),n)
    m=F(9,100)-F(55,100)*p
    margin=m-F(55,2000)
    return t+[float(p),float(m),float(m+F(6,100)),float(margin),
              float(margin+F(6,100)),float(m*100/55)]


def transfer(rows):
    tab=[]
    observed=0
    weights=[]
    deltas=[]
    poly=[1]
    norm=1
    for k in SIZES:
        a=[v for v in rows if v[0]==2 and v[2]==k]
        b=[v for v in rows if v[0]==7 and v[2]==k]
        i=sum(r[-1]!=0 for r in a)
        j=sum(r[3]%2 for r in b)
        m,n=len(a),len(b)
        obs=i+j
        observed+=j
        law=[comb(n,t)*comb(m,obs-t) for t in range(obs+1)]
        norm*=comb(m+n,obs)
        nxt=[0]*(len(poly)+len(law)-1)
        for u,y in enumerate(law):
            for v,x in enumerate(poly):nxt[u+v]+=x*y
        poly=nxt
        assert sum(poly)==norm
        weights.append(F(m*n,m+n))
        deltas.append(F(j,n)-F(i,m))
        tab.append([k,m,i,n,j,float(F(i,m)),float(F(j,n)),float(deltas[-1])])
    tail=F(sum(poly[observed:]),norm)
    W=sum(weights)
    effect=sum(a*b for a,b in zip(deltas,weights))/W
    # sum of squared individual weights over both arms is 1/W
    lower=float(effect)-sqrt(log(200)/(2*float(W)))
    print("Transfer rows",tab)
    print("Upper tail",float(tail),"under 0.005?",tail<F(1,200))
    print("Weighted difference, Hoeffding lower",float(effect),lower)
    return tab,[[observed,str(tail),float(tail),str(W),str(effect),float(effect),lower]]


def save(tag,cols,data):
    if "--save" not in sys.argv:return
    with open("Prism-"+tag+".csv","w",encoding="utf8",newline="") as out:
        wr=csv.writer(out,lineterminator="\n")
        wr.writerow(cols.split())
        wr.writerows(data)


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    cert=[a for n in SIZES for a in verify(n)]
    path=Path("Odd-rows.csv")
    if "--ccd" in sys.argv:path=Path(sys.argv[sys.argv.index("--ccd")+1])
    rows=read(path)
    stats=[]
    for s in (2,1):
        a=estimate(rows,s,SIZES)
        print("Setting",s,"pooled",a)
        stats.append(a)
        for k in SIZES:
            t=estimate(rows,s,[k],conf=False)
            stats.append(t)
            print("Size",k,t[3:10])
        dels=[estimate(rows,s,SIZES,i,conf=False) for i in range(8)]
        stats+=dels
        print("Smallest time-deletion effect (raw)",min(t[8] for t in dels))
    test,scores=transfer(rows)
    save("pivots","N gap pivot value",cert)
    save("conditional","setting N omit_eighth records center near far X contrast4 minus_contrast2 X_upper lower4 lower2 lower4_tv05 lower2_tv05 tv_limit",stats)
    save("transfer","N size2 unequal2 size7 odd7 proportion2 proportion7 difference",test)
    save("comparison","sum_odd tail_exact tail W_exact excess_exact excess lower",scores)


if __name__=="__main__":main()
