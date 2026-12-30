"""Exact certificate for the independent-error two-cut theorem.
Standard library, Python 3.10+. Run without -O, optionally with --save.
All inequalities use rational endpoints. Decimal display is outward rounded.
No raw data or external solver is needed.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import csv,io,sys
from dataclasses import dataclass

def as_i(x):
    return x if isinstance(x,I) else I(x,x)

@dataclass(frozen=True)
class I:
    lo:F
    hi:F
    def __post_init__(self):
        assert self.lo<=self.hi
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __add__(self,y):
        if isinstance(y,(D,Poly)):return NotImplemented
        y=as_i(y)
        return I(self.lo+y.lo,self.hi+y.hi)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return y+(-self)
    def __mul__(self,y):
        if isinstance(y,(D,Poly)):return NotImplemented
        y=as_i(y)
        z=[v*w for v in (self.lo,self.hi) for w in (y.lo,y.hi)]
        return I(min(z),max(z))
    __rmul__=__mul__
    def display(self,n=8):
        k=10**n
        def dec(j):
            return ('-' if j<0 else '')+str(abs(j)//k)+'.'+str(abs(j)%k).zfill(n)
        return dec(self.lo*k//1),dec(-((-self.hi*k)//1))

def dual(x):
    return x if isinstance(x,D) else D(x,0,0)

@dataclass(frozen=True)
class D:
    x:object
    t:object
    b:object
    def __neg__(self):return D(-self.x,-self.t,-self.b)
    def __add__(self,y):
        y=dual(y)
        return D(self.x+y.x,self.t+y.t,self.b+y.b)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return y+(-self)
    def __mul__(self,y):
        y=dual(y)
        return D(self.x*y.x,self.t*y.x+self.x*y.t,self.b*y.x+self.x*y.b)
    __rmul__=__mul__

def poly(x):
    return x if isinstance(x,Poly) else Poly([x])

class Poly:
    """Power basis in t, interval coefficients in b."""
    def __init__(self,z):
        self.z=list(map(as_i,z))
    def __neg__(self):return Poly([-q for q in self.z])
    def __add__(self,y):
        y=poly(y)
        z=[0]*max(len(self.z),len(y.z))
        for r in (self,y):
            for i,v in enumerate(r.z):z[i]+=v
        return Poly(z)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return y+(-self)
    def __mul__(self,y):
        y=poly(y)
        z=[0]*(len(self.z)+len(y.z)-1)
        for i,x in enumerate(self.z):
            for j,v in enumerate(y.z):z[i+j]+=x*v
        return Poly(z)
    __rmul__=__mul__
    def derivative(self):
        return Poly([i*x for i,x in enumerate(self.z) if i])
    def bernstein(self,a,b):
        # First substitute t=a+(b-a)s. Convert s^j to the degree-n basis.
        n=len(self.z)-1
        c=[sum(comb(i,j)*self.z[i]*a**(i-j)*(b-a)**j for i in range(j,n+1))
           for j in range(n+1)]
        return [sum(c[j]*F(comb(i,j),comb(n,j)) for j in range(i+1))
                for i in range(n+1)]

def rec(t,b,n):
    # u[-1]=u[0]=0, list returned starts at index zero.
    u=[0,0,t];c=1-b
    for j in range(1,n):
        z,y,x=u[-3:]
        u.append(b+(2*c-y)*x-y*y*(c-z))
    return u[1:]

def bins(t,b,n=4):
    u=rec(t,b,n-1)
    x=[1-a for a in reversed(u)]
    A=B=q=0;w=1
    for r in x:
        A+=w*r*r;B+=w*r*q;w*=1-r;q=r
    return A,B

def equations(t,b):
    A,B=bins(t,b)
    return rec(t,b,4)[4]-1,2*A+B-F(3,2)

def roots():
    # P=u4-1 increases in t and b. Q=2A+B-3/2 falls in t and rises in b.
    # At each t, solve P=0 in b. Along this graph Q is strictly decreasing.
    t0=F('0.1340728283612587305821481194119269489651')
    b0=F('0.1380483699621656859020455024679626929706')
    e=F(1,10**35)
    t=I(t0-e,t0+e);b=I(b0-2*e,b0+2*e)
    P,Q=equations(D(t,1,0),D(b,0,1))
    assert P.t.lo>F('.88') and P.b.lo>F('.75')
    assert Q.t.hi<F('-.64') and Q.b.lo>F('.019')
    assert equations(t.hi,b.lo)[0]<0<equations(t.lo,b.hi)[0]
    assert equations(t.hi,b.hi)[1]<0<equations(t.lo,b.lo)[1]
    for name,q in zip(('P_t','P_b','Q_t','Q_b'),[P.t,P.b,Q.t,Q.b]):
        print(name,*q.display(6))
    return t,b

def exclusion(report):
    # Uniform over a wider b range than is needed for the constant.
    b=I(F('0.138048'),F('0.138049'))
    u=rec(Poly([0,1]),b,6)
    left,right,top=F('.0728'),F('.0729'),F('.14')
    def bound(name,g,a=F(0),z=top):
        v=g.bernstein(a,z)
        low=min(q.lo for q in v);high=max(q.hi for q in v)
        report.append([name,str(a),str(z),len(v)-1,*I(low,high).display(10)])
        print(name,'Bernstein min',*I(low,low).display(8))
        assert low>0,name
    for j in range(1,4):bound('1-u'+str(j),1-u[j])
    bound('u4 derivative',u[4].derivative())
    bound('u5-1 left',u[5]-1,F(0),left)
    bound('1-u5 right',1-u[5],right,top)
    bound('u5-u6',u[5]-u[6])
    v=rec(I(left,right),b,4)
    score=b+v[4]*v[4]*(1-v[3]-b)
    print('N=5 score at a critical list',*score.display(8))
    assert score.hi<F('.384')

def save(name,rows):
    s=io.StringIO()
    csv.writer(s,lineterminator='\n').writerows(rows)
    Path(name).write_bytes(s.getvalue().encode('ascii'))

def main():
    if not __debug__:raise RuntimeError('Run without -O')
    report=[['polynomial','t_low','t_high','degree','coefficient_low','coefficient_high']]
    exclusion(report)
    t,b=roots()
    assert F('.138048')<b.lo<=b.hi<F('.138049') and 0<t.lo<=t.hi<b.lo
    u=list(map(as_i,rec(t,b,3)))+[I(1,1)]
    masses=[v-w for w,v in zip(u,u[1:])]
    assert all(q.lo>0 for q in masses)
    A,B=bins(t,b)
    S=B+b*A
    assert S.lo>F('.386')>masses[-1].hi
    alpha=A-F(1,2)
    assert alpha.lo>F('.09824619745801031794330802493')
    assert alpha.hi<F('.09824619745801031794330802494')
    results=[('t',t),('b',b),('A',A),('B',B),('S',S),('alpha',alpha)]
    results+=[('probability_'+str(i),q)for i,q in enumerate(masses)]
    rows=[['name','lower','upper']]
    for name,v in results:
        line=[name,*v.display(31)]
        print(*line)
        rows.append(line)
    if '--save'in sys.argv:
        save('Memory-roots.csv',rows)
        save('Memory-degrees.csv',report)
    print('All finite checks passed. The reduction to these polynomials is a mathematical proof.')

if __name__=='__main__':main()
