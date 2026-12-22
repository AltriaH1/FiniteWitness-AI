"""Rational certificates of compatible parity curves on the reported grid.

Public source: Zhu et al., Zenodo 14058873 (CC BY 4.0). Arithmetic means
over the five archived repeats are used, with no inference about shots.
All logical comparisons have deterministic tolerance, including the grid.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import json,hashlib,argparse
from sharp_audit import table,P

M=10**12
RAD=Q(1,20)

def root(x):
    assert x>=0
    k=isqrt(x.numerator*M*M//x.denominator)
    return Q(k,M)

def inputs(folder):
    import h5py
    fn=folder/'W1.8_parity.h5'
    assert hashlib.sha256(fn.read_bytes()).hexdigest()=='024b74d982cad405fe11cf4b8cbae8467f689ea1b28847154c78f5becd532480'
    with h5py.File(fn,'r') as f:
        assert list(f['ts'][:])==[i*5 for i in range(21)]
        assert f['parities'].shape==(5,21,41)
        a=f['parities'][:]
    return [[sum(Q(float(t)) for t in a[:,i,j])/5 for j in range(41)] for i in range(21)]

def trig():
    # k is in units of pi/40. Each returned midpoint has absolute
    # error at most 1/M by the independent radical enclosures.
    A=table()
    def cos(k):
        a,b=A[k%80]
        m=round(Q(a*M,P))
        assert Q(m-1,M)<Q(a,P)<=Q(b,P)<Q(m+1,M)
        return Q(m,M)
    return cos,lambda k:cos(20-k)

def fit(y,coeff):
    assert len(coeff)==7 and all(type(x) is int for x in coeff)
    v=[Q(x,M) for x in coeff]
    c,s=trig()
    B=abs(v[0])
    for j in (1,3,5):
        top=root(v[j]**2+v[j+1]**2)+Q(1,M)
        B+=top
    assert B<=1
    worst=Q(0)
    for i,p in enumerate(y):
        angle=i-20
        row=[1]+[f(m*angle) for m in (2,4,6) for f in (c,s)]
        dev=abs(sum(a*b for a,b in zip(row,v))-p)+sum(map(abs,v))/M
        worst=max(dev,worst)
    assert worst<Q(49999,10**6)
    return worst,top

def high(y):
    # The first 40 knots span one period without duplication for ideal
    # parity. Their normalized sixth coefficient has norm error <=
    # sqrt(2)*RAD by orthogonality of its two trigonometric columns.
    c,s=trig()
    u,v=[sum(q*f(6*(j-20)) for j,q in enumerate(y[:40]))/20 for f in (c,s)]
    assert all(abs(q)<=2 for q in y)
    # Midpoint error in the two components <= 4/M each.
    return max(0,root(u*u+v*v)-Q(6,M)-(root(Q(2))+Q(1,M))*RAD)

def verify(samples,doc,verbose=True):
    if not __debug__:raise RuntimeError('Assertions required')
    assert len(doc['coefficients'])==len(samples)==21 and doc['denominator']==M
    summary=[]
    for j,y in enumerate(samples):
        worst,amp=fit(y,doc['coefficients'][j])
        A=high(y)
        assert A<=amp
        if j<5:assert A>Q(1,2)
        else:assert amp<=Q(1,2)
        if verbose:print(5*j,*(f'{float(z):.8f}' for z in (worst,A,amp,max(0,2*A-1))))
        summary.append((worst,A,amp))
    return summary

def design(lp):
    rows=json.loads(lp.read_bytes())['parity']['times']
    return dict(denominator=M,coefficients=[
      [round(z*(1-1e-7)*M) for z in r['mean']['allowed' if i<5 else 'biseparable']['coefficients']]
      for i,r in enumerate(rows)])

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('folder',type=Path)
    a.add_argument('--design',type=Path)
    a.add_argument('--file',type=Path,default=Path('parity_curves.json'))
    args=a.parse_args()
    samples=inputs(args.folder)
    if args.design:
        doc=design(args.design)
        verify(samples,doc,False)
        args.file.write_bytes((json.dumps(doc,indent=2)+'\n').encode())
    print('ns upper_error lower_sixth fitted_sixth_upper lower_concurrence')
    verify(samples,json.loads(args.file.read_bytes()))
