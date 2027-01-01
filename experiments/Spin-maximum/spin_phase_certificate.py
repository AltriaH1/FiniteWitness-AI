"""Check sparse Hermitian separation certificates with integers only.

The input is a collection of integer magnitude and angle intervals. The
PDF-to-interval operation is separate. See Spin-phase.md for the proof.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement,combinations
from math import factorial,isqrt
from pathlib import Path
import json

S=10**14
UNIT=10**9
RAD=10002
CERT=Path(__file__).with_name('Spin-phase-witnesses.json')


def pi_bounds():
    def atan(q):
        t=sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(21))
        return t-F(1,43*q**43),t
    a,b=atan(5)
    c,d=atan(239)
    return 16*a-4*d,16*b-4*c


PLO,PHI=pi_bounds()
assert PHI< F(22,7) and PHI-PLO<F(1,S*S)


@lru_cache(None)
def trig(j):
    # Each returned value has error strictly below 2/S.
    assert -256<=j<=256
    t=10**18
    a=(PLO*j*t)//256
    assert abs(F(a,t)-PHI*j/256)<F(2,t)
    assert F(4**41,factorial(41))+F(2,t)<F(1,S)
    f=factorial(40)
    total=[0,0]
    for k in range(41):
        total[k%2]+=(-1)**(k//2)*a**k*t**(40-k)*(f//factorial(k))
    return tuple(s*S//(f*t**40)for s in total)


def positive(M):
    # Fraction-free Schur complements on a Hermitian Gaussian integer matrix.
    n=len(M)
    re=[[x for x,y in row]for row in M]
    im=[[y for x,y in row]for row in M]
    den=1
    for k in range(n):
        p=re[k][k]
        assert p>0 and im[k][k]==0
        for i in range(k+1,n):
            a,b=re[i][k],im[i][k]
            for j in range(i,n):
                c,d=re[j][k],im[j][k]
                u,r=divmod(re[i][j]*p-a*c-b*d,den)
                v,s=divmod(im[i][j]*p-b*c+a*d,den)
                assert r==s==0
                re[i][j]=re[j][i]=u
                im[i][j],im[j][i]=v,-v
        den=p
    return True


def read_witness(spec):
    levels=list(map(int,spec['levels']))
    assert len(levels)==len(set(levels)) and all(0<=i<8 for i in levels)
    pairs=list(combinations_with_replacement(levels,2))
    n=len(pairs)
    M=[[(0,0)for j in range(n)]for i in range(n)]
    assert len(spec['diagonal'])==n
    for i,v in enumerate(spec['diagonal']):
        assert type(v)==int
        M[i][i]=(v,0)
    for i,j,a,b in spec['off']:
        assert all(type(x)==int for x in (i,j,a,b)) and 0<=i<j<n
        assert M[i][j]==(0,0)
        assert set(pairs[i]) & set(pairs[j])
        M[i][j],M[j][i]=(a,b),(a,-b)
    assert positive(M)
    Q={}
    for i,j in combinations(levels,2):
        a=b=0
        for p in levels:
            ii=pairs.index(tuple(sorted([p,i])))
            jj=pairs.index(tuple(sorted([p,j])))
            x,y=M[ii][jj]
            a+=x
            b+=y
        Q[i,j]=a,b
    return sum(spec['diagonal']),Q

def upper(data,i,j,q,w):
    # Upper bound for Re(q * conj(C_ij)). One unit in w is a half-bin.
    # data[i,j]=(radius,phase) in units of 10^-9 and pi/256.
    a,b=q
    h,t=data[i,j]
    p=data[i,i][0]
    r=data[j,j][0]
    assert min(h,p,r)>RAD
    x,y=trig(t)
    mid=a*x+b*y
    deriv=-a*y+b*x
    pad=2*(abs(a)+abs(b))
    alpha=w*PHI/256
    z=F(mid+pad,S)+F(max(0,pad-mid),2*S)*alpha**2+F(abs(deriv)+pad,S)*alpha
    if z>=0:
        return z*(h+RAD)/isqrt((p-RAD)*(r-RAD))
    return z*(h-RAD)/(isqrt((p+RAD)*(r+RAD))+1)


def score(data,wit,w):
    tr,Q=wit
    b=F(tr)
    for (i,j),(a,c) in Q.items():
        b+=2*min(upper(data,i,j,(a,c),w),upper(data,j,i,(a,-c),w))
    return b/tr


def check(tables,file=CERT):
    if not __debug__:raise RuntimeError('Enable assertions')
    specs=json.loads(file.read_text(encoding='ascii'))
    rows=[]
    for spec in specs:
        label=spec['panel']
        wit=read_witness(spec)
        vals=[score(tables[label],wit,w)for w in (1,2)]
        # Positive units of 10^-7 achieved below the null lower bound.
        margins=[(-v*10**7)//1 for v in vals]
        assert min(margins)>0
        rows.append([label,spec['levels'],len(spec['diagonal']),*margins])
    assert len(set(r[0]for r in rows))==9
    return rows
