"""A rational fourth-jet experiment with absolute positions of all three bodies.

No numerical integrator, input data files or third-party libraries.
The forward solver uses the three inertial equations directly. The
inverse uses only the pairs of unit directions, including their jets.
Coefficients are Taylor coefficients, not raw derivatives.
"""
from fractions import Fraction as Q
from math import isqrt,factorial
from pathlib import Path
import hashlib,json

class Series(tuple):
    N=5
    def __new__(cls,y=0):
        a=list(y) if isinstance(y,(list,tuple)) else [y]
        return tuple.__new__(cls,tuple(map(Q,(a+[0]*cls.N)[:cls.N])))
    def __neg__(self):return Series([-s for s in self])
    def __add__(self,b):return Series([x+y for x,y in zip(self,Series(b))])
    __radd__=__add__
    def __sub__(self,b):return self+-Series(b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        b=Series(b)
        return Series([sum(self[j]*b[i-j]for j in range(i+1)) for i in range(self.N)])
    __rmul__=__mul__
    def __pow__(self,n):
        if not n:return Series(1)
        if n==1:return self
        if n<0:return Series(1)/(self**(-n))
        y=self**(n//2)
        return y*y if n%2==0 else y*y*self
    def __truediv__(self,b):
        b=Series(b)
        a=[]
        for i in range(self.N):
            a.append((self[i]-sum(a[i-j]*b[j]for j in range(1,i+1)))/b[0])
        return Series(a)
    def __rtruediv__(self,b):return Series(b)/self
    def sqrt(self):
        x=self[0]
        a=[Q(isqrt(x.numerator),isqrt(x.denominator))]
        assert a[0]**2==x>0
        for i in range(1,self.N):
            a.append((self[i]-sum(a[j]*a[i-j]for j in range(1,i)))/(2*a[0]))
        assert Series(a)**2==self
        return Series(a)
    def der(self):return Series([i*a for i,a in list(enumerate(self))[1:]])
    def at(self,x):
        assert x[0]==0
        return sum(c*x**i for i,c in enumerate(self))

T=Series([0,1])
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return [x-y for x,y in zip(a,b)]
def cross(a,b):return [a[i-2]*b[i-1]-a[i-1]*b[i-2]for i in range(3)]
def der(x):return [s.der()for s in x]
def scale(f,x):return [f*a for a in x]
def unit(x):return scale(1/dot(x,x).sqrt(),x)
def view(data,t):return [[x.at(t)for x in n]for n in data]
def coeff(data,i):return tuple(x[i]for n in data for x in n)
def same(a,b,k):return all(coeff(a,j)==coeff(b,j)for j in range(k+1))

def forward(p,pars,states):
    # Evolve three absolute positions. Use a nonzero arbitrary boost.
    xyz=[[(3+q)+(2-q)*T for q in range(3)]]
    for x,v in states:xyz.append([o+a+b*T for o,a,b in zip(xyz[0],x,v)])
    for order in range(3):
        acc=[]
        for i in range(3):
            val=[Series() for _ in range(3)]
            for j in range(3):
                if j==i:continue
                ray=sub(xyz[j],xyz[i])
                a=pars[j]/(dot(ray,ray).sqrt()**p)
                val=[x+a*y for x,y in zip(val,ray)]
            acc.append(val)
        power=order+2
        for i in range(3):
            for j in range(3):
                xyz[i][j]+=T**power*(acc[i][j][order]/(power*(power-1)))
    return [unit(sub(q,xyz[0]))for q in xyz[1:]]

def initial():
    return (Q(5),Q(2),Q(3)),state([Q(1),Q(0),Q(0)],[Q(3,5),Q(4,5),Q(0)],
          [Q(0),Q(1),Q(1,3)],[Q(4,5),-Q(3,5),Q(1,4)],Q(6,5),Q(1,6),Q(1,7))

def state(n,m,a,b,z,ell,L):
    x=scale(z,n)
    dx=[z*(v+(ell+L)*y) for v,y in zip(a,n)]
    dy=[v+L*y for v,y in zip(b,m)]
    return [(x,dx),(m,dy)]

def components(n,m):
    a=der(n)
    b=der(a)
    u=cross(n,a)
    A=dot(u,b)/dot(u,m)
    F=dot(a,sub(scale(A,m),b))/dot(a,a)
    return A,F,dot(a,a)
def read(pair):
    n,m=pair
    A,F,v=components(n,m)
    B,H,w=components(m,n)
    c=dot(n,m)
    P=w-v+(B-A)*c+(F-H).der()/2+(F*F-H*H)/4
    assert A[0]==0 and A[1] and B[0]
    z=2*c[0]
    ell=(F[0]-H[0])/2
    d1=z*(c[0]*ell-c[1])
    alpha=z*P[0]/B[0]
    beta=(alpha*(B[1]-ell*B[0])/z-P[1])/(z*A[1])
    return dict(z=z,ell=ell,d1=d1,F=F[0],H=H[0],A1=A[1],B=B[0],B1=B[1],
                P=P[0],P1=P[1],alpha=alpha,beta=beta)
def vfrom3(q,p):
    z=q['z']
    return -q['A1']*z*z*(1-z**(-p))/(q['B']*q['d1']*p)
def vfrom4(q):return (q['alpha']-1)/(q['beta']-1)
def construct(pair,q,p,L4=None):
    z,H,B=q['z'],q['H'],q['B']
    den=1-z**(-p)
    j=B/(z*den)
    s=q['B1']/B-q['ell']+p*(q['d1']-z**(-p)*q['ell'])/den+2*H
    if p!=4:L=s/(4-p)
    else:
        assert s==0 and L4 is not None
        L=L4
    h=j*(q['alpha']-1)
    k=j*vfrom3(q,p)
    assert min(h,j,k)>0
    n,m=pair
    pos=state(*[[x[i]for x in u]for i in (0,1)for u in (n,m)],z,q['ell'],L)
    return (h,j,k),pos

def chart(actual,target):
    # Match a single observed coordinate. Test agreement on all the rest.
    a=actual[0][1]
    b=target[0][1]
    r=T
    for d in range(1,5):
        r+=T**d*((b[d]-a.at(r)[d])/a[1])
    assert a.at(r)==b and r[1]==1
    return r

def example(p):
    pars,states=initial()
    # Deliberately distort the physical time.
    t=T+T**2/4-2*T**3/7+5*T**4/9
    pair=view(forward(p,pars,states),t)
    q=read(pair)
    assert vfrom4(q)==vfrom3(q,p)==pars[2]/pars[1]
    assert q['alpha']==1+pars[0]/pars[1]
    assert q['beta']==1+pars[0]/pars[2]
    assert construct(pair,q,p,Q(1,7))==(pars,states)
    tests={}
    for j in range(1,11):
        if j==4:continue
        # Supply only orders 0 through 3 when finding a matching model.
        chopped=[[Series(x[:4]) for x in a] for a in pair]
        a=read(chopped)
        assert all(a[x]==q[x] for x in q if x not in ('P1','beta'))
        guess,z=construct(chopped,a,j)
        data=forward(j,guess,z)
        s=chart(data,pair)
        copy=view(data,s)
        assert same(copy,pair,3)
        assert same(copy,pair,4)==(j==p)
        assert vfrom4(read(copy))==guess[2]/guess[1]
        tests[j]=dict(masses=guess,chart=list(s),fourth_delta=tuple(u-v for u,v in zip(coeff(copy,4),coeff(pair,4))))
    if p==4:
        for shift in (Q(-2),Q(1,11),Q(7)):
            guess,z=construct(pair,q,p,Q(1,7)+shift)
            data=forward(p,guess,z)
            assert same(view(data,t/(1-shift*t)),pair,4)
    return dict(jets=pair,measurements=q,alternatives=tests)
def main():
    assert __debug__
    out={p:example(p) for p in (1,2,3,4,5,6,9)}
    print('7 reconstructions, 63 third-order matches, 57 fourth-order rejections, 3 projective tests')
    print('Newtonian example',out[3]['measurements'])
    for p in (2,3,5):
        d=out[3]['alternatives'][p]
        print('p',p,d['masses'],'delta',d['fourth_delta'][2])
    b=(json.dumps(out,sort_keys=True,default=str,separators=(',',':'))+'\n').encode('ascii')
    path=Path('rational-jets.json')
    if path.exists():assert path.read_bytes()==b
    else:
        with path.open('xb')as f:f.write(b)
    print(path,len(b),hashlib.sha256(b).hexdigest())
if __name__=='__main__':main()
