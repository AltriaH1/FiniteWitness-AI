"""Seven points of a half-scan. See Phase-plan.md.
No input runs the certificate and an ideal example only. Pass the directory
containing W1.8_parity.h5 to score. Zhu et al., Zenodo 14058873, CC BY 4.0.
This program uses the measured parity columns, never the fitted parities.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
from pathlib import Path
import argparse, hashlib, json

# Signed weights with unit sum of absolute values, symmetric across the center.
GRID=(0,6,12,17)
W=tuple(Q(j,10000) for j in (1454,-2781,2966,-2799))
D=[
 [1970,63,-1575,552,1324,-430,-1051],
 [63,1970,-748,-1191,476,1119,-430],
 [-1575,-748,1970,-8,-1578,476,1324],
 [552,-1191,-8,1970,-8,-1191,552],
 [1324,476,-1578,-8,1970,-748,-1575],
 [-430,1119,476,-1191,-748,1970,63],
 [-1051,-430,1324,552,-1575,63,1970]]
CORNER=Q(514,1000)
REM=Q(197,1000)
BOUND=Q(454,1000)
BUDGET=Q(1,20)
NOM_PI=Q(314159265358979323846,10**20)
DIGEST='024b74d982cad405fe11cf4b8cbae8467f689ea1b28847154c78f5becd532480'

def certify_pi():
    # The standard Machin identity with two alternating-series enclosures.
    def atan(n,m):
        return sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(m))
    assert NOM_PI < 16*atan(5,18)-4*atan(239,7)
    assert 16*atan(5,19)-4*atan(239,6)<NOM_PI+Q(1,10**20)

@lru_cache(None)
def co(k):
    # |error| <= 1e-18, integer k times pi/40. Reduce to [0,pi/2].
    m=abs((k+40)%80-40)
    if m>20:return -co(40-m)
    x=NOM_PI*m/40
    a=sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(15))
    z=Q(round(a*10**19),10**19)
    assert abs(a-z)+x**30/factorial(30)+Q(1,10**20)<Q(1,10**18)
    return z

def ldl(A):
    piv=[]
    n=len(A)
    assert all(A[i][j]==A[j][i] for i in range(n) for j in range(n))
    for k in range(n):
        p=A[k][k]
        assert p>0
        piv.append(p)
        for i in range(k+1,n):
            for j in range(k+1,n):
                A[i][j]-=A[i][k]*A[k][j]/p
    return piv

def certificate():
    if not __debug__:raise RuntimeError('Assertions required')
    certify_pi()
    assert sum(map(abs,W))==1 and REM+CORNER/2==BOUND
    f=[sum(w*co(m*g) for w,g in zip(W,GRID)) for m in range(7)]
    # Approximate rational Toeplitz entries have error <=1e-12 each.
    q=[Q(round(x*10**12),10**12) for x in f]
    assert max(abs(x-y) for x,y in zip(q,f))+Q(1,10**18)<Q(1,10**12)
    assert all(Q(row[i],10000)==REM for i,row in enumerate(D))
    q[6]-=CORNER
    piv=[]
    for s in (-1,1):
        A=[[Q(x,10000)+s*q[abs(i-j)]-Q(7*int(i==j),10**12)
            for j,x in enumerate(row)] for i,row in enumerate(D)]
        piv.append([float(y) for y in ldl(A)])
    return dict(null=float(BOUND),margin_budget=float(BUDGET),pivots=piv,
        response=[float(x) for x in f],ideal_balanced=float(f[-1]),
        ideal_sqrt3_over_two=float(f[-1])*3**.5/2)

def scalar_weights():
    # A different proof. For the four observed symmetric means and three
    # unobserved values, the Lagrange formula gives the sixth cosine term.
    # Enclose every weight by bracketing each node difference.
    z=[co(j) for j in GRID]+[Q(-1,15),Q(-5,8),Q(-1)]
    out=[]
    for i,x in enumerate(z):
        a=b=Q(32)
        for j,y in enumerate(z):
            if j==i:continue
            v=abs(x-y)
            rad=Q(2,10**18)
            assert v>rad and ((x<y)==(i>j))
            a*=v-rad
            b*=v+rad
        out.append(((-1)**i*(1/a+1/b)/2,(1/a-1/b)/2))
    return out

SW=scalar_weights()

def sym(p,shift):
    c=20+shift
    return [(p[c+j]+p[c-j])/2 for j in GRID]

def contrast(p,shift):
    return sum(q*w for q,w in zip(sym(p,shift),W))

def scalar(p,shift):
    v=sym(p,shift)
    ww=SW[:4]
    val=abs(sum(q*w for q,(w,r) in zip(v,ww)))
    rad=sum(abs(q)*r+(abs(w)+r)*BUDGET for q,(w,r) in zip(v,ww))
    return val-rad-sum(abs(w)+r for w,r in SW[4:])

def score(p):
    raw=[contrast(p,h) for h in range(-3,4)]
    k=max(range(7),key=lambda i:abs(raw[i]))
    def summarize(h):
        s=abs(raw[h+3])
        low=(s-BUDGET-REM)/CORNER
        b=scalar(p,h)
        return dict(shift=h,contrast=float(s),budget_pass=s>BOUND+BUDGET,
            nominal_pass=s>BOUND,absolute_radius=float(s-BOUND),
            corner_lower=float(max(0,low)),scalar_lower=float(max(0,b)),
            scalar_pass=b>Q(1,2),instrument_norm_limit=float((s-BUDGET)/BOUND))
    return dict(center=summarize(0),best=summarize(k-3),signed=list(map(float,raw)))

def read(directory):
    import h5py
    import numpy as np
    path=directory/'W1.8_parity.h5'
    assert hashlib.sha256(path.read_bytes()).hexdigest()==DIGEST
    with h5py.File(path,'r') as f:
        assert f['parities'].shape==(5,21,41)
        assert list(f['ts'][:])==[5*i for i in range(21)]
        assert all(abs(Q(float(x))-(i-20)*NOM_PI/40)<Q(1,10**6)
            for i,x in enumerate(f['gammas'][:]))
        p=f['parities'][:]
    assert np.isfinite(p).all()
    report=[]
    for i in range(21):
        rows=[[Q(float(x)) for x in a] for a in p[:,i,:]]
        mean=[sum(c)/len(c) for c in zip(*rows)]
        report.append(dict(t=5*i,rows=[score(q) for q in rows],mean=score(mean)))
    first=report[0]
    verdict=dict(primary=first['mean']['center']['budget_pass'],
       individual=all(x['center']['nominal_pass'] for x in first['rows']),
       scalar=first['mean']['center']['scalar_pass'],
       shifted_10=report[2]['mean']['best']['budget_pass'])
    return dict(source=DIGEST,verdict=verdict,
        stored_range=[float(p.min()),float(p.max())],times=report)

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('directory',type=Path,nargs='?')
    opt=a.parse_args()
    ans=dict(certificate=certificate())
    if opt.directory:ans['observations']=read(opt.directory)
    print(json.dumps(ans,indent=2,allow_nan=False))
