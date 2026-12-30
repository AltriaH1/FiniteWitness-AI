"""Recompute the star transition, including rigorous ceilings of Y.
Only the secondary sigma forecast uses unverified floating-point estimates.
Requires Python 3.10+. Run in the release directory.
"""
from math import log, log1p, atanh, isqrt, comb, ceil
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from depth_graphs import emit

Q=1<<88
def positive_log(a,b):
    # Endpoints enclose Q*log(a/b). Here 0<=v<=1/3.
    assert b<=a<=2*b
    h=a-b
    d=a+b
    j=8 if h*64<=d else 30
    u=Q*h//d
    x,y=h*h,d*d
    total=0
    for i in range(j):
        total+=2*(u//(2*i+1))
        u=u*x//y
    # u underestimates Q*v^(2i+1) by <=1/(1-1/9)=9/8 units.
    # The floor in each term costs <1 more, then multiply by two.
    # For both choices of j the tail after scaling is below 1.
    return total,total+5*j+1

L2=positive_log(2,1)
def ln(a):
    if a>=Q:return positive_log(a,Q)
    if 2*a>=Q:
        x,y=positive_log(Q,a)
        return -y,-x
    m=Q.bit_length()-a.bit_length()
    if (a<<m)<Q:m+=1
    lo,hi=positive_log(a<<m,Q)
    return lo-m*L2[1],hi-m*L2[0]

def sign(n,j):
    # The value of t at Y=j is the positive root of
    # (n+1)t^2-(n-2j)t-1=0. Evaluate the increasing shape there.
    h=n-2*j
    i=(h*Q+isqrt((h*h+4*(n+1))*Q*Q))//(2*(n+1))
    assert 1<=i<Q-1 and 0<j<n
    # t between i/Q and (i+1)/Q. A log's range per tick is bounded
    # separately by 1/i or 1/(Q-i-1), using log(1+u)<=u.
    a,b=ln(Q+i)
    c,d=ln(i)
    e,f=ln(Q-i)
    lo=(n-j)*a+c+j*(e-Q//(Q-i-1)-1)
    hi=(n-j)*(b+1)+d+Q//i+1+j*f
    assert lo>0 or hi<0
    return lo>0

def star(n):
    l=1/(n+1)
    r=1.
    for _ in range(56):
        t=(l+r)/2
        y=(n+1+1/t)*(1-t)/2
        if (n-y)*log1p(t)+log(t)+y*log1p(-t)>0:r=t
        else:l=t
    return y,0.5+atanh(1/((n+1)*t))/(2*atanh(t))

def fits(n,b):
    # C(n-b,j) / C(b+j-1,b-2) has its consecutive quotient
    # above one precisely when the quadratic below is positive.
    assert 2<=b<n//2 and 2*n-3*b>0
    h=n-2*b-3
    i=(h+isqrt(h*h+8*(2*n-3*b)))//4
    def gap(j):return (n-b-j)*(j+2)-(j+1)*(b+j)
    if gap(i)>0:i+=1
    assert gap(i)<=0<gap(i-1)
    return all(comb(n-b,j)<=comb(b+j-1,j+1)
               for j in range(i-1,i+2) if j%2 and 1<=j<=n-b)

def critical(n,r):
    b=r+1
    if fits(n,b):
        while fits(n,b-1):b-=1
    else:
        b+=1
        while not fits(n,b):b+=1
    return b

def run():
    rows=[];miss=[];others=[];N=rare=0
    old,cor=star(10000)
    for end in range(20000,100001,10000):
        H={1:0,2:0}
        diff=0
        for n in range(end-9999,end+1):
            pred=ceil(1+old+cor)
            old,cor=star(n)
            if n in (16384,65536):continue
            r=ceil(old)
            assert sign(n,r-1) and not sign(n,r)
            b=critical(n,r)
            H[b-r]=H.get(b-r,0)+1
            N+=1
            if b-r==2:rare+=1
            if b-r not in (1,2):others.append([n,b,r])
            if b!=pred:
                diff+=1
                miss.append([n,b,r,pred])
        rows.append((end-9999,end,sum(H.values()),H[1],H[2],diff))
        print(rows[-1],flush=True)
    print('total',N,rare,rare/N,'outside',len(others),others[:4],
          'forecast misses',len(miss),miss[:4])
    print('criteria',not others,all(r[3] and r[4] for r in rows),
          .025<rare/N<.085,len(miss)/N<.01)
    emit('Depth-stars.csv','start stop tested shift_one shift_two forecast_errors',rows)
    emit('Depth-stars-off.csv','n budget ceil_Y predicted',miss)
    emit('Depth-stars-other.csv','n budget ceil_Y',others)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run()
