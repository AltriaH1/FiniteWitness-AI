"""Rational enclosure for the 12,20,28 ns three-readout diagonal-state null.
No numerical libraries, diagonalization, archived data or floating-point decisions.
Open chain of six sites. Coefficients in MHz. Time in ns. Target projection
onto (|101010> + sqrt(3)*exp(i theta)|010101>)/2 with any FIXED theta.

Check p(20)^2 <= K^2 p(12) p(28), for each computational basis input.
At nominal W=8, J=-2 and theta=0, K=2. With both |W| and |J| freely
varying within +/-5% of nominal and arbitrary fixed phase, K=9/4.
The two global staggered signs and signs of J are equivalent for this
second assertion since the open bipartite lattice has a sign gauge.
See the methods note for error budgets and the subdivision proof.
"""
from math import isqrt, factorial
from fractions import Fraction as F
import json
from functools import lru_cache

D=1<<14
S=1<<70
R=isqrt(3*S*S)
L=9
N=52
PI=3141592653589793238462643383279
DEN=10**30
TIMES=(12,20,28)
STATES=tuple(n for n in range(64) if n.bit_count()==3)
A,B=42,21
KLIST=tuple((a,b) for a in range(L+1) for b in range(L+1-a))
Z=[0]*20
E=(S+10**10-1)//10**10


def check_errors():
    if not __debug__:
        raise RuntimeError('Assertions required')
    def atan(q,n):
        return sum(F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n))
    lo=16*atan(5,28)-4*atan(239,29)
    hi=16*atan(5,29)-4*atan(239,28)
    assert F(PI,DEN)<lo<hi<F(PI+1,DEN)
    assert R*R<=3*S*S<(R+1)**2
    b=F(2*28*34,1000)*hi
    # Norm of the perturbation is bounded by b/20. Dyadic errors in
    # both coordinates of each amplitude are included in E, in units of 1/S.
    assert b/20 < F(3,10) and F(21,20)*b<7
    # Monomial absolute-sum tail past N for the degree <= L derivatives.
    tail=2*F(7**(N+1),factorial(N+1))
    dyson=F(3,10)**(L+1)/factorial(L+1)
    roundoff=F(2*(N+1)*len(KLIST)+2,S)
    pierr=F(2*28*36,1000*DEN)
    assert tail+dyson+roundoff+pierr < F(E,S)


def recurrence(source,sign):
    # Exact integer coefficients in ((20+x)D0+(20+y)B0)^n applied to |source>.
    # Keep total degree <=L. A discarded term can never lower its degree.
    diag=[8*sign*sum((-1)**(5-k)*((j>>k)&1) for k in range(6)) for j in STATES]
    nbr=[[STATES.index(j^(3<<k)) for k in range(5) if j^(3<<k) in STATES] for j in STATES]
    d={(0,0):[int(j==source) for j in STATES]}
    for n in range(N+1):
        yield n,d
        res={}
        for (a,b),v in d.items():
            t=res.setdefault((a,b),Z.copy())
            if a+b<L:
                u=res.setdefault((a+1,b),Z.copy())
                w=res.setdefault((a,b+1),Z.copy())
            for j in range(20):
                x=diag[j]*v[j]
                y=-2*sum(v[k] for k in nbr[j])
                t[j]+=20*(x+y)
                if a+b<L:
                    u[j]+=x
                    w[j]+=y
        d=res


