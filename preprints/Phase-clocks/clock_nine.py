"""Nine settings on forty sites. Certify an odd-cut lower bound and
a nearby product alternative. The exact measurement is defined using
the positive square root of a Gram matrix and a real skew exponential.
Run Python with assertions. Requires coherent.py, no numerical libraries.
"""
from fractions import Fraction as F
from math import isqrt
from coherent import D,cs,mach

q=41
labels=[0,2,4,6,8,40,30,20,10]
a=5
m=len(labels)
b=[446802630,62314670,408369592,107365110,365164630,134544696,344535298,
   157330286,319616879,178010446,303277783,194981672,284224137,211994898,
   270964935,224790140,256479289,238024123,247576064,243632723]
r=[[9868578,2490914,724689,-13051040],[6345232,-3686809,19376199,-7020481],
   [4641385,-9478744,16456230,-4317093],[5760146,-12193705,10290829,-4735891],
   [10192138,-2783561,3306121,-7515133]]
J=range(m)
def cross(i,j):return (i<a)!=(j<a)
def mat(f):return [[f(i,j) for j in J] for i in J]
def mul(A,B):return mat(lambda i,j:sum(A[i][k]*B[k][j] for k in J))
def nt(A):return max(sum(map(abs,row)) for row in A)
def series(A,sqrt,n):
    Y=Z=mat(lambda i,j:F(i==j))
    c=F(1)
    for k in range(1,n+1):
        c*=F(3-2*k,2*k) if sqrt else F(1,k)
        Z=mul(A,Z)
        Y=mat(lambda i,j:Y[i][j]+c*Z[i][j])
    return Y

def lower():
    # Each signed difference occurs once, up to sign.
    assert {z*(i-j)%q for z in (-1,1) for i in labels[:a] for j in labels[a:]}==set(range(1,q))
    L=[];U=[]
    for i in J:
        v=[abs(cs(q,2*(labels[i]-labels[j]))) for j in J if cross(i,j)]
        assert min(v)>1
        L.append(sum(F(D,t+1)**2 for t in v))
        U.append(sum(F(D,t-1)**2 for t in v))
    assert min(L)>F(25,4)
    R=10**8
    V=sum(F(isqrt(int(u*R*R))+1,R) for u in U)
    assert V<92
    delta=F(26,10**6)
    root=F(66,1000)
    lam=1+2*root
    assert 4*V*delta/F(5,2)<root**2/lam
    assert root**2<F(1,40)
    assert 4*V**2*delta*lam<1
    print('sum of row and column lengths below',float(V))
    print('odd-cut simulation error strictly above',float(delta))

def product():
    B=b+b[::-1]
    assert len(B)==q-1 and min(B)>0
    p=[F(x+y,2*sum(B)) for x,y in zip([0]+B,B+[0])]
    assert sum(p)==1 and p==p[::-1]
    # Symmetry makes the Gram matrix real. Each entry has error <= 1/D.
    def entry(i,j):
        d=labels[i]-labels[j]
        return sum(w*cs(q,4*(k-20)*d) for k,w in enumerate(p))/D
    A=mat(lambda i,j:entry(i,j)-(i==j))
    K=mat(lambda i,j:F(r[i][j-a] if i<a<=j else -r[j][i-a] if j<a<=i else 0,10**10))
    assert all(K[i][j]+K[j][i]==0 for i in J for j in J)
    d=F(1,20);k=F(1,100);err=F(m,D)
    assert nt(A)+err<d and nt(K)<k
    n=6
    # Telescoping powers in maximum row norm and two geometric tails.
    e=(d**(n+1)+k**(n+1))/((1-k)*(1-d))+err/((1-k)*(1-d)**2)
    P=mul(series(K,False,n),series(A,True,n))
    bounds=[sum((abs(P[i][j])+e)**2 for i in J if cross(i,j)) for j in J]
    print('upper bounds in millionths',[round(float(t*10**6),6) for t in bounds])
    assert max(bounds)<F(30,10**6)
    return max(bounds)

def check():
    if not __debug__:raise RuntimeError('Assertions required')
    mach()
    lower()
    return product()
if __name__=='__main__':check()
