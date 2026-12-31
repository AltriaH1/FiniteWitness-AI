"""Pair the two raw frames of a shot, find sites from initial images only.
The optional nominal readout is kept for comparison. Analyze all paired
identifiers, including numbers beyond the loop limits in the example code.
No call to any script in the public deposit.
"""
from kz_camera import *
from scipy.ndimage import maximum_filter,uniform_filter


def image(b):
    assert len(b)<500000
    a=np.loadtxt(io.BytesIO(b),delimiter=',',dtype=np.int32)
    assert a.ndim==2 and 0<=a.min()<=a.max()<65536
    return a.astype('uint16')


def centers(avg,cfg):
    # A vertical ordering of distinct fluorescence maxima, not a fit to
    # post-evolution outcomes. Spatial agreement is checked up to translation.
    L=cfg['L']
    sm=uniform_filter(avg.astype(float),size=3,mode='nearest')
    candidate=(sm==maximum_filter(sm,size=7,mode='nearest'))
    y,x=np.nonzero(candidate)
    top=np.argsort(-sm[y,x],kind='stable')[:L]
    p=np.array(sorted(zip(y[top],x[top])))
    assert p.shape==(L,2)
    bx,by=positions(cfg)
    nominal=np.stack((by[0,:L],bx[0,:L]),axis=1)
    residual=p-nominal
    shift=np.median(residual,axis=0)
    spread=float(abs(residual-shift).max())
    ok=bool((p.min()>=4) and (p+4<np.array(avg.shape)).all()
            and abs(shift).max()<=12 and spread<=2.5
            and np.all(np.diff(p[:,0])>=6) and np.all(np.diff(p[:,0])<=13))
    return p,nominal,shift,spread,ok


def signals(img,p):
    a,b=np.indices((9,9))-4
    v=img[:,p[:,0,None,None]+a,p[:,1,None,None]+b].astype(np.int32)
    ring=(np.maximum(abs(a),abs(b))==4)
    rim=np.median(v[:,:,ring],axis=2)
    raw=v[:,:,3:6,3:6].sum(axis=(2,3))
    net=raw/9-rim
    wide=v[:,:,2:7,2:7].mean(axis=(2,3))-rim
    corner=v[:,:,0,0].astype(float)-rim
    return np.stack((raw,net,wide,corner),axis=-1)


def readout(cfg,ids,get):
    def raw(tag):
        frames=[];checks=[]
        for j in ids:
            b=get(cfg['run']+'/'+str(j)+tag)
            frames.append(image(b))
            checks.append(hashlib.sha256(b).hexdigest())
        return np.stack(frames),np.array(checks)
    a,ha=raw(BEFORE)
    p,nominal,shift,spread,ok=centers(a.mean(0),cfg)
    # Safe fallback only to compute flow diagnostics when geometry fails.
    if not ok:p=nominal
    before=signals(a,p)
    ref=np.median(before[:,:,1],axis=0)
    ok=bool(ok and np.min(ref)>=200)
    nominal_before=signals(a,nominal)[:,:,0]
    shape=a.shape
    del a
    b,hb=raw(AFTER)
    assert b.shape==shape
    return dict(spec=np.array(json.dumps(cfg,sort_keys=True)),ids=ids,
                p=p,nominal=nominal,shift=shift,spread=np.array(spread),ok=np.array(ok),
                ref=ref,obs=np.stack([before,signals(b,p)],axis=1),
                old=np.stack([nominal_before,signals(b,nominal)[:,:,0]],axis=1),
                hashes=np.stack([ha,hb],axis=1))


def run(cfg,ids,get,out):
    r=readout(cfg,ids,get)
    file=Path(out)/str(cfg['L'])/filename(cfg)
    file.parent.mkdir(parents=True,exist_ok=True)
    if file.exists():
        with np.load(file,allow_pickle=False)as chk:
            assert all(np.array_equal(val,chk[key]) for key,val in r.items())
    else:
        with file.open('xb')as fp:np.savez(fp,**r)
    print(file.name,len(ids),r['shift'],r['spread'],bool(r['ok']),flush=True)


def extract(archive,out,L=15):
    assert L in (15,23,31)
    with open(archive,'rb')as fp:
        assert hashlib.file_digest(fp,'md5').hexdigest()==MD5
    with zipfile.ZipFile(archive)as outer:
        name,=[s for s in outer.namelist()if s.endswith('/'+SETTINGS)]
        runs=list(configs(outer.read(name).decode('utf8')))
        assert len(runs)==len({c['run']for c in runs})==36
        assert outer.getinfo(DATA).file_size==833001532
        with zipfile.ZipFile(io.BytesIO(outer.read(DATA)))as z:
            paths=z.namelist()
            assert len(paths)==len(set(paths))
            assert all(i.file_size<500000 for i in z.infolist()if i.filename.endswith('.csv'))
            for cfg in runs:
                if cfg['L']!=L:continue
                run(cfg,names(cfg,paths),z.read,out)


if __name__=='__main__':
    extract(*sys.argv[1:3],*map(int,sys.argv[3:]))
