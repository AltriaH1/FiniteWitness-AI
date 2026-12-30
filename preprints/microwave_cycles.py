"""Two independent permutation checks, exact integers and fractions.
Small cases illustrate the identities. General proofs are in the paper.
"""
from fractions import Fraction as R
from itertools import permutations,product
from math import factorial,comb
def cycles(p):
    seen=set();c=0
    for i in range(len(p)):
        if i in seen:continue
        c+=1
        while i not in seen:
            seen.add(i)
            i=p[i]
    return c
def path(z):
    # z[i] is the square of the exponential coherence factor just
    # after vertex i; the final cut has to be empty.
    h={0:1}
    for v in z:
        new={}
        for j,a in h.items():
            for to,w in [(j+1,1),(j,2*j+1),(j-1,j*j)]:
                if w:new[to]=new.get(to,0)+a*w*v**to
        h=new
    return h[0]

def check(nmax=8):
    s=R(11,173)
    c=[R(1)]
    count=0
    for n in range(1,nmax+1):
        u=[(i*7+3)%5+1 for i in range(n)]
        B=[[1 for j in range(n)]for i in range(n)]
        for i in range(n):
            for j in range(i+1,n):
                B[i][j]=B[j][i]=B[i][j-1]*u[j-1]
        h=[0]*(n+1)
        per=0
        for p in permutations(range(n)):
            count+=1
            h[cycles(p)]+=1
            a=1
            for i,j in enumerate(p):a*=B[i][j]
            per+=a
        assert per==path([w*w for w in u])
        total=sum(R(h[k]*factorial(k),factorial(n))*s**(n-k)for k in range(1,n+1))
        assert total==sum(c[-i]*s**(i-1)/i for i in range(1,n+1))
        c.append(total)
    print('permutations',count,'maximum size',nmax)
def polynomial(nmax=96):
    # All coefficients by Stirling recurrence versus ordered cycles.
    # D[n,j]=n! times the coefficient of x^j in C_n(x).
    d=[[1]]
    stir=[1]
    count=0
    for n in range(1,nmax+1):
        stir=[0]+[stir[k-1]+((n-1)*stir[k]if k<n else 0)for k in range(1,n+1)]
        u=[0]*n
        for k in range(1,n+1):
            mult=comb(n,k)*factorial(k-1)
            for i,v in enumerate(d[n-k]):u[i+k-1]+=v*mult
        for j in range(n):
            assert u[j]==stir[n-j]*factorial(n-j)
            count+=1
        d.append(u)
    print('cycle coefficients',count,'maximum size',nmax)
def points(nmax=10):
    # Choose arbitrary subsets of integer points and remove a point.
    # Every distinct resulting empirical-count threshold is checked.
    count=0
    def gaps(v):return [a-b for a,b in zip(v,[0]+v)]
    for mask in product([False,True],repeat=nmax):
        z=[i+1 for i,b in enumerate(mask)if b]
        x=gaps(z)
        for k in range(len(z)):
            y=gaps(z[:k]+z[k+1:])
            for t in range(0,nmax+1):
                assert 0<=sum(a<=t for a in x)-sum(a<=t for a in y)<=2
                count+=1
    print('gap deletion checks',count)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    check()
    polynomial()
    points()
