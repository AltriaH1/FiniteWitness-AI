"""Check locked delays against Fig. 1(b) in Schapeler et al.
Run with the arXiv v1 PDF as first argument. No figure is redistributed.
Only seven increments, aggregate errors, and residuals for our predictions.
The axis ticks are 1 microsecond apart. No per-stage adjustment.
"""
import numpy as np
import csv,io,sys,hashlib
from pathlib import Path
import pdfplumber
import pypdf

SHA='cbb471110b78b1f1c65f8b6217f28948a02425cb30ec0680e54c8c5ac122e415'
def ruler(peak,ticks):
    assert len(peak)==128 and len(ticks)==13
    assert np.all(np.diff(peak)>0)
    s,b=np.polyfit(np.arange(13)*1000,ticks,1)
    r=(np.asarray(ticks)-b)/s-1000*np.arange(13)
    return (np.asarray(peak)-b)/s,r
def highest(pts,gap):
    a=np.asarray(pts)
    return np.array([p[np.argmin(p[:,1]),0]for p in np.split(a,np.flatnonzero(np.diff(a[:,0])>gap)+1)])
def page_coordinates(path,cut=235.0,gap=.5):
    with pdfplumber.open(path)as f:
        p=f.pages[1]
        q=max(p.curves,key=lambda x:len(x['pts']))
        assert len(q['pts'])==567
        pts=[(x,y) for x,y in q['pts'] if y<cut]
        ticks=sorted(g['x0']for g in p.lines if abs(g['top']-244.7)<.1 and
                     3.5<g['height']<3.8 and g['width']<.01)
        return ruler(highest(pts,gap),ticks)
def raw_coordinates(path,cut=172.,gap=.30,debug=False):
    r=pypdf.PdfReader(path)
    main=r.pages[1]['/Resources']['/XObject']['/Im1']['/Resources']['/XObject']['/x7']
    ops=lambda v:pypdf.generic.ContentStream(v,r).operations
    ticks=[]
    prev=None
    for a,k in ops(main):
        if k==b'l'and prev is not None:
            x,y=map(float,a)
            if prev[0]==x and abs(prev[1]-184.84)<.1 and 3.49<y-prev[1]<3.51:
                ticks.append(x)
        prev=tuple(map(float,a))if k==b'm'else None
    c=main['/Resources']['/XObject']['/x173']
    pts=[tuple(map(float,q))for q,k in ops(c) if k in (b'm',b'l')]
    assert len(pts)==567
    peaks=[(x,y)for (_,p),(x,y),(_,u)in zip(pts,pts[1:],pts[2:])if y<p and y<u and y<cut]
    if debug:print('local upward extrema',len(peaks),'groups',len(highest(peaks,gap)))
    return ruler(highest(peaks,gap),sorted(ticks))
def output(filename,header,rows):
    b=io.StringIO()
    w=csv.writer(b,lineterminator='\n')
    w.writerow(header.split())
    for v in rows:w.writerow([('%0.9f'%x if isinstance(x,(float,np.floating))else x)for x in v])
    p=Path(filename)
    t=b.getvalue().encode('ascii')
    if p.exists():assert p.read_bytes()==t
    elif '--save'in sys.argv:
        with p.open('xb')as f:f.write(t)
def main():
    if not __debug__:raise RuntimeError('assertions required')
    p=Path(sys.argv[1])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==SHA
    y,r=page_coordinates(p)
    yr,rr=raw_coordinates(p,debug=True)
    assert np.max(abs(y-yr))<1e-7
    # Threshold sensitivity. All peak choices must survive modest changes.
    for h,g in [(230,.25),(240,1.25)]:
        assert np.max(abs(page_coordinates(p,h,g)[0]-y))<1e-7
    for h,g in [(164,.1),(177,.9)]:
        assert np.max(abs(raw_coordinates(p,h,g)[0]-y))<1e-7
    T=Path('Path-times.csv')
    assert hashlib.sha256(T.read_bytes()).hexdigest()=='86e8b12b24a315f0f492e0175f682217b5b08fb3f18f4574c3e0cfc457acd6ca'
    m=np.loadtxt(T,delimiter=',',skiprows=1)[:,3]
    I=np.arange(128)
    U=(I[:,None]>>np.arange(7))&1
    X=U@m
    def cen(z):return z-z.mean()
    def rms(z):return np.sqrt((z**2).mean())
    d=cen(y-X)
    stages=(U-.5).T@y/32
    print('tick rms ns',rms(r),'first-to-last',y[-1]-y[0],X[-1])
    print('peak residual RMS ns',rms(d),'maximum absolute',max(abs(d)))
    slope=np.polyfit(I,y,1)[0]
    line=cen(y-I*slope)
    print('line RMS ns',rms(line),'slope ns',slope,'ratio',rms(line)/rms(d))
    for name,val in [('100 ns',100*I),('affine model',np.polyfit(X,y,1)[0]*X),('free stages',U@stages)]:
        print(name,'RMS ns',rms(cen(y-val)))
    print('predicted',np.round(m,6),'plot',np.round(stages,6))
    print('plot minus predicted ps',np.round(1000*(stages-m),3))
    assert rms(d)<1 and max(abs(stages-m))<2 and 2*rms(d)<rms(line)
    output('Axis-stages.csv','bit forecast_ns plot_contrast_ns residual_ps',
           [[k,a,b,1000*(b-a)]for k,(a,b)in enumerate(zip(m,stages))])
    output('Axis-residual.csv','bin offset_fit_ns best_line_ns',
           [[j,d[j],line[j]]for j in I])
if __name__=='__main__':main()
