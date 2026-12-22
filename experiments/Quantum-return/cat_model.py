"""Ideal dynamics for a six-qubit staggered XY chain (Zhu et al. 2025).
Computational basis product null in the fixed weight-three sector.
Check both staggered sign conventions. All times in ns and inputs in MHz.
"""
import itertools
import numpy as np
import math
from collections import Counter

def model(W,J=-2.,sign=1,n=6,phase=0):
    states=[i for i in range(2**n) if i.bit_count()==n//2]
    aa=int('10'*(n//2),2)
    bb=int('01'*(n//2),2)
    occ = np.array([[int(c) for c in f"{i:0{n}b}"] for i in states])
    H = np.diag(occ @ (float(W)*sign*(-1)**np.arange(n)))
    for i,r in enumerate(states):
        for b in range(n-1):
            u=r^(3<<b)
            if u in states:
                H[i,states.index(u)]=J
    a,b=states.index(aa),states.index(bb)
    psi=np.zeros(len(states),complex)
    psi[a],psi[b]=0.5,0.5*np.sqrt(3)*np.exp(1j*phase)
    return H,psi,states,a,b

def evolve(t,W,**kw):
    H,psi,states,a,b = model(W,**kw)
    E,U=np.linalg.eigh(H)
    # rows <psi| exp(-i H t)
    rows=(np.exp(-2j*np.pi/1000*np.outer(t,E))*(psi.conj()@U))@U.T
    return rows,psi,states,a,b

def margin(t,W,top=6,**kw):
    t=np.asarray(t)
    rows,psi,states,a,b=evolve(t,W,**kw)
    logp=np.log(np.maximum(abs(rows),1.e-19))
    F=abs(rows@psi)
    obs=np.log(np.maximum(F,1.e-19))
    vals=[]
    for i,j,k in itertools.combinations(range(len(t)),3):
        u=(t[j]-t[i])/(t[k]-t[i])
        lim=logp[j]-(1-u)*logp[i]-u*logp[k]
        real=obs[j]-(1-u)*obs[i]-u*obs[k]
        vals.append((real-max(0,lim.max()),real-max(0,lim[a],lim[b]),*[t[r] for r in [i,j,k]],real,lim.max(),f'{states[lim.argmax()]:06b}',min(F[i],F[j],F[k])))
    best=sorted(vals,reverse=True)
    fmt=lambda r:tuple(round(float(x),5) if not isinstance(x,str) else x for x in r)
    print('W',W,'times',t.min(),t.max(),[fmt(r) for r in best[:top]])
    for cutoff in (.2,.4):
        print('F>=',cutoff, [fmt(r) for r in best if r[-1]>=cutoff][:2])
    print('just parents',fmt(max(best,key=lambda x:x[1])))
if __name__=='__main__':
    for W in (0.,1.8,8.):
        H,psi,states,a,b=model(W)
        print('moments',W,np.vdot(psi,H@psi),np.linalg.norm(H@psi-np.vdot(psi,H@psi)*psi))
        margin(np.arange(1.,41.),W,2)
