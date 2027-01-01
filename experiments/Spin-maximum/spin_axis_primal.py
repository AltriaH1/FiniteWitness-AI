"""Optional search used for the post hoc examples. Verification is independent.
Numerical optimizers can return different ensembles. Writes to a new trial file.
"""
import json
from math import comb,pi,tan
from pathlib import Path
import sys
import numpy as np
from itertools import combinations
from scipy.optimize import linprog
from spin_three_scans import CASES,panels,weights,rot
from spin_axis_design import grid,effects

def oracle(U,W):
    D=len(W)
    c=np.array(list(combinations(range(D),3)))
    m=U.conj().transpose(0,2,1)@(W@U)
    a=m[:,c[:,:,None],c[:,None,:]]
    v=np.linalg.eigvalsh(a)[:,:,-1]
    i=v.argmax(axis=0)
    j=np.arange(len(c))
    x,y=np.linalg.eigh(a[i,j])
    b=U[i[:,None,None],np.arange(D)[None,:,None],c[:,None,:]]
    z=(b@y[:,:,-1,None])[:,:,0]
    assert np.max(abs((z.conj()*(z@W)).sum(1)-x[:,-1]))<1e-13
    return x[:,-1],i,c,y[:,:,-1],z

def solve(p,L,flag=False,n=1,m=1,lim=45,tol=2e-5,den=89,verbose=False):
    D=2*L
    t=90*D
    H=effects(L,den)
    P=p.mid[:,p.selected()]
    if flag:H=H*np.repeat(P.sum(1),D)[:,None]
    obj=P.ravel()/90
    U=grid(L,n,m)
    u=weights(L)
    v=np.r_[np.eye(D),u[None,:]]
    probs=(v[:,:,None]*v[:,None,:]).reshape(len(v),-1)@H.T
    where=[(0,np.arange(i,i+3)%D,np.array([1.,0.,0.]))for i in range(D)]
    where.append((0,np.array([L-3,L-1,L+1]),u[[L-3,L-1,L+1]]))
    for step in range(lim):
        A=np.c_[probs,-np.ones(len(probs))]
        res=linprog(np.r_[-obj,1.],A,np.zeros(len(A)),bounds=[(0,1)]*t+[(None,None)],
                    options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
        assert res.success,res.message
        w=res.x[:-1]
        x=res.x[-1]
        W=(w@H).reshape(D,D)
        s,i,c,y,z=oracle(U,W)
        cap=max(s)
        lam=-res.ineqlin.marginals
        tv=np.maximum(lam@probs-obj,0).sum()
        assert abs(lam.sum()-1)<1e-6 and abs(tv-(-res.fun+(0 if flag else 1-obj.sum())))<1e-6
        if verbose and step%5==0:print(step,len(lam),sum(lam>1e-9),tv,cap-x,flush=True)
        if cap-x<tol or step==lim-1:
            keep=np.where(lam>2e-9)[0]
            return tv,[(lam[k],*where[k])for k in keep],step,cap-x
        keep=s>x+tol*.04
        for u0,c0,y0 in zip(i[keep],c[keep],y[keep]):
            where.append((u0,c0,y0))
        v=z[keep]
        extra=(v[:,:,None]*v[:,None,:].conj()).real.reshape(len(v),-1)@H.T
        probs=np.r_[probs,extra]
        if len(probs)>360 and step%6==5:
            keep=np.r_[res.ineqlin.residual<.0001,np.full(len(extra),True)]
            probs=probs[keep]
            where=[l for l,b in zip(where,keep)if b]



def encode(L,trial):
    A=10**8
    B=round(A*tan(pi*{4:103/200,3:102/200}[L]))
    terms=[]
    for mass,u0,sites,y in trial:
        s=int(u0%2)*(-1)**int(u0//2)
        phase=y[np.argmax(abs(y))]
        v=y*phase.conjugate()/abs(phase)
        assert max(abs(v.imag))<1e-10
        c=[round(float(x)*(-1)**int(i*(u0//2))*comb(2*L-1,int(i))**.5*10**8)
           for i,x in zip(sites,v.real)]
        terms.append([round(float(mass)*10**10),s,list(map(int,sites)),c])
    return dict(axis=[A,B],terms=terms)


def main(path):
    x={p.name:p for p in panels(path)}
    out={}
    for tag,L,name in [('full8',4,'S7-U3'),('full6',3,'S9-U3'),('flag6',3,'S9-U3')]:
        tv,trial,step,err=solve(x[name],L,tag=='flag6')
        out[tag]=encode(L,trial)
        print(tag,len(trial),tv,step,err)
    path=Path('Spin-axis-three-trial.json')
    with path.open('x',encoding='ascii',newline='')as f:
        f.write(json.dumps(out,separators=(',',':'))+'\n')


if __name__=='__main__':
    main(sys.argv[1]if len(sys.argv)>1 else 'Equator-bins.csv')
