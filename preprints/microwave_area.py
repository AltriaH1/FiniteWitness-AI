"""Line-shape-free process bounds. Python standard library only.
Read the original source archive and discrepancy certificates. Independent
of the spectral fits, time-order tests, and numerical optimizers.
"""
from microwave_proof import files,R,sys,csv,math
from microwave_cdf_proof import main as audit,exp_bounds
from pathlib import Path
from hashlib import sha256

CLIPS=[R(5,4),R(5,2),5,10,20,25,40,80,160,320,640,1280,2560]
TOLS=[0,20,250,1000,3000,5000,10000,20000,40000]

def limits(T,n,d):
    # T is measured in seconds. d is a simultaneous lower bound on the
    # sup-norm discrepancy for every exponential rate, truncated at 1/10.
    d=min(d,R(1,10))
    margin=2*d*d-R(13,n)
    factor=(1+exp_bounds(8*d)[1])/2
    def necessary(b):
        return max(R(0),min(T-R(1,b),margin/(b*factor)))
    return max((necessary(b),b)for b in CLIPS)

def record(name,rows):
    assert all(len(r)==len(rows[0])for r in rows)
    assert all(','not in str(s)for r in rows for s in r)
    p=Path(name)
    b=('\n'.join(','.join(map(str,r))for r in rows)+'\n').encode('ascii')
    if '--save'in sys.argv:
        if p.exists():assert p.read_bytes()==b
        else:
            with p.open('xb')as f:f.write(b)
    print(name,len(rows)-1,sha256(b).hexdigest())

def main():
    audit()
    tab={}
    h=sum(R(1,math.factorial(i))for i in range(8))
    err=R(2*14*3*len(CLIPS),h**13)
    assert err<R(25,10000)
    print('process and spread budgets',float(err),float(err+R(14*3*1000*11*16,h**21)))
    with open('Microwave-discrepancy.csv','r',encoding='ascii')as f:
        for row in list(csv.reader(f))[1:]:
            t,n,N,d,v,i,j,r=map(int,row)
            tab[t,N,d]=R(v,10000)
    rows=['T_mK n delta_us mean_us_min D_1e4 clip_x4 area_ns_min'.split()]
    combined=[['T_mK']+['d%dus'%d for d in TOLS]]
    for t,(cc,x)in sorted(files().items()):
        res=[t]
        for d in TOLS:
            L=sum(max(R(0),v-d)for v in x)
            weakest=[]
            for N in range(len(x),cc+1):
                E=tab.get((t,N,d),R(0))
                lower,clip=limits(L/(10**6*N),N,E)
                value=math.floor(10**9*lower)
                weakest.append(value)
                rows.append([t,N,d,math.floor(L/N),int(E*10000),int(clip*4),value])
            res.append(min(weakest))
        print(*res,flush=True)
        combined.append(res)
    record('Microwave-area.csv',rows)
    record('Microwave-summary.csv',combined)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    main()
