"""Optional numerical search for post hoc score tables and free-state fits.
The integer certificates do not rely on replaying this optimization.
Run with single-threaded BLAS to reduce platform-dependent variation.
"""
import json
import math
from pathlib import Path
import sys
from spin_axis_design import rot,grid,viol
from spin_axis_design import effects
from spin_three_scans import CASES, panels
import numpy as np
from scipy.optimize import linprog
import scipy.sparse as sparse

def fit(p,L,den=89,steps=160,show=False):
    # Real density matrices suffice because the measurement matrices are real.
    D=2*L
    d=D*D
    t=90*D
    obs=p.mid[:,p.selected()]
    H=effects(L,den)*90
    A=sparse.hstack([sparse.csr_matrix(H),-sparse.eye(t)],format='csr')
    b=obs.ravel()
    eq=np.r_[np.eye(D).ravel(),np.zeros(t)][None,:]
    c=np.r_[np.zeros(d),np.ones(t)/90]
    lo=[(-1,1)]*d+[(0,None)]*t
    outside=np.empty((0,d))
    best=1
    for j in range(steps):
        M=sparse.vstack([A,sparse.hstack([sparse.csr_matrix(outside),sparse.csr_matrix((len(outside),t))])])
        v=linprog(c,M,np.r_[b,np.zeros(len(outside))],eq,[1],bounds=lo,
            options={'primal_feasibility_tolerance':1e-8})
        assert v.success,v.message
        r=v.x[:d].reshape(D,D)
        r=.5*(r+r.T)
        z,u=np.linalg.eigh(r)
        neg=z<-1e-7
        y=np.maximum(z,0)
        q=(u*(y/y.sum()))@u.T
        val=H@q.ravel()
        tv=np.maximum(val-b,0).sum()/90
        if tv<best:
            best=tv
            optimal=q
            vec=val.reshape(90,D)
        if show and j%10==0:print(j,z.round(5),v.fun,best)
        if best-v.fun<.00001 or not np.any(neg):break
        inc=np.array([-np.outer(s,s).ravel() for s in u[:,neg].T])
        outside=np.vstack((outside,inc))
    return v.fun,best,optimal,vec

def test(p,L,ds=(89,90),k=2,n=60,m=24,iters=80,say=False):
    N=2*L
    rows=p.mid[:,p.selected()]
    obj=rows.ravel()/90
    H=[effects(L,d) for d in ds]
    U=grid(L,n,m)
    A=np.empty((0,len(obj)+1))
    y=[np.eye(N) for h in H]
    best=-1
    for step in range(iters):
        for h,v in zip(H,y):
            W=(v[:,:,None]*v[:,None,:].conj()).real.reshape(len(v),N*N)@h.T
            A=np.vstack([A,np.c_[W,-np.ones(len(W))]])
        B=linprog(np.r_[-obj,1.],A,np.zeros(len(A)),bounds=(0,1),
               options={'dual_feasibility_tolerance':1e-8,'primal_feasibility_tolerance':1e-8})
        assert B.success,B.message
        w=B.x[:-1]; score=w@obj; C=B.x[-1]
        y=[];cap=-1
        for h in H:
            Q=(w@h).reshape(N,N)
            z,v=viol(Q,U,k,7)
            cap=max(cap,z[0]);y.append(v[z>C+1e-6])
        if say and step%5==0:print('step',step,len(A),score,cap,C,best,flush=True)
        if score-cap>best:
            best=score-cap
            sol=w,score,cap,C
        if cap-C<1.1e-6:break
        if len(A)>800 and step%10==0:
            keep=B.ineqlin.residual<0.0003
            A=A[keep]
    return sol,step


def main(src):
    out={}
    for p in panels(src):
        if p.name not in ['S7-U3','S9-U3']:continue
        L=CASES[p.name]
        d=2*L
        n=d-1
        _,tv,r,_=fit(p,L,steps=100)
        (w,score,cap,_),step=test(p,L,(89,90),n=52,m=26,iters=75)
        A=np.round(w.reshape(90,d)*10000).astype(int)
        U=rot(L,2*math.pi*{4:103/200,3:102/200}[L])
        v=U@r@U.T
        c=np.sqrt([math.comb(n,i)for i in range(d)])
        R=np.rint(np.outer(c,c)*(v+np.eye(d)*1e-9)*1e11).astype(np.int64)
        assert (R==R.T).all() and np.linalg.eigvalsh(R)[0]>0
        print(p.name,'free TV',tv,'step',step,'sampling gap',score-cap)
        out[str(L)]=dict(operator_weights=A.tolist(),state_matrix=R.tolist())
    target=Path('Spin-axis-fit-trial.json')
    with target.open('x',encoding='ascii',newline='')as f:
        f.write(json.dumps(out,separators=(',',':'))+'\n')


if __name__=='__main__':
    main(sys.argv[1]if len(sys.argv)>1 else 'Equator-bins.csv')
