"""Two-jump tests for Spin-matrices. No spin-precession inputs.

Use --save to write Spin-window.csv. The values are floating-point
cross-checks. For a quick check, --short stops before the largest cases.
Python 3.10+, NumPy and SciPy (with the rtol argument for cg).
"""
import csv
import math
import os
import sys
for name in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name] = '1'
import numpy as np
from scipy.fft import rfft, irfft
from scipy.sparse.linalg import LinearOperator, cg
from scipy.special import eval_hermite, roots_legendre

R = 0.7


class Window:
    """Even-number matrix of the indicator [-R,R] computed by endpoint values."""
    def __init__(self,m):
        self.m = m
        h = np.empty(2*m+1)
        h[0] = math.pi**(-.25)*math.exp(-R*R/2)
        h[1] = math.sqrt(2)*R*h[0]
        for n in range(1,2*m):
            h[n+1] = math.sqrt(2/(n+1))*R*h[n]-math.sqrt(n/(n+1))*h[n-1]
        d = np.sqrt(2*np.arange(1,2*m+1))
        diag = np.r_[math.erf(R),math.erf(R)-np.cumsum(2*h[:-1]*h[1:]/d)]
        self.diag = diag[:2*m:2,None].copy()
        self.h = h[:2*m:2,None].copy()
        self.dh = (R*h[:2*m:2]-d[::2]*h[1::2])[:,None]
        ker = np.zeros(2*m)
        a = np.arange(1,m)
        ker[a] = .5/a
        ker[-a] = -.5/a
        self.spec = rfft(ker)[:,None]

    def apply(self,x):
        h,d = self.h,self.dh
        p = x.shape[1]
        pair = np.concatenate((x*d,x*h),axis=1)
        s = rfft(pair,n=2*self.m,axis=0)
        s *= self.spec
        y = irfft(s,axis=0,overwrite_x=True)[:self.m]
        return self.diag*x+h*y[:,:p]-d*y[:,p:]

    def audit(self):
        m = self.m
        assert m<=32
        z,w = roots_legendre(140)
        z *= R
        f = np.array([eval_hermite(n,z)*np.exp(-z*z/2)/
                      math.sqrt(2**n*math.factorial(n)*math.sqrt(math.pi))
                      for n in range(0,2*m,2)])
        mat = (f*(w*R))@f.T
        err = np.max(abs(self.apply(np.eye(m))-mat))
        print('window quadrature error',err)
        assert err<2e-13
        return mat


def model(size):
    if size==1:
        return np.array([[1.]]),np.array([[4.]]),np.array([1.]),np.array([-1.])
    return np.diag([1.,4.]),np.array([[2.5,1.5],[1.5,2.5]]),np.array([1.,0.]),np.array([0.,-1.])


def prediction(size):
    inside,outside,u,v = model(size)
    def isqrt(A):
        a,O = np.linalg.eigh(A)
        return (O/np.sqrt(a))@O.T
    J = (u-v)*math.pi**(-.25)*math.exp(-R*R/2)
    D = 2*J@np.linalg.solve(isqrt(inside)+isqrt(outside),J)
    F = 0.
    z,w = roots_legendre(128)
    for t,weight in zip((1+z)/2,w/2):
        A = t*np.linalg.inv(inside)+(1-t)*np.linalg.inv(outside)
        F += weight * (J@np.linalg.solve(A,J))
    return np.array([D*D/8,2*F/math.pi,J@(inside+outside)@J/math.pi,2*(J@J)/math.pi,D])


