"""Exact enclosures of the two finite endpoints cited by Zaw and Scarani.

Run python spin_brackets.py without -O. Python 3.10+, NumPy and SciPy.
Floating point generates arbitrary integer proposals only. All checks
are integer computations. See Spin-counter.md for the spectral reduction.
"""
from decimal import Decimal, Inexact, Rounded, localcontext
from math import isqrt
import os
for _name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[_name] = '1'
import numpy as np
from scipy.signal import fftconvolve
from scipy.sparse.linalg import LinearOperator, eigsh

D = 10**28
T = 10**15
# Integer candidates for the two large outliers per centered block,
# in T units. The second target in the odd case is a negative eigenvalue.
CASES = [(65000,True,1257132769676265,-1255237082251797),
         (75000,False,1256183896069752,1254781227068372)]


def weights(l,odd):
    B = [D]
    for r in range(1,3*l+2):
        B.append(B[-1]*(2*r-1)//(2*r))
    def pair(i,j,f):
        assert min(i,j)>=0 and f>0
        return f*B[i]*B[j], f*(B[i]+i)*(B[j]+j)
    if odd:
        return [pair(3*i,3*(l-i)+1,6*(l-i)+3) for i in range(l+1)], None
    return ([pair(3*i,3*(l-i),1) for i in range(l+1)],
            [pair(3*j+1,3*(l-j-1)+1,(6*j+3)*(6*(l-j-1)+3)) for j in range(l)])


def propose(l,p,q,second):
    """Independent convolution layout, separate from the pole experiment."""
    a = np.sqrt([t/D**2 for t,_ in p])
    b = a[::-1] if q is None else np.sqrt([t/D**2 for t,_ in q])
    kernel = 1./(1+2*np.arange(len(b)-1,-len(a),-1))
    def act(z):
        return a*fftconvolve(b*z,kernel,mode='valid')
    def tr(z):
        return b*fftconvolve(a*z,kernel[::-1],mode='valid')
    r = -1 if second else 1
    def mv(z):
        if q is None:
            return r*act(z[::-1])
        z = (z-r*z[::-1])/2
        w = act(tr(z))
        return (w-r*w[::-1])/2
    init = np.zeros(l+1)
    init[0] = 1.
    op = LinearOperator((l+1,l+1),matvec=mv,dtype=float)
    _,z = eigsh(op,k=1,which='LA',v0=init,tol=2e-14,ncv=16)
    def integer(v):
        return [round(float(val)*2**65) for val in v]
    x = z[:,0]
    if q is None:
        return integer(a*x), None
    y = tr(x)
    return integer(a*x), integer(b*y/np.linalg.norm(y))


def apply(x,m,sign):
    """Exact convolution with floor(D/(1+2 sign (j-i)))."""
    n = len(x)
    off = max(0,-min(x))
    h = [D//(1+2*sign*(n-1-i))+D for i in range(m+n-1)]
    y = [v+off for v in x]
    assert min(y)>=0 and min(h)>=0
    # No carry between coefficient blocks. Trap any rounded operation.
    width = len(str(n*max(y)*max(h)))+1
    def pack(v):
        return Decimal(''.join(str(z).zfill(width) for z in reversed(v)))
    with localcontext() as ctx:
        ctx.prec = (m+2*n)*width
        ctx.Emax = ctx.prec
        ctx.traps[Inexact] = ctx.traps[Rounded] = True
        s = format(pack(y)*pack(h),'f').zfill((m+2*n-2)*width)
    assert s.isdigit() and len(s)==(m+2*n-2)*width
    out = []
    correct = D*sum(x)+off*sum(h[:n])
    for i in range(m):
        j = (m+n-2-i)*width
        out.append(int(s[j:j+width])-correct)
        if i<m-1:
            correct += off*(h[i+n]-h[i])
    for i in (0,1,m//2,m-1):
        assert out[i]==sum(v*(D//(1+2*sign*(j-i))) for j,v in enumerate(x))
    return out, sum(map(abs,x))


def check(p,x,y,sign,c):
    # For the exact trial component x_i/sqrt(p_i), the residual
    # multiplied by sqrt(p_i) is p_i*(C y)_i - (c/T)*x_i.
    # p_i is stored in D^2 units, the transform in D units.
    assert len(p)==len(x) and D**3%T==0
    raw,e = apply(y,len(x),sign)
    upper = lower = 0
    for (u,v),xi,t in zip(p,x,raw):
        assert 0<u<=v
        lower += xi*xi*D**2//v
        delta = (D**3//T)*c*xi
        r = max(abs(w*h-delta) for w in (u,v) for h in (t-e,t+e))
        upper -= (-r*r)//(u*D**4)
    return upper,lower


def run(l,odd,c1,c2):
    p,q = weights(l,odd)
    print('2j',3*(2*l+int(odd)),flush=True)
    for second,c in enumerate((c1,c2)):
        x,y = propose(l,p,q,second)
        assert len(x)==len(p) and (y is None if odd else len(y)==len(q))
        if odd:
            u,v = check(p,x,x[::-1],1,c)
        else:
            u1,v1 = check(p,x,y,1,c)
            u2,v2 = check(q,y,x,-1,c)
            u,v = u1+u2,v1+v2
        assert u>=0 and v>0
        err = isqrt(u*T*T//v)+1
        print('center/T',c,'error below',err,'/ T',flush=True)
        # Use a uniform reported radius, independent of the proposal.
        if err>1000:
            raise ArithmeticError('insufficiently accurate proposal')
        assert abs(c)>124*T//100+1000
    assert c1>abs(c2)+2000
    den = 6*T
    digits = 10**13
    lo = (3*T+c1-1000)*digits//den
    hi = -((-(3*T+c1+1000))*digits//den)
    print('maximum score in [%d, %d] / %d'%(lo,hi,digits),flush=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    for case in CASES:
        run(*case)
