"""Tight L-infinity radii and minimum GME concurrence under trusted parity.
Zhu et al. (2025), Zenodo 14058873, CC BY 4.0. All solver output is
untrusted. Verification of the supplied JSON uses only rational bounds.
"""
import json, argparse
from pathlib import Path
from fractions import Fraction as Q
from parity_limits import inputs,trig,M,root

EPS=Q(1,M)
NAMES=['any','bisep','min6']

def amplitudes(v):
    return [abs(v[0])]+[root(x*x+y*y)+EPS for x,y in zip(v[1::2],v[2::2])]

def check(y,doc,mode,table):
    # Preliminary curve at rational Fourier coefficients.
    a=doc['curve'];w=doc['weights']
    assert len(a)==7 and len(w)==41 and all(type(v)==int for v in a+w)
    a=[Q(z,M) for z in a]
    A=amplitudes(a)
    assert sum(A)<=1
    if mode=='bisep':assert A[-1]<=Q(1,2)
    err=max(abs(q-sum(z*b for z,b in zip(a,f))) for q,f in zip(y,table))+sum(map(abs,a))*EPS
    if mode=='min6':
        assert err<=Q(1,20)
        hi=A[-1]
    else:hi=err
    norm=sum(map(abs,w))
    assert norm
    w=[Q(z,norm) for z in w]
    m=sum(x*z for x,z in zip(y,w))
    b=amplitudes([sum(x*f[j] for x,f in zip(w,table)) for j in range(7)])
    # The trigonometric columns have entry errors <= EPS, so add
    # 2*EPS to each support radius for the two coordinates.
    u=max(b[:-1])+2*EPS
    v=b[-1]+2*EPS
    if mode=='min6':
        if v>u:lo=max(0,(m-Q(1,20)-u)/(v-u))
        else:lo=0
        lo=max(0,2*lo-1)
        hi=max(0,2*hi-1)
    else:
        lo=max(0,m-max(u,v if mode=='any' else (u+v)/2))
    assert lo<=hi
    return lo,hi

def table_of_values():
    c,s=trig()
    return [[Q(1)]+[g(k*n) for n in (2,4,6) for g in (c,s)] for k in range(-20,21)]

def verify(rows,doc,verbose=True):
    if not __debug__:raise RuntimeError('Keep assertions enabled')
    F=table_of_values()
    assert len(rows)==len(doc)==21
    width=0
    bundles=[]
    for j,(y,group) in enumerate(zip(rows,doc)):
        out=[]
        for name in NAMES:
            l,h=check(y,group[name],name,F)
            width=max(width,h-l)
            out.append((l,h))
        a,b,g=out
        assert a[1]<Q(1,20)
        assert (b[0]>Q(1,20) and g[0]>0) if j<5 else (b[1]<Q(1,20) and g[1]==0)
        bundles.append(out)
        if verbose:print(5*j,*(f'{float(z):.9f}' for r in out for z in r))
    if verbose:print('max width',float(width))
    return bundles

def design(y,mode):
    import numpy as np
    from scipy.optimize import linprog
    xy=np.array(y,dtype=float)
    F=np.array(table_of_values(),dtype=float)
    A=[];b=[]
    def make(rhs=0.):
        z=np.zeros(12)
        A.append(z);b.append(rhs)
        return z
    for f,q in zip(F,xy):
        for s in (1,-1):
            z=make(s*q)
            z[:7]=s*f
            z[11]=-1.
    for t in (1,-1):make()[[0,7]]=[t,-1]
    make(1.)[7:11]=1.
    if mode=='bisep':make(.5)[10]=1.
    if mode=='min6':make(.05-2e-8)[11]=1.
    def support(k,t):
        r=make()
        r[2*k+1:2*k+3]=np.cos(t),np.sin(t)
        r[k+8]=-1.
    for k in range(3):
        for t in np.arange(16)*np.pi/8:support(k,t)
    c=np.eye(12)[10 if mode=='min6' else 11]
    bounds=[(None,None)]*7+[(0,None)]*5
    for _ in range(60):
        r=linprog(c,A,b,bounds=bounds,method='highs',options=dict(
            primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10))
        if not r.success:raise ArithmeticError(r.message)
        v=r.x[:7].copy()
        z=v[1::2]+1j*v[2::2]
        delta=abs(z)-r.x[8:11]
        if max(delta)<3.e-10:break
        for k in range(3):
            if delta[k]>1.e-10:support(k,np.angle(z[k]))
    v/=max(1.,abs(v[0])+abs(z).sum(),2*abs(z[2]) if mode=='bisep' else 0.)
    w=r.ineqlin.marginals[:82].reshape(-1,2)
    w=w[:,0]-w[:,1]
    if not np.linalg.norm(w,1)>1.e-12:w=np.ones(41)
    w=w/np.linalg.norm(w,1)
    return dict(curve=np.rint(v*(M-100)).astype('int64').tolist(),
        weights=np.rint(w*M).astype('int64').tolist())

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('--file',type=Path,default=Path('ideal_bounds.json'))
    p.add_argument('--design',action='store_true')
    args=p.parse_args()
    rows=inputs(args.folder)
    if args.design:
        doc=[{name:design(y,name) for name in NAMES} for y in rows]
        verify(rows,doc,False)
        args.file.write_bytes((json.dumps(doc,separators=(',',':'))+'\n').encode())
    print('ns  any_low  any_high  bisep_low  bisep_high  concurrence_low  concurrence_high')
    verify(rows,json.loads(args.file.read_bytes()))
