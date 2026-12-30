"""Complete bipartite test, exact forbidden intervals and an unrelated check.
Requires Python 3.10+. Run in this directory with depth_independent.py.
Integer calculations decide every depth. No floating point thresholds.
"""
import csv, io, sys
from math import comb, isqrt
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from depth_independent import supported

def inverse(D,j,d):
    a,b=j-1,d
    assert 0<D<=comb(d,j)
    while a+1<b:
        u=(a+b)//2
        if comb(u,j)<D:a=u
        else:b=u
    return b

def interval(n,ell):
    d=(n+1)//2+ell
    assert 1<=ell and d<=n
    Ts=[(inverse(comb(d,j)-comb(n-d+j-1,j),j,d),j) for j in range(2,2*ell+1,2)]
    R,i=max(Ts)
    S,h=max((t-j,j) for t,j in Ts)
    # inclusive integer endpoints, before clipping to m in [1,n]
    return d-R+1,d+S,i,h

def witness(n,m,d):
    # Return zero on acceptance, else a negative-coefficient index.
    if d>n:return -1
    r=s=t=1
    for j in range(1,2*d-n+1):
        r=r*(d+1-j)//j
        s=s*(n-d+j-1)//j
        t=t*(m-d+j-1)//j
        if not j%2 and r>s+t:return j
    return 0

def depth(n,m):
    assert 1<=m<=n
    a=(n+1)//2
    w=1
    while a+w<=n and witness(n,m,a+w)==0:w*=2
    b=min(n+1,a+w)
    while a+1<b:
        mid=(a+b)//2
        if witness(n,m,mid):b=mid
        else:a=mid
    assert witness(n,m,a)==0 and witness(n,m,b)
    return a

def balanced(n,d):
    if d>=n:return n==d==1
    j=d-n//2
    if j%2:j-=1 if n%2 else -1
    return comb(d,j)<=2*comb(n-d+j-1,j)

def emit(name,head,rows):
    h=io.StringIO()
    w=csv.writer(h,lineterminator='\n')
    w.writerow(head.split())
    w.writerows(rows)
    b=h.getvalue().encode('ascii')
    p=Path(__file__).with_name(name)
    if p.exists():assert p.read_bytes()==b
    elif '--save' in sys.argv:
        with p.open('xb') as f:f.write(b)

def small():
    rows=[];levels=cnt=0
    for n in range(1,97):
        bands=[interval(n,l) for l in range(1,n//2+1)]
        for l,(a,b,i,h) in enumerate(bands,1):
            rows.append((n,l,a,b,i,h))
        for m in range(1,n+1):
            d=depth(n,m)
            for l,(a,b,i,h) in enumerate(bands,1):
                assert (d<(n+1)//2+l)==(a<=m<=b)
                levels+=1
            # Counts of squarefree monomials not vanishing in the quotient.
            # Every nonempty support is contained in one part.
            support=[1]+[comb(n,j)+comb(m,j) for j in range(1,n+1)]
            assert min(supported(support,d))>=0
            if d<n:assert min(supported(support,d+1))<0
            cnt+=1
    print(cnt,'graphs independently checked;',levels,'level tests')
    emit('Depth-bands.csv','n ell first_bad last_bad left_index right_index',rows)
    print('first n=64 bands',rows[sum(n//2 for n in range(64)):][:5])

def cases():
    rows=[]
    for a in range(4,19,2):
        n=1<<a
        mset={'star':1,'small':isqrt(n),'quarter':n//4,
              'center':n//2,'large':n-isqrt(n),'equal':n}
        for key,m in mset.items():
            d=depth(n,m)
            j=witness(n,m,d+1)
            rows.append((key,n,m,d,d-(n+1)//2,j))
            if n==m:assert balanced(n,d) and not balanced(n,d+1)
        print(n,[r[4] for r in rows[-6:]],flush=True)
    emit('Depth-graphs.csv','regime n m depth excess next_failure',rows)

def modes():
    for n in range(1,2501):
        d=depth(n,n)
        assert balanced(n,d) and not balanced(n,d+1)
    print('2500 exact balanced modal checks')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    small()
    cases()
    modes()
