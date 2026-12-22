"""Exploratory linear witness. Zhu et al., Zenodo 14058873 (CC BY 4.0).
Calculate from stored binary probabilities with exact rational comparisons.
Decimal displays are rounded. Shared systematics are possible. No p-values.
"""
from fractions import Fraction as Q
from math import factorial, log, hypot, sqrt
from pathlib import Path
import argparse
import hashlib
import json
import h5py

def exp_hi(x):
    assert 0<=x<=Q(1,2)
    return sum(x**k / factorial(k) for k in range(31))+2*x**31/factorial(31)

def affine(x,y,z,delta=Q(1,50)):
    # x,y,z are probabilities at 0,t,2t. No 4t observation.
    assert all(0<=v<=1 for v in [x,y,z])
    e=exp_hi(2*delta)
    lo,hi,last=x/e,min(1,y*e),z/e
    W=9*x-2*y+3*z
    L=9*lo-2*hi+3*last
    G=(12*last-8*hi-4)/9
    assert G<=1
    # exp(2d) solves 2y u²+10u−(9x+3z)=0, unless y reaches the cap first.
    t=float(9*x+3*z)
    u=2*t/(10+sqrt(100+8*float(y)*t))
    if y*u>1:u=t/12
    lower=max(0,1-(1-lo)/G) if G>0 else 0
    def mean_error():
        return float((W-10)/14)
    return dict(values=list(map(float,[x,y,z])),W=float(W),low_W=float(L),
        margin=float(L-10),pass_nominal=W>10,pass_budget=L>10,
        min_gain=float(max(0,G)),fidelity_floor=float(lower),
        signed_log_amp_radius=log(u)/2 if u>0 else None,
        signed_absolute_radius_uncapped=mean_error())

def sweep(t,p):
    assert t[0]==0 and list(t)==sorted(set(t))
    seq=[]
    for w in t[1:]:
        if 4*w>t[-1] or 2*w not in t:continue
        A=[[Q(float(q)) for q in row] for row in p[:,[0,t.index(w),t.index(2*w)]]]
        def score(R):
            return affine(*(sum(c)/len(c) for c in zip(*R)))
        rec=dict(t=w,mean=score(A),rows=[score([r]) for r in A])
        if len(A)>1:
            rec['leave']=[score(A[:i]+A[i+1:]) for i in range(len(A))]
        seq.append(rec)
    return seq

def main(data):
    if not __debug__:raise RuntimeError('Assertions required')
    fn=data/'fig3.h5'
    assert hashlib.sha256(fn.read_bytes()).hexdigest()=='c0dc41889ad425e0a724b522b395cff2651e01086621ed3a999a97baf69db022'
    out={}
    with h5py.File(fn,'r') as f:
        for name in ('W=0','W=1.8','W=8'):
            g=f[name]
            assert g['fids'].shape==(5,21)
            out[name]=dict(main=sweep(g['ts'][:].tolist(),g['fids'][:]),
              auxiliary=sweep(g['ts_tomo'][:].tolist(),g['fids_tomo'][:][None]))
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('--table',action='store_true')
    args=parser.parse_args()
    ans=main(args.directory)
    if args.table:
        print('Field series t W lower_W floor rows_above_10 leave_above_10')
        for name,kind in ans.items():
            for key,seq in kind.items():
                for row in seq:
                    m=row['mean']
                    print(name,key,row['t'],*(f'{m[k]:.7f}' for k in ('W','low_W','fidelity_floor')),
                          *(sum(s['pass_budget'] for s in row.get(k,[])) for k in ('rows','leave')))
        print(json.dumps(ans['W=8']['main'][-1]['mean'],indent=2))
    else:
        print(json.dumps(ans,indent=2,allow_nan=False))
