"""Check the leading constant for phase tables with distinct literal gaps.
Only the theorem supplies a limit. These independent floating-point
constructions use NumPy on the occupied charge span. In particular
all integer charges used by the second probe lie in [0, m(q-1)-r].
Use python -B clock_constant.py. No solver and no experimental data.
"""
from math import pi,sqrt,isqrt
from itertools import combinations
import numpy as np

def near(x,y,prec=3e-10):
    err=np.max(abs(np.asarray(x)-y))
    assert err<prec,err

def template(A,B,q):
    A=np.asarray(A,dtype=int)
    B=np.asarray(B,dtype=int)
    h=A[:,None]-B[None,:]
    assert sorted(abs(h.ravel()))==list(range(1,q))
    assert len(set(A%q))==len(A)
    u=np.arange(q)
    Z=np.exp(2j*pi*np.outer(u,u)/q)
    # Determine the normal from the derivative samples, using the
    # sine-product identity only as a check at separate points.
    delta=np.zeros(q)
    delta[0]=1
    delta[-1]=-1
    c=Z.conj()@delta/(2j*pi*q)
    t=np.linspace(0,q-1,317)
    V=np.exp(2j*pi*np.outer(t,u)/q)
    samples=2*(V@c).real
    near(2*(Z@c).real,0)
    near(2*(Z@(c*u)*2j*pi/q).real,delta)
    near(c[1:],-np.conjugate(c[:0:-1]))
    f=np.sin(pi*t/q)*np.sin(pi*(q-1-t)/q)
    norm=pi/q*np.sin(pi/q)
    for i in range(1,q-1):
        f*=np.sin(pi*(t-i)/q)**2
        norm*=np.sin(pi*i/q)**2
    near(samples,f/norm)
    W=np.where(h>0,c[abs(h)],c[abs(h)].conj())
    classes,rep,k=np.unique(B%q,return_index=True,return_inverse=True)
    K=np.eye(len(rep))[k]
    R=W@K
    v=np.linalg.norm(W,axis=0)
    w=np.linalg.norm(R,axis=1)
    assert min(v)>0
    w[w<1e-13]=0.
    total=sum(v)+sum(w)
    if q>2:assert total>=1/(pi*sqrt(q))-1e-12
    C=1/(2*q*total)
    beta=C*W.conj()/v
    alpha=np.zeros_like(R)
    take=w>0.
    alpha[take]=C*R[take].conj()/w[take,None]
    H=alpha@K.T+beta
    near(2*np.sum(W*H).real,1/q)

    # A second inversion by a real dense interpolation system.
    # Unknowns are q-1 weights with the zeroth weight eliminated,
    # and q-1 displacements with the zeroth held fixed.
    U=Z[h.ravel()%q,1:]
    T=np.hstack([U-1,U*(2j*pi/q**2)*h.reshape(-1,1)])
    sol=np.linalg.solve(np.vstack([T.real,T.imag]),np.r_[H.real.ravel(),H.imag.ravel()])
    p=np.r_[0,sol[:q-1]]
    p[0]=-sum(p)
    x=np.r_[0,sol[q-1:]]
    near(x[-1],-1.)
    x[-1]=-1.
    # Verify the claimed closed inverse separately.
    target=np.zeros(q,complex)
    target[abs(h)]=np.where(h>0,H,H.conj())
    rev=target[(-u)%q].conj()
    X=q*(target-rev)/(2j*pi)
    X[0]=-sum(X[1:])
    P=target-2j*pi*u*X/q**2
    near(Z.conj()@X/q,x)
    near(Z.conj()@P/q,p)
    return C,p,x,rep,alpha,beta

