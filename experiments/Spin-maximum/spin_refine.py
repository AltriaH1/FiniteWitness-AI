"""A tighter Hermite-tail enclosure with a different residual argument.

Requires only the Python standard library and spin_enclose.py. The two
long Cauchy transforms use exact integer polynomial multiplication.
Approximations to the trial coefficients never enter as assumptions.
"""
from decimal import Decimal,localcontext,Inexact,Rounded
from fractions import Fraction as F
from math import isqrt
import csv
import sys
from spin_enclose import I,Q,rat,constants,data,weights


def root(z):
    if type(z)is int:z=I(Q*z)
    return I(isqrt(z.l*Q),isqrt(z.r*Q)+1)


def multiply(x,y):
    # Coefficients are shifted by 2Q to make them nonnegative. Group
    # width exceeds the maximum possible digit count of any coefficient.
    # The Python Decimal context traps any rounding of the integer product.
    O=2*Q
    assert all(-O<=v<=O for v in x)and all(-O<=v<=O for v in y)
    width=len(str(min(len(x),len(y))*(2*O)**2))+1
    def digits(w):
        return Decimal(''.join(str(v+O).zfill(width)for v in reversed(w)))
    with localcontext()as c:
        c.prec=width*(len(x)+len(y))+10
        c.Emax=c.prec
        c.traps[Inexact]=True
        c.traps[Rounded]=True
        out=digits(x)*digits(y)
        text=format(out,'f')
        assert len(text)<=(len(x)+len(y)-1)*width and text.isdigit()
        return width,text.zfill((len(x)+len(y)-1)*width)


def transform(w,ker,reverse=False):
    # ker has indices -m .. M-1, scaled with downward rounding.
    # Forward output j: sum x_i/(1+2j-2i).
    # Reverse output i: sum y_j/(1+2j-2i).
    values=[z.mid()for z in w]
    rad=sum(max(v-z.l,z.r-v)for z,v in zip(w,values))
    # |true kernel| <= 1. The absolute error introduced by rounding
    # the kernel, in units Q^-2, is bounded by the sum of |values|.
    error=Q*rad+sum(map(abs,values))
    x=values[::-1]if reverse else values
    n=len(x)
    width,text=multiply(x,ker)
    O=2*Q
    adjust=O*(sum(x)+sum(ker[:n])+n*O)
    out=[]
    m=len(ker)-n+1
    for j in range(m):
        if j:adjust+=O*(ker[j+n-1]-ker[j-1])
        end=len(text)-(n+j-1)*width
        a=int(text[end-width:end])-adjust
        if j in (0,1,m//3,m//2,m-1):
            assert a==sum(i*k for i,k in zip(reversed(x),ker[j:j+n]))
        out.append(I((a-error)//Q,-(-(a+error)//Q)))
    return out[::-1]if reverse else out


def remote(M,K,S,w,X):
    # Enclose sum_{j >= M} v_j r_j^2. For j >= M and n=Kj+s use
    # C_n^2/C_j^2 = (n+c)/(j+c) for some c in [3/4,3/4+1/(16M+20)].
    # S = 2/pi. X_0=1, other entries have already been negated.
    m=len(X)-1
    assert M>=2*m and X[0]==Q
    c=rat(F(3,4))+I(0,rat(F(1,16*M+20)).r)
    h=I(0,-(-Q//M))              # contains 1/j
    d=root(1-rat(F(K-1,K))*(c-rat('0.5'))*h/(1+c*h))
    jalpha=rat(F(K-1,K))*(c-rat('0.5'))/((1+c*h)*(1+d))
    jv=jalpha/(1+w*jalpha*h)
    # C_j/sqrt(j) by taking n to infinity in the same comparison.
    cscale=root((2*S)*(1+c*h))
    W=sum((I(abs(X[i]))*(2*i))/(2*M+1-2*i)for i in range(1,m+1))
    rho=I(sum(X)-W.r,sum(X)+W.r)
    coeff=S*cscale*jv*rho.sq()/(2+h).sq()
    assert coeff.l>0
    # Integral and midpoint inequalities for sum j^(-5/2) from M.
    low=rat(F(2,3*M))/root(M)
    t=rat(F(2*M-1,2))
    high=rat(F(2,3))/(t*root(t))
    return coeff*I(low.l,high.r)

def refine(K,m,M,low,high,X,verbose=False):
    assert K>=3 and K%2 and M>=2*m and len(X)==m
    assert F(low)<F(high)
    k,t=constants(K)
    B,A,cc=data(K,m,M)
    ker=[Q//(2*j+1)for j in range(-m,M)]
    X=[Q]+[-x for x in X]
    U=transform([I(x)for x in X],ker)
    assert len(U)==M
    D=[k*B[j]*(2*j+1)for j in range(M)]
    # Upper bound on g at the lower candidate from the primal.
    # At the upper candidate bound the same trial's distance to the
    # minimum by a diagonally weighted norm of its gradient / 2.
    results=[]
    for mode,p in enumerate([low,high]):
        W,V,chi=weights(K,t,A,cc,p)
        w=1/(((2*rat(p)-1)*K).sq()-1)
        tail=remote(M,K,k,w,X)
        cost=sum(I(X[i]).sq()/(B[i]*W[i])for i in range(1,m+1))
        Y=[v*r*u for v,r,u in zip(V,D,U)]
        objective=cost+sum(y*u for y,u in zip(Y,U))+tail
        gap=I(0)
        if mode:
            H=transform(Y,ker,True)
            assert len(H)==m+1
            mass=sum(y.sq()/r for y,r in zip(Y,D))
            rest=mass-sum(h.sq()*u for h,u in zip(H,B))
            assert rest.l>0
            near=sum((h*B[i]*W[i]+I(X[i])).sq()/(B[i]*W[i])
                     for i,h in enumerate(H[1:],1))
            far=W[m+1]*rest
            missing=tail*V[M]*W[1]
            gap=(root(near+far)+root(missing)).sq()
            if verbose:print('near, far, missing',near.show(21),far.show(21),missing.show(21),flush=True)
        val=objective-gap
        if verbose:print(K,p,mode,'g and comparison',val.show(19),chi.show(19),
                         'tail',tail.show(18),'gap',gap.show(19),flush=True)
        if mode:assert val.l>chi.r
        else:assert val.r<chi.l
        results.extend([val.show(19),chi.show(19),tail.show(19),gap.show(19)])
    return [K,m,M,low,high,*results]


def main(save,only):
    rows=[]
    for key in ['3','5','7']:
        if only and key not in only:continue
        with open('Spin-x'+key+'.txt',encoding='ascii')as f:
            K,m,M,x,y=f.readline().split()
            assert K==key
            m,M=int(m),int(M)
            z=[int(v)for v in f.read().split()]
        res=refine(int(key),m,M,x,y,[rat(F(c,10**21)).mid()for c in z],True)
        print('verified',*res[:5],flush=True)
        rows.append(res)
    assert len(rows)==(len(only)if only else 3)
    if save and not only:
        with open('Spin-tight.csv','w',encoding='utf8',newline='')as g:
            w=csv.writer(g,lineterminator='\n')
            w.writerow(('K m M lower upper primal_lower chi_lower remote_lower gap_lower '
                        'dual_upper chi_upper remote_upper gap_upper').split())
            w.writerows(rows)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main('--save'in sys.argv,[x for x in sys.argv[1:]if x.isdigit()])
