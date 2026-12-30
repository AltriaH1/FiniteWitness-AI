"""A conditional random-order test on the public JJ data by Pankratov et al.
Requires NumPy and SciPy. Read-only access to the source ZIP, no extraction.
Everything is computed from published rows. Use --fetch for a new directory.
"""
import sys,hashlib
from pathlib import Path
import io,zipfile,re
import numpy as np
from scipy.stats import rankdata

SOURCE='41467_2025_56040_MOESM2_ESM.zip'
URL='https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56040-4/MediaObjects/'+SOURCE
SHA='b0c26bc72da6fea5ef713489ec50467acd95fc02c399757bd2872cb24a0dc46c'
def datafile():
    path=Path('requests_local/microwave')/SOURCE
    if path.is_file():b=path.read_bytes()
    else:
        if '--fetch' not in sys.argv:raise FileNotFoundError('place source at '+str(path)+' or use --fetch')
        import requests
        with requests.Session() as u:
            u.trust_env=False
            r=u.get(URL,timeout=(12,90))
            r.raise_for_status()
            b=r.content
        assert hashlib.sha256(b).hexdigest()==SHA
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.open('xb')as fp:fp.write(b)
    assert hashlib.sha256(b).hexdigest()==SHA
    return zipfile.ZipFile(io.BytesIO(b))
zin=datafile()

def read(k):
 return zin.read(k).decode('latin-1').strip()
vs=sorted((int(re.search('aux([0-9]+)mV',n)[1]),n)for n in zin.namelist()if n.startswith('fig5a/lifetimes '))


def cols(n):
    x=read(n).replace('\r','')
    a=np.loadtxt(io.StringIO(x),skiprows=1)
    return a
temps={int(i):round(1000*float(k))for i,k in [l.split(',')for l in read('fig5a/v_temp.txt').replace('\r','').split('\n')[1:]]}
rates=np.loadtxt(io.StringIO(read('fig5b/sw_rate_T.csv')),delimiter=',',skiprows=1)
def series():
    for (v,n),(_,tm,freq) in zip(vs,rates):
        temp=temps[v]
        assert temp==tm
        a=cols(n)
        yield temp,a,freq

def stats(t,x,reps):
    n=len(x)
    u=np.rint(2*rankdata(x)-n-1).astype(np.int64)
    assert len(u)<=5000 and u.sum()==0
    ss=u@u
    cor=u[1:]@u[:-1]
    ks=np.abs(u.cumsum()).max()
    test=abs(int(cor)*(n-1)+int(ss))
    rng=np.random.default_rng([261230,t])
    ec=ek=0
    for j in range(0,reps,100):
        v=rng.permuted(np.broadcast_to(u,(min(100,reps-j),n)),axis=1)
        cv=(v[:,1:]*v[:,:-1]).sum(axis=1)
        kv=np.abs(v.cumsum(axis=1)).max(axis=1)
        ec+=int(np.count_nonzero(np.abs(cv*(n-1)+ss)>=test))
        ek+=int(np.count_nonzero(kv>=ks))
    return [int(ss),int(cor),int(ks),cor/ss,ks/np.sqrt(ss),ec,ek,(ec+1)/(reps+1),(ek+1)/(reps+1)]

def records():
    assert len(vs)==len(temps)==len(rates)==14
    b=9999
    out=['T_mK n live_mean_s printed_Hz live_Hz wall_Hz elapsed_s overhead_s CV S_half S_one S_ratio SS lag cross corr bridge e_corr e_change p_corr p_change'.split()]
    for t,a,f in series():
        x=a[:,2]
        clock=a[:,5]
        n=len(x)
        assert np.isfinite(x).all()and (x>=0).all()and (np.diff(clock,prepend=0)>=x).all()
        m=x.mean()
        p=np.mean(x>m/2)
        q=np.mean(x>m)
        s=stats(t,x,b)
        out.append([t,n,m,f,1/m,n/clock[-1],clock[-1],(clock[-1]-sum(x))/n,x.std()/m,p,q,q/p**2,*s])
        print(t,n,'rho %.6f'%s[3],'change %.4f'%s[4],s[-4:],'R %.4f'%(q/p**2),flush=True)
    print('total',sum(r[1]for r in out[1:]))
    return out

def save(name,rows):
    import csv
    buf=io.StringIO()
    csv.writer(buf,lineterminator='\n').writerows(rows)
    b=buf.getvalue().encode('utf-8')
    if '--save'in sys.argv:
        out=Path(name)
        if out.exists():assert out.read_bytes()==b
        else:
            with out.open('xb')as fp:fp.write(b)
    print(name,hashlib.sha256(b).hexdigest())

if __name__=='__main__':
    if not __debug__:raise RuntimeError('do not disable assertions')
    save('Microwave-order.csv',records())
