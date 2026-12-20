"""Frozen determinant experiment, 20 December 2026. No model fitting on test data.
Python 3.11+ with NumPy, SciPy and h5py. Keep public TrapDisks.py next to it.
The analysis uses only measured displacements. Synthetic checks and model
quadrature run separately without opening any experimental recording.
"""
from pathlib import Path
import sys,argparse,hashlib,tempfile,shutil,zipfile,itertools,json
import numpy as np
from scipy.sparse import csr_matrix
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import TrapDisks as td

T=.01
C=2/3
M=8
RECORDS={'05':(336923610,'8d2cd9f526021f8aaafd7d3a858a7945'),
         '23':(361108564,'12fbc6a379a73a21e57a78ea16f93c4d')}

def words(k):
    return [''.join(map(str,x)) for x in itertools.product(range(k+1),repeat=4)]

def exact(k):
    # For scoring only. Endpoints pinned, adjacent orders sum to at most k.
    target={}
    for x,y,z in itertools.product(range(k+1),repeat=3):
        if max(x+y,y+z)<=k:
            a=(0,x,y,z,0)
            key=''.join(str(k-u-v) for u,v in zip(a,a[1:]))
            target[key]=[x,y,z]
    return target

def summary(weights):
    # T=q^k. Columns 0 and 2 at k=2 coincide with 0 and 1 at k=1.
    joint=dict(zip(words(2),map(float,weights)))
    ans={}
    for k in [1,2]:
        raw={v:joint[v if k==2 else v.replace('1','2')] for v in words(k)}
        order=sorted(raw,key=lambda v:(-raw[v],v))
        chosen=[v for v in order if raw[v]>=.5]
        truth=exact(k)
        additive={}
        if k==1:
            for i,a in enumerate(chosen):
                for b in chosen[i:]:
                    h=''.join(str(int(x)+int(y)) for x,y in zip(a,b))
                    additive.setdefault(h,[]).append([a,b])
        ans[str(k)]=dict(scores={v:raw[v] for v in order},above=chosen,
            matched=set(chosen)==set(truth),correct=sum(v in truth for v in chosen),
            min_expected=min(raw[v] for v in truth),max_other=max(raw[v] for v in raw if v not in truth),
            separable=set(order[:len(truth)])==set(truth),
            distinct_sums=len(additive),relations={v:a for v,a in additive.items() if len(a)>1})
    return ans

def intensity_operator(s,prior,w,t):
    """One update after integrating out directions. s must be sorted."""
    assert (s>0).all() and (t>0).all() and np.all(np.diff(s)>=0)
    v=w*prior[:,None]
    A=np.vstack([np.zeros((1,v.shape[1])),np.cumsum(v,axis=0)])
    B=np.vstack([np.cumsum((v/s[:,None])[::-1],axis=0)[::-1],np.zeros((1,v.shape[1]))])
    def bound(d):
        cut=np.searchsorted(s,T/d/t,side='right')
        return d*A[cut]+(T/t[:,None])*B[cut]
    return np.stack([np.maximum(0,bound(1.)-bound(C)),np.maximum(0,bound(.1)-bound(C*.1)),
                     np.broadcast_to(T*A[-1],(len(t),v.shape[1]))],axis=-1).reshape(len(t),-1)/T

def gaussian(n):
    # Conditional density of s given s<=1 for a standard complex Gaussian column.
    s=(np.arange(n)+.5)/n
    prior=s*np.exp(-s)
    prior/=prior.sum()
    w=np.ones((n,1))
    for i in range(4):
        w=intensity_operator(s,prior,w,s)
    return prior@w

def sphere(z):
    s=(abs(z)**2).sum(axis=1)
    assert np.all((s>0)&(s<=1))
    u=z[:,0].conj()*z[:,1]
    a=np.stack([2*u.real,2*u.imag,abs(z[:,0])**2-abs(z[:,1])**2],axis=-1)/s[:,None]
    assert abs((a*a).sum(1)-1).max()<1.e-11
    idx=np.argsort(s,kind='stable')
    return s[idx],a[idx]

def measured_step(s,n,w,t,m):
    # Exact pair tests, evaluated in tiles. Each path count is normalized by
    # the previous layer size and T after each edge to avoid overflow.
    out=np.empty((len(t),w.shape[1],3))
    for i in range(0,len(t),96):
        part=slice(i,i+96)
        u=(1-m[part]@n.T)*.5
        at=t[part,None]*s[None,:]
        gate=u*at<=T
        for j,test in enumerate([gate&(u>=C),gate&(u>=C*.1)&(u<=.1),gate&(u<=T)]):
            out[part,:,j]=csr_matrix(test,dtype=float)@w
    return out.reshape(len(t),-1)/(len(s)*T)

def paths(banks):
    s,n=sphere(banks[0])
    w=np.ones((len(s),1));v=w.copy()
    for cur in banks[1:]:
        t,m=sphere(cur)
        v=intensity_operator(s,np.full(len(s),1/len(s)),v,t)
        w=measured_step(s,n,w,t,m)
        s,n=t,m
    return np.stack([w.mean(0),v.mean(0)])

