"""Three occupied levels for all half-odd-integer spins j >= 3/2.

Only standard-library arithmetic. The independent checks are a polynomial
current through the central link and a full Taylor expansion on weighted
paths. See Spin-three.md for the spin model and the remainder estimate.
"""
import csv
import sys
from math import factorial,comb
from fractions import Fraction as F
from functools import lru_cache

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            c[i+j]+=u*v
    return c

def add(a,b,f=1):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]=x
    for i,x in enumerate(b): c[i]+=f*x
    return c

@lru_cache(None)
def sq(n):
    p=[1]
    for i in range(min(-1,n)+1,max(-1,n)+1):
        p=mul(p,[1,-i*i])
    return p

def advance(p):
    # In units of twice the rotation generator. Use the product of link
    # factors on the direct path from -1 to each site as a gauge. A step
    # back toward -1 contributes a squared link. The other step costs one.
    out={}
    for i,v in p.items():
        for n in (i-1,i+1):
            k=max(i,n)
            w=mul(v,[1,-k*k]) if abs(n+1)<abs(i+1) else v
            out[n]=add(out.get(n,[]),w,n-i)
    return out

def form(p,q,sign=True):
    out=[0]
    for i in p.keys() & q.keys():
        out=add(out,mul(sq(i),mul(p[i],q[i])),1 if i>=0 or not sign else -1)
    return out

def poly(v,x,d=20):
    G=[v]
    for i in range(d): G.append(advance(G[-1]))
    p=form(v,v)
    for r in range(2,d+1,2):
        w=[0]
        for i in range(r+1):
            w=add(w,form(G[i],G[r-i]),comb(r,i))
        p=add(p,w,2*(x/2)**r/factorial(r))
    q=form(v,v,False)
    err=2*(2*x)**(d+2)/factorial(d+2)
    while p[-1]==0:p.pop()
    return p,q,err

def B(p,z=F(1,4)):
    # Coefficients in the Bernstein basis after scaling to the unit interval.
    p=list(map(F,p))
    d=len(p)-1
    return [sum(p[i]*z**i*comb(j,i)/comb(d,i) for i in range(j+1)) for j in range(d+1)]

def val(p,z):
    return sum(x*z**i for i,x in enumerate(p))
def flux(v,d):
    # A different basis. Divide by the square root of the binomial weight
    # relative to site -1. In this basis the two off-diagonal entries of
    # twice the generator are linear in h=1/L. At the central link both
    # weight factors are 1. The integrand uses just those two components.
    a,b,c=v
    P={-3:[a,3*a,2*a],-1:[b],1:[c,c]}
    s,t=[],[]
    for k in range(d):
        s.append(P.get(-1,[0]))
        t.append(P.get(0,[0]))
        out={}
        for i,u in P.items():
            out[i+1]=add(out.get(i+1,[]),mul(u,[1,i+1]))
            out[i-1]=add(out.get(i-1,[]),mul(u,[-1,i]))
        P=out
    norm=[a*a+b*b+c*c,-5*a*a-c*c,4*a*a]
    p=[[-a*a-b*b+c*c,5*a*a-c*c,-4*a*a]]
    for r in range(1,d+1,2):
        w=[0]
        for i in range(r+1):
            w=add(w,mul(s[i],t[r-i]),comb(r,i))
        assert not any(w[1::2])
        p.append([F(4*y,2**r*factorial(r+1)) for y in w[::2]])
    return p,norm

def translate(matrix,n,A,B):
    # Rows are coefficients of t^i with inner columns z^j.
    c=[]
    for i in range(n+1):
        z=[0]
        for j in range(i,n+1):
            z=add(z,matrix[j],comb(j,i)*A**(j-i)*(B-A)**i)
        c.append(z)
    return c

def window(v,d,lower,upper,target):
    terms,norm=flux(v,d)
    err=2*(2*upper)**(d+2)/factorial(d+2)
    assert len(terms)==d//2+1
    n=len(terms)-1
    terms[0]=add(terms[0],norm,3-6*target-err)
    coeffs=translate(terms,n,lower**2,upper**2)
    rows=[]
    for j in range(n+1):
        p=[0]
        for i in range(j+1):
            p=add(p,coeffs[i],F(comb(j,i),comb(n,i)))
        while len(p)>1 and not p[-1]:p.pop()
        rows.append(B(p))
    return min(map(min,rows)),rows

V=(10,39,-24)
D=20
CASES=[
    (2145,2155,743,98),
    (2025,2275,740,10316),
    (2000,2300,739,10445),
    (1800,2500,720,40080),
    (1700,2500,713,6919),
    (1500,2700,670,156028),
]

def compare(v,d):
    a,b,c=v
    r={(2*i-3):[m] for i,m in enumerate(v) if m}
    pieces,norm=flux(v,d)
    # d/2+1 distinct values of x^2 suffice for the entire polynomial.
    for i in range(1,d//2+2):
        x=F(i,5)
        p,q,err=poly(r,x,d)
        w=[F(0)]
        for j,k in enumerate(pieces): w=add(w,k,x**(2*j))
        while len(w)>1 and not w[-1]:w.pop()
        assert p==w and q==norm and err==2*(2*x)**(d+2)/factorial(d+2)

def main(save=False):
    if not __debug__:raise RuntimeError("Enable assertions.")
    compare(V,D)
    print('Two polynomial constructions agree at all coefficients.')
    data=[]
    for lo,hi,tgt,num in CASES:
        b,rows=window(V,D,F(lo,1000),F(hi,1000),F(tgt,1000))
        assert b>F(num,1000)>0
        assert len(rows)==11 and all(len(r)==12 for r in rows)
        for i,row in enumerate(rows):
            for j,value in enumerate(row):
                assert value>0
                data.append([lo,hi,tgt,i,j,value])
        print(lo,hi,tgt,'minimum scaled polynomial coefficient >',num,'/ 1000')
    assert len(data)==792
    v={-3:[10],-1:[39],1:[-24]}
    p,q,err=poly(v,F(43,20),32)
    score=(F(3)+p[0]/q[0])/6
    left=F(74301122412179,10**14)
    assert left<score-err/6<score+err/6<left+F(1,10**14)
    print('Three-site limiting probability in (0.74301122412179, 0.74301122412180)')
    for a,tgt in [((0,1,-1),F(18,25)),((0,5,-4),F(29,40))]:
        compare(a,16)
        b,_=window(a,16,F(2),F(2),tgt)
        assert b>0
        print('two levels',a[1:],'at 2, probability >',tgt)
    if save:
        with open('Spin-three.csv','w',newline='',encoding='ascii')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('lower_x_milli upper_x_milli lower_score_milli x2_index z_index coefficient'.split())
            w.writerows(data)

if __name__=='__main__':main('--save' in sys.argv)
