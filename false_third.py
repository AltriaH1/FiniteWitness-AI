"""Exact, scalene example: Newtonian and inverse-distance magnitudes
give the same simultaneous bearing jets through order three.

No dependencies beyond the Python standard library and rational_jets.py.
"""
import sys,json,hashlib
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import rational_jets as R

def check():
    z=Q(3,4)
    d=Q(5,4)
    l=Q(1)
    def slopes(p):return Q(p)/(1-d**(-p)),Q(p)/(1-(d/z)**(-p))
    a,b=slopes(3)
    c,e=slopes(2)
    g=(e-b)*l/((a-b)-(c-e))
    c1=z*l-g*d*d/z
    n,m=[Q(1),Q(0),Q(0)],[Q(0),Q(1),Q(0)]
    dn,dm=[Q(0),Q(1),Q(1)],[c1-1,Q(0),Q(2)]
    state=R.state(n,m,dn,dm,z,l,Q(0))
    mu=Q(1),Q(1),Q(1)
    true=R.forward(3,mu,state)
    A,F,v=R.components(*true)
    B,H,w=R.components(*true[::-1])
    assert F[0]==2 and H[0]==0 and A[0] and B[0]
    assert R.dot(*true)[1]==c1
    assert (A[1]/A[0]-B[1]/B[0]+2*l)==(a-b)*g+b*l==(c-e)*g+e*l
    P=2*B[0]/z-2*A[0]*z
    j=B[0]/z/(d**(-2)-z**(-2))
    k=A[0]*z/(d**(-2)-1)
    h=(P-B[0]/z+A[0]*z)/(1-z**(-2))
    alt=h,j,k
    assert min(alt)>0
    J=B[1]/B[0]-l+2*(d**(-2)*g-z**(-2)*l)/(d**(-2)-z**(-2))
    L=J/2
    second=R.state(n,m,dn,dm,z,l,L)
    pred=R.forward(2,alt,second)
    t=R.chart(pred,true)
    copy=R.view(pred,t)
    assert R.same(copy,true,3)
    assert not R.same(copy,true,4)
    diff=tuple(x-y for x,y in zip(R.coeff(copy,4),R.coeff(true,4)))
    # W is nonsingular. C and its derivative are independent.
    x,y=state
    cross=R.cross
    X,Y=cross(*x),cross(*y)
    T=R.scale(-1,[i+j for i,j in zip(cross(x[0],y[1]),cross(y[0],x[1]))])
    det=R.dot(T,cross(X,Y))
    C=d**(-3)-1
    M=d**(-3)-z**(-3)
    C1=-3*g*d**(-3)
    M1=C1+3*l*z**(-3)
    area=C*M1-M*C1
    assert area and det
    print('dc, L',c1,L,'alternate masses',alt,'det, torque',det,area)
    print('time',list(t))
    print('fourth difference',diff)
    return dict(z=z,d=d,dl=l,dc=c1,p=3,masses=mu,states=state,jets=true,
         other_p=2,other_masses=alt,other_states=second,new_time=list(t),
         other_jets=copy,updates=diff,determinant=det,torque_area=area)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('No -O')
    b=(json.dumps(check(),sort_keys=True,default=str,indent=1)+'\n').encode()
    f=Path('false-third.json')
    if f.exists():assert f.read_bytes()==b
    else:
        with f.open('xb')as o:o.write(b)
    print(f,len(b),hashlib.sha256(b).hexdigest())
