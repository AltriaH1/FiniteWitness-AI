"""Five and seven necessary sites, and the contact count. Python 3.10+, standard library.

Run next to check_saddle.py with assertions enabled. No web requests.
This verifies two explicit intermediate examples and audits the arithmetic
of the bounds. General existence and analytic arguments are in the paper.
"""
from check_saddle import Q, C, X, I, trim, add, sub, mul, scale, divide, pad, deriv, at
from itertools import combinations

def det(A):
    n=len(A)
    B=[list(map(Q,row))for row in A]
    val=Q(1)
    for j in range(n):
        r=next((i for i in range(j,n) if B[i][j]),None)
        if r is None:return Q(0)
        if r!=j:B[j],B[r]=B[r],B[j];val=-val
        val*=B[j][j]
        for i in range(j+1,n):
            q=B[i][j]/B[j][j]
            B[i]=[x-q*y for x,y in zip(B[i],B[j])]
    return val


def five():
    # Each row gives u,w,v, and nine times the weight.
    rows=[(4,-3,-2,2),(3,4,8,1),(3,4,3,3),(4,-3,-5,2),(5,0,-3,1)]
    e=Q(1,200)
    G=sub(mul(X,X),I)
    R=[trim([5,v,u-5+e,w-v]) for u,w,v,k in rows]
    assert max(abs(det([pad(R[i],4) for i in idx])) for idx in combinations(range(5),4))>0
    S=[mul(g,g) for g in R]
    mean=trim([5,0,Q(-4,3),Q(4,9)])
    assert sum(row[-1] for row in rows)==9
    assert add(*(scale(g,Q(row[-1],9)) for g,row in zip(S,rows)))==add(
        C(25),scale(mul(X,X,G,G),Q(38,9)),scale(mul(X,X,mean),2*e),scale(mul(X,X,X,X),e*e))
    assert at(mean,Q(-21,20))>2
    # Chebyshev T4 squared deficit.
    T=trim([1,0,-8,0,8])
    T2=trim([-1,0,2])
    assert sub(I,mul(T,T))==scale(mul(sub(I,mul(X,X)),X,X,T2,T2),16)
    t=[Q(x,20) for x in (-21,-20,-19,19,20,21)]
    tests=[(2,0,0,1,1,0,Q(-4,5)),(0,0,1,1,0,0,Q(1,2)),
           (1,1,0,0,0,2,Q(7,5)),(2,3,0,6,0,0,-7),(0,3,9,0,0,10,Q(131,10))]
    for i,a in enumerate(tests):
        assert min(a[:6])>=0
        p=[sum(d*(at(g,x)-25) for d,x in zip(a,t))+a[-1]*r[2]
           for g,r in zip(S,rows)]
        assert p[i]>0
        gap=-max(p[:i]+p[i+1:])
        assert gap>Q(3,20)
        print('Five sites. Mass at site',i+1,'at least',gap/(gap+p[i]))
    # Even signed weights with total one, zero score and the six
    # inequalities obey stronger bounds. Solve five short dual systems.
    D=[[Q(1)]*5,[Q(r[2]) for r in rows]]
    L=[[at(g,x)-25 for g in S] for x in t]
    triples=[(1,2,5),(2,4,5),(0,3,4),(0,1,3),(1,2,5)]
    for i,(triple,floor) in enumerate(zip(triples,(18,9,27,12,3))):
        matrix=D+[L[a] for a in triple]
        target=[Q(i==j)for j in range(5)]
        co=[det(matrix[:a]+[target]+matrix[a+1:])/det(matrix) for a in range(5)]
        assert min(co[2:])>0 and co[0]>Q(floor,100)
        assert [sum(b*y for b,y in zip(co,col)) for col in zip(*matrix)]==target
        print('Signed test',i+1,'strictly above',floor,'percent. Dual lower bound',co[0])

def seven():
    rows=[(8,-6,-9,6,0),(8,6,-9,-6,0),(10,0,-1,2,0),
          (10,0,3,-6,-3),(10,0,-4,2,0),(10,0,4,-2,-2),(10,0,7,4,-5)]
    weights=[1,1,2,2,1,1,2]
    # g_i multiplied by ten. Coordinates are u,v,d,b,c in the paper.
    G=sub(mul(X,X),I)
    R=[add(trim([u,v]),mul(G,add(trim([d,b]),scale(G,c))))for u,v,d,b,c in rows]
    S=[mul(g,g)for g in R]
    B=mul(G,G,G,G)
    M=[[Q(100)]+[pad(divide(s,B)[1],8)[i]for i in(1,3,5,7,2,4)]for s in S]
    assert det(M)==7464960000000
    assert max(abs(det([pad(R[i],5)for i in idx]))for idx in combinations(range(7),5))==44496
    assert sum(weights)==10 and min(weights)>0
    assert add(*(scale(s,v)for s,v in zip(S,weights)))==add(C(1000),scale(B,72))
    for (u,v,d,b,c),s,r in zip(rows,S,R):
        assert at(r,1)==u+v and at(r,-1)==u-v and u*u+v*v==100
        assert at(deriv(deriv(s)),1)+at(deriv(deriv(s)),-1)==0
    # Chebyshev T6, U5, and the two endpoint components.
    T=trim([-1,0,18,0,-48,0,32])
    U=trim([0,6,0,-32,0,32])
    assert deriv(T)==scale(U,6)
    assert sub(mul(T,T),mul(G,U,U))==I
    assert Q(4,5)**2+Q(3,5)**2==1
    # Laboratory demonstrations. The other weights scale in proportion.
    for skip,(t20,up) in enumerate(zip([-11,11,-13,-30,-11,-26,28],
                                      [6910,6910,9392,4383,9259,9237,5619])):
        val=sum(w*at(g,Q(t20,20)) for i,(w,g) in enumerate(zip(weights,S))
                if i!=skip)/(100*(10-weights[skip]))
        assert up-1<10000*val<=up
        if skip==3:assert val==Q(1795,4096)
    print('Seven sites.  Weights',*weights,'/ 10.  Determinant',det(M))
    print('Loss = 1 + 9 (t^2 - 1)^4 / 125.  Both contacts of order four.')

def ceil(a,b):
    return (a+b-1)//b

def bounds(maxp):
    counts=0
    active=0
    # Endpoints of odd order included. R can even be strictly below
    # the degree bound. Use only the weakest savings in the argument.
    for p in range(1,maxp+1):
        for s in range(1,p+1):
            support=2*p+1-ceil(p,s)
            for R in range(s,2*p+1):
                l=2*p-R
                d=min(s-1,l-int(l>=2))
                q=ceil(R,2*s)-1
                assert l<=s*(l-d)+1
                assert R-q+d<=support
                active+=int(R-q+d==support)
                counts+=1
            for m in range(2,support+1):
                e=min(p,m-1)
                h=2*e+1-m
                assert 1<=h<=e and e<=s*h
                parts=[h]*(e//h)+([e%h]if e%h else [])
                assert 1<=len(parts)<=s and sum(parts)==e and max(parts)==h
    print('Counting inequalities up to degree',maxp,':',counts,'cases,',active,'equalities')

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    five()
    seven()
    bounds(128)

if __name__=='__main__':main()
