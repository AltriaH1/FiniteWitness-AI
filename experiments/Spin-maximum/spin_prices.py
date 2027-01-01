"""Numerical checks of the two price laws. Python 3.10+, NumPy and SciPy.

Run from a directory containing Spin-x{3,5,7}.txt. No optimization data
enter the predictions. The fixed-point inputs are from the unconstrained
calculation. This script uses floating point and is not an interval proof.
"""
import csv
import math
import os
import sys
from pathlib import Path

for name in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[name] = '1'
import numpy as np
from scipy.fft import rfft, irfft, next_fast_len


class Transform:
    """Toeplitz matrix 1/(2*j+1-2*i) with independent row and column multipliers."""
    def __init__(self, left, right):
        self.m = m = len(left)
        self.n = n = len(right)
        self.length = L = next_fast_len(m+n, real=True)
        a = np.zeros(L)
        d = np.arange(-m+1,n)
        a[d] = 1/(2*d+1)
        self.reverse = rfft(a)
        self.forward = self.reverse.conj()
        self.left = left
        self.right = right

    def mul(self,z):
        return self.left * irfft(rfft(self.right*z, self.length) * self.forward,
                                 self.length, overwrite_x=True)[:self.m]

    def tr(self,z):
        return self.right * irfft(rfft(self.left*z, self.length) * self.reverse,
                                  self.length, overwrite_x=True)[:self.n]


def coefficients(K,m):
    """Return B_i, C_i, B_Ki and C_{Ki+s}."""
    q = np.arange(1,K*m+1,dtype=float)
    np.divide(-.5,q,out=q)
    q += 1.
    np.cumprod(q,out=q)
    b = np.r_[1.,q[:m-1]]
    c = b * (2*np.arange(m)+1)
    bk = np.r_[1.,q[K-1:K*(m-1):K]]
    ck = q[K//2-1::K] * (K*(2*np.arange(m)+1))
    assert len(ck)==m==len(bk)
    return b,c,bk,ck


def load_vector(K):
    with Path('Spin-x%d.txt'%K).open(encoding='ascii') as f:
        k,m,M,p,q = f.readline().split()
        inp = np.array([-int(s)/10**21 for s in f])
    assert int(k)==K and len(inp)==int(m)
    return (float(p)+float(q))/2, int(M), np.r_[1.,inp]


def wave(K,n):
    """Reconstruct the two halves of the maximizing ray from a primal vector.
    Order is the Hermite sign convention of Spin-oscillator. Both pieces
    use the same overall normalization, no count cutoff is optimized here.
    """
    p,_,X = load_vector(K)
    a = K*(2*p-1)
    lam = a*a/math.sqrt(K)
    b,c,bk,ck = coefficients(K,n)
    H = Transform(np.sqrt(b),np.sqrt(2/math.pi*c))
    al = bk/b
    d = ck/(c*math.sqrt(K))
    w = 1/(a*a-1)
    u = np.zeros(n)
    u[:len(X)] = X/np.sqrt(b[:len(X)])
    h = H.tr(u)/(1+w*(1-d))
    z = u - w*H.mul((1-d)*h)
    x = z/np.sqrt(al)
    y = np.sqrt(d/lam)*h
    norm = np.linalg.norm(x)
    jump2 = 2*math.fsum(X)**2/(math.sqrt(math.pi)*lam*norm**2)
    # Omitting the distant tail barely affects x, whose squared decay
    # is faster than that of y. Do not normalize y separately.
    return x/norm, y/norm, jump2


def predict(K):
    p,M,_ = load_vector(K)
    a = K*(2*p-1)
    rp,rm = math.sqrt(a-1),math.sqrt(a+1)
    b = rp*rm/(rp+rm)
    _,_,jump2 = wave(K,2*M)
    _,_,prev = wave(K,M)
    t = math.sqrt(K)*jump2/(math.sqrt(2)*math.pi)
    mean = b*b*jump2**2/16
    hard = (a*a-1)/(4*K)*math.log((a+1)/(a-1))*t
    naive = a*t/(2*K)
    print('prediction',K,'jump^2',format(jump2,'.11g'),'tail',format(t,'.11g'),
          'mean',format(mean,'.11g'),'hard',format(hard,'.11g'),
          'plain',format(naive,'.11g'),'change',format(jump2-prev,'.3g'),flush=True)
    return [K,p,a,jump2,prev,t,mean,hard,naive,hard/naive,b*jump2]


def save_csv(path,cols,rows):
    with open(path,'w',encoding='ascii',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(cols.split())
        for row in rows:
            w.writerow([format(x,'.15g') if isinstance(x,(float,np.floating)) else x for x in row])


def predictions(save):
    rows = [predict(k) for k in (3,5,7)]
    if save:
        save_csv('Spin-price-predictions.csv',
                 'K p a jump2 previous_jump2 tail mean hard naive ratio penalty',rows)
    return rows


if __name__=='__main__':
    predictions('--save' in sys.argv)
