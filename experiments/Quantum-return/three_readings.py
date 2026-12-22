"""Frozen analysis of pre-existing tables from Zhu et al. (2025), CC BY 4.0.
Use python -B three_readings.py --synthetic to test the analysis on generated data.
Use python -B three_readings.py PATH_TO_FIG_FILES to score all four original HDF5s.
JSON report to stdout. See Plan.md and Methods.md. Python 3.12, NumPy, h5py.
"""
from pathlib import Path
import argparse
import hashlib
import json
import math
import numpy as np
import h5py
import survival as sv

FILES = (
    "8ef267f265bf5b46cc9e7f37c3c2465762dea2e1dd0642e1f44fea25c4c00c04",
    "018b9c1aa34f53a3974b03904ba6192b1444ae16c716d3dfe980ccfe9bd4f2e6",
    "c0dc41889ad425e0a724b522b395cff2651e01086621ed3a999a97baf69db022",
    "9fdb55c7eac8965285f55cd598fe352706cb58f7d133dfda71d6efcaab41b30d")
CASES = ((-2.5,0,2.5),(-15,-5,8.5),(0,1.8,8),(0,3.4,6.5))
TOL=.02
K=9/4


def triple(t,y,points):
    a,b,c=[float(y[list(t).index(x)]) for x in points]
    if not all(math.isfinite(q) and q>0 for q in (a,b,c)):
        return dict(valid=False,pass_wide=False,pass_nominal=False)
    r=b*b/(a*c)
    rr=r*math.exp(-4*TOL)
    return dict(valid=True,amplitudes=[a,b,c],ratio=r,
        pass_nominal=r>2,pass_wide=rr>K,worst_case_ratio=rr,
        margin_log_error=math.log(r/K)/4,
        projective_floor=max(1.,rr/K),additive_center_fraction=max(0.,1-math.sqrt(K/rr)))


def cat(t,prob,tt,aux,x):
    # Report identical analysis of a secondary series whose metadata are
    # incomplete. No inference of independence or of its measurement method.
    points=(12,20,28) if x==8 else (10,20,30)
    with np.errstate(invalid='ignore'):
        amp=np.sqrt(prob)
        z=triple(t,amp.mean(axis=0),points)
        reps=[triple(t,row,points) for row in amp]
        secondary=triple(tt,np.sqrt(aux),points)
        aux_as_amp=triple(tt,aux,points)
        pooled=triple(t,np.sqrt(prob.mean(axis=0)),points)
        leave=[triple(t,np.delete(amp,j,axis=0).mean(axis=0),points) for j in range(len(amp))]
    return dict(W=x,times=points,primary=z,by_row=reps,leave_one=leave,
        root_mean_probability=pooled,aux_probability=secondary,aux_amplitude=aux_as_amp)


def measure(t,y,e,ref):
    # The tabulated nominal angular standard deviation sets the window and
    # the scale for comparisons. The inversion uses original times and y.
    ref=float(ref)
    s=ref*math.pi/500
    mask=(t>=0)&(t*s<=.85*math.pi/2)
    t,y,e=map(lambda z:z[mask],(t,y,e))
    if not np.all(np.isfinite(y)&(y>0)) or len(t)<3:
        return dict(valid=False,n=len(t),in_range=False)
    out=dict(valid=True,times=t.tolist(),amplitudes=y.tolist(),n=len(t),
        ref_MHz=ref,window_end_scaled=s*t[-1],limits={})
    for err in (0.,.01,.02,.03,.05):
        f=sv.floor(t,y,err)
        direct,_=sv.by_triples(t,y,err)
        r=f['hi']/s
        if abs(direct/s-r)>2.e-7:
            raise ArithmeticError((r,direct/s))
        out['limits'][str(err)]=dict(ratio=r,MHz=f['hi']*500/math.pi,
            subcritical=f['subcritical'],triplet_ns=None if f['witness'] is None else
            [float(t[i]) for i in f['witness']])
    r=out['limits'][str(TOL)]['ratio']
    out['in_range']=.70<=r<=1+1e-10
    out['ref_error_log']=sv.radius(t,y,s)[0]
    if np.all(np.isfinite(e)&(e>=0)):
        out['spread']=e.tolist()
        out['spread_ratio']={}
        for z in (1,2):
            low=[math.log(v) if v>0 else -math.inf for v in y-z*e]
            out['spread_ratio'][str(z)]=sv.floor_bands(t,low,np.log(y+z*e))['hi']/s
    # A log-gain with curvature at least -0.25*s_ref^2 is a broader model.
    out['curved_gain_ratio']=sv.floor(t,y,TOL,kappa=.25*s*s)['hi']/s
    # Unknown constant and exponential gain sanity check.
    tilted=7*y*np.exp(-1.4*t/t[-1])
    out['tilt_difference']=sv.floor(t,tilted,TOL)['hi']/s-r
    if abs(out['tilt_difference'])>2.e-7:
        raise ArithmeticError('gain invariance')
    return out


