"""Independent reconstructions of the ideal, time-independent generators.
Inputs are in MHz. The overlap F below is an amplitude modulus.
"""
import numpy as np
import math
from cat_model import model
import survival
SETTINGS=((-2.5,0,2.5),(-15,-5,8.5),(0,1.8,8),(0,3.4,6.5))
def generator(j,x,sign=1):
    if j==1:
        return np.array([[0.,x],[x,12.5]]),np.ones(2)/math.sqrt(2)
    if j==2:
        b=math.sqrt(2)*x
        return np.array([[0.,x,0],[x,0,b],[0,b,-212.]]),np.array([1,3/math.sqrt(2),3/math.sqrt(2)])/math.sqrt(10)
    if j==3:
        H,psi,*_=model(x,sign=sign)
        return H,psi
    if j!=4:raise ValueError(j)
    # Checkerboard 3x3. Use nominal couplings from the article. The
    # diagonal links do not move an excitation in the initial basis state.
    occ=[n for n in range(1<<9) if n.bit_count()==5]
    init=int('101010101',2)
    H=np.zeros((len(occ),len(occ)))
    psi=np.zeros(len(occ))
    psi[occ.index(init)]=1
    for i,n in enumerate(occ):
        H[i,i]=x*sum((-1)**k*((n>>k)&1) for k in range(9))
        for l in range(9):
            for r in range(l):
                d=(l//3-r//3)**2+(l%3-r%3)**2
                m=n^((1<<l)+(1<<r))
                if m in occ and d in (1,2):
                    H[i,occ.index(m)]=-2. if d==1 else .597
    return H,psi
def synthetic(j,x,sign=1,verbose=True):
    H,psi=generator(j,x,sign)
    f=H@psi
    sigma=np.linalg.norm(f-np.vdot(psi,f)*psi)
    s=sigma*math.pi/500
    t=np.arange([0,13,11,21,41][j])*[0,5,.5,2 if x==8 else 5,5][j]
    t=t[t*s<=.85*np.pi/2]
    E,V=np.linalg.eigh(H)
    y=np.abs(np.exp(-1j*math.pi/500*np.outer(t,E))@(abs(psi.conj()@V)**2))
    ratio=[survival.floor(t,y,tol)['hi']/s for tol in [0,.02,.05]]
    if verbose:print(j,x,'MHz',round(sigma,7),'times',t[-1],len(t),'fraction',np.round(ratio,5))
    return t,y,sigma,ratio
if __name__=='__main__':
    for j,settings in enumerate(SETTINGS,1):
        for x in settings:
            synthetic(j,x)
            if j==3:synthetic(j,x,-1)
