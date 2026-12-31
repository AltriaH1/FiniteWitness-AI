"""Swap refinement. Each proposal only touches the twenty closest cells."""
import numpy as np
from numba import njit
from tw_geometry import cells


def neighbours(side):
    x=cells(side)
    r=((x[:,None,:]-x[None,:,:])**2).sum(2)
    lookup=np.full(r.max()+1,-1,dtype='i')
    lookup[[1,2,4,5]]=np.arange(4)
    slot=np.full((len(x),20),-1,dtype='i')
    ring=np.zeros_like(slot)
    for i,d in enumerate(lookup[r]):
        j=np.flatnonzero(d>=0)
        v=j[np.argsort(d[j],kind='stable')]
        slot[i,:len(v)]=v
        ring[i,:len(v)]=d[v]
    return slot,ring


@njit
def at(cell,item,other,state,W,slot,ring):
    if item<0:
        return 0.
    val=0.
    for i in range(20):
        p=slot[cell,i]
        if p<0:
            break
        j=state[p]
        if j>=0 and j!=other:
            val+=W[ring[cell,i],item,j]
    return val


@njit
def energy(state,W,slot,ring):
    acc=0.
    for i,j in enumerate(state):
        acc+=at(i,j,-1,state,W,slot,ring)
    return .5*acc


@njit
def difference(p,q,state,W,slot,ring):
    a,b=state[p],state[q]
    return (at(p,b,a,state,W,slot,ring)+at(q,a,b,state,W,slot,ring)
          -at(p,a,b,state,W,slot,ring)-at(q,b,a,state,W,slot,ring))


@njit
def thermal(state,W,slot,ring,seed,T,steps):
    np.random.seed(seed)
    n=len(state)
    current=energy(state,W,slot,ring)
    hist=current
    winner=state.copy()
    for sweep in range(steps):
        temp=T*(.22/T)**(sweep/(steps-1))
        for j in range(10*n):
            p=np.random.randint(n)
            mode=np.random.random()
            if mode<.25:
                q=np.random.randint(n)
            elif mode<.6:
                q=slot[p,np.random.randint(4)]
            else:
                q=slot[p,np.random.randint(20)]
            if q<0 or p==q or state[p]==state[q]:
                continue
            d=difference(p,q,state,W,slot,ring)
            if d>=0. or np.random.random()<np.exp(d/temp):
                state[p],state[q]=state[q],state[p]
                current+=d
                if current>hist+1e-6:
                    hist=current
                    winner=state.copy()
    assert abs(energy(winner,W,slot,ring)-hist)<1.e-4
    return winner,hist


@njit
def polish(state,W,slot,ring,maxsteps=128):
    for _ in range(maxsteps):
        best=1.e-6
        left=-1
        right=-1
        for p in range(len(state)):
            for q in range(p):
                if state[p]==state[q]:
                    continue
                d=difference(p,q,state,W,slot,ring)
                if d>best:
                    best=d
                    left,right=p,q
        if left<0:
            break
        state[left],state[right]=state[right],state[left]
    return state,energy(state,W,slot,ring)


def roundtrip(p,side,W,params,seed,temp,steps):
    n=len(p)
    state=np.full(side*side,-1,dtype='i')
    state[p[:,0]*side+p[:,1]]=np.arange(n)
    assert (state>=0).sum()==n
    if temp:
        state,_=thermal(state,W,*params,seed,temp,steps)
    state,en=polish(state,W,*params)
    result=np.zeros((n,2),dtype=int)
    result[state[state>=0]]=cells(side)[state>=0]
    return result,en
