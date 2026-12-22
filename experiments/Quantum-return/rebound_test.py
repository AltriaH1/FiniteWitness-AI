"""Exact deterministic recovery from dip-and-rebound contrasts.
Zhu et al., Zenodo 14058873 (CC BY 4.0). Post hoc analysis.
The optional --test also exercises independent LP formulations.
"""
from pathlib import Path
from fractions import Fraction as Q
import argparse, hashlib, json, random
from affine_test import exp_hi

def floor(low0,contrast,c=1,d=0):
    assert 0<=low0<=1 and c>=1 and d>=0
    if contrast<=d:return Q(0)
    return max(Q(0),1-c*(1-low0)/(contrast-d))

def inverse(low,high,c=Q(1),d=Q(0)):
    assert len(low)==len(high) and len(low)>=1 and c>=1 and d>=0
    assert all(0<=l<=h<=1 for l,h in zip(low,high))
    H,i,j=max([(Q(0),0,0)]+[(low[j]-high[i],i,j)
       for j in range(2,len(low)) for i in range(1,j)])
    g=max(1-low[0],(H-d)/c)
    w=min(Q(1),c*g)
    ans=floor(low[0],H,c,d)
    b=[1-g]
    p=[ans]
    for k in range(1,len(low)):
        b.append(min(1-w,high[k],min(high[1:k+1])+d))
        p.append(max(0,(low[k]-b[k])/w) if w else Q(0))
    assert all(0<=x<=1 for x in p)
    assert all(0<=b[k]<=b[0] and b[k]+v<=1 and low[k]<=b[k]+p[k]*v<=high[k]
       for k,v in enumerate([g]+[w]*(len(low)-1)))
    assert all(b[j]<=b[i]+d for j in range(1,len(b)) for i in range(1,j))
    return dict(F=ans,H=H,i=i,j=j,b=b,p=p,g=g,w=w)

def profile(low,high,order,r):
    # order[k][i] is True if setting k precedes or ties i.
    n=len(r)
    assert len(low)==len(high)==len(order)==n
    assert all(0<=v<=1 for v in r)
    m=[min(high[k] for k in range(n) if order[k][i]) for i in range(n)]
    lo=Q(0);hi=Q(1)
    for i,v in enumerate(r):
        if v:
            lo=max(lo,(low[i]-m[i])/v)
        elif low[i]>m[i]:
            return False
        if v<1:hi=min(hi,(1-low[i])/(1-v))
    if lo>hi:return False
    b=[min(1-lo,t) for t in m]
    assert all(0<=b[i]<=min(high[i],1-lo) and low[i]<=b[i]+lo*r[i] for i in range(n))
    assert all(b[k]>=b[i] for k in range(n) for i in range(n) if order[k][i])
    return True

def demo(low,high,times):
    def one(c,d):
        ans=inverse(low,high,c,d)
        return dict(F=float(ans['F']),H=float(ans['H']),
            times=[times[ans[i]] for i in ['i','j']] if ans['H'] else [])
    def fixed(x,y):
        if x not in times or y not in times:return None
        j=times.index(x);k=times.index(y)
        return float(floor(low[0],low[k]-high[j]))
    H=inverse(low,high)['H']
    maxp=H/(1-low[0]+H) if H else Q(0)
    # Full profile on the same monotone trace. Include the root as
    # a preceding point even when its lower endpoint is not the maximum.
    Hfull=max(Q(0),max(x-min(high[:i+1]) for i,x in enumerate(low)))
    maxp=Hfull/(1-max(low)+Hfull) if Hfull else Q(0)
    order=[[u<=v for v in times] for u in times]
    assert profile(low,high,order,[maxp]*len(times))
    if maxp>0:assert not profile(low,high,order,[maxp*Q(999999,1000000)]*len(times))
    return dict(ordered=one(1,0),allow_1p25_and_p05=one(Q(5,4),Q(1,20)),
       allowance_d_at_c1=float(H-4*(1-low[0])),allowance_c_at_d0=float(H/(4*(1-low[0]))) if low[0]<1 else None,
       fixed_10_to_20=fixed(10,20),fixed_12_to_20=fixed(12,20),
       fixed_30_to_40=fixed(30,40),min_max_monotone=float(maxp))

