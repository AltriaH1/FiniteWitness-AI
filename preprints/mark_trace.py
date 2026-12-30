"""Two diagnostics on the Fig. 3a illustration by Pankratov et al.
Do not interpret drawing vertices as an equally spaced ADC record.
Run with --fetch locally for the two public files. The masks and fit
intervals are specific to these versions. No figure is reproduced.
"""
import sys,re,io,csv,hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from pypdf import PdfReader
from PIL import Image
D=Path('requests_local/microwave')
FILES={
's41467-025-56040-4.pdf':('https://pmc-oa-opendata.s3.amazonaws.com/PMC11992117.1/PMC11992117.1.pdf','c110bbe5fc8bd7f0e99e94ea8ee73e7562a3b32b91738a5940cf46e77dfc6a77'),
'fig3-2.png':('https://static-content.springer.com/image/art%3A10.1038%2Fs41467-025-56040-4/MediaObjects/41467_2025_56040_Fig3_HTML.png','fb2844aabcc3b9aee018542342798e8e3b051b0ff4d1aa00af9d77c1eaada197')
}
def get(name):
    url,digest=FILES[name]
    p=D/name
    if not p.is_file():
        if '--fetch'not in sys.argv:raise FileNotFoundError(str(p))
        import requests
        with requests.Session()as u:
            u.trust_env=False;r=u.get(url,timeout=(15,120));r.raise_for_status()
        assert hashlib.sha256(r.content).hexdigest()==digest
        D.mkdir(parents=True,exist_ok=True)
        with p.open('xb')as f:f.write(r.content)
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
    return p
def raster():
    # Rowwise horizontal centres. This edge is tall and very narrow.
    im=np.array(Image.open(get('fig3-2.png')).convert('RGB'),float)
    assert im.shape[1]==1999
    y,x=np.indices(im.shape[:2]);blue=(im[:,:,2]-im[:,:,0]).clip(min=0)/255
    out=[]
    for l,h in [(261,285),(447,478)]:
        u=blue[:,l:h];avg=(u*x[:,l:h]).sum(1)/(u.sum(1)+1e-10)
        for minb in [.9,1.4]:
            cond=(y[:,0]>=41)&(y[:,0]<=264)&(u.sum(1)>=minb)
            sign=1 if l==261 else -1
            X=avg[cond]*sign;Y=(265.3-y[:,0][cond])/(265.3-39.1)
            mid=275.82 if sign==1 else -459.8
            # Pilot convention included 4 normalization anchors at each end.
            # Repeat without them, as the anchors are not drawn samples.
            dt=(525.5-269.4)/60
            for flat in [False,True]:
                if flat:
                    X=np.r_[X,mid-6.5-np.arange(4)/4,mid+6.5+np.arange(4)/4]
                    Y=np.r_[Y,np.zeros(4),np.ones(4)]
                for name,f in [('linear',lambda t:t),('sin2',lambda t:np.sin(np.pi*t/2)**2),('cubic',lambda t:t*t*(3-2*t))]:
                    def fun(v):
                        s,t=v
                        return f(np.clip(.5+(X-s)/(dt*t),0,1))-Y
                    q=least_squares(fun,[mid,3],bounds=([mid-2,2.4],[mid+2,3.6]))
                    assert q.success
                    out.append(['rise' if sign==1 else 'fall',minb,8*int(flat),name,int(np.sum(cond)),
                                '%.5f'%q.x[1],'%.9f'%np.mean(q.fun**2)])
    for v in out:
        if v[1]==.9:print(*v)
    return out

def vertices():
    b=PdfReader(get('s41467-025-56040-4.pdf')).pages[2].get_contents().get_data()
    def stroke(color):
        spec=color+b' RG\n2 J\n.32300001 w\n'
        assert b.count(spec)==1
        j=b.index(spec)
        st=b[j:b.index(b'\nS\n',j)]
        anchor=re.search(rb'1 0 0 1 ([-.0-9]+) ([-.0-9]+) cm\n0 0 m',st)
        x0,y0=map(float,anchor.groups())
        # Parse endpoints only. Omit both Bezier control points.
        points=np.array([[float(x),float(y)]for x,y in re.findall(rb'([-.0-9]+) ([-.0-9]+) [lc]\b',st)])
        return x0,y0,points
    x,y,blue=stroke(b'0 0 1')
    a,c,v=stroke(b'1 0 0')
    # Calibrate the two sets of axis ticks. Encoded origins are unrounded.
    for token in [b'125.45600128 290.97799682 cm',b'186.79400634 290.97799682 cm',
                  b'196.30099487 295.04501342 cm',b'196.30099487 349.29699707 cm']:
        assert token in b
    x0=125.45600128
    width=186.79400634-x0
    y0=295.04501342
    height=349.29699707-y0
    t=60*(v[:,0]+a-x0)/width
    volts=.4*(v[:,1]+c-y0)/height
    assert len(v)==6689 and len(blue)==10
    # The initial move-to is excluded in both cases.
    f=blue[:-1]
    u=(f[:,0]-f[0,0])/(f[-1,0]-f[0,0])
    z=f[:,1]/f[-1,1]
    j=np.rint(u*49).astype(int)
    assert list(j)==[0,1,2,23,24,25,47,48,49]
    print('fall ms',60*(f[-1,0]-f[0,0])/width,'49-grid max phase error',abs(u-j/49).max())
    for grid in [u,j/49]:
        preds=[grid,np.sin(grid*np.pi/2)**2,grid*grid*(3-2*grid)]
        print('max vertical errors linear, sin2, cubic',*[round(max(abs(z-v)),9)for v in preds])
    print('voltage endpoints, backward path steps',len(t),sum(np.diff(t)<0))
    return t,volts

def rise(t,z):
    def edge(t,b,A,t0,tau):return b-A*np.expm1(-np.maximum(0,t-t0)/tau)
    out=[]
    for stop in [41.5,42,43,43.22,43.6,43.71]:
        for loss in ['linear','soft_l1']:
            idx=(t>=39.1)&(t<stop)
            fit=least_squares(lambda v:edge(t[idx],*v)-z[idx],[-.01,.37,40.19,.55],loss=loss,f_scale=.003)
            b,A,t0,tau=fit.x
            assert fit.success and A>.200-b>0 and tau>0
            delay=-tau*np.log1p(-(.200-b)/A)
            rms=1000*np.sqrt(np.mean(fit.fun**2))
            s=(b+A-.2)*1000/(102.4*tau)
            out.append([stop,loss,len(fit.fun)]+['%.7f'%x for x in (b,A,t0,tau,delay,rms,s)])
            if loss=='linear':print(*out[-1])
    cut=np.where(z>.2)[0][0]
    print('first pair bracketing .2 mV',t[cut-1:cut+1],z[cut-1:cut+1])
    for a,b in [(5,39),(3,40),(38,40.185),(48,66)]:
        vals=z[(t>=a)&(t<=b)]*1000
        print('illustrative segment',a,b,len(vals),'SD about mean uV','%.5f'%vals.std())
    return out
def save(name,h,rows):
    u=io.StringIO()
    w=csv.writer(u,lineterminator='\n')
    w.writerow(h.split());w.writerows(rows)
    Path(name).write_bytes(u.getvalue().encode('ascii'))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    rows=raster()
    red=rise(*vertices())
    if '--save'in sys.argv:
        save('Mark-current.csv','edge min_blue extra_anchors shape rows ms mse',rows)
        save('Mark-voltage.csv','cut_ms loss count base_mV jump_mV onset_ms time_constant_ms delay_ms rms_uV step_uV',red)