def sample_check():
    gen=np.random.default_rng(91283)
    banks=[]
    for _ in range(5):
        v=gen.normal(size=(7,4)).view(np.complex128)
        z=v/np.linalg.norm(v,axis=1)[:,None]*np.exp(-gen.random((7,1))*4)
        banks.append(z)
    # Independent brute enumeration of all 7^5 tuples. Direct complex determinants.
    columns=[np.stack(tup) for tup in itertools.product(*banks)]
    z=np.stack(columns)
    s=(abs(z)**2).sum(2)
    det=abs(z[:,:-1,0]*z[:,1:,1]-z[:,:-1,1]*z[:,1:,0])**2
    u=det/(s[:,:-1]*s[:,1:])
    code=np.where(u>=C,0,np.where((u>=C*.1)&(u<=.1),1,np.where(u<=T,2,-1)))
    idx=(det.max(1)<=T)&(code.min(1)>=0)
    sizes=np.bincount(code[idx]@np.array([27,9,3,1]),minlength=81)
    y=T/(s[:,:-1]*s[:,1:])
    P=np.stack([np.maximum(0,np.minimum(1,y)-C),np.maximum(0,np.minimum(.1,y)-.1*C),
                np.minimum(y,T)],axis=-1)
    theory=np.array([np.prod(P[:,np.arange(4),a],axis=1).mean() for a in itertools.product(range(3),repeat=4)])
    w,v=paths(banks)
    assert np.allclose(w*T**4,sizes/7**5,rtol=1e-11,atol=1e-15)
    assert np.allclose(v*T**4,theory,rtol=1e-11,atol=1e-15)
    assert len(exact(1))==5 and len(exact(2))==14
    x,y=gaussian(8000),gaussian(32000)
    assert np.max(abs(x-y))<1e-4
    ans=summary(y)
    assert ans['1']['matched'] and ans['1']['distinct_sums']==14
    assert not ans['2']['separable']
    return dict(gaussian=ans,max_grid_difference=float(abs(x-y).max()),brute_tuples=len(z))

def steps(obs,left,right,start,stop):
    # Two disjoint halves of a plateau. Each difference uses distinct samples.
    a=np.stack([td.segment(o,start*td.PERIOD,stop*td.PERIOD).reshape(-1,td.PERIOD)[:,left:right]
                for o in obs],axis=-1)
    assert np.isfinite(a).all() and np.min(abs(a[:,:,2]))>0
    q=a[:,:,:2]/a[:,:,2,None]
    return q[:,1::2,:]-q[:,::2,:]

def train(obs,left,right,cut):
    a=steps(obs,left,right,0,cut).reshape(-1,2)
    mu=a.mean(0)
    R=a-mu
    gram=R.T@R/len(a)
    W=np.linalg.inv(np.linalg.cholesky(gram)).T/np.sqrt(2.)
    assert np.allclose(W.T@gram@W,.5*np.eye(2))
    return mu,W

def get_banks(hdf):
    groups=list(td.raw_groups(hdf))
    assert len(groups)==4
    banks=[[[] for _ in range(5)] for _ in range(M)]
    info=[]
    for name,obs,n in groups:
        cut=n//2
        scales=[]
        for lo,hi in td.WINDOWS:
            mu,W=train(obs,lo,hi,cut)
            scales.append(dict(mean=mu.tolist(),whitener=W.tolist()))
            v=(steps(obs,lo,hi,cut,n)-mu)@W
            q=v[...,0]+1j*v[...,1]
            z=np.stack(np.split(q,2,axis=1),axis=-1)
            # Chronologically partition each validation half into eight strata.
            # Each stratum into five contiguous time blocks, one per path vertex.
            for b,part in enumerate(np.array_split(z,M,axis=0)):
                for j,r in enumerate(np.array_split(part,5,axis=0)):
                    s=(abs(r)**2).sum(-1)
                    banks[b][j].append(r[(s<=1)&(s>0)])
        info.append(dict(periods=n,train=cut,scales=scales))
    return [[np.concatenate(items) for items in b] for b in banks],info

def run(hdf):
    banks,info=get_banks(hdf)
    sizes=[[len(z) for z in b] for b in banks]
    if min(min(row) for row in sizes)<1000:raise ValueError('Too few retained columns')
    stats=[]
    for b in banks:
        stats.append(paths(b))
        print('stratum',len(stats),[len(z) for z in b],flush=True)
    a=np.stack(stats)
    obs,iso=map(summary,a.mean(0))
    leave=[summary((a[:,0].sum(0)-z)/(M-1))['1']['matched'] for z in a[:,0]]
    return dict(training=info,retained=sizes,observed=obs,isotropic=iso,
                leave_one_stratum_out=leave,blocks=a.tolist())

def analyze(directory,day):
    import h5py
    size,md5=RECORDS[day]
    archive=directory/('calibration_optical_tweezers_01-'+day+'-2015_bead_1.zip')
    assert archive.stat().st_size==size
    h=hashlib.md5()
    with archive.open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    assert h.hexdigest()==md5
    with zipfile.ZipFile(archive) as z:
        data,=[x for x in z.infolist() if x.filename.lower().endswith(('.h5','.hdf5'))
               and not x.filename.startswith(('__MACOSX/','.'))]
        assert data.file_size<2_000_000_000
        with tempfile.TemporaryFile() as tmp:
            with z.open(data) as stream:shutil.copyfileobj(stream,tmp,2**20)
            tmp.seek(0)
            with h5py.File(tmp,'r') as f:return run(f)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use assertions')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data',type=Path,default=Path('raw_local'))
    p.add_argument('--day',choices=['05','23'])
    p.add_argument('--save',type=Path)
    args=p.parse_args()
    if args.save and args.save.exists():raise FileExistsError(args.save)
    assert hashlib.sha256((ROOT/'TrapDisks.py').read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='37d4a03e13081ec2a336257a5cc70133685e2196a38f9fe50b501fbd6d34d815'
    if args.day:
        rec=analyze(args.data,args.day)
        q=rec['observed']
    else:
        rec=sample_check()
        q=rec['gaussian']
    print(json.dumps(q['1'],indent=2))
    print('k=2 separable',q['2']['separable'],q['2']['min_expected'],q['2']['max_other'])
    if args.save:args.save.write_bytes((json.dumps(rec,indent=2,allow_nan=False)+'\n').encode('ascii'))
