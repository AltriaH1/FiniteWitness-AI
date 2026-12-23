"""Additional synthetic tests with independent Born calculations.
The exact conclusions rely on proofs and rational checks. These dense
complex matrix diagnostics use NumPy and SciPy and are not data.
"""
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from math import isqrt
import json
from fractions import Fraction as F

def near(x,y,tol=4.e-12):
    d=np.max(np.abs(np.array(x)-np.array(y)))
    assert d<tol,d
    return d

def eig(A):
    near(A,A.conj().T)
    s=np.linalg.eigvalsh(A)
    assert min(s)>-1.e-11 and max(s)<1+1.e-11

def trace(M,S):
    x=np.diag(S.conj().T@M@S)
    near(x.imag,0.)
    return x.real

def orbit(psi,k,points):
    return psi[:,None]*np.exp(-1j*np.outer(k,points))

def deletion(A,B,q):
    k=np.arange(q)
    for omit in A+B:
        y=sorted(set(A)-{omit})
        z=sorted(set(B)-{omit})
        dif={(s*(i-j))%q for i in y for j in z for s in (-1,1)}
        for t in sorted(set(range(1,q))-dif):
            p=2*np.sin(np.pi*k*t/q)**2/q
            near(p.sum(),1)
            near(p[0],0)
            # First site fixed. Remaining N-1 sites represented by one
            # string per charge from 0 to q-2.
            psi=np.kron([0,1],np.sqrt(p[1:]))
            level=(np.arange(2)[:,None]+np.arange(q-1)).ravel()
            S=orbit(psi,level,k*2*np.pi/q)
            H=S[:,y]@np.linalg.pinv(S[:,y])
            eig(H)
            u=trace(H,S)
            near(u[y],1,5.e-11)
            near(u[z],0,5.e-11)
            assert abs(u[omit]-(omit in A))>0.05

def coherent(doc):
    q,d=doc['q'],doc['d']
    k=np.arange(q)
    A=doc['yes'];B=doc['no']
    J=sorted(set(range(q))-set(A+B))
    W=np.zeros((q,q))
    W[A,A]=1
    I=np.asarray(J)
    i,j=np.triu_indices(len(J))
    W[I[i],I[j]]=W[I[j],I[i]]=np.array(doc['effect'])/1.e14
    # Centering changes the phases on orbit vectors. Keep them fixed
    # when translating the proposed real matrix to the charge basis.
    psi=np.ones(q)/np.sqrt(q)
    S=orbit(psi,k-q//2,2*np.pi*k/q)
    E=S@W@S.conj().T
    eig(E)
    y=trace(E,S)
    near(y[A],1)
    near(y[B],0)
    R=4*q+3
    V=orbit(psi,k,2*np.pi*np.arange(R)/R)
    v=trace(E,V)
    f=np.fft.fft(v)/R
    assert abs(f[d])>1.e-5
    e=near(f[d+1:q],0)
    if q==41:deletion(A,B,q)
    return e

def odd(q):
    n=q//2
    a=np.ones(2)/2
    b=np.ravel(np.column_stack([n-np.arange(n),np.arange(1,n+1)]))/(n*(n+1))
    p=np.convolve(a,b)
    near(p.sum(),1)
    near(p,np.array([1/(q+(-1)**k) for k in range(q)]))
    # Effective orthonormal charge basis for the actual product.
    psi=np.sqrt(np.kron(a,b))
    k=(np.arange(2)[:,None]+np.arange(q-1)).ravel()
    T=psi[:,None]*(k[:,None]==np.arange(q))/np.sqrt(p)
    V=orbit(psi,k,np.arange(q)*2*np.pi/q)
    Fourier=np.fft.fft(np.eye(q))/np.sqrt(q)
    W=T@Fourier
    near(W.conj().T@W,np.eye(q))
    P=abs(W.conj().T@V)**2
    near(P.sum(axis=0),1)
    goal=(1-np.sqrt(1-1/q**2))/2
    near(1-P.diagonal(),goal)
    rng=np.random.default_rng(q)
    table=rng.dirichlet(np.ones(5),size=q).T
    assert np.max(abs(table@P-table).sum(axis=0))<2*goal+1e-12
    # Rational stress checks of the paired alternating moment inequality.
    for x in (F(0),F(1,3),F(7,8),F(9999,10000),F(1)):
        u=[x**j for j in range(q)]
        v=[(-1)**j*s/sum(u) for j,s in enumerate(u)]
        for h in (1,3,5,7):
            assert sum(t**h for t in v)>=sum(t**(h+1) for t in v)>=F(1,q**h)
    return goal

def nine():
    from clock_nine import labels,b,r
    k=np.r_[np.arange(40),np.arange(40)+1]
    B=np.array(b+b[::-1],float)
    psi=np.kron(np.sqrt([.5,.5]),np.sqrt(B/B.sum()))
    S=orbit(psi,k,2*np.pi*np.array(labels)/41)
    # Restore the centered phase because the skew rotation acts in
    # the prescribed phase convention.
    S*=np.exp(40j*np.pi*np.array(labels)/41)
    C=S.conj().T@S
    near(C.imag,0)
    g,T=np.linalg.eigh(C)
    assert min(g)>.95
    O=S@T@np.diag(1/np.sqrt(g))@T.conj().T
    near(O.conj().T@O,np.eye(9))
    K=np.zeros((9,9))
    K[:5,5:]=np.array(r)/1.e10
    L=O@expm(K.T-K)
    M=L[:,:5]@L[:,:5].conj().T
    eig(M)
    near(M@M,M)
    errors=abs(trace(M,S)-np.r_[np.ones(5),np.zeros(4)])
    assert 29.71e-6<max(errors)<29.72e-6
    print('nine approximate errors per million',np.round(errors*10**6,6))
    # For q=7 a specific even cut does better at full discrimination.
    a=np.array([4059207,1881586,4059207],dtype=np.int64)
    b0=np.array([3199186,1800814,0,1800814,3199186],dtype=np.int64)
    p=list(map(int,np.convolve(a,b0)))
    floor=sum(isqrt(k*10**28) for k in p)
    assert F(floor*floor,7*sum(p)*10**28)>1-F(26,10**4)
    assert (1-2*F(5,1000))**2>1-F(1,49)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    for q in (3,5,7,9,11,15,21,25,33,41,63):
        h=odd(q)
        if q in (7,41):print(q,'sharp odd-cut error for full clock',h)
    u=json.loads(Path('coherent.json').read_bytes())
    print('max roundoff on nominally silent coefficients for trial effects',
          max(coherent(d) for d in u))
    nine()
    print('Born checks complete.')
