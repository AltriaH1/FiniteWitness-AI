"""Verify the split between bounded interpolation and quantum interpolation.
All inequalities use rational numbers. Only Python's standard library.
The two signed polynomials are the corrected Hermite interpolants
specified in this file. Invertible right-inverse modifications supply
exact grid contacts. Cubic Hermite error bounds treat every angle.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from coherent import system,cs,definite,verify,mach,PI,D,T
from coherent_audit import test
q=41
d=21
U=10**12
PILO=PI
PIHI=PI+F(1,10**30)

def upper(doc):
    A,B,y,G=map(doc.get,['A','B','y','Z'])
    assert A==[0,2,4,6,8] and B in ([10,19,29,40],[10,29,30,40])
    m,M,b=system(q,d,A,B)
    assert len(y)==len(M)==38 and len(G)==m*(m+1)//2
    assert all(type(t)==int for t in y+G)
    # M/D encloses the coefficient matrix with entry error 2q/D.
    # Form H in units of 1/(2DU), halving off-diagonal coefficients.
    Z=[[0]*m for i in range(m)]
    H=[[0]*m for i in range(m)]
    h=0
    for i in range(m):
        for j in range(i,m):
            Z[i][j]=Z[j][i]=G[h]
            v=sum(row[h]*r for row,r in zip(M,y))
            H[i][j]=H[j][i]=(1+(i==j))*v
            h+=1
    pad=4*m*q*sum(map(abs,y))
    trace=sum(Z[i][i] for i in range(m))
    definite([[2*D*Z[i][j]-H[i][j]-(i==j)*pad for j in range(m)] for i in range(m)])
    definite(Z)
    gap=F(sum(x*r for x,r in zip(b,y))-q*len(A)*sum(map(abs,y))-D*trace,D*U)
    assert gap>F(23 if B[1]==19 else 28,10000)
    return gap

def row(n,i,der):
    # The derivative row is divided by d. Common scale d*D.
    def v(k,phase):
        return (k if der else d)*cs(n,4*((k*i)%n)+n*(int(der)-phase))
    return [v(0,0)]+[v(k,s) for s in [0,1] for k in range(1,d+1)]

def repair(doc):
    A,B,z,J,R=map(doc.get,['A','B','g','col','R'])
    C=[row(q,i,h) for h in [False,True] for i in A+B]
    b=[1]*len(A)+[-1]*len(B)+[0]*len(A+B)
    n=len(C)
    assert len(z)==2*d+1 and len(R)==len(J)==len(set(J))==n
    assert all(type(t)==int and 0<=t<=2*d for t in J)
    assert all(type(t)==int for y in [z]+R for t in y)
    assert all(len(r)==n for r in R)
    unit=d*D*T
    sz=sum(map(abs,z))
    rmax=sum(sum(map(abs,r)) for r in R)
    e=max(sum(abs((i==j)*unit-sum(y[k]*r[j] for k,r in zip(J,R)))
                    for j in range(n)) for i,y in enumerate(C))
    residual=max(abs(t*unit-sum(x*f for x,f in zip(y,z))) for t,y in zip(b,C))
    rho=F(e+d*rmax,unit)
    delta=F(residual+d*sz,unit)
    assert rho<1
    correction=F(max(sum(map(abs,r)) for r in R),T)*delta/(1-rho)
    assert correction<F(1,10**11)
    assert F(abs(z[d]),T)>correction or F(abs(z[2*d]),T)>correction
    return correction

def envelope(doc,m=32):
    A,B,z=map(doc.get,['A','B','g'])
    shift=repair(doc)
    n=q*m
    sz=sum(map(abs,z))
    # Grid value or derivative divided by d. Each trigonometric
    # entry is enclosed in one unit of 1/D before correction.
    error=F(sz,D*T)+len(z)*shift
    define={m*j:1 if j in A else -1 for j in A+B}
    def pair(i):
        if i in define:return F(define[i]),F(0),F(0)
        def center(der):
            return F(sum(x*t for x,t in zip(z,row(n,i,der))),D*T*d)
        return center(False),center(True),error
    k=[0]+list(range(1,d+1))*2
    fourth=sum((F(abs(x),T)+shift)*j**4 for j,x in zip(k,z))
    step=2*PIHI/n
    remainder=step**4*fourth/144
    def edge(u,sgn):
        val,slope,err=u
        # Control point with derivative contribution of signed step/3.
        center=val+sgn*step*d*slope/3
        radius=err*(1+step*d/3)+abs(slope)*2*(PIHI-PILO)*d/(3*n)
        return center,radius
    table=[pair(i) for i in range(n)]
    worst=F(0)
    for i,a in enumerate(table):
        b=table[(i+1)%n]
        l,r=edge(a,1),edge(b,-1)
        assert abs(a[0])+a[2]<=1
        assert abs(l[0])+l[1]<=1 and abs(r[0])+r[1]<=1
        # H0,H1,H2,H3 are inside [-1,1]. After degree elevation,
        # only the middle quartic coefficient needs a remainder allowance.
        t=(abs(l[0]+r[0])+l[1]+r[1])/2+remainder
        worst=max(worst,t)
        assert t<1,(i,float(t),float(remainder))
    return shift,1-worst

def check():
    if not __debug__:raise RuntimeError('Assertions required')
    mach()
    docs=json.loads(Path('clock_split.json').read_bytes())
    assert [doc['B'] for doc in docs]==[[10,19,29,40],[10,29,30,40]]
    for d0 in docs:
        gap=upper(d0)
        change,margin=envelope(d0)
        print('dark labels',d0['B'],'trace gap',float(gap),'repair',float(change),'quartic slack',float(margin))
    d0=json.loads(Path('clock_other.json').read_bytes())
    assert d0['yes']==[0,2,4,6,8] and d0['no']==[10,19,20,40] and d0['q']==41
    print('other tied quantum effect',verify(d0))
    test(d0)
if __name__=='__main__':check()