def analyze(folder):
    import h5py
    raw=folder/'fig3.h5'
    assert hashlib.sha256(raw.read_bytes()).hexdigest()=='c0dc41889ad425e0a724b522b395cff2651e01086621ed3a999a97baf69db022'
    out={};shared={}
    def bounds(vec,e):
        return [x/e for x in vec],[min(Q(1),x*e) for x in vec]
    with h5py.File(raw,'r') as f:
        for name in ('W=0','W=1.8','W=8'):
            g=f[name];out[name]={}
            for key in ('','_tomo'):
                times=g['ts'+key][:].tolist()
                p=g['fids'+key][:]
                if key:p=p[None]
                rows=[[Q(float(x)) for x in a] for a in p]
                values=[sum(c)/len(c) for c in zip(*rows)]
                if not key:shared[name]=dict(zip(times,values))
                records={}
                for loss in (0,2,3,4,5):
                    e=exp_hi(Q(loss,50))
                    record=demo(*bounds(values,e),times)
                    if loss==2:
                        record['rowwise']=[demo(*bounds(v,e),times) for v in rows]
                    records[str(loss)]=record
                out[name]['aux' if key else 'main']=records
    # Alternative: same response at t=10 across the W=0,8 experiments.
    # Does not require temporal ordering of the offsets.
    e=exp_hi(Q(1,25))
    contrast=shared['W=0'][10]/e-shared['W=8'][10]*e
    l0=shared['W=8'][0]/e
    out['common_at_10']=dict(contrast=float(contrast),floor=float(floor(l0,contrast)),
       high_W0=float(shared['W=0'][10]),low_W8=float(shared['W=8'][10]))
    return out

def test():
    import numpy as np
    from scipy.optimize import linprog
    rng=random.Random(12023)
    q=lambda:Q(rng.randint(0,20),20)
    def feasible(l,u,c,d,r,order=None):
        # LP variables [b_j followed by g_j]. In the initial-only
        # model use b_j<=b_i+d after the root, a stronger requirement.
        n=len(l); A=[];B=[]
        def row(b,terms):
            z=np.zeros(2*n)
            for j,v in terms:z[j]+=float(v)
            A.append(z);B.append(float(b))
        for i in range(n):
            row(u[i],[(i,1)])
            row(1,[(i,1),(i+n,1)])
            row(-l[i],[(i,-1),(i+n,-r[i])])
            row(0,[(i+n,1),(n,-c)])
            for j in range(n):
                if order is not None and order[j][i]:
                    row(0,[(i,1),(j,-1)])
                    row(0,[(i+n,1),(j+n,-1)])
                elif order is None and 0<j<i:
                    row(d,[(i,1),(j,-1)])
        res=linprog(np.zeros(2*n),A,B,bounds=(0,1),method='highs')
        assert res.status in (0,2)
        return res.success
    nlp=0
    for _ in range(480):
        n=rng.randint(2,11)
        l,u=zip(*(sorted((q(),q())) if rng.randrange(2) else [q()]*2 for _ in range(n)))
        d=q()/4;c=1+q()
        a=inverse(l,u,c,d)
        for r in (q(),a['F'],max(0,a['F']-Q(1,1000))):
            assert feasible(l,u,c,d,[r]+[Q(1)]*(n-1))==(r>=a['F'])
            nlp+=1
        # Two-coordinate order, ties and incomparabilities allowed.
        pairs=[(0,0)]+[(rng.randrange(4),rng.randrange(4)) for i in range(n-1)]
        order=[[x<=X and y<=Y for X,Y in pairs] for x,y in pairs]
        r=[q() for i in range(n)]
        assert profile(l,u,order,r)==feasible(l,u,1,0,r,order)
        nlp+=1
    return nlp

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('directory',type=Path,nargs='?')
    a.add_argument('--test',action='store_true')
    opt=a.parse_args()
    if opt.test:print('LP comparisons',test())
    if opt.directory:print(json.dumps(analyze(opt.directory),indent=2,allow_nan=False))