def readfig(path,fig):
    fn=path/f'fig{fig}.h5'
    with fn.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=FILES[fig-1]:
            raise ValueError(fn.name+' digest mismatch')
    with h5py.File(fn,'r') as f:
        p=f['phase_1d']
        key='Omega' if fig<=2 else 'W'
        for x in CASES[fig-1]:
            d=f[f'{key}={x}']
            j=np.abs(np.asarray(p[key+'s'],float)-x).argmin()
            if abs(float(p[key+'s'][j])-x)>1e-4:raise ValueError((key,x))
            ref=float(p['delta_Es'][j])
            if fig<=2:
                t,y,e=[np.asarray(d[k],float) for k in ('ts_exp','overlaps_exp_mean','overlaps_exp_std')]
                aux=None
            else:
                t=np.asarray(d['ts'],float)
                ps=np.asarray(d['fids'],float)
                if ps.shape!=(5,len(t)):raise ValueError(ps.shape)
                with np.errstate(invalid='ignore'):
                    ys=np.sqrt(ps)
                    y,e=ys.mean(0),ys.std(0,ddof=1)
                aux=cat(t,ps,np.asarray(d['ts_tomo'],float),np.asarray(d['fids_tomo'],float),x) if fig==3 else None
            yield x,t,y,e,ref,aux


def mock(fig):
    from energy_reference import synthetic
    from cat_model import evolve
    for x in CASES[fig-1]:
        t,y,ref,_=synthetic(fig,x,1,False)
        aux=None
        if fig==3:
            raw_t=np.arange(21)*(2. if x==8 else 5.)
            rows,psi,*_=evolve(raw_t,x)
            ps=abs(rows@psi)**2
            aux=cat(raw_t,np.tile(ps,(5,1)),raw_t[::2],ps[::2],x)
        yield x,t,y,np.zeros_like(y),ref,aux


def analyze(path=None):
    E={}
    C={}
    for fig in range(1,5):
        for x,t,y,e,ref,aux in (mock(fig) if path is None else readfig(path,fig)):
            E[f'{fig}/{x}']=measure(t,y,e,ref)
            if aux:C[str(x)]=aux
    num=sum(z['in_range'] for z in E.values())
    q=E['1/0']
    balanced=q['valid'] and .90<=q['limits'][str(TOL)]['ratio']<=1+1e-10
    main=C['8']
    diagonal=main['primary']['pass_wide']
    nominal=sum(z['pass_nominal'] for z in main['by_row'])
    aux=main['aux_probability']['pass_wide']
    controls=all(C[z]['primary']['valid'] and C[z]['primary']['ratio']<2 for z in ('0','1.8'))
    report=dict(synthetic=path is None,scores=dict(
        primary_diagonal=diagonal,energy_joint=num>=9 and balanced,n_in_range=num,
        balanced=balanced,n_nominal=nominal,all_rows_nominal=nominal==5,
        auxiliary=aux,controls=controls),cat=C,energy=E)
    return report


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('data',nargs='?',type=Path)
    p.add_argument('--synthetic',action='store_true')
    a=p.parse_args()
    if a.synthetic == (a.data is not None):p.error('Choose --synthetic or a data directory')
    print(json.dumps(analyze(a.data),indent=2,allow_nan=False))
