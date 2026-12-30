"""Exact finite certificate for Two Hilbert-depth conjectures.
Python 3.10+ standard library. No floating-point operations.
Run here. --save also writes the finite table if absent.
"""
import csv, io, sys
from fractions import Fraction as Q
from math import comb, ceil, floor
from pathlib import Path

def write(name,head,rows):
    h=io.StringIO();w=csv.writer(h,lineterminator='\n')
    w.writerow(head.split());w.writerows(rows)
    buf=h.getvalue().encode('ascii')
    if Path(name).exists():assert Path(name).read_bytes()==buf
    elif '--save'in sys.argv:
        with Path(name).open('xb') as f:f.write(buf)

def smalllog(x,M=44):
    assert 1<=x<=2
    v=(x-1)/(x+1)
    lo=2*sum(v**(2*j+1)/(2*j+1) for j in range(M))
    return lo,lo+2*v**(2*M+1)/((2*M+1)*(1-v*v))
L2=smalllog(Q(2))
def logb(x):
    assert x>0
    x=Q(x);m=0
    while x<1:x*=2;m-=1
    while x>2:x/=2;m+=1
    a,b=smalllog(x)
    return a+m*L2[m<0],b+m*L2[m>=0]

def slope(t):return (t+Q(1,2))*(1-t)/t
def sign(t,k):
    u=slope(t)
    return (1-u)*logb(1+t)[k]+logb(t)[k]+u*logb(1-t)[k]

def squared(yl,yh,xl,xh):
    return ((1-yh)*(1+yl+xl)**3/(yh*(1+xh)*xh*(1-yl-xl)),
            (1-yl)*(1+yh+xh)**3/(yl*(1+xl)*xl*(1-yh-xh)))

def enclose(a,b,n):
    # Decimal enclosure printed as integers on scale 10^n.
    return floor(10**n*a),ceil(10**n*b)
def constants():
    l=Q('0.88315748136308254316697661552457')
    u=l+Q(1,10**32)
    assert sign(l,1)<0<sign(u,0)
    c0,c1=slope(u),slope(l)
    assert Q('.18299')<c0<c1<Q('.18300')
    print('alpha enclosing integers times 10^-28',enclose(2-c1,2-c0,28))
    g0,g1=squared(c0,c1,l-Q(1,2),u-Q(1,2))
    left=logb(g0)[0]/(2*logb((1+u)/(1-u))[1])
    right=logb(g1)[1]/(2*logb((1+l)/(1-l))[0])
    print('delta enclosing integers times 10^-25',enclose(left,right,25))
    assert Q('.77558431251250')<left<right<Q('.77558431251251')
    return c0,c1

def box():
    a,b,d,e=map(Q,['.177','.194','.35','.42'])
    r=Q(1,200)
    assert a<Q('.18299')-r and Q('.183')+2*r<b
    g,h=squared(a,b,d,e)
    assert 7**2<g<=h<11**2
    assert (1-a-d)*b/((1-b)*(1+a+d))<Q('.08')
    assert 1/(1-b-e)+1/d<8
    assert 6*r/(12*a)<Q('.02')
    assert 7*(1-r)*(1-Q('.02')-4*r)>1
    assert 11*Q('.08')/(1-Q('.02'))<Q('.9')
    assert a/r-1>=4 and Q(1,2)**4<Q('.1')
    def lag(x,y,o):
        return (1-y-x)*(1+x)-(x+o)*(1+y+x-o)
    assert lag(d,b,r)>0 and lag(Q('.41'),a,0)<0 and Q('.41')+r<e
    print('all large-n inequalities certified')

def coefficient(n,b,k):
    if b==0:return -n if k==1 else None
    return (comb(n+b+k-2,b-1)-comb(b+k-1,b-1)+(-1)**k*comb(n-b,k))

def finite(c0,c1):
    rows=[]
    for n in range(2,200):
        j=ceil(c0*n)
        assert j==ceil(c1*n)==ceil(Q('.18299')*n)==ceil(Q('.183')*n)
        mins=[]
        for b in range(j-1,j+2):
            if not b:crit=(-n,1)
            else:crit=min((coefficient(n,b,k),k) for k in range(1,n-b+1,2)) if b<n else (coefficient(n,b,1),1)
            mins.append(crit)
        assert mins[0][0]<0<=mins[-1][0]
        bmin=j+int(mins[1][0]<0)
        rows.append([n,j,2*n-1-bmin,bmin,*[u for v in mins for u in v]])
    write('Depth-finite.csv','n ceil_cn depth budget below k0 middle k1 above k2',rows)
    print(len(rows),'small cases checked. Lower choice count',sum(r[3]>r[1]for r in rows))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    box()
    finite(*constants())
