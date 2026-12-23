"""Optional discovery script for Silent-harmonics.
With Python, NumPy, SciPy and Clarabel, design a free effect for a
given set of deterministic labels by maximizing the distance to the
two spectral constraints. The rational verifier in coherent.py must
accept every resulting object before it is written. No claim depends
on the optimizer's objective. A different solver can give different
valid matrices and may fail to find a feasible point.
"""
from pathlib import Path
import argparse,json
import clarabel as cb
import numpy as np
import scipy.sparse as sp
from scipy.linalg import qr
from coherent import system,verify,D,T

def solve(c,equalities,matrices):
    rows=[np.array(equalities)]
    cones=[cb.ZeroConeT(len(equalities))]
    for Y in matrices:
        n=Y.shape[-1]
        j,i=np.tril_indices(n)
        W=Y[:,i,j]*np.where(i==j,1,np.sqrt(2))
        rows.append(W.T)
        cones.append(cb.PSDTriangleConeT(n))
    A=np.vstack(rows)
    n=len(c)-1
    settings=cb.DefaultSettings()
    settings.verbose=False
    settings.max_threads=1
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=1e-10
    solver=cb.DefaultSolver(sp.csc_matrix((n,n)),c[1:],sp.csc_matrix(-A[:,1:]),A[:,0],cones,settings)
    res=solver.solve()
    return np.r_[1,res.x],str(res.status)

def effect(q,d,yes,no):
    n=q//2
    labels=sorted(set(range(q))-set(yes)-set(no))
    m=len(labels)
    X=np.eye(m*(m+1)//2+2)
    one,t=X[:2];dim=len(one)
    B=np.zeros((dim,m,m))
    i,j=np.triu_indices(m)
    B[2:,i,j]=np.eye(dim-2)
    B[2:,j,i]=np.eye(dim-2)
    L=np.asarray(labels)
    f=np.exp(-2j*np.pi/q*np.outer(L,np.arange(-n,n+1)))
    c=[]
    for k in range(d+1,q):
        a=sum(np.exp(-2j*np.pi*k*y/q) for y in yes)
        row=np.sum(np.einsum('ia,xij,ja->xa',f[:,k:],B,f[:,q-1:k-1:-1]),axis=1)/(q-k)+a*one
        c.extend([row.real,row.imag])
    eye=np.eye(m)
    z,status=solve(-t,c,[B-t[:,None,None]*eye,(one-t)[:,None,None]*eye-B])
    W=np.einsum('xij,x->ij',B,z)
    eig=np.linalg.eigvalsh(W)
    err=max(abs(np.array(c)@z))
    return status,err,min(eig[0],1-eig[-1]),W

def tryone(q,d,yes,no):
    s,e,r,W=effect(q,d,yes,no)
    print('status, magnitude',q,d,s,e,r,flush=True)
    if r<1.e-7 or e>1.e-7:return None
    m,A,b=system(q,d,yes,no)
    A=np.array(A,float)/D
    b=np.array(b,float)/D
    i,j=np.triu_indices(m)
    x=W[i,j]
    _,_,p=qr(A,mode='economic',pivoting=True)
    sel=p[:len(b)]
    L=A[:,sel]
    if L.shape[0]!=L.shape[1] or np.linalg.cond(L)>1e9:
        print('ill-conditioned',L.shape,np.linalg.cond(L));return None
    R=np.linalg.inv(L)
    x[sel]+=R@(b-A@x)
    doc=dict(q=q,d=d,yes=list(map(int,yes)),no=list(map(int,no)),reserve=int(T*r*.4),
          effect=[round(T*t) for t in x],columns=sel.tolist(),
          inverse=[[round(T*v) for v in row] for row in R])
    info=verify(doc)
    print(info,flush=True)
    return doc

choices=[(5,(0,),(1,3)),(7,(0,2),(6,4)),(9,(0,2),(8,4)),(11,(0,2),(10,4,6)),
         (13,(0,2),(12,8,4)),(15,(0,2,4),(14,10,6)),(17,(0,2,4,6),(16,14,12,10,8)),
         (19,(0,2,4),(18,14,10,6)),(23,(0,2,4,6),(22,15,8)),
         (29,(0,2,4,6,8),(28,22,16,10)),(31,(0,2,4,6,8),(30,26,22,18,14,10)),
         (37,(0,2,4,6,8,10),(36,32,28,24,20,16,12)),(41,(0,2,4,6,8),(40,30,20,10))]

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--q',type=int,choices=[k[0] for k in choices])
    p.add_argument('--output',type=Path)
    z=p.parse_args()
    out=[]
    for q,A,B in choices:
        if z.q and z.q!=q:continue
        doc=tryone(q,(q+1)//2,list(A),list(B))
        if doc is None:raise ValueError(q)
        out.append(doc)
    if z.output:
        with z.output.open('xb') as fh:
            fh.write((json.dumps(out,separators=(',',':'))+'\n').encode())
