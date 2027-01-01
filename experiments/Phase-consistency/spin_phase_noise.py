"""Check the two bounds in Phase-noise.md. Numerical diagnostics only."""
import csv
import sys
from math import sqrt,sin,cos,tan,atan2,hypot
from scipy.optimize import brentq
from itertools import product
import numpy as np
a=2/5
d=37/50
def boundary(w):
    h=tan(w)**2
    beta=1/(2*cos(w)**2)
    alpha=1-beta
    ang=atan2(h,2-h)
    ratio=hypot(2-h,h)/2
    eps=h*(1-h/2)/(1+ratio)
    v=a*ratio*sin(ang)/(beta*cos(w))
    ell=a*ratio*(2*sin(ang/2)**2-sin(ang))/(beta*sin(w))
    avg=lambda y:(sqrt(1-(v+y)**2)+sqrt(1-(v-y)**2))/2
    eta=brentq(lambda y:avg(y)-y-ell,.5,.93,xtol=1e-15,rtol=1e-15)
    z=1/sqrt(2)
    V0=(a*ratio*cos(ang)-beta*sin(w)*eta)/alpha
    U0= -beta*sin(w)*z/alpha
    V1=sqrt(1-V0*V0)
    U1=(d*ratio-beta*z*(eta+avg(eta))-alpha*U0*V0)/(alpha*V1)
    mass=alpha*(U0*U0+U1*U1)+beta
    M=np.zeros((5,5),complex)
    def add(weight,q,p,t,V,U):
        x=np.array([q+1j*p,q-1j*p,(1+1j)*t/sqrt(2),V,U])
        return weight*np.outer(x,x.conj())
    for s in (1,-1):
        M+=add(alpha/2,cos(ang),-sin(ang),1.,V0+1j*s*V1,U0+1j*s*U1)
    for s,r in product([1,-1],repeat=2):
        M+=add(beta/4,sin(ang+s*w),cos(ang+s*w),cos(w)+1j*r*sin(w),
               v+s*eta+1j*r*sqrt(1-(v+s*eta)**2),z*(s+1j*r))
    target=np.eye(5,dtype=complex)
    target[2,:2]=ratio*np.array([1,1j])/sqrt(2)
    target[3,:3]=ratio*a*np.array([1.,1.,(1-1j)/sqrt(2)])
    target[4,3]=d*ratio
    target=target+target.conj().T-np.eye(5)
    target[4,4]=mass
    assert abs(M-target).max()<1e-12 and hypot(U0,U1)<1
    return eps,mass,abs(M-target).max()

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    out=[]
    for m in (2,3,5,8,12,16,32,64,128,256):
        b=.82-1/(25*m*m)
        def residual(w):
            eps,mass,_=boundary(w)
            return mass-((1-eps)*b+eps/m)
        root=brentq(residual,1e-10,.11,xtol=1e-15)
        eps,value,err=boundary(root)
        assert abs(residual(root))<1e-12
        c=.03/(m*m)
        lo=(2*c/(4/15+sqrt((4/15)**2+88*c)))**2
        assert 0<lo<eps
        out.append([m]+[format(x,'.10g')for x in [root,lo,eps,lo*m**4,eps*m**4]])
        print(m,'scaled estimates',round(lo*m**4,9),round(eps*m**4,9))
    print('exact limit',81/6400)
    if '--save' in sys.argv:
        with open('Phase-noise.csv','w',encoding='ascii',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('m angle lower_estimate sufficient_estimate scaled_lower scaled_sufficient'.split())
            w.writerows(out)

if __name__=='__main__':main()
