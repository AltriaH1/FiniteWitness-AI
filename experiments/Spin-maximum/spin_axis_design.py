"""Build fixed score weights from an ideal state. No observations as inputs."""
from math import pi
from itertools import combinations
import csv
import numpy as np
from scipy.optimize import linprog
import scipy.linalg as la
import sys
from pathlib import Path

def unit(u):
    return u/la.norm(u)


def rot(L,t):
    k=np.arange(1,2*L)
    g=np.sqrt(k*(2*L-k))/2
    return la.expm(t*(np.diag(g,-1)-np.diag(g,1)))


def weights(L):
    u=np.sqrt(1-1/L**2)
    n=np.arange(-L,L)
    return unit(10*u*np.sqrt(1-4/L**2)*(n==-3)+39.*(n==-1)-24*u*(n==1))





def effects(L,den):
    shift={4:103/200,3:102/200,2:151/300}[L]
    U=np.stack([rot(L,t)for t in 2*pi*(np.arange(90)/den+shift)])
    return (U[:,:,:,None]*U[:,:,None,:]).reshape(-1,(2*L)**2)/90


def grid(L,n,m):
    # Opposite axes reverse the order of magnetic levels. Complex conjugation
    # reflects the azimuth, so the northern half with 0<=phi<=pi suffices.
    D=2*L
    Y=np.stack([rot(L,v)for v in np.arange(n+1)*pi/(2*n)])
    z=np.exp(1j*np.outer(np.arange(m+1)*pi/m,np.arange(D)))
    return (z[:,None,:,None]*Y[None,:,:,:]).reshape(-1,D,D)


def viol(W,U,k,nout=32):
    D=len(W)
    m=U.conj().transpose(0,2,1)@(W@U)
    d=m.diagonal(axis1=1,axis2=2).real
    if k==1:
        idx=np.argsort(-d.ravel(),kind='stable')[:nout]
        a,b=np.unravel_index(idx,d.shape)
        return d[a,b],U[a,:,b]
    a,b=np.array(list(combinations(range(D),2))).T
    val=(d[:,a]+d[:,b])/2+np.hypot((d[:,a]-d[:,b])/2,abs(m[:,a,b]))
    # Return distinct high violations and the worst for each column pair.
    idx=np.argsort(-val.ravel(),kind='stable')[:nout]
    i,j=np.unravel_index(idx,val.shape)
    i=np.r_[i,val.argmax(axis=0)]
    j=np.r_[j,np.arange(len(a))]
    sub=np.stack([U[i,:,a[j]],U[i,:,b[j]]],axis=2)
    sm=sub.conj().transpose(0,2,1)@(W@sub)
    sq,z=np.linalg.eigh(sm)
    y=(sub@z[:,:,1:])[:,:,0]
    assert max(abs(val[i,j]-sq[:,1]))<2e-14
    return sq[:,1],y


def design(L,k,denoms=(89,90),n=24,m=12,iterations=36,verbose=False):
    D=2*L
    v=weights(L)
    H=[effects(L,d) for d in denoms]
    obj=[h@np.outer(v,v).ravel() for h in H]
    U=grid(L,n,m)
    # w in [0,1], lower score on ideal target, cap on all alternatives.
    A=[np.c_[-np.stack(obj),np.ones(len(H)),np.zeros(len(H))]]
    y=[np.eye(D) for h in H]
    best=-1
    for step in range(iterations):
        for V,h in zip(y,H):
            p=(V[:,:,None]*V[:,None,:].conj()).real.reshape(len(V),D*D)@h.T
            A.append(np.c_[p,np.zeros(len(V)),-np.ones(len(V))])
        B=np.vstack(A)
        r=linprog(np.r_[np.zeros(len(H[0])),-1.,1.],B,np.zeros(len(B)),bounds=(0,1),
                  options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
        assert r.success,r.message
        w=r.x[:-2]
        score,t=r.x[-2:]
        y=[]
        cap=-1
        for h in H:
            W=(w@h).reshape(D,D)
            values,vectors=viol(W,U,k,12)
            cap=max(cap,values[0])
            y.append(vectors[values>t+1e-6])
        if score-cap>best:
            best=score-cap
            sol=(w,score,cap,t)
        if verbose:print(step,len(B),score,cap,t,score-cap)
        if cap<t+1.1e-6:break
    return sol

CASES=[(4,2),(3,2),(4,1),(3,1),(2,1)]
SCALE=10000

def main():
    rows=[]
    for L,k in CASES:
        w,score,cap,t=design(L,k,(89,90),96,40,80)
        w=np.rint(w*SCALE).astype(int)
        assert w.min()>=0 and w.max()<=SCALE
        print('L',L,'k',k,'approximate design before rounding',
              round(score,7),round(cap,7),'active gap',round(cap-t,8))
        for i,row in enumerate(w.reshape(90,2*L)):
            rows.append([L,k,i,*row])
        U=grid(L,180,100)
        for d in (89,89.5,90):
            W=(w@effects(L,d)/SCALE).reshape(2*L,2*L)
            alt=viol(W,U,k)[0][0]
            print(' ',d,round(weights(L)@W@weights(L),7),round(alt,7))
    if '--save' in sys.argv:
        # Do not overwrite the fixed reference table.
        dst=Path('Spin-axis-trial.csv')
        with dst.open('x',encoding='ascii',newline='')as f:
            u=csv.writer(f,lineterminator='\n')
            u.writerow(['L','k','index','weights_in_descending_measured_order_divide_by_10000'])
            u.writerows(rows)

if __name__=='__main__':main()
