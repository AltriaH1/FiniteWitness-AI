"""Does the KIC 3858884 harmonic anomaly survive in TESS?
Default uses synthetic cadences and no data access. Reproduction needs
Kepler-lock.zip extracted in this directory and TESS-plan.md from GitHub.
"""
from pathlib import Path
from astropy.io import fits
from scipy.linalg import lstsq
import hashlib, argparse, json, requests, numpy as np, io
HOME=Path(__file__).resolve().parent
TIC=138303452
LOCK='560c8b720d134e5569483941d8e8937b76e130b5fda626a1932c9f446cc173e5'
# sector, object size and MAST AWS ETag prior to accessing the data
PRODUCTS={
  41:(411840,'2788a6d4c997aa2dd5d2622fdd6f7f42'),
  54:(408960,'5cc0952628f02c80c0a370f608b394a8'),
  55:(420480,'21772c9d9e3fd0ebf032a958a72dee21'),
  74:(1183680,'ed37c391570200c883514c639453e2e7'),
  81:(1180800,'47e4261e341491cdb7d59e12bc7be533'),
}
GROUPS={'all':list(PRODUCTS),'early':[41,54,55],'late':[74,81]}
kepler_R=2.3249208336715625
kepler_angle=-.19379358922498116
def sha(b):return hashlib.sha256(b).hexdigest()

def clocks():
    raw=(HOME/'Kepler-lock.json').read_bytes()
    assert sha(raw)==LOCK
    name='results/385_multitone.json'
    lines=(HOME/name).read_bytes()
    assert sha(lines)==json.loads(raw)['files'][name]
    f={int(k):v for k,v in json.loads(lines)['main']['tones'].items()}
    assert len(f)==45 and f[7]==f[1]+f[2] and f[27]==2*f[1] and f[28]==2*f[2]
    return f

def acquire(sector):
    folder=HOME/'tess_archive'
    folder.mkdir(exist_ok=True)
    tag=f's{sector:04d}'
    name=f'hlsp_tess-spoc_tess_phot_{TIC:016d}-{tag}_tess_v1_lc.fits'
    source=f'https://stpubdata.s3.amazonaws.com/mast/hlsp/tess-spoc/{tag}/target/0000/0001/3830/3452/'+name
    path=folder/name
    n,etag=PRODUCTS[sector]
    if path.is_file():b=path.read_bytes()
    else:
        with requests.Session() as q:
            q.trust_env=False
            for _ in range(4):
                try:
                    r=q.get(source,timeout=(18,65))
                    r.raise_for_status()
                    assert r.headers['ETag'].strip('"')==etag
                    b=r.content
                    break
                except requests.RequestException:
                    if _==3:raise
    assert len(b)==n and hashlib.md5(b,usedforsecurity=False).hexdigest()==etag
    if not path.exists():path.write_bytes(b)
    return b,dict(source=source,sha256=sha(b),nbytes=len(b),sector=sector)
def light(sec,b,field):
    with fits.open(io.BytesIO(b)) as h:
        a,w=h[0].header,h[1].header
        assert int(a.get('TICID',w.get('TICID',-1)))==TIC and int(a.get('SECTOR',w.get('SECTOR',-1)))==sec
        assert str(w['TIMESYS']).upper()=='TDB'
        offset=(w['BJDREFI']-2454833)+w.get('BJDREFF',0)
        assert abs(offset-2167)<1.e-5
        d=h[1].data
        t=np.array(d['TIME'],float)+offset
        y=np.array(d[field],float)
        ok=(d['QUALITY']==0)&np.isfinite(t)&np.isfinite(y)&(y>0.)
        meta={k:w.get(k,a.get(k)) for k in ('TIMEDEL','CROWDSAP','FLFRCSAP','CAMERA','CCD','TESSMAG')}
        meta.update(rows=len(t),usable=int(ok.sum()))
    return t[ok],y[ok],meta
def step(sec):return (600. if sec<60 else 200.)/86400.
def outside(t):
    good=np.ones(len(t),bool)
    for center,width in ((180.83270,.80),(174.87819,.95)):
        dt=(t-center)/25.951931
        good&=abs(dt-np.rint(dt))*25.951931>width
    return good
def design(t,sec,freq):
    nu=np.array(list(freq.values()))
    r=np.exp(2j*np.pi*(t[:,None]-500.)*nu)*np.sinc(nu*step(sec))
    return np.column_stack((r.real,-r.imag))
def block(t,y,sec,freq):
    ix=outside(t)
    t=t[ix];y=y[ix]
    assert np.all(np.diff(t)>0.) and len(t)>500
    A=np.column_stack((design(t,sec,freq),1.e6*(y/np.median(y)-1.)))
    labels=np.floor((t-t.min())/2.2).astype(int)
    for k in np.unique(labels):
        loc=(labels==k)
        if loc.sum()<5:
            A[loc]=0
            continue
        u=t[loc]-np.mean(t[loc])
        Q=np.linalg.qr(np.vander(u,4))[0]
        A[loc]-=Q@(Q.T@A[loc])
    return A*np.sqrt(step(sec)*144.),len(t)

