"""Independent score, physical parity-model checks and numerical stress tests.

Zhu et al., Zenodo 14058873 (CC BY 4.0). Inputs are archived estimates.
No imports from the original witness program, no use of fitted parities.
Only the protocol's fraction comparisons are formal numerical decisions.
The extra LPs here are post hoc diagnostics, not tests with calibrated size.
"""
from pathlib import Path
import math,json,hashlib,sys,argparse
import numpy as np
import h5py
from scipy.optimize import linprog
from scipy.linalg import toeplitz

def raw(folder):
    p=folder/'W1.8_parity.h5'
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='024b74d982cad405fe11cf4b8cbae8467f689ea1b28847154c78f5becd532480'
    with h5py.File(p,'r') as f:
        t=f['ts'][...];x=f['gammas'][...].astype('d')
        y=f['parities'][...].astype('d')
        assert np.max(np.abs(x-np.linspace(-np.pi/2,np.pi/2,41)))<1e-6
        assert np.array_equal(t,np.arange(21)*5)
        assert np.all(np.isfinite(y)) and y.shape==(5,21,41)
    return t,x,y

def audit(y,record):
    digest=hashlib.sha256(record.read_bytes()).hexdigest()
    assert digest=='3876124748542aebd05d856507553cdec61c048cf025b4ccb5fa513601693436'
    res=json.loads(record.read_bytes())
    obs=res['observations']
    # Direct sliding-window convolution on the 41 reported values.
    tap=np.zeros(35);tap[[0,5,11,17,23,29,34]]=[-2799,2966,-2781,2908,-2781,2966,-2799]
    tap/=20000
    assert abs(np.sum(abs(tap))-1)<1.e-14
    A=np.lib.stride_tricks.sliding_window_view(y,35,axis=-1)@tap
    all_rows=np.concatenate([y,y.mean(axis=0)[None]],axis=0)
    # Solve the 7 moment equations directly, independent of the product formula.
    nodes=np.r_[np.cos(np.pi*np.array([0,6,12,17])/40),-1/15,-5/8,-1]
    M=np.polynomial.chebyshev.chebvander(nodes,6).T
    weights=np.linalg.solve(M,np.eye(7)[6])
    diff=[];count=0
    for i,rec in enumerate(obs['times']):
        for j,rr in enumerate(rec['rows']+[rec['mean']]):
            s=A[j,i] if j<5 else A[:,i].mean(axis=0)
            assert np.argmax(abs(s))==rr['best']['shift']+3
            diff.extend(abs(s-np.array(rr['signed'])))
            for name,k in (('center',3),('best',np.argmax(abs(s)))):
                assert (abs(s[k])>.504)==rr[name]['budget_pass']
                assert (abs(s[k])>.454)==rr[name]['nominal_pass']
                tr=all_rows[j,i]
                p=17+k
                means=[(tr[p+d]+tr[p-d])/2 for d in (0,6,12,17)]
                scalar=abs(weights[:4]@means)-np.sum(abs(weights[4:]))-.05*np.sum(abs(weights[:4]))
                diff.append(abs(max(0,scalar)-rr[name]['scalar_lower']))
                assert (scalar>.5)==rr[name]['scalar_pass']
                count+=1
    assert max(diff)<2e-13
    q=np.cos(np.pi*np.outer(np.arange(7),np.arange(-17,18))/40)@tap
    K=toeplitz(q)
    assert np.max(abs(q-np.array(res['certificate']['response'])))<1e-14
    sub=[0,1,5,6]
    att=np.linalg.svd(K[np.ix_(sub,sub)],compute_uv=False).sum()/4
    # A nominal phase-encoding mismatch on the grid is controlled by
    # the half-width of the generator times 2 in operator norm.
    return dict(contrasts=int(A.size+np.prod(A.shape[1:])),scalar_checks=count,
        max_difference=float(max(diff)),cosine_response=q.tolist(),
        balanced_product=float(att))

