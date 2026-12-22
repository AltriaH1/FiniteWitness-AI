"""Independent certificates for the L-infinity brackets.
Uses rational complex Schur complements, Taylor series, direct
quadratic extrema and pointwise evaluation of every entry of X.
Data by Zhu et al. (2025), Zenodo 14058873, CC BY 4.0.
"""
from arc_audit import data,pd,co,certify_pi,kernels,certify_part,decode,supports
from fractions import Fraction as Q
from pathlib import Path
import argparse,json

def check_state(a,b,seq,free):
    assert (len(a)==1 if free else len(a) in (2,3,4)) and len(a)+len(b)==8
    assert min(a+b)>=0 and all(type(x)==int for x in a+b)
    assert sum(a)*sum(b)>0
    v=[sum(Q(x*b[k-i],sum(a)) for i,x in enumerate(a) if 0<=k-i<len(b)) for k in range(7)]
    X=decode(seq)
    for h in (-1,1):
        pd([[((v[i] if j==i else 0)+h*u,h*t) for j,(u,t) in enumerate(row)] for i,row in enumerate(X)])
    return X

def at(X,k):
    return sum(u*co((i-j)*k)+t*co(20-(i-j)*k)
               for i,row in enumerate(X) for j,(u,t) in enumerate(row))

def check(obs,doc,free=False):
    w=doc['weights'];n=sum(map(abs,w))
    K=kernels(w)
    if 'flat' in doc:
        H=max(supports(*K,doc['flat']))
    else:
        assert not free and len(doc['cuts'])==3
        H=max(certify_part(K,L,r) for r,L in enumerate(doc['cuts'],1))
    lower=(sum(u*v for u,v in zip(obs,w))-H)/n
    total=sum(sum(b) for a,b,_ in doc['states'])
    X=[check_state(*t,free) for t in doc['states']]
    # For each component |-X| is controlled in Loewner order by
    # diag(p), so sum |X_ij| <= (sum sqrt(p_i))^2 <= 7 sum p_i.
    # Real and imaginary parts get the same absolute envelope.
    upper=max(abs(y-sum(at(u,k-20) for u in X)/total) for k,y in enumerate(obs))+Q(14,10**18)
    assert 0<lower<=upper and upper-lower<Q(3,10**6)
    return lower,upper

def verify(folder,file):
    if not __debug__:raise RuntimeError('Assertions required')
    certify_pi()
    rows=data(folder);doc=json.loads(file.read_bytes())
    assert len(rows)==len(doc)==21
    for j,(y,d) in enumerate(zip(rows,doc)):
        l,h=check(y,d)
        if 'free' in d:u,v=check(y,d['free'],True)
        else:
            assert 'flat' in d
            u,v=l,h
        assert u<=h and v-u<Q(1,10**6)
        assert (l>Q(1,20) if j<5 else h<Q(1,20))
        print(5*j,*(f'{float(x):.10f}' for x in (u,v,l,h)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('--file',type=Path,default=Path('phase_distance.json'))
    a=p.parse_args()
    verify(a.folder,a.file)
