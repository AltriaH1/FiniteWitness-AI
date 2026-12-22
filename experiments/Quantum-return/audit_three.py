"""Independent numerical checks for Zhu et al., Zenodo 14058873.
Uses direct HDF5 inputs. No imports from the precommitted score program.
Rational inequalities certify the main and post hoc comparisons for stored
binary values. A separate high-precision calculation checks energy floors.
"""
from pathlib import Path
from math import isqrt,factorial
from fractions import Fraction as Q
import h5py, json, itertools, argparse, hashlib, decimal
from decimal import Decimal as D
PI=D('3.141592653589793238462643383279502884197169399375105820974944592307816406')
decimal.getcontext().prec=58


def sqrtI(x,p=120):
    d=2**p
    k=isqrt(x.numerator*d*d//x.denominator)
    assert k*k*x.denominator <= x.numerator*d*d < (k+1)**2*x.denominator
    return Q(k,d), Q(k+1,d)


def expI(t):
    assert 0<=t<=Q(1,2)
    a=sum(t**j/factorial(j) for j in range(31))
    return a,a+2*t**31/factorial(31)


def ratio_certificate(rows):
    # Arithmetic mean of amplitudes, with row index first.
    def means(v):
        return [sum(u)/len(v) for u in zip(*[sqrtI(q) for q in v])]
    a,b,c=[means(v) for v in zip(*rows)]
    lo,hi=b[0]**2/a[1]/c[1],b[1]**2/a[0]/c[0]
    assert hi-lo<Q(1,10**30)
    limit=Q(9,4)*expI(Q(8,100))[1]
    return dict(ratio=float(lo),above_nominal=lo>2,above_wide=lo>limit,
        lower_after_error=float(lo/expI(Q(8,100))[1]))


def npt_certificate(rows):
    # Average *probabilities*. The physical extension was derived after
    # reading the frozen test outcomes. Model-based and exploratory.
    a,b,c=[sum(v)/len(v) for v in zip(*rows)]
    e=expI(Q(4,100))[1]
    center=b/e
    geo=sqrtI(a*c)[1]*e
    floor=Q(5,8)+Q(3,8)*geo
    slack=center-floor
    with decimal.localcontext() as ctx:
        # Ideal error radius, given A=sqrt(a*c), root t=e^(2 delta)
        # of 3 A t^2 + 5 t - 8 b = 0.
        dec=lambda x:D(x.numerator)/D(x.denominator)
        root=16*dec(b)/(5+(25+96*dec(b)*dec(a*c).sqrt()).sqrt())
        delta=root.ln()/2
    return dict(probabilities=list(map(float,(a,b,c))),low_center=float(center),
        high_geometric=float(geo),high_limit=float(floor),margin=float(slack),
        violation=slack>0,log_amplitude_radius=float(delta),
        min_efficiency_plus_offset_ceiling=float(1+Q(8,5)*slack))


def coherence(data):
    fn=data/'fig3.h5'
    assert hashlib.sha256(fn.read_bytes()).hexdigest()=='c0dc41889ad425e0a724b522b395cff2651e01086621ed3a999a97baf69db022'
    with h5py.File(fn,'r') as f:
        g=f['W=8']
        ids=[6,10,14]
        assert list(g['ts'][ids])==[12,20,28]
        raw=[[Q(float(x)) for x in r] for r in g['fids'][:,ids]]
        assert len(raw)==5
        assert list(g['ts_tomo'][[3,5,7]])==[12,20,28]
        aux=[[Q(float(x)) for x in g['fids_tomo'][[3,5,7]]]]
    def audit(rs):
        return dict(frozen=ratio_certificate(rs),exploratory=npt_certificate(rs))
    return dict(all=audit(raw),rows=[audit([v]) for v in raw],
                leave=[audit(raw[:i]+raw[i+1:]) for i in range(len(raw))],aux=audit(aux))


def logcos(z):
    a=abs(z)
    assert a<=D('1.54')
    q=D(1)
    b=D(1)
    for k in range(1,42):
        q=-q*a*a/(2*k*(2*k-1))
        b+=q
    return b.ln()


def floor(t,y,ref):
    # Reject levels by comparing intersections of the allowed slopes
    # of supporting lines at each lower endpoint. Only Decimal arithmetic.
    s=ref*PI/500
    r=D('.02')
    a=[v.ln() for v in y]
    def ok(factor):
        data=[p-logcos(u*factor*s) for u,p in zip(t,a)]
        for j in range(1,len(t)-1):
            left=max((data[j]-data[i]-2*r)/(t[j]-t[i]) for i in range(j))
            right=min((data[k]-data[j]+2*r)/(t[k]-t[j]) for k in range(j+1,len(t)))
            if left>right:return False
        return True
    assert ok(1) and not ok(0)
    x,z=D(0),D(1)
    for _ in range(86):
        b=(x+z)/2
        if ok(b):z=b
        else:x=b
    return str(z)


def floors(data,report):
    results={}
    get=lambda v:D.from_float(float(v))
    # Use an explicit independent set of windows and the original grids.
    for fig,groups in enumerate((((-2.5,30),(0,30),(2.5,30)),((-15,2),(-5,2),(8.5,1.5)),
            ((0,45),(1.8,30),(8,8)),((0,30),(3.4,30),(6.5,30))),1):
        with h5py.File(data/f'fig{fig}.h5','r') as f:
            for v,tmax in groups:
                name=f'{fig}/{v}'
                prefix='W' if fig>2 else 'Omega'
                g=f[f'{prefix}={v}']
                t=[get(x) for x in g['ts' if fig>2 else 'ts_exp'] if x<=tmax]
                if fig>2:
                    y=[sum(get(d).sqrt() for d in g['fids'][:,i])/5 for i in range(len(t))]
                else:
                    y=[get(d) for d in g['overlaps_exp_mean'][:len(t)]]
                p=f['phase_1d']
                chosen,=[get(m) for x,m in zip(p[prefix+'s'],p['delta_Es']) if abs(get(x)-get(v))<D('0.0001')]
                ans=floor(t,y,chosen)
                old=report['energy'][name]['limits']['0.02']['ratio']
                assert abs(float(ans)-old)<2e-11
                results[name]=ans
    return results


def main(data,report):
    if not __debug__:raise RuntimeError('Assertions required')
    r=json.loads(report.read_bytes())
    a=coherence(data)
    assert abs(a['all']['frozen']['ratio']-r['cat']['8']['primary']['ratio'])<5e-14
    b=floors(data,r)
    assert sum(D('.70')<=D(x)<=1 for x in b.values())==10
    return dict(coherence=a,energy_fractions=b,max_difference=max(abs(float(v)-
        r['energy'][k]['limits']['0.02']['ratio']) for k,v in b.items()))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('score',type=Path)
    args=parser.parse_args()
    print(json.dumps(main(args.directory,args.score),indent=2))
