"""Angular-grid diagnostics of the Vaartjes et al. PDF, supplemental pages 22-24.

Use in directory with equator_extract.py. No network. Figures S7-S11 contain a
probability curve, an ideal reference path and measured cyclic shift scores.
Infer the shifts directly by testing their linear relation across the curves.
"""
from pathlib import Path
import csv
import hashlib
import re
import sys
import numpy as np
import pypdf
from equator_extract import DIGEST, PANELS, TOL, curve

RIGHT=r'1 0 0 1 (383[.]\d+) ([0-9.]+) cm\s*0 0 m\s*-3.5 0 l\s*S\s*Q\s*BT((?:(?!ET).)*)ET'
LEFT=RIGHT.replace('383','212')
LINE=r'q 1 0 0 1 (218[.]\d+) ([0-9.]+) cm\s*0 0 m\s*((?:[0-9.]+ [-0-9.]+ l\s*){3,})S'


def calibration(ticks):
    def decimal(lab):
        s=re.search(r'<(.*?)>Tj',lab)[1]
        assert s[:8]in('00090007','000A0007')
        vals=[int(s[i:i+4],16)-9 for i in range(8,len(s),4)]
        assert len(vals)>0 and all(0<=i<=9 for i in vals)
        return (s[:4]=='000A')+sum(v/10**(i+1) for i,v in enumerate(vals))
    q=np.array([decimal(z)for x,y,z in ticks])
    y=np.array([float(y)for x,y,z in ticks])
    assert len(q)>=2 and min(np.diff(q))>.049
    a,b=np.polyfit(q,y,1)
    assert a>40 and max(abs(y-a*q-b))<.0002
    return a,b


def ideal(block):
    pre=block.split('0 TL/Fm')[0]
    a,b=calibration(re.findall(LEFT,pre,re.S))
    curves=re.findall(LINE,block,re.S)
    x,y,s=curves[0]
    assert abs(float(x)-218.6287)<.0002
    offsets=np.array([[0.,0.]]+[[float(u),float(v)]for u,v in re.findall(r'([0-9.]+) ([-0-9.]+) l',s)])
    t=offsets[:,0]/(343.1569-218.6287)
    return t,(offsets[:,1]+float(y)-b)/a


def score(w,block,m,top=False):
    ticks=re.findall(RIGHT,block,re.S)
    if m==40:
        assert len(ticks)==5
        ticks=ticks[:2] if top else ticks[2:]
    a,b=calibration(ticks)
    raw=re.findall(r'/Fm([0-9]+) Do',block)
    assert len(raw)==9*m+(1 if m==40 else 2)
    sel=raw[-6*m:-3*m] if top else raw[-3*m:]
    def point(n):
        s=w['/Fm'+n].get_data().decode('latin1')
        xy=re.search(r'1 0 0 1 ([0-9.]+) ([0-9.]+) cm',s)
        return float(xy[1]),float(xy[2])
    pts=np.array([point(z) for z in sel]).reshape(3,m,2)
    lo,hi,cy=pts[:,:,1]
    cy=cy+1.25
    assert np.max(np.abs((lo+hi)/2-cy))<.00021
    x=pts[2,:,0]
    assert np.ptp(x-np.linspace(x[0],x[-1],m))<.0005
    assert abs(x[0]-389.855)<.001 and abs(x[-1]-514.3829)<.001
    return (cy-b)/a,(hi-lo)/2/a


