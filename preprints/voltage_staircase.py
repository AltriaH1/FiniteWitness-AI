"""Integer tests of the fine staircase in fig5a switch voltages.
Run first: python memory_voltage.py --fetch
Only Python standard library modules are needed.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from math import floor,ceil
import sys,io,zipfile,csv,hashlib
Q=F(100000,2**30)
S=F('135.316436767578125')
T=F(1,10**8)
Z=2**16
FILE=Path('requests_local/microwave/41467_2025_56040_MOESM2_ESM.zip')
DIGEST='b0c26bc72da6fea5ef713489ec50467acd95fc02c399757bd2872cb24a0dc46c'
def source():
    assert hashlib.sha256(FILE.read_bytes()).hexdigest()==DIGEST
    out={}
    with zipfile.ZipFile(FILE)as data:
        for f in data.namelist():
            if f.startswith('fig5a/lifetimes ')and f.endswith('.txt'):
                label=int(f.split('aux')[1].split('mV')[0])
                assert label not in out
                rows=csv.DictReader(io.StringIO(data.read(f).decode('ascii')),delimiter='\t')
                a=[]
                for r in rows:
                    t=F(r['Lifetime [s]'])*102400
                    assert abs(t-round(t))<F(1,1000000)
                    a.append((round(t),F(r['Switch Voltage [mV]'])*1000/Q))
                out[label]=a
    assert len(out)==14 and sum(map(len,out.values()))==61987
    return out

def limits(z):
    # Extremes of (y2-y1 +/- 1)/(x2-x1), all arithmetic integral.
    low,p=0,1
    hi,q=1000,1
    for i,(x,y)in enumerate(z):
        for u,v in z[i+1:]:
            a=u-x; b=v-y
            if a<=0:return None,None
            if (b-1)*p>low*a:low,p=b-1,a
            if (b+1)*q<hi*a:hi,q=b+1,a
    return F(low,p),F(hi,q)

def phase(z,k):
    w={round(v*k)%k for v in z}
    err=max(abs(v-F(round(v*k),k))for v in z)
    passed=len(w)==1 and err<=T
    return len(w),min(w),err,passed

@lru_cache(None)
def test(z):
    n,h,e,ok=phase(z,4096)
    n2,h2,e2,ok2=phase(z,16384)
    y=[round(v-z[0])for v in z]
    x=[round(a/S)for a in y]
    r=[a-S*j for j,a in zip(x,y)]
    width=max(r)-min(r)
    low,hi=limits(list(zip(x,y)))
    if low is not None:
        assert (low<S<hi)==(width<1)
        for s in (low,hi):
            det=[a-s*j for j,a in zip(x,y)]
            assert max(det)-min(det)>=1
            if low<=hi:assert max(det)-min(det)==1
    return [n,h,str(e),int(ok),int(ok2),h2,max(x),min(r),max(r),width,int(width<1),low,hi]

def analyze():
    runs=source()
    rows=[]
    for crop in [6,0]:
        lower=0;upper=1000;allok=True
        for a,rec in sorted(runs.items()):
            raw=[v for t,v in rec if t>=crop]
            z=tuple(sorted(set(raw)))
            r=test(z)
            n,h,e,p,p2,h2,x,v0,v1,d,b,l,u=r
            pilot=int(a in (0,12))
            if crop==6 or not (p and b):
                print(crop,a,len(raw),len(z),'phase',p,h,n,p2,'step',b,float(d),l,u,flush=True)
            allok&=bool(p and b)
            if l is None:lower,upper=1000,0
            else:lower,upper=max(lower,l),min(upper,u)
            rows.append([crop,a,pilot,len(raw),len(z),z[0]]+r)
        print('common',crop,lower,upper,float(lower),float(upper),
              'mesh',floor(Z*lower)+1,ceil(Z*upper)-1,'predicted',S*Z,'pass',
              allok and floor(Z*lower)+1==ceil(Z*upper)-1==S*Z,flush=True)
    if '--save'in sys.argv:
        s=io.StringIO()
        w=csv.writer(s,lineterminator='\n')
        w.writerow('cut aux pilot records levels first_q phases residue_4096 max_err_q phase_pass alt_pass residue_16384 max_code min_res max_res range_q step_pass low high'.split())
        w.writerows(rows)
        Path('Voltage-staircase.csv').write_bytes(s.getvalue().encode('ascii'))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    analyze()
