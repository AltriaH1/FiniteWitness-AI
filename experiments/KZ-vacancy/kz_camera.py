"""Measure paired camera frames in the public archive Zenodo 14979884.

Read trusted-size numeric CSV data and parameter literals only. No file
extraction, path execution, imports or calls to any code from the deposit.
The default length is 15. A different length must be requested explicitly.
"""
from pathlib import Path
import csv,io,hashlib,json,re,sys,time,zipfile
import numpy as np

BASE='Kibble_Zurek_Data/'
DATA=BASE+'Experimental_Data.zip'
SETTINGS='occupancy_matrix_generation.txt'
MD5='880189c6e2069e87e69ffa35d108f7f7'
TAG='Data/'
BEFORE='_after_rearrange.csv'
AFTER='_after.csv'


def configs(text):
    """The two records omitting dimensions inherit the previous dimensions."""
    rec={}
    for line in text.splitlines():
        pair=line.strip().split('=',1)
        if len(pair)!=2: continue
        key,val=map(str.strip,pair)
        if key in ('start_x','start_y','dx','dy','num_x','num_y','theta',
                   'threshold','nfile_tot'):
            rec[key]=float(val)if '.' in val else int(val)
        elif key=='config':
            rec[key]=val.strip("'")
        elif key=='file_path':
            path='/'.join(p for p in val.strip("'").split('\\') if p)
            rec['run']=TAG+path.split('Experimental_Data/')[1]
        elif key.startswith('occupancy_before_matrix_t,'):
            a=rec.copy()
            a['L']=a['num_y']-1
            assert a['L'] in (15,23,31)
            assert '/N=%d/'%a['L'] in a['run'] or '/Zigzag/%d_'%a['L'] in a['run']
            assert a['config'].title() in a['run']
            yield a


def positions(c):
    """Reproduce the nominal pixel locations in the supplied readout notes."""
    dx,dy=c['dx'],c['dy']
    i,j=np.indices((c['num_y'],c['num_x']))
    x=c['start_x']+j*dx
    y=np.linspace(c['start_y'],c['start_y']+dy*(c['num_y']-1),c['num_y'])[:,None]+j*0
    if c['config']=='zigzag':
        theta=np.deg2rad(c['theta']/2)
        x=x-np.where(i%2==1,dy,np.where(i%4==2,2*dx,0))*np.cos(theta)
        y=c['start_y']+i*dy*np.sin(theta)
    return x.astype(int).T,y.astype(int).T


def names(config,allpaths):
    prefix=config['run']+'/'
    for ext in (BEFORE,AFTER):
        ids={int(k[len(prefix):-len(ext)]) for k in allpaths if
             k.startswith(prefix) and k.endswith(ext)}
        if ext==BEFORE:ref=ids
        else:assert ids==ref,config['run']
    return np.array(sorted(ref),int)


def camera(buf,c):
    # Preserve the sum in the nominal 3 x 3 aperture of every lane.
    # Retain a 9 x 9 target cutout for an independent background check.
    assert len(buf)<500000
    img=np.loadtxt(io.BytesIO(buf),delimiter=',',dtype=np.int32)
    assert img.ndim==2 and 0<=img.min()<=img.max()<65536
    x,y=positions(c)
    yy,xx=np.indices((9,9))-4
    assert (x[0].min()>=4 and y[0].min()>=4 and x[0].max()+4<img.shape[1]
            and y[0].max()+4<img.shape[0]),(x[0],y[0],img.shape)
    square=img[y[0,:,None,None]+yy,x[0,:,None,None]+xx]
    # Some unused auxiliary positions can be at the edge of the camera.
    frame=np.pad(img,10)
    counts=frame[y[:,:,None,None]+yy[3:6,3:6]+10,
                 x[:,:,None,None]+xx[3:6,3:6]+10].sum(axis=(-1,-2))
    assert np.array_equal(counts[0],square[:,3:6,3:6].sum(axis=(1,2)))
    return square.astype('uint16'),counts.astype('uint32'),img.shape


def collect(cfg,ids,get):
    p=cfg['run']+'/'
    frames=[]
    for i in ids:
        row=[]
        for phase in (BEFORE,AFTER):
            b=get(p+str(i)+phase)
            row.append(camera(b,cfg)+(hashlib.sha256(b).hexdigest(),))
        frames.append(row)
    out={}
    for j,k in enumerate(('cut','counts','shape','digest')):
        out[k]=np.array([[obs[j]for obs in r]for r in frames])
    out['ids']=ids
    out['spec']=np.array(json.dumps(cfg,sort_keys=True))
    return out


def filename(cfg):
    return cfg['run'][len(TAG):].replace('/','-')+'.npz'


def save(cfg,ids,out,get):
    t=time.time()
    r=collect(cfg,ids,get)
    folder=Path(out)/str(cfg['L'])
    folder.mkdir(exist_ok=True,parents=True)
    file=folder/filename(cfg)
    if file.exists():
        with np.load(file,allow_pickle=False) as check:
            assert all(np.array_equal(value,check[key]) for key,value in r.items())
    else:
        with file.open('xb')as fp:np.savez(fp,**r)
    print(file.name,len(ids),round(time.time()-t,2),flush=True)


def measure(path,out,length=15):
    assert length in (15,23,31)
    with open(path,'rb')as fp:assert hashlib.file_digest(fp,'md5').hexdigest()==MD5
    with zipfile.ZipFile(path)as outer:
        name,=[s for s in outer.namelist() if s.endswith('/'+SETTINGS)]
        settings=list(configs(outer.read(name).decode('utf8')))
        assert len(settings)==len({a['run']for a in settings})==36
        assert outer.getinfo(DATA).file_size<1_000_000_000
        with zipfile.ZipFile(io.BytesIO(outer.read(DATA)))as z:
            allpaths=z.namelist()
            assert len(allpaths)==len(set(allpaths))
            assert all(i.file_size<500000 for i in z.infolist() if i.filename.endswith('.csv'))
            for cfg in settings:
                if length!=cfg['L']:continue
                ids=names(cfg,allpaths)
                save(cfg,ids,out,z.read)


if __name__=='__main__':
    measure(*sys.argv[1:3],*map(int,sys.argv[3:]))
