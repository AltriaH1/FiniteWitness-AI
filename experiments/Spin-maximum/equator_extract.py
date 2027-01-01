"""Read numeric bins and aggregate markers from one published scientific PDF.

No network. No external code execution. Run this script beside a copy of
https://arxiv.org/pdf/2410.07641, or pass the PDF as the sole argument.
Requires pypdf and numpy. See the paper and README for attribution.
"""
from pathlib import Path
import csv
import hashlib
import re
import sys
import numpy as np
import pypdf

DIGEST='43e13ec16f88f7d8b73003b3e89860a5e6556626725a7c0048cc14b609d99765'
PANELS={
    (22,'/Im12'):['S7-7','S7-5','S7-3','S7-U5','S7-U3'],
    (23,'/Im13'):['S8-coherent'],
    (23,'/Im14'):['S9-5','S9-3','S9-U3'],
    (24,'/Im15'):['S10-3'],
    (24,'/Im16'):['S11-3']
}
TOL=0.00005


def indexed(u):
    space=u['/ColorSpace']
    assert space[:2]==['/Indexed','/DeviceRGB'] and u['/BitsPerComponent']==8
    pal=space[3]
    if hasattr(pal,'get_object'):pal=pal.get_object()
    if hasattr(pal,'get_data'):pal=pal.get_data()
    if hasattr(pal,'original_bytes'):pal=pal.original_bytes
    colors=np.frombuffer(pal,dtype=np.uint8).reshape(-1,3)
    idx=np.frombuffer(u.get_data(),dtype=np.uint8).reshape(u['/Height'],u['/Width'])
    return colors,idx


def heat(w,i):
    a,u=indexed(w['/Im'+str(i)])
    b,v=indexed(w['/Im'+str(i+1)])
    assert u.shape==(314,571) and v.shape==(13,399)
    assert (v==v[:1]).all()
    X=np.r_[0,np.flatnonzero(np.any(u[:,1:]!=u[:,:-1],axis=0))+1,u.shape[1]]
    Y=np.r_[0,np.flatnonzero(np.any(u[1:]!=u[:-1],axis=1))+1,u.shape[0]]
    assert len(Y)==9 and np.ptp(np.diff(X))<=1 and np.ptp(np.diff(Y))<=1
    colors=b[v[0][np.r_[True,v[0,1:]!=v[0,:-1]]]]
    assert len(colors)==256 and len(np.unique(colors,axis=0))==256
    index={tuple(c):q for q,c in enumerate(colors)}
    blocks=u[Y[:-1,None],X[:-1]]
    assert np.array_equal(u,np.repeat(np.repeat(blocks,np.diff(Y),axis=0),np.diff(X),axis=1))
    return np.array([[index[tuple(a[z])] for z in r]for r in blocks]).T


def curve(w,block,m):
    pre=block.split('0 TL/Fm')[0]
    ticks=re.findall(r'1 0 0 1 (212[.]\d+) ([0-9.]+) cm\s*0 0 m\s*-3.5 0 l\s*S\s*Q\s*BT((?:(?!ET).)*)ET',pre,re.S)
    labs=[re.findall(r'<(.*?)>Tj',lab)[0]for _,y,lab in ticks]
    assert all(re.fullmatch('000[9A]0007000[9BCDEF]|000900070011',t) for t in labs)
    q=np.array([1 if s.startswith('000A')else (int(s[-4:],16)-9)/10 for s in labs])
    y=np.array([float(y)for _,y,_ in ticks])
    assert len(q)>=2 and min(np.diff(q))>.19
    scale,origin=np.polyfit(q,y,1)
    assert scale>=40 and np.max(abs(scale*q+origin-y))<.0002
    raw=re.findall(r'/Fm([0-9]+) Do',block)
    def point(n):
        s=w['/Fm'+n].get_data().decode('latin1')
        xy=re.search(r'1 0 0 1 ([0-9.]+) ([0-9.]+) cm',s)
        return float(xy[1]),float(xy[2])
    pts=np.array([point(z) for z in raw[:3*m]]).reshape(3,m,2)
    lo,hi,cy=pts[:,:,1]
    cy=cy+1.25
    assert np.max(np.abs((lo+hi)/2-cy))<.00015
    x=pts[2,:,0]
    assert np.ptp(x-np.linspace(x[0],x[-1],m))<.0005
    assert abs(x[0]-218.6287)<.001 and abs(x[-1]-343.1569)<.001
    # Centers at both labelled endpoints of the probability plot.
    # Independently check the horizontal axis of the heat map.
    xt=re.findall(r'1 0 0 1 ([0-9.]+) [0-9.]+ cm\s*0 0 m\s*0 -3.5 l\s*S',pre)
    xt=np.array([float(t)for t in xt if 40<float(t)<180])[:6]
    assert len(xt)==6
    assert np.max(abs(xt-(41.176+136.981*(np.arange(6)*(m-1)/5+.5)/m)))<.001
    return y.mean(),(cy-origin)/scale,(hi-lo)/2/scale


def read(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==DIGEST
    file=pypdf.PdfReader(path)
    assert len(file.pages)==24
    for (page,key),names in PANELS.items():
        X=file.pages[page-1]['/Resources']['/XObject'][key]
        content=X.get_data().decode('latin1')
        w=X['/Resources']['/XObject']
        blocks=re.split(r'/Im[02468] Do',content)[1:]
        assert len(blocks)==len(names)
        found=[]
        for i,block in enumerate(blocks):
            cells=heat(w,2*i)
            pos,y,e=curve(w,block,len(cells))
            found.append((pos,2*i,cells,y,e))
        for name,(_,i,a,y,err) in zip(names,sorted(found,reverse=True),strict=True):
            assert len(a)==(91 if name=='S7-7' else 40 if name=='S8-coherent'else 90)
            yield name,page,i,a,y,err


def records(path):
    rows=[]
    for name,page,i,a,y,err in read(path):
        lo=a/256
        hi=(a+1)/256
        assert np.all(lo.sum(1)<=1) and np.all(hi.sum(1)>=1)
        l=np.maximum(lo[:,:4].sum(1),1-hi[:,4:].sum(1))
        r=np.minimum(hi[:,:4].sum(1),1-lo[:,4:].sum(1))
        miss=np.maximum(0,np.maximum(l-y,y-r))
        print(name,'page',page,'image',i,'points',len(a),
              'max outside half sums',round(max(miss),7),'conflicts',sum(miss>TOL))
        for j in range(len(a)):
            rows.append([name,j,*a[j],format(y[j],'.9f'),format(err[j],'.9f')])
    assert len(rows)==941
    return rows


def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    path=Path(sys.argv[1] if len(sys.argv)>1 else '2410.07641.pdf')
    rows=records(path)
    with open('Equator-bins.csv','w',encoding='utf8',newline='')as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['panel','index',*['bin'+str(i)for i in range(8)],'positive','halfwidth'])
        w.writerows(rows)


if __name__=='__main__':main()
