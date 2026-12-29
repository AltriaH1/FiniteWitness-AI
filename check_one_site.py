"""Check one-site ideal minima, four lunar bounds and the local archive offline.
Use Python 3.10+ in the repository root. Only data are read from the ZIP.
"""
from pathlib import Path
from fractions import Fraction as Q
import math,json,hashlib,zipfile
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()

def check():
    # Re-evaluate the first crossing with rational bisection and a different
    # expression for the tide. Strict signs enclose it away from every integer.
    for h,L,n in [(1,1750,787561),(1,1740,6565),(1,1700,317),(10,1750,8032)]:
        R=1750+h
        r=Q(L,R)
        b=Q(R,R+1750)
        def force(x):return x*(1+(1-r*r)*x*x)/2
        def sign(x):
            tide=3*force(x)**2/(2*x)-x**3/2
            return (tide-b**3)*(1-b*b)-(force(x)-b*b)*(1-b**3)
        a,e=1/(1+r),1/(1-r)
        for _ in range(80):
            x=(a+e)/2
            if sign(x)>0:e=x
            else:a=x
        assert sign(a)<0<sign(e)
        assert n-1<(force(a)-b*b)/(1-b*b)<(force(e)-b*b)/(1-b*b)<n
        print('Ideal height',h,'depth',1750-L,'least count',n)

def polar(read):
    # Independent directed integer rounding bounds. Each contribution is
    # enclosed before summation. No root formula from the archived scripts.
    raw=read('GRGM1200A.csv')
    assert sha(raw)=='4f0e23b4c919c4c1c589be774fcc2ca46c8ad0323e81cd39eb420925e568e4a0'
    rows=raw.decode('ascii').splitlines()[1:]
    assert len(rows)==1200
    scale=10**16
    for R,M,z in [(1751,700000,1000),(1760,7000,99)]:
        r=Q(1750,R)
        c=1-r*r
        b=1/(1+r)
        def f(x):return x*(1+c*x*x)/2
        assert M*(Q(21,20)-b*b)<f(b+z)-b*b
        assert b**3+(Q(21,20)-b*b)/10<Q(1,4)
        # Show T/10-Y >= 0 on b+[0,z] using the degree-5 Bernstein basis.
        coeff={1:-Q(13,40),3:c/20-(1-3*r*r)/4,5:-3*c*c/8}
        power=[Q(0)]+[sum(v*math.comb(j,k)*b**(j-k)*z**k
                      for j,v in coeff.items()if j>=k)for k in range(1,6)]
        assert all(sum(power[k]*math.comb(i,k)/math.comb(5,k)
                   for k in range(i+1))>0 for i in range(1,6))
        for pole in [1,-1]:
            F=scale+scale//100
            G=scale-scale//20
            a=d=1
            for l,row in enumerate(rows,1):
                m,x,y=row.split(',')
                assert int(m)==l and Q(y)>=0
                a*=1738
                d*=R
                j=math.isqrt((2*l+1)*scale*scale)
                hi=pole**l*Q(x)+3*Q(y)
                lo=pole**l*Q(x)-3*Q(y)
                u=(j+int(hi>0))*a*(l+1)*hi.numerator
                v=(j+int(lo<0))*a*(l+1)*(l+2)*lo.numerator
                F-=(-u)//(d*hi.denominator)
                G+=v//(2*d*lo.denominator)
            assert Q(F,scale)<Q(21,20) and Q(G,scale)>Q(1,4)
            print('GRGM1200A',R,'N' if pole==1 else 'S',
                  'force < 1.05, tide > 0.25, count >',M)

def archive():
    path=D/'preprints'/'Altimeter-gravity.zip'
    assert sha(path.read_bytes())=='39677b507a37011ae6d97525a8dcec891d73a9928b3feee18a487645f05d5a7b'
    with zipfile.ZipFile(path) as z:
        stem='Altimeter-gravity/'
        def read(n):return z.read(stem+n)
        pairs=[l.split('  ')for l in read('SHA256SUMS').decode('ascii').splitlines()]
        assert len(set(z.namelist()))==len(z.namelist())==len(pairs)+1
        assert len(set(n for _,n in pairs))==len(pairs)
        for h,n in pairs:assert sha(read(n))==h
        for n in ['Altimeter.lean','PolarTest.lean','Altimeter-gravity.md','Altimeter-gravity.pdf','Altimeter-lab.html']:
            b=(path.parent/n).read_bytes()
            if n.endswith(('.md','.lean','.html')):b=b.replace(b'\r\n',b'\n')
            assert b==read(n)
        v=json.loads(read('kernel_altimeter.json'))['reports']
        for name,k in [('Altimeter',6),('PolarTest',5)]:
            assert sha(read(name+'.lean'))==v[name]['sha256']
            assert len(v[name]['accepted'])==k and len(v[name]['rejected'])==3
        print('Files and Lean module digests agree.')
        polar(read)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Keep assertions on')
    check()
    archive()
    print('Read the general proof in the paper. See the archive for all 48 sharp minima.')
