"""Conditional two-bin sensitivity analysis. Standard-library Python 3.10+.
Uses Pankratov et al. (2025), DOI 10.1038/s41467-025-56040-4, Fig. 5a.
Run without -O, optionally with --fetch --save. Downloaded data stay local.
No part of the slope or threshold assumptions is treated as a calibration.
"""
from fractions import Fraction as F
from bisect import bisect_left
from pathlib import Path
from math import factorial,floor,ceil
import csv,hashlib,io,re,sys,zipfile
from urllib.request import build_opener,ProxyHandler

D=Path('requests_local/microwave')
NAME='41467_2025_56040_MOESM2_ESM.zip'
SHA='b0c26bc72da6fea5ef713489ec50467acd95fc02c399757bd2872cb24a0dc46c'
URL='https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56040-4/MediaObjects/'+NAME
b=F(138048369962,10**12)
S=F(386094517479036807499947,10**24)
N=62000
RAD=F(13014,10**6)
assert 2*N*RAD**2>=21>2*N*(RAD-F(1,10**6))**2
TINY=F(1,10**6)

def input_bytes():
    p=D/NAME
    if p.is_file():u=p.read_bytes()
    else:
        if '--fetch'not in sys.argv:raise FileNotFoundError(str(p)+' or run with --fetch')
        with build_opener(ProxyHandler({})).open(URL,timeout=120)as f:u=f.read()
        assert hashlib.sha256(u).hexdigest()==SHA
        D.mkdir(parents=True,exist_ok=True)
        with p.open('xb')as f:f.write(u)
    assert hashlib.sha256(u).hexdigest()==SHA
    return u

def samples():
    records={}
    with zipfile.ZipFile(io.BytesIO(input_bytes()))as f:
        for name in sorted(f.namelist()):
            m=re.fullmatch(r'fig5a/lifetimes [^/]*?aux(\d+)mV [^/]*?CC(\d+) [^/]*?\.txt',name)
            if not m:continue
            label,count=map(int,m.groups())
            lines=f.read(name).decode('ascii').splitlines()
            assert lines[0].split('\t')[2:5]==['Lifetime [s]','Switch Bias Current [nA]','Switch Voltage [mV]']
            keep=[];zero=early=large=0
            for s in lines[1:]:
                if not s.strip():continue
                row=s.split('\t');ticks=F(row[2])*102400
                assert len(row)==7 and ticks>=0 and abs(ticks-round(ticks))<F(1,10**6)
                v=1000*F(row[4])-200
                if ticks==0:
                    zero+=1;large+=v>25
                elif round(ticks)<6:early+=1
                else:keep.append(v)
            missing=count-len(keep)-zero-early
            assert 0<=missing<=2 and label not in records
            records[label]=(count,missing,zero,early,large,sorted(keep))
    assert len(records)==14
    assert [sum(r[k]for r in records.values())for k in range(5)]==[N,13,786,323,9]
    return records

def pole(d,A,upper):
    # 1-exp(-d/A), rational upper or lower Taylor bounds. d/A<1.
    x=d/A
    assert 0<x<1
    return sum((-1)**(n+1)*x**n/factorial(n)for n in range(1,12 if upper else 13))

def bounds(l,h,tol,E=None):
    l,h,tol=map(F,[l,h,tol])
    if E is None:
        # At T the nominal change since T-3 is <=3h and since T-6 is >=6l.
        upper,lower=3*h,6*l
    else:
        # One-pole, A in [150,200], |terminal error|<=E. The mark cut for
        # m steps is (A+error)*(1-exp(-m*s/A)), with s in [l,h].
        upper=200*pole(3*h,200,True)+E*pole(3*h,150,True)
        lower=(150-E)*pole(6*l,150,False)
    return upper+tol+TINY,lower-tol-TINY

def count(z,kl,kh):
    # Printed delta below kl commands at least b when also below kh.
    # In [kl,kh) it commands one. Every other slot contributes zero.
    i=bisect_left(z,min(kl,kh));j=bisect_left(z,kh)
    return i,j-i

def fmt(x,d=10):
    k=10**d
    j=floor(abs(x)*k)
    return ('-' if x<0 else '')+str(j//k)+'.'+str(j%k).zfill(d)

def test(z,label,l,h,tol,E=None):
    left,right=bounds(l,h,tol,E)
    i,j=count(z,left,right)
    mean=(i*b+j)/N
    a=max(F(0),mean-S)
    logcost=2*N*a*a
    spare=max(0,ceil(N*(mean-S-RAD)))
    assert spare==0 or 2*(N*a-(spare-1))**2>N*21
    return [label,str(l),str(h),str(tol),''if E is None else E,
            fmt(left,9),fmt(right,9),i,j,fmt(mean,9),fmt(mean-S,9),fmt(logcost,5),spare]

def emit(name,header,rows):
    s=io.StringIO()
    w=csv.writer(s,lineterminator='\n')
    w.writerow(header.split())
    w.writerows(rows)
    Path(name).write_bytes(s.getvalue().encode('ascii'))

def main():
    if not __debug__:raise RuntimeError('Run without -O')
    rec=samples()
    z=sorted(y for t in rec.values()for y in t[-1])
    runs=[]
    for a,(n,missing,zero,early,out,y)in sorted(rec.items()):
        i,j=count(y,*bounds('2.6','3.0','.5'))
        runs.append([a,n,missing,zero,early,out,len(y),i,j])
    assert len(z)==60878
    table=[]
    for params in [
        ('example','2.6','3.0','.5'),('wide','2.5','3.1','.5'),
        ('local','2.8','2.8','0'),('offset','2.8','2.8','.5'),
        ('step','2.5','3.1','0'),('tight','2.7','2.9','.5'),
        ('pole6','2.75','2.85','.25',6),('pole9','2.75','2.85','.25',9),
        ('pole6wide','2.75','2.85','.5',6)]:
        row=test(z,*params)
        print(*row);table.append(row)
    assert table[0][7:9]==[sum(row[k]for row in runs)for k in (7,8)]==[35135,20184]
    assert table[0][-1]==290 and table[1][-1]==0
    if '--save'in sys.argv:
        cols='case l h tol E upper_first_uV lower_second_uV count_b count_one score excess hoeffding_exponent min_edits'
        emit('Memory-voltage.csv',cols,table)
        emit('Memory-runs.csv','aux_mV nominal missing zero short high_zero retained count_b count_one',runs)
        surf=[test(z,'range',F(28,10)-F(j,100),F(28,10)+F(j,100),F(k,100))
              for j in range(0,41,2) for k in range(0,101,5)]
        emit('Memory-surface.csv',cols,surf)
        bins=[(i,*(count(z,F(i,2),F(i+1,2))[1:]))for i in range(48)]
        assert sum(r[1]for r in bins)==len(z)
        emit('Memory-hist.csv','half_microvolt_index count',bins)
if __name__=='__main__':main()
