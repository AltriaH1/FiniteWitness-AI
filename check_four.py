"""Recompute the four-visit exclusions from the archived coefficients.
Only Python 3.10+ standard library. No extraction, downloads or execution of
archive code. See preprints/Four-guide.md for the full provenance checks.
"""
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import json,zipfile,hashlib,sys

FILE=Path(__file__).resolve().parent/'preprints'/'Four-visits.zip'
PIN='c035325d0815f7a5395f93f177a0b34728aed2d3036be6e690208babbab0f6b4'
DIR='Four-visits/'
PRIMARY=['2415002.1875','2419019.6875','2419359.3125','2430428.4375']
SECOND=['2416194.625','2417240.125','2423148.125','2425971.625']

def component(coefs,d,half):
    """Taylor coefficients of a polynomial about an interior date up to t^3."""
    b=[F(0)]*4
    c=b.copy()
    def step(a,b,c,m):
        return [(a if i==0 else 0)-v+m*(d*u+(b[i-1]if i else 0))/half
                for i,(u,v)in enumerate(zip(b,c))]
    f=list(map(lambda x:F(float.fromhex(x)),coefs))
    for a in f[:0:-1]:b,c=step(a,b,c,2),b
    return [x*factorial(j)for j,x in enumerate(step(f[0],b,c,1))]

def read(arc,jd):
    row,=[v for k,v in arc['cells'].items()if abs(jd-F(k))<2]
    assert 1<=len(row)<=2
    out=[[F(0)]*3 for _ in range(4)]
    for i,p in enumerate(row):
        d=jd-F(p['centre'])
        half=F(p['half'])
        assert abs(d)<half
        for j,c in enumerate(p['cf']):
            for k,l in enumerate(component(c,d,half)):
                out[k][j]+=(-1)**i*l
    return out

def det(a,b,c):
    x,y,z=a
    return x*(b[1]*c[2]-b[2]*c[1])+y*(b[2]*c[0]-b[0]*c[2])+z*(b[0]*c[1]-b[1]*c[0])
def aim(jet):
    x,v,a,j=jet
    d=det(x,v,a)
    assert d
    g=det(x,a,j)
    return [d*u+g*w for u,w in zip(a,x)]
def check(arc,dates):
    n=[aim(read(arc,F(t)))for t in dates]
    assert len(n)==4
    p=[(-1)**i*det(*(n[:i]+n[i+1:]))for i in range(4)]
    assert max(p)<0 or min(p)>0
    assert all(sum(abs(c)*l for c,l in zip(p,row))==0 for row in zip(*n))
    return [float(z/sum(p))for z in p]

def main():
    if not __debug__:raise SystemExit('Run without -O')
    assert hashlib.sha256(FILE.read_bytes()).hexdigest()==PIN
    with zipfile.ZipFile(FILE)as z:
        def take(n):return json.loads(z.read(DIR+n+'.json'))
        dates=take('selection')['picks']
        assert len(dates)==8
        for k in ['405','421','423','440']:
            a,b=take('fixed'+k),take('transfer'+k)
            assert a['series']==b['series']==k
            w=check(a,PRIMARY)
            check(a,SECOND)
            for group in dates:check(b,group)
            print('DE'+k,'10/10. Primary weights before unit normalization',
                  ' '.join('%.5g'%x for x in w))
    print('40 exact positive balances. All observed scalar triple products nonzero.')
    print('This checks stored coefficients. Interpreting the result needs the hypotheses in the paper.')
if __name__=='__main__':main()
