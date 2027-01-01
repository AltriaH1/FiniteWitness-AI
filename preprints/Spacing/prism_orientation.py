"""Verify count orientation, the two scales, and one-bit reference tags.

Only the Python standard library is used. Run with --write to create CSV tables.
There are no simulated or experimental records in these calculations.
"""
from fractions import Fraction as F
from math import comb, cos, fsum, isclose, pi, sqrt
import csv
import sys


def row(n):
    a=[1]
    for k in range(1,n+1):
        a.append(a[-1]*(n-k+1)//k)
    return a


def sign(a):
    return [(-1)**i*x for i,x in enumerate(a)]


def convolve(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c


def append_bits(a,g):
    for _ in range(g):a=[x+y for x,y in zip([0]+a,a+[0])]
    return a


def counts(n,g):
    # The three signed polynomials have degrees 0,n,2n in the Walsh basis.
    N=2*n+g
    f=row(N)
    c=[0]*(2*n+1)
    c[::2]=sign(row(n))
    c=append_bits(c,g)
    h=append_bits(sign(row(2*n)),g)
    return f,c,h


def direct(n,g):
    p=row(n)
    f,c,h=counts(n,g)
    for a,b in [(3,-2),(-3,2),(3,-3),(-3,3),(0,3),(3,2)]:
        # Both amplitudes measured in quarters.
        def tilt(u):return [x*(4+u*(-1)**k) for k,x in enumerate(p)]
        out=append_bits(convolve(tilt(a),tilt(b)),g)
        expected=[16*x+4*(a+b)*y+a*b*z for x,y,z in zip(f,c,h)]
        assert out==expected and min(out)>0 and sum(out)==16*(1<<(2*n+g))
        if b==-a:
            assert out==append_bits(convolve(tilt(-a),tilt(-b)),g)
        assert sum(out[::2])==sum(out[1::2])
    N=2*n+g
    Z=1<<N
    assert sum(F(y*y,x*Z) for x,y in zip(f,c))==F(1,f[n])
    assert sum(F(z*z,x*Z) for x,z in zip(f,h))==F(1,f[g])
    assert not sum(F(z*y,x*Z) for x,y,z in zip(f,c,h))
    assert all(not sum(y*k**j for k,y in enumerate(c)) for j in range(n))
    assert all(not sum(z*k**j for k,z in enumerate(h)) for j in range(2*n))


def returns(n,g,last):
    """Exact walk on degrees. No polynomial evaluation."""
    N=2*n+g
    v={n:1}
    den=comb(N,g)
    for j in range(last+1):
        assert sum(v.values())==den**j
        yield F(v.get(n,0),den**j)
        w={}
        for i,m in v.items():
            for s in range(max(0,g-N+i),min(g,i)+1):
                k=N-i-g+2*s
                w[k]=w.get(k,0)+m*comb(i,s)*comb(N-i,g-s)
        v=w


def moment(g,j):
    return F(comb(g*j,g*(j//2)),1<<(g*j))


def walk_test(n,g,last):
    # Finite formula via the count table and independent integer walk.
    N=2*n+g
    f,c,h=counts(n,g)
    exact=n<=32
    z=1<<N
    if exact:
        w=[F(v*v*f[n],x*z) for v,x in zip(c,f)]
        t=[F(y,x) for y,x in zip(h,f)]
    else:
        w=[(v*v*f[n])/(x*z) for v,x in zip(c,f)]
        t=[y/x for y,x in zip(h,f)]
    largest=0
    for j,answer in enumerate(returns(n,g,last)):
        y=(a*(b**j) for a,b in zip(w,t))
        if exact:
            assert sum(y)==answer
        else:
            assert isclose(fsum(y),float(answer),abs_tol=3e-15,rel_tol=3e-14)
        largest=max(largest,abs(answer-moment(g,j)))
    return w,t,float(largest)


def limiting(g,q,u):
    # |q|<=0.9 on this grid. Truncation <= 0.9^513/(1-0.9).
    assert 0<q<=0.9
    val=fsum((-u*q)**j*float(moment(g,j)) for j in range(513))
    def fn(t):
        x=cos(t)**g
        return (1-u*q*cos(g*t)*x)/(1-(q*x)**2)
    integral=fsum(fn((j+0.5)*pi/4096) for j in range(4096))/4096
    assert abs(val-integral)<3e-14
    if g==1:
        d=1/sqrt(1-q*q)
        assert abs(val-d+u*(d-1)/q)<3e-14
    return val


def calibration(f,c,m,w,N,r):
    # Given tag y=±1, common count mass is (f+y*r*m)/2^(N+1),
    # its correction per unit amplitude is (c+y*r*w)/2^(N+1).
    a,b=r.numerator,r.denominator
    z=1<<(N+1)
    exact=N<=70
    def terms():
        for x,y,t,v in zip(f,c,m,w):
            for d in [-1,1]:
                den=b*x+d*a*t
                diff=b*y+d*a*v
                assert 0<=abs(diff)<=den
                if den:
                    yield F(diff*diff,b*z*den) if exact else (diff*diff)/(b*z*den)
    return sum(terms()) if exact else fsum(terms())


def step_tables(n):
    p=row(n)
    # One-bit tag is parity times the sign of K-n/2, with sign(0)=+1.
    signal=sign([x if 2*k>=n else -x for k,x in enumerate(p)])
    return convolve(signal,p),convolve(signal,sign(p))

def step_limit(g):
    def squares(j):
        return 2/pi*comb(2*j,j)/(4**j*(2*j+1))
    return fsum(squares(j)*comb(g+2*j+1,2*j+1)/(2**(2*j+1)) for j in range(80))


def tag_rows(n,gs):
    m0,w0=step_tables(n)
    for g in gs:
        f,c,h=counts(n,g)
        N=2*n+g
        m=append_bits(m0,g)
        w=append_bits(w0,g)
        scale=f[g]
        full=F(scale,comb(n+g,g))
        for r in (F(1),F(1,3),F(0)):
            parity=calibration(f,c,c,h,N,r)*scale
            shifted=calibration(f,c,m,w,N,r)*scale
            if N<=70:
                assert 0<=parity<=full and 0<=shifted<=full
                if not r: assert parity==shifted==F(scale,f[n])
            else:
                assert min(parity,shifted)>=0 and max(parity,shifted)<float(full)
            if r:yield [n,g,str(r),float(full),float(parity),float(shifted),
                        float(r**2),float(r**2)*step_limit(g)]


def run(write):
    if not __debug__:raise RuntimeError('Enable Python assertions')
    gs=[1,2,3,4,6]
    qs=[0.25,0.75,0.9]
    limits={(g,q,u):limiting(g,q,u) for g in gs for q in qs for u in [-1,1]}
    print('g     K-(.75)  K+(.75)  step/parity limit')
    for g in gs:
        print('%d %11.7f %9.7f %12.7f'%(g,limits[g,0.75,-1],limits[g,0.75,1],step_limit(g)))
    print('Checking exactly through n=32, then extending the walk to n=4096')
    table=[]
    for n in [2,3,4,7,8,15,16,31,32,64,128,256,512,1024,2048,4096]:
        for g in gs:
            if g>=n:continue
            if n<=32:direct(n,g)
            w,t,err=walk_test(n,g,12)
            w=list(map(float,w))
            t=list(map(float,t))
            for q in qs:
                for u in [-1,1]:
                    finite=fsum(x/(1+u*q*y) for x,y in zip(w,t))
                    limit=limits[g,q,u]
                    table.append([n,g,q,u,finite,limit,finite-limit,err])
                    if n==4096 and q==0.75 and u==-1:
                        print('n=4096 g=%d K- %.9g gap %+.3g'%(g,finite,finite-limit))
    tags=[]
    for n in [7,8,15,16,31,32,63,64,127,128,255,256,511,512,1023,1024]:
        for rec in tag_rows(n,gs):
            tags.append(rec)
            if n==1024 and rec[2]=='1':
                print('n=1024 g=%d full %.6g parity %.6g step %.8g limit %.8g'%(
                    rec[1],rec[3],rec[4],rec[5],rec[7]))
    if write:
        for name,header,data in [
            ('Prism-orientation.csv','n g q u K K_limit gap max_moment_gap_through_12',table),
            ('Prism-tags.csv','n g correlation full parity phase_step parity_limit phase_step_limit',tags)]:
            with open(name,'w',newline='',encoding='utf8') as out:
                c=csv.writer(out,lineterminator='\n')
                c.writerow(header.split())
                c.writerows(data)
    print(len(table),'information rows and',len(tags),'tag rows checked.')


if __name__=='__main__':run('--write' in sys.argv)