def summary(stack,freq):
    M=np.vstack(stack)
    X,y=M[:,:-1],M[:,-1]
    a,_,rank,s=lstsq(X,y,lapack_driver='gelsd')
    assert rank==X.shape[1]
    n=len(freq);z=dict(zip(freq,a[:n]+1j*a[n:]))
    C,A,B=[z[j] for j in [7,27,28]]
    u,v,w=abs(C),abs(A),abs(B)
    theta=np.angle(C*C/(A*B))
    R=u/(2*np.sqrt(v*w))
    def root(l,r,flag):
        for _ in range(60):
            q=(l+r)*.5
            if flag(q):l=q
            else:r=q
        return l
    low=root(0.,u,lambda x:u-x>2.00032*np.sqrt((v+x)*(w+x)))
    high=root(0.,min(v,w),lambda x:u+x<27*np.sqrt((v-x)*(w-x)))
    angle_dist=abs(np.angle(np.exp(1j*(theta-kepler_angle))))
    return dict(ppm=[u,v,w],z_ppm={j:[b.real,b.imag] for j,b in z.items()},
            R=R,angle=theta,angle_distance=angle_dist,distance_ppm=[low,high],
            condition=s[0]/s[-1],weighted_residual=np.linalg.norm(y-X@a))
def fit(data,f):
    vv={k:block(t,y,k,f) for k,(t,y) in data.items()}
    parts={}
    for name,secs in GROUPS.items():
        v=summary([vv[s][0] for s in secs],f)
        parts[name]=v
        v['n']=sum(vv[s][1] for s in secs)
        print(name,v['n'],'S H1 H2',np.round(v['ppm'],2),'R, theta',np.round([v['R'],v['angle']],5),
              'distances',np.round(v['distance_ppm'],2),'condition %.1f'%v['condition'],flush=True)
    # All three predictions are fixed. The first two are nested.
    both=bool(min(parts['all']['distance_ppm'])>90. and
              min(min(parts[k]['distance_ppm']) for k in ['early','late'])>0.)
    transfer=bool(both and abs(np.log(parts['all']['R']/kepler_R))<np.log(1.30) and
                  parts['all']['angle_distance']<.50 and
                  max(parts[k]['angle_distance'] for k in ['early','late'])<.85)
    signs=bool(all(parts[k]['angle']<0. for k in GROUPS))
    print('two margins / complex transfer / negative phase',both,transfer,signs)
    return dict(groups=parts,margins=both,complex_transfer=transfer,negative=signs)

def synthetic():
    f=clocks()
    # Five artificial uniform sectors with midsector interruptions.
    rng=np.random.default_rng(9832)
    v=rng.standard_normal(2*len(f))*235
    w=v[:len(f)]+1j*v[len(f):]
    for k,x in [(1,10000),(2,9000),(7,1140*np.exp(-.1j)),(27,260),(28,240)]:w[list(f).index(k)]=x
    data={}
    for sec,start in zip(PRODUCTS,[4560.,4910.,4937.,5455.,5657.]):
        t=np.arange(start,start+26.5,step(sec))
        t=t[abs(t-start-13.3)>.65]
        y=1.+design(t,sec,f)@np.r_[w.real,w.imag]*1.e-6
        y/=np.median(y[outside(t)])
        data[sec]=(t,y)
    r=fit(data,f)
    assert r['complex_transfer'] and r['negative']
    for a in r['groups'].values():
        assert abs(a['R']-1140/2/np.sqrt(260*240))<.008 and abs(a['angle']+.2)<.008
    print('Synthetic only. No TESS light curves accessed.')

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--receipt',type=Path)
    args=p.parse_args()
    if args.receipt is None:return synthetic()
    digest=sha(Path(__file__).read_bytes())
    receipt=args.receipt.read_text('utf8')
    assert ('tess385.py-SHA256 '+digest) in receipt and LOCK in receipt
    files={};info={};f=clocks()
    for sec in PRODUCTS:
        files[sec],info[sec]=acquire(sec)
    ans=dict(program=digest,products=info)
    for field in ['SAP_FLUX','PDCSAP_FLUX']:
        print(field,flush=True)
        data={};metadata={}
        for sec,b in files.items():
            t,y,metadata[sec]=light(sec,b,field)
            data[sec]=(t,y)
        ans[field]=dict(metadata=metadata,**fit(data,f))
        (HOME/'results'/'385_TESS.json').write_text(json.dumps(ans,indent=2,allow_nan=False)+'\n','utf8')
if __name__=='__main__':main()
