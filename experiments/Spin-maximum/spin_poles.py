"""Reproduce the spin-pole experiment from Spin-poles-plan.md.

Run with --save to write the comparison tables.  The targeted comparison is
also included. Floating-point here, independent rigorous check in
spin_counter.py and spin_brackets.py. Requires spin_direct.py, spin_prices.py, Spin-x{3,5,7}.txt, NumPy and SciPy.
"""
from spin_prices import Transform, load_vector, coefficients, wave, save_csv
import math
import sys
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh


def reference(K, n):
    p,_,_ = load_vector(K)
    a = K*(2*p-1)
    _,y,J2 = wave(K,n)
    J = math.sqrt(J2)
    _,c,_,ck = coefficients(K,n)
    d = ck/(math.sqrt(K)*c)
    re = math.pi**.25*(a*a-1)*J/2
    term = np.sqrt(c/d)*(1-d)*y
    raw = np.cumsum(term)
    # The j^-3/2 term sums to a constant times n^-1/2 beyond n.
    # Estimate its sum in two ways.
    est = raw[-1] + J*(1-1/K)/(4*math.pi**.75*math.sqrt(n))
    alt = 2*raw[-1]-raw[n//4-1]
    ro = -a/math.sqrt(2)*est
    plus = (a*a-1)*J2/(8*K)
    minus = 3*re*ro/(4*K*math.sqrt(2*math.pi)*(a*a-1))
    return [K,p,a,n,J2,re,ro,raw[-1],est,alt,plus,-plus,minus,-2*plus/a]


def solve(K,l,kind):
    m = l+1
    _,_,bk,ck = coefficients(K,m)
    odd = kind[:3]=='odd'
    sym = 1 if kind.endswith('+') else -1
    init = np.zeros(m)
    init[0] = 1.
    if odd:
        q = bk*ck[::-1]
        T = Transform(np.sqrt(q),np.sqrt(q[::-1]))
        def mv(v):
            return sym*T.mul(v[::-1])
    else:
        T = Transform(np.sqrt(bk*bk[::-1]),np.sqrt(ck[:l]*ck[:l][::-1]))
        def proj(z):
            return (z+sym*z[::-1])/2
        def mv(v):
            return proj(T.mul(T.tr(proj(v))))
        init[l] = sym
    op = LinearOperator((m,m), matvec=mv, dtype=float)
    ev,X = eigsh(op,k=1,which='LA',v0=init,tol=2e-14,ncv=min(14,m))
    x = X[:,0]*math.copysign(1,X[0,0])
    res = np.linalg.norm(mv(x)-ev[0]*x)
    assert res<1e-9
    root = ev[0] if odd else math.sqrt(ev[0])
    return (1+root/K)/2, res, x*np.sqrt(q) if odd else None


def target():
    for l in (65000,75000):
        score,res,v = solve(3,l,'odd+')
        print('target',3*(2*l+1),format(score,'.15f'),'residual',format(res,'.3g'),
              'range',v.min(),v.max(),flush=True)


def check_small():
    from spin_direct import physical
    err = 0.
    count = 0
    for k in (3,5,7):
        for l in range(2,25):
            for odd in (True,False):
                N = (2*l+int(odd))*k
                mat = physical(N)
                obs = k*mat[::k,::k][::2,1::2]
                # For odd N reverse columns. Undo the two Hermite signs.
                P = np.arange(l+1)
                R = np.arange(l+int(odd))
                obs *= (-1.)**(P[:,None]+R[None,:]+k//2)
                if odd:
                    e = np.linalg.eigvalsh(obs[:,::-1])
                    vals = [(e[-1],'odd+'),(-e[0],'odd-')]
                else:
                    G = obs@obs.T
                    vals = [(np.sqrt(np.linalg.eigvalsh((G+sgn*G[::-1])/2)[-1]),kind)
                            for sgn,kind in ((1,'even+'),(-1,'even-'))]
                for val,kind in vals:
                    p,_,_ = solve(k,l,kind)
                    err = max(err,abs((1+val/k)/2-p))
                    count += 1
    print('direct spin comparisons',count,'max discrepancy',err)
    assert err<2e-12


def main(save):
    predictions = []
    checks = []
    for k in (3,5,7):
        row = reference(k,262144)
        predictions.append(row)
        p = row[1]
        print('K',k,'estimates',row[-6:],flush=True)
        for l in (128,512,2048,8192,32768,131072):
            for kind,expected in zip(('odd+','odd-','even-','even+'),row[-4:]):
                score,res,_ = solve(k,l,kind)
                val = (score-p)*(l if kind=='even-' else math.sqrt(l))
                num = k*(2*l+int(kind.startswith('odd')))
                checks.append([k,l,num,kind,score,res,expected,val,val/expected])
                print(k,l,kind,'%.14f'%score,'%.9g'%(val/expected),flush=True)
    if save:
        save_csv('Spin-pole-predictions.csv',
                 'K p a n J2 Re Ro sum corrected extrapolated odd_top odd_other even_top even_other',
                 predictions)
        save_csv('Spin-poles.csv',
                 'K l N branch P residual predicted scaled ratio',checks)


if __name__=='__main__':
    if '--target' in sys.argv:
        target()
    else:
        check_small()
        main('--save' in sys.argv)
        target()
