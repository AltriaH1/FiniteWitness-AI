"""Synthetic compatibility checks for phase clocks.
No experimental data. The exact proof is in Silent-harmonics.md.
Run Python 3.12 with NumPy. Optional --exact uses SymPy as well.
"""
from functools import lru_cache
import argparse
import numpy as np

def radices(q):
    a=2
    out=[]
    while q>1:
        if q%a:a+=1
        else:out.append(a);q//=a
    return out

def law(q):
    assert q>=7 and q%4==3
    r=(q-3)//4
    h=1.
    u=np.zeros(q)
    u[0]=1.
    for k in range(1,r+1):
        h*=np.sin((2*k-1)*np.pi/q)/np.sin(2*k*np.pi/q)
        u[2*k]=u[2*k-2]+(-1)**k*h
    for k in range(r):u[4*r-2*k]=u[2*k]
    assert np.all((0<=u)&(u<=1)) and u[0]==1 and max(u[1::2])==0
    return u

def response(q,spacing=1):
    # Dense state plus the effect on a single physical string per
    # occupied charge. Local projections count ones. The effect is set
    # to zero on the orthogonal complement of this q-dimensional span.
    u=law(q);n=(q-1)*spacing
    t=np.arange(q)*2*np.pi/(spacing*q)
    k=np.arange(q)*spacing
    S=np.exp(-1j*np.outer(t,k))/np.sqrt(q)
    assert np.max(abs(S@S.conj().T-np.eye(q)))<5e-13
    E=S.T@(u[:,None]*S.conj())
    assert np.max(abs(E-E.T.conj()))<1e-14
    eig=np.linalg.eigvalsh(E)
    assert min(eig)>-2e-13 and max(eig)<1+2e-13
    P=np.diag(S.conj()@E@S.T)
    assert max(abs(P-u))<4e-13
    for j in range(1,q):
        assert abs(P[j if j%2 else -j])<4e-13
    d=np.arange(2*n+1)
    V=np.exp(-2j*np.pi*np.outer(d,k)/(2*n+1))/np.sqrt(q)
    y=np.sum((V.conj()@E)*V,axis=1)
    f=np.fft.fft(y)/(2*n+1)
    A=np.fft.fft(u)
    assert max(abs(f[k]-A*(q-np.arange(q))/q**2))<5e-13
    r=(q-3)//4
    want=set(range((r+1)*spacing,(q-r)*spacing,spacing))
    got=set(np.nonzero(abs(f[1:n+1])>1e-10)[0]+1)
    assert want==got
    return max(want),abs(f[n])

def exact(q):
    import sympy as s
    # Independent calculation in the polynomial ring modulo Phi_q.
    # Conjugation of a primitive root is substitution by its inverse.
    x=s.Symbol('x')
    cyc=s.Poly(s.cyclotomic_poly(q,x),x,domain=s.ZZ)
    r=(q-3)//4
    def poly(d):return s.Poly(d,x,domain=s.ZZ).rem(cyc)
    def phase(d):return poly(x**(d%q))
    c=[poly(1)]
    for j in range(1,r+1):
        b=[poly(1),-phase(2*j)-phase(-2*j),poly(1)]
        t=[poly(0)]*(len(c)+2)
        for i,v in enumerate(c):
            for l,w in enumerate(b):
                t[i+l]=(t[i+l]+v*w).rem(cyc)
        c=t
    assert c[0]==c[-1]==poly(1) and list(reversed(c))==c
    assert all(v.is_zero is False for v in c)
    vanished=[]
    for j in range(1,q):
        v=sum((b*phase(2*j*i) for i,b in enumerate(c)),poly(0)).rem(cyc)
        if v.is_zero:vanished.append(j)
    assert vanished==list(range(1,r+1))+list(range(q-r,q))
    return vanished

def depth_check(q):
    # Choose a factor whose set contains the least positive digit.
    # The possible maximal spans in a complete splitting are also
    # checked directly by recursively splitting the remaining set.
    @lru_cache(None)
    def split(S):
        best=max(S)
        blocks=1
        if len(S)<4:return best,blocks
        @lru_cache(None)
        def go(a,b):
            nonlocal best,blocks
            pairs=[i+j for i in a for j in b]
            U=set(S)
            if len(pairs)!=len(set(pairs)) or not set(pairs)<=U:return
            if len(pairs)==len(S):
                if min(len(a),len(b))>1:
                    x,m=split(a);y,n=split(b)
                    best=min(best,max(x,y))
                    blocks=max(blocks,m+n)
                return
            t=min(U-set(pairs))
            go(a+(t,),b)
            if len(a)>1:go(a,b+(t,))
        go((0,),(0,))
        return best,blocks
    p=radices(q)
    assert split(tuple(range(q)))==(q-q//p[0],len(p))
    return split(tuple(range(q)))

def mixed(rad,m):
    # Verify the converse by convolving actual block laws. The order
    # can be arbitrary. The overall charged orbit must be orthogonal.
    p=np.ones(1);s=1
    for b in rad:
        a=np.zeros((b-1)*s*m+1)
        a[::s*m]=1/b
        p=np.convolve(p,a)
        s*=b
    assert len(p)==m*(s-1)+1
    goal=np.zeros_like(p);goal[::m]=1/s
    assert np.max(abs(p-goal))<1e-14

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--exact',action='store_true')
    z=a.parse_args()
    for q in range(2,49):
        depth_check(q)
        p=radices(q)
        for m in (1,2,3,5):
            mixed(p,m);mixed(p[::-1],m)
    print('Depth and maximal block count checked exhaustively through 48 clock labels.')
    for q in range(7,104,4):
        d,e=response(q)
        assert response(q,3)[0]==3*d
        if q<32 or q>=99:print(q,'required',q-1,'actual degree',d,'last residue',float(e))
        if z.exact and q<32:print('symbolic zeros',q,exact(q))