def sweep(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==DIGEST
    file=pypdf.PdfReader(path)
    for (page,key),names in PANELS.items():
        X=file.pages[page-1]['/Resources']['/XObject'][key]
        content=X.get_data().decode('latin1')
        w=X['/Resources']['/XObject']
        blocks=re.split(r'/Im[02468] Do',content)[1:]
        found=[]
        for i,b in enumerate(blocks):
            m=40 if key=='/Im13' else 91 if page==22 and i==0 else 90
            pos,p,err=curve(w,b,m)
            found.append((pos,i,p,err,ideal(b),b))
        for name,(_,i,p,e,ref,b) in zip(names,sorted(found,reverse=True),strict=True):
            if len(p)==40:
                for k in (3,7):
                    yield name,k,p,e,ref,*score(w,b,len(p),k==3)
            else:
                yield name,int(name[-1]),p,e,ref,*score(w,b,len(p))

def gridref(ref):
    # A path is simplified by deleting some vertices. Find its coarsest
    # uniform abscissa lattice to 1e-5 of the labelled horizontal extent.
    t,v=ref
    m=next(q for q in range(4,2000)if np.max(abs(t*q-np.rint(t*q)))<q*1.e-5)
    ix=np.rint(t*m)
    assert ix[0]==0 and ix[-1]==m-1 and min(np.diff(ix))>=1
    def project(den):
        X=np.exp(2j*np.pi*np.outer(ix/den,np.arange(1,8,2)))
        Y=np.c_[X.real,X.imag]
        a,_,rank,_=np.linalg.lstsq(Y,v-.5,rcond=None)
        assert rank==8
        return np.hypot(a[:4],a[4:]),max(abs(v-.5-Y@a))
    amps,E=project(m)
    return [m,len(ix),E,project(m-1)[1],*amps]


def infer(p,s,k,direction):
    # For X_ri = p_{i +/- r}, solve Xd=k*s for a nonnegative integer
    # stencil d of sum k. Use the numerical inverse only to generate
    # an approximate left multiplier. Certify intervals with integers.
    D,H=10**9,10**7
    r=np.arange(len(p))
    X=p[(direction*r[:,None]+r[None,:])%len(p)]
    B=np.rint(H*np.linalg.inv(X)).astype(np.int64).astype(object)
    A=np.rint(D*X).astype(np.int64).astype(object)
    v=np.rint(D*s).astype(np.int64).astype(object)
    T=int(round(D*TOL))
    assert T==50000
    bound=k*(2*T*max(abs(B).sum(1))+abs(B@A-H*D*np.eye(len(r),dtype=object)).max())
    numer=k*(B@v)
    scale=D*H
    near=(numer+scale//2)//scale
    error=max(abs(numer-scale*near))
    if direction==1:
        assert error>bound
    else:
        assert 2*bound<scale and error<=bound and set(near)=={0,1} and sum(near)==k
        # One feasible choice holds the probability midpoints fixed
        # and gives the scores the exact implied stencil averages.
        assert max(abs(A@near-k*v))<=k*T
    return np.flatnonzero(near),float(bound/scale),float(error/scale)


def slack(idx,den):
    # Exact minimum angular displacement radius for an extra positive,
    # in degrees, at each shift. k is odd. The endpoints move toward
    # each other by up to the radius each. Report the infimum.
    m,k=idx.shape
    j=(k+1)//2
    x=np.sort(idx,axis=1)
    gap=(np.concatenate((x,x+den),1)[:,j:j+k]-x).min(1)
    assert min(2*gap-den)>0
    return (2*gap-den)*90/den


def details(name,k,p,e,ref,s,se):
    m=len(p)
    sel,r,eps=infer(p,s,k,-1)
    _,r1,eps1=infer(p,s,k,+1)
    idx=(sel-np.arange(m)[:,None])%m
    fit=p[idx].mean(1)
    bars=np.sqrt((e[idx]**2).sum(1))/k
    # Distinguish the plotted maximum (rounded ties possible) and a
    # conservative radius over all possible maxima, at graph precision.
    candidate=(s>=max(s)-2*TOL)
    a=slack(idx,m-1)
    b=slack(idx,m)
    assert max(abs(s-fit))<TOL and max(abs(se-bars))<TOL
    return [name,k,m,' '.join(map(str,sel)),s.max(),max(abs(s-fit)),max(abs(se-bars)),
            r,eps,r1,eps1,a.min(),a[candidate].min(),b.min(),*gridref(ref)]


def run(path,save):
    rows=[]
    for item in sweep(path):
        z=details(*item)
        rows.append(z)
        print(z[0],z[1],z[3],'peak %.6f, A/B radii %.4f %.4f deg, ref %d'%(z[4],z[11],z[13],z[14]))
    if save:
        with open('Equator-score.csv','w',encoding='utf8',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(('panel K m offsets peak score_error bar_error radius_minus defect_minus radius_plus defect_plus '
                        'A_degrees A_peaks_degrees B_degrees M vertices periodic_error endpoint_error amp1 amp3 amp5 amp7').split())
            w.writerows(rows)
    return rows


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    args=[x for x in sys.argv[1:]if x!='--save']
    run(Path(args[0] if args else '2410.07641.pdf'),'--save'in sys.argv)
