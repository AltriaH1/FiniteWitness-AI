"""Find candidate separators by a constrained nearest-completion fit.
Only a discovery aid. The published integer certificates are checked separately.
"""
import sys
import numpy as np
from pathlib import Path
from math import pi
import json
from spin_tomography import NAMES,source,geometric,palette,decode
from spin_tomography_checks import makepos
from spin_phase_certificate import check

from scipy.optimize import minimize
def square(n):
    i,j=np.triu_indices(n)
    rows=len(i)
    ix=np.zeros((n,n),int)
    ix[i,j]=ix[j,i]=np.arange(rows)
    block=np.zeros((rows,rows),complex)
    block[ix[:,:,None],ix[:,None,:]]=1
    a,b=np.where(np.triu(block==0,1))
    return ix,a,b

def separating(C,noise=.024545,maxiter=900):
    ix,a,b=square(len(C))
    d=ix.max()+1
    X=np.zeros((d,d),complex)
    X[ix[:,:,None],ix[:,None,:]]=C
    # Optimize a lower-dimensional supporting form after allowing
    # every off-diagonal entry to move on its tangent segment.
    ia,ib=np.triu_indices(len(C),1)
    n=len(a)
    p=len(ia)
    link=1j*C[ia,ib]
    def f(x,ret=False):
        model=C.copy()
        model[ia,ib]+=link*x[2*n:]
        model[ib,ia]=model[ia,ib].conj()
        X[ix[:,:,None],ix[:,None,:]]=model
        X[a,b]=x[:n]+1j*x[n:2*n]
        X[b,a]=X[a,b].conj()
        v,U=np.linalg.eigh(X)
        r=np.minimum(v,0)
        G=(U*r)@U.conj().T
        if ret:return -G
        q=G[ix[:,:,None],ix[:,None,:]].sum(0)
        return .5*r@r,2*np.r_[G[a,b].real,G[a,b].imag,(q[ia,ib].conj()*link).real]
    ans=minimize(f,np.zeros(2*n+p),bounds=[(-1.,1.)]*(2*n)+[(-noise,noise)]*p,jac=True,method='L-BFGS-B',options={'gtol':2e-10,'ftol':1e-15,'maxiter':maxiter,'maxcor':35})
    W=f(ans.x,True)
    W[a,b]=W[b,a]=0
    W=(W+W.conj().T)/2
    W+=np.eye(d)*max(0,1e-10-np.linalg.eigvalsh(W)[0])
    W/=W.trace().real
    Q=W[ix[:,:,None],ix[:,None,:]].sum(0)
    np.fill_diagonal(Q,0)
    return W,Q,ans.nit


def encode(W,name,levels):
    # Leave much more padding than the row sum of all rounding errors.
    W=W*10**10
    d=len(W)
    diag=[int(round(v.real))+64 for v in W.diagonal()]
    off=[]
    for i,j in zip(*np.triu_indices(d,1)):
        a,b=int(round(W[i,j].real)),int(round(W[i,j].imag))
        if a or b:off.append([int(i),int(j),a,b])
    return dict(panel=name,levels=levels,diagonal=diag,off=off)


def find(file):
    G=list(geometric(source(file)))
    idx=palette(G)[0]
    specs=[]
    for k,ids in enumerate(['1567','0167','0267','1567','0567','0127','0367','0134','12456']):
        R=decode(*G[3*k][:3],idx)
        A=makepos(R)[-1]
        C=A/np.sqrt(np.outer(A.diagonal().real,A.diagonal().real))
        r=np.ix_(*[list(map(int,ids))]*2)
        noise=.0123 if k in [7,8] else .02455
        W,Q,n=separating(C[r],noise)
        specs.append(encode(W,NAMES[k],ids))
        if k==8:
            for key in ['123456','01234567']:
                r=np.ix_(*[list(map(int,key))]*2)
                W,Q,n=separating(C[r],.02455)
                specs.append(encode(W,NAMES[k],key))
    return specs


if __name__=='__main__':
    path=Path(sys.argv[2])
    if path.exists():raise FileExistsError(path)
    specs=find(sys.argv[1])
    path.write_bytes((json.dumps(specs,separators=(',',':'))+'\n').encode('ascii'))
    from spin_phase import intervals
    print(*check(intervals(sys.argv[1]),path),sep='\n')
