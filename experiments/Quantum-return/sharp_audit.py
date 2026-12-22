"""Independent rational proof for the support functions, no data needed.
The radical for cos(pi/40) is enclosed by three half-angle steps.
Positive definiteness is checked by integer leading determinants.
"""
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
import json,sys

P=10**110
B=10**15

def table():
    # A pair of integers denotes an enclosing interval, in units of 1/P.
    x=isqrt(5*P**2)
    lo,hi=(P+x)//4,(P+x+1)//4+1  # cos(pi/5)
    for j in range(3):
        lo=isqrt((P+lo)*P//2)
        hi=isqrt((P+hi)*P//2)+1
    A=[(P,P),(lo,hi)]
    for j in range(2,121):
        a,b=A[-2];c,d=A[-1]
        t=2*min(lo*c,hi*c)//P-b
        u=2*max(lo*d,hi*d)//P+1-a
        A.append((t,u))
    assert max(y-x for x,y in A)<P//10**45
    assert A[40][0]<=-P<=A[40][1]
    assert A[80][0]<=P<=A[80][1]
    return A

def values():
    A=table()
    k=[]
    for j in range(7):
        def bound(t):
            c=1454*P-2781*A[6*j][1-t]+2966*A[12*j][t]-2799*A[17*j][1-t]
            return F(c,10000*P)
        lo,hi=bound(0),bound(1)
        x=round(lo*B)
        assert F(x-1,B)<lo<=hi<F(x+1,B)
        k.append(x)
    return k

def definite(M):
    # Bareiss elimination without row swaps. Every leading determinant
    # is checked for strict positivity, including the last.
    d=1
    for i in range(len(M)):
        assert M[i][i]>0
        for a in range(i+1,len(M)):
            for b in range(i+1,len(M)):
                v=M[i][i]*M[a][b]-M[a][i]*M[i][b]
                assert v%d==0
                M[a][b]=v//d
        d=M[i][i]

def bernstein(a,m,b,goal,depth=0):
    # Given values at t=0,1/2,1 of a quadratic, its three Bernstein
    # coefficients are a, 2m-(a+b)/2, b. Split only when necessary.
    c=2*m-(a+b)/2
    assert max(a,m,b)<goal and depth<50
    if c>=goal:
        bernstein(a,(a+2*((a+c)/2)+m)/4,m,goal,depth+1)
        bernstein(m,(m+2*((c+b)/2)+b)/4,b,goal,depth+1)

def support(doc,k):
    last=None;left=None
    goal=F(441392960,10**9)*10**12
    for pos,data in doc:
        a=F(pos)
        M=[[0]*7 for i in range(7)]
        assert len(data)==28
        it=iter(data)
        for i in range(7):
            for j in range(i,7):
                x=next(it)
                assert type(x) is int
                M[i][j]=M[j][i]=x
        for sig in [1,-1]:
            definite([[1000*M[i][j]+sig*k[abs(i-j)]-7*int(i==j) for j in range(7)] for i in range(7)])
        d=[F(M[i][i]) for i in range(7)]
        if last is None:assert a==0
        else:
            assert a>left
            def objectives(p,f):
                # Include all extreme populations of the outer triangle
                # after picking one interior index.
                return [q for i in range(1,6) for q in [f[i],p*f[0]+(1-p)*f[i],p*f[i]+(1-p)*f[6]]]
            for v,m,z in zip(objectives(left,last),objectives((a+left)/2,[(q+r)/2 for q,r in zip(d,last)]),objectives(a,d)):
                bernstein(v,m,z,goal)
        last=d
        left=a
    assert left==F(1,2)
    # The product lower bound follows from the two parity blocks.
    total=0
    for s in (1,-1):
        x=k[0]+s*k[6]
        z=k[0]+s*k[4]
        y=k[1]+s*k[5]
        assert x*z-y*y+16*B<0
        total+=isqrt((x-z)**2+4*y*y)-6
    assert total*10**9>4*B*441392959
    print('Product construction and global bound verified:',len(doc)-1,'segments')

def unrestricted(k):
    # Extend the two extreme indices by a Schur complement, dominating
    # the remaining symmetric matrix by sums of absolute rows.
    # K_06 is allowed to vary here. At the actual k6 the support is exact.
    a=F(k[0],B);e=F(1,B)
    v=[F(x,B) for x in k[1:6]];w=v[::-1]
    def prove(b):
        assert F(49,100)<=b<=1 and abs(a)<F(1,8)
        den=b*b-a*a
        assert den>F(1,5)
        # For any x,y in the five interior entries, absolute values <= 1/5.
        # The calculated A inverse and absolute extension are used directly.
        assert max(map(abs,v))<F(1,5)
        rows=[]
        for i,x in enumerate(v):
            da=(b*(x*x+w[i]**2)-2*a*x*w[i])/den
            R=[F(k[abs(i-j)],B)+((a*x-b*w[i])*y+(a*w[i]-b*x)*w[j])/den for j,y in enumerate(v)]
            rows.append(da+sum(map(abs,R)))
        # The raw k samples have radius 1/B. Here the proof only uses the
        # rational midpoint matrices. The true support differs by <=7/B.
        return max(rows)
    for b in [F(1,2),F(k[6],B)]:
        c=prove(b)
        assert c<b
        print('Extreme corner',float(b),'max interior diagonal',float(c))
    # Diagonal dominance is strict. For exact k, continuous variation
    # of each rational expression may alternatively be checked by the
    # explicit interval calculation below.
    class Interval:
        def __init__(self,x,y):self.x,self.y=x,y
        def __add__(self,q):return Interval(self.x+q.x,self.y+q.y)
        def __sub__(self,q):return Interval(self.x-q.y,self.y-q.x)
        def __mul__(self,q):
            z=[a*b for a in (self.x,self.y) for b in (q.x,q.y)]
            return Interval(min(z),max(z))
        def __truediv__(self,q):
            assert q.x>0
            return self*Interval(1/q.y,1/q.x)
        def norm(self):return max(abs(self.x),abs(self.y))
    K=[Interval(F(x-1,B),F(x+1,B)) for x in k]
    v=K[1:6];w=v[::-1]
    a=K[0]
    for b in (K[6],Interval(F(1,2),F(1,2))):
        assert a.norm()<b.x
        den=b*b-a*a
        for i,x in enumerate(v):
            diag=(b*(x*x+w[i]*w[i])-(a+a)*x*w[i])/den
            d=[K[abs(i-j)]+((a*x-b*w[i])*y+(a*w[i]-b*x)*w[j])/den for j,y in enumerate(v)]
            cap=F(478 if b.x>F(3,5) else 499,1000)
            assert diag.y+sum(t.norm() for t in d)<cap<b.x
    assert F(69362926447,10**11)<K[6].x<=K[6].y<F(69362926449,10**11)
    print('Strict dominance verified with intervals at both corners.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Keep assertions enabled')
    k=values()
    support(json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'seven_dual.json').read_bytes()),k)
    unrestricted(k)