def polynomials(source,sign):
    # Coefficients on the scale S. For a real symmetric H the two
    # rows of exp(-iHt) are obtained as columns.
    res=[[[[0,0] for _ in KLIST] for j in range(20)] for t in TIMES]
    for n,d in recurrence(source,sign):
        den=factorial(n)*(1000*20*DEN)**n
        for t,dest in zip(TIMES,res):
            num=S*(-1)**((n+1)//2)*(2*PI*t)**n
            for k,key in enumerate(KLIST):
                if key not in d:
                    continue
                for j,v in enumerate(d[key]):
                    dest[j][k][n%2]+=num*v//den
    return res


def upper_norm(x,y):
    return isqrt(x*x+y*y)+1


def node(poly):
    l1=sum(a*upper_norm(x,y) for (a,b),(x,y) in zip(KLIST,poly))
    l2=sum(b*upper_norm(x,y) for (a,b),(x,y) in zip(KLIST,poly))
    p=[(a,b,x<<(14*(L-a-b)),y<<(14*(L-a-b))) for (a,b),(x,y) in zip(KLIST,poly) if x or y]
    def evaluate(X,Y):
        r=i=0
        for a,b,x,y in p:
            t=X**a*Y**b
            r+=x*t
            i+=y*t
        return r>>(14*L),i>>(14*L)
    return l1,l2,evaluate


def proof(column,k,l,fixed):
    # x,y,u run from -1 to 1 on a grid of centers scaled by D.
    # Phase = +/- (1-u^2 + 2 i u)/(1+u^2). The angular derivative has
    # modulus <=2. For each time compute bounds for |A+sqrt(3)e^(i theta)B|^2.
    nodes=[(node(p),node(q)) for p,q in column]
    @lru_cache(maxsize=4096)
    def evaluate(X,Y):
        return [(a(X,Y),b(X,Y)) for (_,_,a),(_,_,b) in nodes]
    @lru_cache(maxsize=4096)
    def box(X,Y,dx,dy):
        out=[]
        for ((ax,ay),(bx,by)),((da,ea,_),(db,eb,_)) in zip(evaluate(X,Y),nodes):
            ma,mb=upper_norm(ax,ay),upper_norm(bx,by)
            ex=(da+2*db)*dx//D+1
            ey=(ea+2*eb)*dy//D+1
            h=ex+ey+3*E+3
            m=ma+2*mb
            error=h*(2*m+h)
            re=ax*bx+ay*by
            im=ax*by-ay*bx
            out.append((ax*ax+ay*ay+3*(bx*bx+by*by), 2*R*re, -2*R*im,
                error+2*ma*mb//S+3, 8*ma*mb,ex*(2*m+h),ey*(2*m+h)))
        return out
    count=0
    longest=0
    # Each stack entry is a closed box. Subdivide only if the enclosing
    # interval fails to certify it. Scores affect runtime only.
    stack=[(0,0,0,0,0,0,1,0)] if fixed else [(0,0,0,D,D,D,s,0) for s in (-1,1)]
    while stack:
        X,Y,u,dx,dy,du,s,depth=stack.pop()
        count+=1
        if count>4000000:
            raise RuntimeError('subdivision budget')
        longest=max(longest,depth)
        c=s*(D*D-u*u)
        v=s*2*u*D
        den=(D*D+u*u)*S
        ans=[]
        scores=[0,0,0]
        for base,re,im,err,phase,ex,ey in box(X,Y,dx,dy):
            g=base+(c*re+v*im)//den
            ep=phase*du//D+1
            rad=err+ep
            ans.append((max(0,g-rad),g+rad))
            for d,e in enumerate((ex,ey,ep)):
                scores[d]+=e*S//max(1,g+rad)
        if l*l*ans[1][1]**2<=k*k*ans[0][0]*ans[2][0]:
            continue
        width=[dx,dy,du]
        if max(width)<2:
            raise AssertionError(('not certified',X,Y,u,s,ans))
        idx=max((j for j in range(3) if width[j]>=2),key=lambda j:scores[j])
        width[idx]//=2
        for direction in (-1,1):
            pos=[X,Y,u]
            pos[idx]+=direction*width[idx]
            stack.append((*pos,*width,s,depth+1))
    return count,longest


def check(verbose=False):
    check_errors()
    answer={}
    for sign in (1,-1):
        p=polynomials(A,sign)
        q=polynomials(B,sign)
        for j,label in enumerate(STATES):
            column=[(a[j],b[j]) for a,b in zip(p,q)]
            nom=proof(column,2,1,True)
            wide=proof(column,9,4,False) if sign==1 else None
            key=f'{sign:+d}/{label:06b}'
            answer[key]=dict(nominal=nom,box=wide)
            if verbose:print(key,answer[key],flush=True)
    return answer


if __name__=='__main__':
    print(json.dumps(check(),indent=2))
