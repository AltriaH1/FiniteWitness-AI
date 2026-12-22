"""A posteriori global biseparable support of the seven-angle statistic.
The committed 0.454 bound remains the historical score. The optional
--design regenerates a tighter dual certificate numerically. Verification
of that certificate uses exact integers and rational inequalities only.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from functools import lru_cache
import json, argparse
from phase_check import W,GRID,co,certify_pi,ldl
SCALE=10**12
UNIT=10**14
E=Q(1,UNIT)
GOAL=Q(441392960,10**9)

def kernel():
    assert sum(map(abs,W))==1
    certify_pi()
    a=[sum(w*co(m*g) for w,g in zip(W,GRID)) for m in range(7)]
    k=[Q(round(x*UNIT),UNIT) for x in a]
    assert max(abs(u-v) for u,v in zip(a,k))+Q(1,10**18)<E
    return k

def attain(k):
    # Products of balanced one- and five-site cats. For the 4x4
    # restriction to indices 0,1,5,6 the range is the nuclear norm /4.
    a,b=0,0
    for s in (-1,1):
        x,y,z=k[0]+s*k[6],k[1]+s*k[5],k[0]+s*k[4]
        assert x*z-y*y+8*E+8*E**2<0
        # Spectral spread of the centrosymmetric two-dimensional block.
        r=(x-z)**2+4*y*y
        u=Q(isqrt(r.numerator*UNIT**2//r.denominator),UNIT)
        assert u*u<=r<(u+E)**2
        # The spread is the norm of (x-z,2y), error <= 6E.
        a+=(u-6*E)/4
        b+=(u+7*E)/4
    return a,b

def quad(m,b,h,k,L,R):
    # Max of (m*t+b)*t + (h*t+k)*(1-t) on [L,R] for affine functions
    # specified by their values (m,b) and (h,k) at the two endpoints.
    a=(b-m)-(k-h)
    d=(R-L)*a
    e=(k-h)+(R-L)*(m-h)+L*a
    f=h+L*(m-h)
    u=max(f,d+e+f)
    if d<0 and 0<e< -2*d:u=max(u,f-e**2/(4*d))
    return u

def bound(L,R,x,y):
    # Coefficients in units of 1/SCALE.
    return max(max(x[j],y[j],quad(x[0],y[0],x[j],y[j],L,R),
               quad(x[j],y[j],x[6],y[6],L,R)) for j in range(1,6))/Q(SCALE)

def matrix(t):
    assert len(t)==28 and all(type(x) is int for x in t)
    A=[[0]*7 for i in range(7)]
    p=0
    for i in range(7):
        for j in range(i,7):
            A[i][j]=A[j][i]=t[p]
            p+=1
    return A

def diagonal(t):
    return [t[i] for i in (0,7,13,18,22,25,27)]

def verify(doc):
    if not __debug__:raise RuntimeError('Assertions required')
    k=kernel()
    L=Q(0)
    hi=Q(0);prev=None
    for pos,t in doc:
        R=Q(pos)
        A=matrix(t)
        assert diagonal(t)==[A[i][i] for i in range(7)]
        for s in (-1,1):
            B=[[Q(A[i][j],SCALE)+s*k[abs(i-j)]-(7*E if i==j else 0)
                  for j in range(7)] for i in range(7)]
            ldl(B)
        d=diagonal(t)
        if prev is not None:
            assert L<R
            hi=max(hi,bound(L,R,prev,d))
        else:assert R==0
        prev=d
        L=R
    assert L==Q(1,2)
    lo,a=attain(k)
    assert Q(441392959,10**9)<lo<=a<=hi<GOAL
    return dict(intervals=len(doc)-1,lower=float(lo),upper=float(hi),gap=float(hi-lo))

def design():
    # Search for dual majorants only. Every entry will be rounded and
    # checked independently, so optimizer status is never proof.
    import numpy as np
    from scipy.optimize import root
    K=np.array([float(q) for q in kernel()])[np.abs(np.subtract.outer(range(7),range(7)))]
    T=[0,1,5,6];I=[2,3,4]
    A=K[np.ix_(T,T)]
    B=K[np.ix_(T,I)]
    C=np.linalg.solve(A,B)
    def absolute(m):
        u,v=np.linalg.eigh(m)
        return (v*abs(u))@v.T
    F=absolute(K[np.ix_(I,I)]-B.T@C)
    def at(x,p):
        y,b=p
        a=x*y;z=(1-x)*(1-y)
        w=np.sqrt([a,b,1-a-b-z,z])
        M=np.outer(w,w)
        return absolute(A*M)/M
    @lru_cache(None)
    def get(t):
        x=max(.125,float(t))
        def f(p):
            a,b,c,z=np.diag(at(x,p))
            return [b-c,x*(a-b)-(1-x)*(z-c)]
        y=.5+(.5-x)*.51
        p=root(f,[y,.25+.11*(.5-x)],tol=1.e-12)
        assert max(abs(p.fun))<1.e-9
        V=at(x,p.x)
        D=np.zeros((7,7))
        D[np.ix_(T,T)]=V
        D[np.ix_(T,I)]=V@C
        D[np.ix_(I,T)]=C.T@V
        D[np.ix_(I,I)]=F+C.T@V@C
        D=(D+D.T)/2
        Z=np.rint(D*SCALE).astype('int64')+10*np.eye(7,dtype='int64')
        return Z[np.triu_indices(7)].tolist()
    def segment(L,R,depth):
        t,u=get(L),get(R)
        if bound(L,R,diagonal(t),diagonal(u))<GOAL:return [[str(L),t]]
        assert depth<34,(L,R,bound(L,R,diagonal(t),diagonal(u)))
        a=(L+R)/2
        return segment(L,a,depth+1)+segment(a,R,depth+1)
    return segment(Q(0),Q(1,2),0)+[['1/2',get(Q(1,2))]]

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--design',action='store_true')
    p.add_argument('--file',type=Path,default=Path('seven_dual.json'))
    a=p.parse_args()
    if a.design:
        obj=design()
        print(verify(obj))
        a.file.write_bytes((json.dumps(obj,separators=(',',':'))+'\n').encode('ascii'))
    print(verify(json.loads(a.file.read_bytes())))