def construct(A,B,q,m,r,params):
    C,p,x,rep,alpha,beta=params
    a=r/m
    weights=1/q+a*p
    assert r>0 and min(weights)>0
    # Split adjacent integer charges when the desired displacement
    # is fractional. Different clock nodes have disjoint supports.
    left=np.floor(r*x).astype(int)
    frac=r*x-left
    charges=np.arange(q,dtype=np.int64)*m+left
    n=m*(q-1)-r
    assert charges[0]==0 and charges[-1]==n and frac[-1]==frac[0]==0
    assert min(np.diff(charges))>=2
    levels=np.r_[charges,charges[1:-1]+1]
    prob=np.r_[weights*(1-frac),(weights*frac)[1:-1]]
    assert min(prob)>=0 and min(levels)>=0 and max(levels)==n
    near(sum(prob),1)
    S=np.sqrt(prob[:,None])*np.exp(-2j*pi*np.outer(levels.astype(float)/(q*m),np.r_[A,B]))
    # Cross-check in integer residue units before taking the phase.
    # A 32-bit outer product would overflow for the largest trials.
    ix=np.outer(levels.astype(np.int64),np.array([*A,*B],dtype=np.int64))%(q*m)
    Sc=np.sqrt(prob[:,None])*np.exp((-2j*pi/(q*m))*ix)
    near(S,Sc,2e-12)
    b=len(A)
    X,Y=S[:,:b],S[:,b:]
    # Physical yes projector on the span of adjusted bright vectors.
    D=X-a*Y[:,rep]@alpha.conj().T
    U,R=np.linalg.qr(D)
    near(U.conj().T@U,np.eye(b))
    assert min(abs(np.diag(R)))>.5
    errA=np.linalg.norm(X-U@(U.conj().T@X),axis=0)**2
    errB=np.linalg.norm(U.conj().T@Y,axis=0)**2
    got=np.r_[errA,errB]/a**2
    want=np.r_[np.sum(abs(alpha)**2,axis=1),np.sum(abs(beta)**2,axis=0)]
    return max(got),max(abs(got-want))/C**2

def cases():
    yield 2,[0],[1]
    yield 3,[0],[1,2]
    yield 3,[0],[2,-1]
    yield 5,[0,1],[2,4]
    yield 7,[0,2,4],[6,-1]
    yield 7,[0,1],[2,4,6]
    yield 11,[0,1],[-1,-3,-5,-7,10]
    yield 41,[0,2,4,6,8],[40,30,20,10,-1,-11,-21,-31]
    yield 41,list(range(0,40,2)),[40,-1]
    yield 41,list(range(5)),list(range(5,41,5))

def small():
    # Literal covers. Set the smallest label to zero, try every
    # assignment up to translations and exchange of the two classes.
    total=0
    for q in (3,5,7,11):
        best=0
        for a in range(1,isqrt(q-1)+1):
            if (q-1)%a:continue
            b=(q-1)//a
            # A range of length at most 2(q-1) suffices. The longest
            # cross distance is q-1. At most two values in one class
            # can coincide modulo q.
            for left in (True,False):
                if a==b and not left:continue
                s,t=(a,b) if left else (b,a)
                # Anchor the smallest label in the first list.
                for J in combinations(range(1,q),t):
                    choices=sorted(set(range(1,min(J)+q))-set(J))
                    for rest in combinations(choices,s-1):
                        I=(0,)+rest
                        if sorted(abs(i-j) for i in I for j in J)!=list(range(1,q)):continue
                        A,B=(I,J) if len({i%q for i in I})==len(I) else (J,I)
                        C,*_=template(A,B,q)
                        best=max(best,C**2)
                        total+=1
        near(best,pi**2/(4*q))
    print('small covers checked',total)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    for q,A,B in cases():
        params=template(A,B,q)
        C=params[0]
        if q==2:near(C,pi/4)
        if q==41 and len(B)==2:near(C,pi/(2*sqrt(q)))
        if q==41 and min(B)<-2:near(C**2,.016831110905348726)
        z=[]
        for m,r in ((100,1),(1000,1),(10**4,1),(10**6,1),(10**7,37)):
            u,e=construct(A,B,q,m,r,params)
            z.append(u)
            if m>=10**6:assert e<.0002,(q,m,r,e)
        print(q,len(A)+len(B),'limit',round(C*C,11),'normalized trial errors',np.round(z,10))
    small()
