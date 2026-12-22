"""Certify two-sided distances from phase scans to biseparability.
Source data by Zhu et al. (2025), Zenodo 14058873 (CC BY 4.0).
Integer principal minors, radical bounds and Bernstein coefficients.
Verification does not need semidefinite optimization.
"""
from pathlib import Path
from fractions import Fraction as Q
import json, argparse
from sharp_audit import definite
from parity_limits import inputs,trig,M

def unpack(seq):
    assert len(seq)==49 and all(type(q)==int for q in seq)
    A=[[0]*7 for _ in range(7)]
    B=[[0]*7 for _ in range(7)]
    x=iter(seq)
    for i in range(7):
        for j in range(i,7):
            A[i][j]=A[j][i]=next(x)
            if i!=j:
                B[i][j]=next(x)
                B[j][i]=-B[i][j]
    return A,B

def positive(A,B):
    assert all(A[i][j]==A[j][i] and B[i][j]==-B[j][i] for i in range(7) for j in range(7))
    H=[a+[-x for x in b] for a,b in zip(A,B)]+[b+a for a,b in zip(A,B)]
    definite(H)

def dual(w,C,S,doc):
    assert len(w)==41 and all(type(x) is int for x in w)
    norm=sum(map(abs,w))
    assert norm>0
    K=[sum(t*C[d*(j-20)] for j,t in enumerate(w)) for d in range(-6,7)]
    L=[sum(t*S[d*(j-20)] for j,t in enumerate(w)) for d in range(-6,7)]
    def check(seq):
        A,B=unpack(seq)
        # Every real row has 14 entries with error <= norm in scaled units.
        for h in (-1,1):
            R=[[M*t+h*K[i-j+6]-14*norm*(i==j) for j,t in enumerate(row)] for i,row in enumerate(A)]
            I=[[M*t+h*L[i-j+6] for j,t in enumerate(row)] for i,row in enumerate(B)]
            positive(R,I)
        return [A[i][i] for i in range(7)]
    if 'flat' in doc:
        assert 'cuts' not in doc
        return Q(max(check(doc['flat'])),norm)
    assert len(doc['cuts'])==3
    bound=0
    for r,knots in enumerate(doc['cuts'],1):
        # A pure product has charge population a*b across an r | (6-r)
        # cut. Split a into its endpoints in ratio t:(1-t) and an
        # arbitrary distribution on the interior. Check the cost for
        # each pure charge j of b and every possible interior event.
        def vals(d,t):
            z=[t*x+(1-t)*v for x,v in zip(d,d[r:])]
            return z+(d[1:-1] if r>1 else [])
        prev=None
        for arg,seq in knots:
            t=Q(arg)
            d=check(seq)
            bound=max(bound,*vals(d,t))
            if prev is None:
                assert t==0
            else:
                s,f=prev
                assert t>s
                # Quadratic Bernstein middle coefficient under linear
                # interpolation of both t and the dual.
                for x,v in zip(vals(d,s),vals(f,t)):
                    bound=max(bound,Q(x+v,2))
            prev=t,d
        # The other half uses reversed, conjugated matrices.
        assert prev is not None and prev[0]==Q(1,2)
    return Q(bound,norm)

def primal(parts,y,C,S,free=False):
    # Each part specifies a flagged product via population convolution
    # and the two operator inequalities for its signed response.
    total=0
    real=[0]*7;imag=[0]*7
    for a,b,flat in parts:
        assert len(a)+len(b)==8 and (len(a)==1 if free else 2<=len(a)<=4)
        assert all(type(x)==int and x>=0 for x in a+b)
        q=sum(a)
        assert q>0 and sum(b)>0
        total+=sum(b)
        p=[0]*7
        for i,u in enumerate(a):
            for j,v in enumerate(b):p[i+j]+=u*v
        A,B=unpack(flat)
        for h in (-1,1):
            R=[[(p[i] if i==j else 0)+h*q*v for j,v in enumerate(row)] for i,row in enumerate(A)]
            I=[[h*q*v for v in row] for row in B]
            positive(R,I)
        for i in range(7):
            for j in range(i,7):
                real[j-i]+=A[i][j]*(2 if i!=j else 1)
                imag[j-i]-=B[i][j]*2
    assert total>0
    # Evaluate the summed signal by diagonal sums and bound every
    # trigonometric rounding error by 1/M.
    out=[]
    for j,v in enumerate(y):
        mid=sum(real[d]*C[d*(j-20)]+imag[d]*S[d*(j-20)] for d in range(7))
        out.append(abs(Q(mid,M*total)-v))
    return max(out)+Q(sum(map(abs,real+imag)),M*total)

def grids():
    c,s=trig()
    def tab(f,k):
        x=f(k)*M
        assert x.denominator==1
        return int(x)
    return [{i:tab(f,i) for i in range(-120,121)} for f in (c,s)]

def verify(rows,doc,verbose=True):
    if not __debug__:raise RuntimeError('Assertions required')
    assert len(rows)==len(doc)==21
    c,s=grids()
    bounds=[]
    for k,(y,v) in enumerate(zip(rows,doc)):
        w=v['weights']
        cap=dual(w,c,s,v)
        sig=sum(q*t for q,t in zip(w,y))/sum(map(abs,w))
        lower=sig-cap
        upper=primal(v['states'],y,c,s)
        if 'free' in v:
            f=v['free'];g=f['weights']
            assert 'flat' in f
            H=dual(g,c,s,f)
            lo=sum(q*t for q,t in zip(g,y))/sum(map(abs,g))-H
            hi=primal(f['states'],y,c,s,True)
        else:
            # A flat dual already bounds every state. The flagged
            # biseparable model gives an unrestricted upper bound.
            assert 'flat' in v
            lo,hi=lower,upper
        if verbose:print(5*k,*(f'{float(u):.10f}' for u in (lo,hi,lower,upper,upper-lower)),len(v['states']),flush=True)
        assert 0<lo<=hi and hi-lo<Q(1,10**6) and lo<=upper
        assert 0<lower<=upper and upper-lower<Q(3,10**6)
        if k<5:assert lower>Q(1,20)
        else:assert upper<Q(1,20)
        bounds.append((lo,hi,lower,upper))
    return bounds
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('--file',type=Path,default=Path('phase_distance.json'))
    a=p.parse_args()
    print('ns  free_low  free_high  bisep_low  bisep_high  bisep_width  parts')
    verify(inputs(a.folder),json.loads(a.file.read_bytes()))
