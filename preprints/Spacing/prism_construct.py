"""Construct compact test vectors w for prism_residual.py.

The Decimal band solver is untrusted. The residual test certifies each
answer over integers, regardless of the accuracy of the solver.
"""
from decimal import Decimal as Q, localcontext
from pathlib import Path
import json
import sys
from prism_residual import verify


def matrix_row(N,j,h):
    # Multiply a row by each tridiagonal factor. Restrict the final
    # product to the local window only after taking all h steps.
    mat={}
    for s in (-1,1):
        row={j:1}
        for t in range(1,h+1):
            z={}
            for i,w in row.items():
                z[i]=z.get(i,0)+(N+2*t-h-s*h)*w
                if i>0:z[i-1]=z.get(i-1,0)-s*i*w
                if i<N:z[i+1]=z.get(i+1,0)-s*(N-i)*w
            row=z
        for i,w in row.items():mat[i]=mat.get(i,0)+w
    return mat


def trial(N,n,h,radius,places):
    L=max(0,n-radius)
    R=min(N,n+radius)
    size=R-L+1
    A=[]
    v=[Q(0)]*size
    v[n-L]=Q(1)
    with localcontext() as ctx:
        ctx.prec=places+32
        for j in range(L,R+1):
            A.append({i-L:Q(w) for i,w in matrix_row(N,j,h).items() if L<=i<=R and w})
        for i in range(size):
            b=A[i][i]
            assert b>0
            for j in range(i+1,min(i+h+1,size)):
                if i not in A[j]:continue
                k=A[j].pop(i)/b
                for t,a in A[i].items():
                    if t<=i:continue
                    A[j][t]=A[j].get(t,Q(0))-k*a
                v[j]-=k*v[i]
        for i in reversed(range(size)):
            v[i]=(v[i]-sum(a*v[j]for j,a in A[i].items() if j>i))/A[i][i]
        def encode(x):
            if not x:return "0E0"
            z=x.as_tuple()
            return ("-" if z.sign else "")+"".join(map(str,z.digits))+"E"+str(z.exponent)
        return [N,n,h,L,[encode(x)for x in v],places]


def certificate(N,n,h,d):
    radius=max(16,(d+3)*h)
    for _ in range(7):
        out=trial(N,n,h,radius,d)
        a,b,c,e,z=verify(out)
        if z<=1:return out
        if len(out[4])==N+1:break
        radius=3*radius//2
    raise ArithmeticError((N,n,h,radius,d))


def boundary():
    from prism_diagram import P,at
    from prism_noise import power
    # Refine the bracket to identify the nearest allowed lattice points
    # even at N=10^24. This uses directed interval arithmetic.
    def gap(x):
        return power(at(2,x)/at(5,x),16)-power(at(3,x)/at(5,x),21)
    l=-706*P//1000
    r=-705*P//1000
    assert gap(l).lo>0 and gap(r).hi<0
    while r-l>200000:
        m=(l+r)//2
        s=gap(m)
        if s.lo>0:l=m
        elif s.hi<0:r=m
        else:break
    assert gap(l).lo>0 and gap(r).hi<0
    return l,r,P


def cases():
    for n,g in [(5,9),(9,5),(12,12),(17,37)]:
        for h in range(1,6):yield n+g,n,h,24
    l,r,P=boundary()
    for N in (512,262144,10**6,10**12,10**24):
        g0=N*(P+l)//(2*P)
        assert g0==N*(P+r)//(2*P) and N*(P+l)>g0*(2*P)
        for g in (g0,g0+1):
            for h in (2,3,5):
                yield N,N-g,h,max(30,2*len(str(N))+10)


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    rows=[]
    for N,n,h,d in cases():
        a=certificate(N,n,h,d)
        rows.append(a)
        if N>=512 and h==5:
            print("Certified",N,"g",N-n,"gap",h,"places",d,"sites",len(a[4]))
    assert len(rows)==50
    if "--save" in sys.argv:
        Path("Prism-local.json").write_bytes((json.dumps(rows,separators=(",",":"))+"\n").encode("ascii"))


if __name__=="__main__":main()
