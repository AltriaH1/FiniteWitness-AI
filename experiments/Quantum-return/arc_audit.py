"""Second check of complex phase witnesses, using rational complex
Schur complements and direct maximization of the quadratic costs.
See Phase-results.md. Zhu et al. (2025), Zenodo 14058873, CC BY 4.0.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib, json, argparse
from phase_check import certify_pi,co,DIGEST

def data(folder):
    import h5py
    p=folder/'W1.8_parity.h5'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==DIGEST
    with h5py.File(p,'r') as f:
        a=f['parities'][...].tolist()
    assert len(a)==5 and all(len(y)==21 and all(len(v)==41 for v in y) for y in a)
    return [[sum(Q(y[i][j]) for y in a)/5 for j in range(41)] for i in range(21)]

def pd(H):
    # Each entry is the pair of rational real and imaginary parts.
    for i in range(len(H)):
        for j in range(len(H)):
            u,v=H[i][j]
            assert H[j][i]==(u,-v)
    while H:
        (r,t),*col=H[0]
        assert t==0 and r>0
        B=[]
        for row,(a,b) in zip(H[1:],col):
            B.append([(h-(a*c+b*d)/r,g-(a*d-b*c)/r)
                 for (h,g),(c,d) in zip(row[1:],col)])
        H=B

def decode(seq):
    # 49 independent entries. Row i begins at 49-(7-i)^2.
    assert len(seq)==49 and all(type(u)==int for u in seq)
    def item(i,j):
        if i>j:
            x,y=item(j,i)
            return x,-y
        base=49-(7-i)**2
        if i==j:return Q(seq[base]),Q(0)
        end=base+2*(j-i)
        return Q(seq[end-1]),Q(seq[end])
    return [[item(i,j) for j in range(7)] for i in range(7)]

def kernels(w):
    # phase_check.co uses Machin/Taylor, with error under 10^(-18).
    # The sine is a shifted cosine.
    assert len(w)==41 and all(type(q)==int for q in w)
    n=sum(map(abs,w))
    assert n>0
    u=[(j-20,q) for j,q in enumerate(w) if q]
    ks=[(sum(q*co(k*d) for k,q in u),sum(q*co(20-k*d) for k,q in u)) for d in range(7)]
    assert ks[0][1]==0
    return ks,Q(14*n,10**18)

def supports(ks,err,flat):
    B=decode(flat)
    for h in (-1,1):
        A=[]
        for i,row in enumerate(B):
            t=[]
            for j,(x,y) in enumerate(row):
                a,b=ks[abs(i-j)]
                t.append((x+h*a-err*(i==j),y+h*b*(1 if i>j else -1)))
            A.append(t)
        pd(A)
    return [B[i][i][0] for i in range(7)]

def maxq(a,m,b):
    # Quadratic at 0,1/2,1. Check endpoints and the stationary point.
    p=2*(a+b-2*m)
    q=b-a-p
    v=max(a,b)
    if p<0 and 0<q<-2*p:v=max(v,a-q*q/(4*p))
    return v

def costs(s,d,r):
    if r==0:
        return [q for u in d[1:-1] for q in [u,s*d[0]+(1-s)*u,s*u+(1-s)*d[-1]]]
    assert 1<=r<=3
    return [s*v+(1-s)*u for v,u in zip(d,d[r:])]+(d[1:-1] if r>=2 else [])

def certify_part(K,knots,r):
    best=0
    prev=None
    for key,vals in knots:
        u=Q(key)
        f=supports(*K,vals)
        if prev is not None:
            s,d=prev
            assert s<u
            mid=[(x+y)/2 for x,y in zip(d,f)]
            polys=zip(costs(s,d,r),costs((s+u)/2,mid,r),costs(u,f,r))
            best=max(best,*(maxq(*v) for v in polys))
        else:assert u==0
        prev=u,f
    assert prev is not None and prev[0]==Q(1,2)
    return best

def verify(doc,y):
    w=doc['weights']
    K=kernels(w)
    sig=sum(v*q for v,q in zip(y,w))
    B=certify_part(K,doc['matrices'],0)
    n=sum(map(abs,w))
    rad=(sig-B)/n
    assert rad>Q(59345,1000000)
    print('Nine settings, direct quadratic extrema',float(sig/n),float(B/n),float(rad))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('--file',type=Path,default=Path('scan_twenty.json'))
    a=p.parse_args()
    certify_pi()
    verify(json.loads(a.file.read_bytes()),data(a.folder)[4])