def model(tol=False,cap=False,n=128):
    # Ideal parity model. Parameter vector = constant, cosine and sine
    # at 2,4,6, four radii, final absolute residual. Supporting planes
    # enclose the norm by an outer polygon, tightened for an inner one.
    x=np.linspace(-np.pi/2,np.pi/2,41)
    E=np.column_stack([np.ones_like(x)]+[f(m*x) for m in (2,4,6) for f in (np.cos,np.sin)])
    lines=[];b=[]
    def row(rhs=0.):
        z=np.zeros(12);lines.append(z);b.append(rhs)
        return z
    for u in E:
        for s in (1,-1):
            v=row();v[:7]=s*u
            if not tol:v[-1]=-1.
    row()[[0,7]]=[1.,-1.]
    row()[[0,7]]=[-1.,-1.]
    row(1.)[7:11]=1.
    if cap:row(.5)[10]=1.
    for j in range(3):
        for ang in np.arange(n)*(2*np.pi/n):
            row()[[1+2*j,2+2*j,8+j]]=[np.cos(ang),np.sin(ang),-1.]
    A=np.stack(lines);b=np.array(b)
    c=np.eye(12)[10 if tol else 11]
    bounds=[(None,None)]*7+[(0,1)]*4+[(0,0 if tol else 2)]
    def fit(v):
        b[:2*len(x)]=np.stack((v,-v),axis=1).ravel()+(.05 if tol else 0.)
        result=linprog(c,A,b,bounds=bounds,method='highs')
        if result.status==2:return None
        assert result.success
        # Return a feasible coefficient vector by normalizing the outer solution.
        u=result.x[:7].copy()
        amp=np.r_[abs(u[0]),np.hypot(u[1::2],u[2::2])]
        u/=max(1,amp.sum(),2*amp[-1] if cap else 0)
        terms=np.r_[abs(u[0]),np.hypot(u[1::2],u[2::2])]
        assert terms.sum()<=1.000000001 and (not cap or terms[-1]<=.500000001)
        worst=np.max(abs(v-E@u))
        return dict(outer_objective=float(result.fun),explicit_error=float(worst),
                    amplitudes=terms.tolist(),coefficients=u.tolist())
    return fit

def study(t,x,y):
    f=model()
    b=model(cap=True)
    p=model(tol=True)
    reports=[]
    for ti,r in zip(t,y.transpose(1,0,2)):
        def fit(z):
            return dict(allowed=f(z),biseparable=b(z),least_sixth=p(z))
        reports.append(dict(t=float(ti),mean=fit(r.mean(axis=0)),rows=[fit(z) for z in r]))
    return dict(grid_error=float(np.max(abs(x-np.linspace(-np.pi/2,np.pi/2,41)))),
                times=reports)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Keep assertions enabled')
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('folder',type=Path);a.add_argument('record',type=Path)
    a.add_argument('--save',type=Path)
    opt=a.parse_args()
    t,x,y=raw(opt.folder)
    summary=audit(y,opt.record)
    print(summary,flush=True)
    s=study(t,x,y)
    print('grid error',s['grid_error'])
    print('ns feasible_err bisep_lo bisep_err sixth_lo rows_fit rows_reject_bisep')
    for r in s['times']:
        m=r['mean'];u=m['least_sixth']
        print('%3d %.6f %.6f %.6f %.6f %d %d'%(r['t'],m['allowed']['explicit_error'],
            m['biseparable']['outer_objective'],m['biseparable']['explicit_error'],
            u['outer_objective'] if u else -1.,
            sum(q['allowed']['explicit_error']<=.05 for q in r['rows']),
            sum(q['biseparable']['outer_objective']>.05 for q in r['rows'])))
    if opt.save:opt.save.write_bytes((json.dumps(dict(audit=summary,parity=s),indent=2,allow_nan=False)+'\n').encode())
