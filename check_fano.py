"""Check the example for Liu, Question 4.6, via Proposition 2.4.
No floating point, third-party dependencies or input files. Python >= 3.9.
The proof in arbitrary dimension is analytic and does not rely on this file.
"""
from math import gcd
from collections import Counter
def phi(n):
    m=n;v=n;i=2
    while i*i<=m:
        if m%i==0:
            v=v//i*(i-1)
            while m%i==0:m//=i
        i+=1
    return v if m==1 else v//m*(m-1)
def verify():
    y=1
    for n in range(1,6):
        if n!=5:y=y*(y+1)
    assert y==1806
    Q=y*(2*y-1)
    W=[3257121,2171414,930606,151494,1804,1803]
    q=sum(W)
    assert q==6514242 and Q==6521466
    assert W[:4]==[q//d for d in [2,3,7,43]]
    assert all(gcd(*(W[:i]+W[i+1:]))==1 for i in range(len(W)))
    # Update each residue using addition only. Check all k, including the
    # endpoints whose ages should be 1 and 5. Check the shadow count too.
    a,b,c,d,e,f=W
    A=B=C=D=E=F=0
    hist=Counter();interior=0
    for k in range(1,q):
        A=(A+a)%q;B=(B+b)%q;C=(C+c)%q;D=(D+d)%q;E=(E+e)%q;F=(F+f)%q
        h,r=divmod(A+B+C+D+E+F,q)
        assert r==0 and 1<=h<=5
        assert (h==5)==(k==q-1)
        if h==1 and all((A,B,C,D,E,F)):
            interior+=1
            assert k==1
        hist[h]+=1
    assert interior==1 and sum(hist.values())==q-1
    print('q =',q,'all ages on [1,q-1]:',dict(sorted(hist.items())))
    assert phi(q)==1817424>1729728==phi(Q)
    for t in (q,Q):
        assert sum(gcd(k,t)==1 for k in range(1,t+1))==phi(t)
    print('phi(q) =',phi(q),'phi(Q) =',phi(Q),'excess =',phi(q)-phi(Q))
    # Independent finite checks of the recursion in the infinite family.
    x=1
    for n in range(1,15):
        if n>=6 and n%3==0:
            m=prev;u=m*m+1;v=m*m-1
            assert x%11==6 and (2*x-1)%11==0
            assert x==m*(m+1) and 1<=v<u<=x and gcd(u,v)==1
            assert 11*(u+v)>10*(2*x-1) and (x**3)%(u+v)==0
        prev=x;x=x*(x+1)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    verify()
