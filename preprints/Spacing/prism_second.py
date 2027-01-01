"""Independent arithmetic checks on the retrospective comparisons.

Use the authors' table of rotation histograms instead of the per-shot file.
Build the rotation by diagonalizing Jx instead of generating polynomials.
Also evaluate the Gaussian phase mixture by quadrature on the finite model.
Requires Python 3.10+ and NumPy. Assertions required.
"""
import csv
import hashlib
from math import comb,exp,fsum,log,pi,sqrt
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import sys
import numpy as np
from prism_spacing import pairs,average


def read_table(name):
    with open(name,newline="",encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def algebra(n):
    a=np.arange(1,n+1)
    t=np.sqrt(a*(n+1-a))/2
    vals,U=np.linalg.eigh(np.diag(t,1)+np.diag(t,-1))
    assert np.max(abs(vals-np.arange(-n//2,n//2+1)))<1e-12
    # Sign convention for eigenvectors cannot affect these eigenvalues.
    p=np.sqrt([comb(n,j) for j in range(n+1)])
    x=np.array([0 if i==0 else 18 if i==1 else 55 for i in abs(vals).round()])
    tab=read_table("Prism-pivots.csv")
    for h,s,c in [(2,-1,15),(4,1,9)]:
        ref=np.zeros((n+1+h,n+1))
        ref[:n+1,:]+=np.diag(p)
        ref[h:,:]+=np.diag(p)
        ref/=np.linalg.norm(ref,axis=1)[:,None]
        op=ref.T@ref/2
        cross=op-np.diag(np.diag(op))
        assert np.linalg.eigvalsh(op).min()>-1e-12
        assert np.linalg.eigvalsh(op).max()<1+1e-12
        mat=s*(U.T@cross@U)-np.diag((c-x)/100)
        assert np.linalg.eigvalsh(mat)[0]>1e-4
        # Reversing and changing the signs of the eigenbasis preserves
        # the determinant. Undo the diagonal congruence.
        q=F(1)
        for row in tab:
            if int(row["N"])==n and int(row["gap"])==h:
                q*=F(row["value"])*comb(n,int(row["pivot"]))
        assert abs(float(q)/np.linalg.det(mat)-1)<1e-10
        # Independent check on the ideal input and its fully dephased version.
        observed=U[:,n//2]
        v=pairs(n//2,n//2,4)[h-1]
        assert abs(observed@op@observed-v[0])<1e-11
        assert abs(observed@cross@observed-v[2])<1e-11
    return True


def empirical(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==(
        "e0260a9f8326110fa37bdf92aa4c0e8c7545bc7b29a5c184399f65fdb756942e")
    s=1
    counts={}
    with path.open(newline="") as f:
        for row in csv.reader(f):
            if row and row[0].startswith("theta"):s+=1
            if row and row[0].startswith("N="):
                n=int(row[0][2:])
                counts[s,n]=list(map(int,filter(None,row[1:])))
                assert len(counts[s,n])==n+1
    assert s==7
    laws=[]
    observed=0
    X=[]
    raw=read_table("Prism-transfer.csv")
    for i,n in enumerate((8,10,12)):
        a,b=counts[2,n],counts[7,n]
        assert algebra(n)
        na,nb=sum(a),sum(b)
        un=na-a[n//2]
        odd=sum(b[1::2])
        assert [na,un,nb,odd]==[int(raw[i][k])for k in ("size2","unequal2","size7","odd7")]
        observed+=odd
        m=un+odd
        # Condition on labels of m selected events; use the dual counting formula.
        law=[F(comb(m,j)*comb(na+nb-m,nb-j),comb(na+nb,nb))
             for j in range(m+1)]
        assert sum(law)==1
        laws.append(law)
        for j,num in enumerate(a):
            v=abs(j-n//2)
            X.extend([0 if v==0 else (18/55 if v==1 else 1)]*num)
    prob=sum(x*y*z for (i,x),(j,y),(k,z) in product(*(enumerate(v)for v in laws))
             if i+j+k>=observed)
    assert prob==F(read_table("Prism-comparison.csv")[0]["tail_exact"])
    out=read_table("Prism-conditional.csv")[0]
    avg=fsum(X)/len(X)
    p=float(out["X_upper"])
    def KL(q):
        return avg*log(avg/q)+(1-avg)*log((1-avg)/(1-q))
    assert KL(p-1.00001e-8)*len(X)<log(200)<KL(p)*len(X)
    assert abs(.09-.55*(p+.05)-float(out["lower4_tv05"]))<1e-12
    print("All six matrices, measured bins, rational tail and KL bound checked")


def phase():
    nodes,w=np.polynomial.hermite.hermgauss(56)
    w=w/sqrt(pi)
    data=[]
    for t in [1,4]:
        n=50000*t
        for g in (8000*t,8617*t):
            v=pairs(n,g,16)
            for degrees in [0,3,6,7,7.35246860833,8,9,12]:
                sigma=degrees*pi/180
                q=[]
                for h,(_,b,z) in enumerate(v,1):
                    f=exp(-.5*(h*sigma)**2)
                    # Direct Gaussian mixture including the dephased part.
                    rotation=np.cos(h*sqrt(2)*sigma*nodes)
                    actual=float(w@(b+z*rotation))
                    assert abs(actual-(b+z*f))<3e-13
                    pred=.5+f*(average(n,g,h)-.5)
                    q.append([n,g,h,degrees,actual,pred,actual-pred])
                finite=1+max(range(len(q)),key=lambda i:q[i][4])
                limit=1+max(range(len(q)),key=lambda i:q[i][5])
                for r in q:data.append(r+[finite,limit])
                if t==4:print("n g degrees",n,g,round(degrees,4),"finite limit",finite,limit)
    print("Compared",len(data),"finite phase mixtures, max error",max(abs(row[6])for row in data))
    return data


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    path=Path("extended_data_figure_5.csv")
    if "--fig" in sys.argv:path=Path(sys.argv[sys.argv.index("--fig")+1])
    empirical(path)
    data=phase()
    if "--save" in sys.argv:
        with open("Prism-phase.csv","w",newline="",encoding="utf8") as f:
            writer=csv.writer(f,lineterminator="\n")
            writer.writerow("n g gap sigma_deg finite predicted difference finite_max_to_16 limit_max_to_16".split())
            writer.writerows(data)
