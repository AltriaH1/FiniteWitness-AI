"""Numerical cross-check using the spectral theorem for angular momentum.

This is a diagnostic independent of the optimizer. It does not replace
the exact sphere and interval proofs. Run after the exact programs.
"""
from itertools import combinations
from pathlib import Path
from math import comb,atan2,pi
import csv
import json
import sys

import numpy as np
import spin_axis_certificate as sp
from spin_axis_distances import CAP,NAMES
from spin_axis_three import density


def rotations(L):
    N=2*L-1
    m=np.arange(N+1)-N/2
    j=N/2
    b=np.sqrt((j+m[1:])*(j-m[1:]+1))/2
    h=1j*(np.diag(b,-1)-np.diag(b,1))
    x,V=np.linalg.eigh(h)
    assert np.max(abs(x-m))<2e-14
    def turn(t):
        z=(V*np.exp(-1j*np.asarray(t)[...,None]*m)[...,None,:])@V.conj().T
        assert np.max(abs(z.imag))<1e-14
        return z.real
    return turn


def check_mixture(L,trial):
    N=2*L-1
    turn=rotations(L)
    c=np.sqrt([comb(N,i)for i in range(N+1)])
    A,B=trial['axis']
    R=np.zeros((N+1,N+1))
    for mass,side,sites,coeff in trial['terms']:
        theta=2*atan2(B,A)+side*pi/2
        a=turn(theta)[:,sites]@(np.array(coeff)/c[sites])
        R+=mass*np.outer(a,a)/(a@a)
    R/=np.trace(R)
    Z=np.array(density(L,trial),float)/np.outer(c,c)
    Z/=np.trace(Z)
    err=np.max(abs(Z-R))
    assert err<2e-13
    return err


def bern(B,t,u):
    # Evaluate the unnormalized tensor Bernstein representation directly.
    a=len(B)-1
    b=len(B[0])-1
    x=np.array([t**i*(1-t)**(a-i)for i in range(a+1)])
    y=np.array([u**i*(1-u)**(b-i)for i in range(b+1)])
    return x@np.array(B,float)@y


def audit(L,k,table,ceiling,rng):
    D=2*L
    N=D-1
    w=np.array(table)/10000
    turn=rotations(L)
    c=np.sqrt([comb(N,i)for i in range(D)])
    delta=(ceiling-2)/10000
    pairs=list(combinations(range(D),2))
    a,b=np.array(pairs).T
    # Include poles, complex phases, both hemispheres and arbitrary rates.
    polar=np.r_[0,pi/2,pi,rng.uniform(0,pi,193)]
    phi=np.r_[0,pi,pi/2,rng.uniform(0,2*pi,193)]
    V=np.exp(1j*phi[:,None,None]*np.arange(D)[None,:,None])*turn(polar)
    def matrix(g):
        t=2*pi*np.arange(90)*(1/90+g/(8010*sp.PARTS))
        R=turn(t)
        return np.einsum('rai,ra,raj->ij',R,w,R)/90
    def test(W):
        z=V.conj().transpose(0,2,1)@(W@V)
        d=z.diagonal(axis1=1,axis2=2).real
        if k==1:return d.max()
        return ((d[:,a]+d[:,b])/2+np.hypot((d[:,a]-d[:,b])/2,abs(z[:,a,b]))).max()
    peak=operr=polyerr=interp=0
    for g in range(sp.PARTS+1):
        Q=sp.operator(N,table,g)
        H=matrix(g)
        W=np.outer(c,c)*Q/sp.S
        operr=max(operr,np.linalg.norm(W-H,2))
        peak=max(peak,test(H))
        if g<sp.PARTS:
            J=matrix(g+1)
            for t in [.5,*rng.random(3)]:
                Y=matrix(g+t)
                interp=max(interp,np.linalg.norm(Y-((1-t)*H+t*J),2))
                peak=max(peak,test(Y))
        x,y=rng.random((2,3))
        for t,z in [(0.,0.),(1.,1.),*zip(x,y)]:
            P=np.exp(1j*np.arccos(2*z-1)*np.arange(D))[:,None]*turn(2*np.arctan(t))
            R=delta*np.eye(D)-P.conj().T@W@P
            m=int(rng.integers(D))
            threshold=(ceiling-2)*(sp.S//10000)
            v=sp.one(Q,m,threshold)
            val=bern(sp.patch(v),t,z)/sp.S/(1+t*t)**N
            polyerr=max(polyerr,abs(val-R[m,m]))
            if k==2:
                n=(m+int(rng.integers(1,D)))%D
                u=sp.one(Q,n,threshold)
                box=sp.patch(sp.two(Q,m,n,v,u))
                val=bern(box,t,z)/sp.S**2/(1+t*t)**(2*N)
                exact=R[m,m]*R[n,n]-abs(R[m,n])**2
                polyerr=max(polyerr,abs(val-exact))
    assert operr<1e-10 and polyerr<1e-10 and interp<float(sp.errors(N)[1])+1e-13
    assert peak<ceiling/10000
    return [peak,operr,polyerr,interp]


def main(path,save):
    if not __debug__:raise RuntimeError('Enable assertions')
    rng=np.random.default_rng(270101)
    tables=[('fixed',L,k,A,sp.TARGET[L,k])for (L,k),A in sp.read().items()]
    fits=json.loads(Path(__file__).with_name('Spin-axis-fit.json').read_bytes())
    trials=json.loads(Path(__file__).with_name('Spin-axis-three.json').read_bytes())
    with path.open(encoding='ascii',newline='')as f:
        rows=list(csv.reader(f))[1:]
    results=[]
    for key,L in [('full8',4),('full6',3),('flag6',3)]:
        e=check_mixture(L,trials[key])
        print(key,'matrix discrepancy',format(e,'.3g'))
        T=fits[str(L)]['operator_weights']
        cap=CAP[L]
        if key=='flag6':
            p=[r for r in rows if r[0]==NAMES[L]]
            a=1-np.array([[int(r[2])+int(r[9])]for r in p])/256
            T=np.ceil(a*np.array(T)).astype(int).tolist()
            cap=6126
        tables.append((key,L,2,T,cap))
    for key,L,k,A,cap in tables:
        vals=audit(L,k,A,cap,rng)
        print(key,L,k,*[format(x,'.7g')for x in vals],flush=True)
        results.append([key,L,k,cap,*[format(x,'.7g')for x in vals]])
    if save:
        with open('Spin-axis-audit.csv','w',encoding='ascii',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('table L k cap_ten_thousandths sampled_max operator_error polynomial_error interpolation_error'.split())
            w.writerows(results)


if __name__=='__main__':
    a=[n for n in sys.argv[1:]if n!='--save']
    main(Path(a[0]if a else 'Equator-bins.csv'),'--save'in sys.argv)