class Loss:
    """Positive multiplication W, minus a single outer product."""
    def __init__(self,window,size):
        self.window=window
        m=window.m
        self.size=size
        self.inside,self.outside,u,v = model(size)
        inside,outside = self.inside,self.outside
        self.delta=inside-outside
        Wg=math.erf(R)*(u@inside@u)+(1-math.erf(R))*(v@outside@v)
        f0=np.zeros((m,1))
        f0[0]=1
        chi=window.apply(f0)
        self.phi=chi*(u-v)+f0*v
        self.z=(chi*(inside@u-outside@v)+f0*(outside@v))/math.sqrt(Wg)
        self.n=(2*np.arange(m,dtype=float))[:,None]

    def wmul(self,x):
        return x@self.outside+self.window.apply(x@self.delta)

    def outcome(self,x):
        y=x/np.linalg.norm(x)
        coeff=np.sum(y*self.z)
        err=self.wmul(y)-self.z*coeff
        return np.sum(y*err),np.sum(y*y*self.n),y,err

    def solve(self,t):
        """Find minimum of W+t*N-zz^T, by a scalar secular equation."""
        z=self.z
        shape=z.shape
        count=0
        def apply(x):
            nonlocal count
            count+=1
            y=x.reshape(shape)
            return (self.wmul(y)+y*(t*self.n-value)).ravel()

        def prec(x):
            return (x.reshape(shape)/(2.5+t*self.n-value)).ravel()

        B=LinearOperator((z.size,z.size),dtype='float64',matvec=apply)
        P=LinearOperator((z.size,z.size),dtype='float64',matvec=prec)
        value=0.
        y=None
        for _ in range(10):
            y,flag=cg(B,z.ravel(),x0=y,M=P,rtol=4e-13,atol=0.)
            assert flag==0
            selfval=z.ravel()@y
            step=(1-selfval)/(y@y)
            value+=step
            assert value<.99
            if abs(step)<3e-12:break
        loss,en,x,err=self.outcome(y.reshape(shape))
        res=np.linalg.norm(err+t*self.n*x-value*x)
        assert res<3e-10 and 0<value<1 and loss>0
        return loss,en,value,res,count

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    short = '--short' in sys.argv
    low=Window(16)
    mat=low.audit()
    rows=[]
    for size in (1,2):
        I,O,_,_=model(size)
        model0=Loss(low,size)
        z=model0.z.ravel()
        dense=np.kron(np.eye(16),O)+np.kron(mat,I-O)-np.outer(z,z)
        for t in (0.,2**-6):
            ref=np.linalg.eigvalsh(dense+t*np.diag(np.repeat(2*np.arange(16),size)))[0]
            assert abs(model0.solve(t)[2]-ref)<5e-12
        mean,hard,naive,tail,D=prediction(size)
        print('prediction',size,mean,hard,naive,tail,D,flush=True)
        for q in ([8,10,12] if short else [8,10,12,14,16,18]):
            m=2**q
            W=Window(m)
            A=Loss(W,size)
            L=2*m-2
            plain=A.outcome(A.phi)[0]
            missing=1-np.sum(A.phi**2)
            items=[0.]
            if q>=(10 if short else 14):
                items.extend(2.**-k for k in (6,9,12))
            for t in items:
                loss,E,penalized,residual,iterations=A.solve(t)
                if t:
                    obs,pr=E*loss,mean
                    rat=penalized/(D*math.sqrt(t/2))
                else:
                    obs,pr=math.sqrt(2*L)*loss,hard
                    rat=obs/pr
                sf=math.sqrt(2*L)
                rows.append([size,m,L,t,E,loss,obs,pr,obs/pr,penalized,rat,
                             plain*sf,naive,plain*sf/naive,
                             missing*sf,tail,missing*sf/tail,residual,iterations])
                print('comparison',size,q,format(t,'.5g'),format(E,'.6g'),format(obs/pr,'.9f'),
                      'plain',format(plain*sf/naive,'.9f'),'tail',format(missing*sf/tail,'.9f'),
                      'residual',format(residual,'.2g'),iterations,flush=True)
    if '--save' in sys.argv and not short:
        with open('Spin-window.csv','w',encoding='ascii',newline='')as g:
            w=csv.writer(g,lineterminator='\n')
            w.writerow(('channels m L penalty E loss scaled predicted fraction penalized '
                        'penalized_fraction projected projected_prediction projected_fraction '
                        'tail tail_prediction tail_fraction residual matvecs').split())
            for row in rows:
                w.writerow([format(t,'.13g') for t in row])


if __name__=='__main__':main()
