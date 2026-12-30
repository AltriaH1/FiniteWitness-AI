"""Independent standard-library proof of selected bounds.
Run after downloading the unmodified public archive as in microwave_order.py.
Uses rational arithmetic, not the optimizers, flint or any tabulated p-values.
"""
import sys,io,csv,hashlib,zipfile,re,math
from fractions import Fraction as R
from pathlib import Path

SRC=Path('requests_local/microwave/41467_2025_56040_MOESM2_ESM.zip')
SHA='b0c26bc72da6fea5ef713489ec50467acd95fc02c399757bd2872cb24a0dc46c'
KS=(2,3,4,5,8,10,16,20,32,64,100)
LM=[R(a,10000)for a in [625,1000,1500,2000,3000,4500,7000,12000]]
B=21
def files():
    b=SRC.read_bytes()
    assert hashlib.sha256(b).hexdigest()==SHA
    z=zipfile.ZipFile(io.BytesIO(b))
    lines=z.read('fig5a/v_temp.txt').decode('ascii').splitlines()
    T={int(a):int(R(b)*1000)for a,b in [s.split(',')for s in lines if s and s[0].isdigit()]}
    runs={}
    for f in z.namelist():
        m=re.fullmatch(r'fig5a/lifetimes [^/]*?aux([0-9]+)mV [^/]*?CC([0-9]+) [^/]*\.txt',f)
        if not m:continue
        a=z.read(f).decode('ascii').splitlines()
        assert a[0].split('\t')[2]=='Lifetime [s]'
        x=[R(line.split('\t')[2])*1000000 for line in a[1:]if line.strip()]
        t,n=T[int(m[1])],int(m[2])
        assert t not in runs and 0<=n-len(x)<=2
        runs[t]=(n,x)
    assert len(runs)==14 and sum(len(x)for n,x in runs.values())==61987
    return runs

def ebox(z):
    # Last omitted-tail ratio ≤ |z|/34, so twice first omitted suffices.
    assert isinstance(z,R)and abs(z)<=2
    a=R(1)
    for j in range(32,0,-1):a=1+z*a/j
    rad=2*abs(z)**33/math.factorial(33)
    return a-rad,a+rad
def tests(n,i,p,d):
    # d negative is upper; d positive lower.
    for h in LM:
        t=d*h
        if 1+p*(ebox(t)[1]-1)<ebox((t*i-B)/n)[0]:
            return t
    raise AssertionError((n,i,p,d))
def certificate(args,runs):
    t,delta,h,s,u,k,m,ip,iq,p,q=args
    assert k in KS and 1<=u<=1000 and s>0 and 0<q<=p<1
    cc,x=runs[t]
    # Use original printed decimals directly. Equality at raw cut on left
    # is conservatively included for an upper bound.
    i=sum(v>=u*1000-delta for v in x)
    j=sum(v>u*1000*k+delta for v in x)
    assert i<=ip and j>=iq,(t,delta,h,u,k,i,j,ip,iq)
    for n in range(len(x),cc+1):
        tests(n,ip+n-len(x),p,-1)
        tests(n,iq,q,1)
    r=p-s*s/(1-p)
    assert 0<=r<p
    if h:
        assert h in (1,100) and m>=2
        assert h*(h*k+1)**m<=(h+1)*(h*k)**m
        assert (1-p)*(1-r**m)>(1-q)*(1-r)
    else:
        assert m==0 and k*(1-p)>(1-q)*(k-(k-1)*r)
    return True

def main():
    runs=files()
    # 7th-degree exponential polynomial with positive remainder at 1,
    # raised to the 21st power. No floating-point tail estimate.
    assert R(14*3*1000*11*16,sum(R(1,math.factorial(k))for k in range(8))**21)<R(561,100000)
    cases=0
    with open('Microwave-certificates.csv','r',encoding='ascii')as f:
        for line in list(csv.reader(f))[1:]:
            t,d,h,s,u,k,m,i,j,p,q=map(int,line)
            args=t,d,h,R(s,10000),u,k,m,i,j,R(p,10**8),R(q,10**8)
            assert certificate(args,runs)
            cases+=1
    print('checked',cases,'positive lower bounds against 61987 source records')
    assert cases>0

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    main()
