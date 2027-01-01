"""Evaluate the frozen three-site comparison on Vaartjes et al. Figures S7, S9, S10.

Requires NumPy, SciPy, equator_recover.py and Equator-bins.csv from the
cited PDF via equator_extract.py. Use the working directory containing
the CSV or pass its path explicitly. This program makes no network calls.
"""
from pathlib import Path
from math import pi
import csv
import sys

import numpy as np
import scipy.linalg as la
from equator_recover import panels,grid

CASES={'S7-U3':4,'S9-U3':3,'S10-3':2}
# Coefficients of the three printed preparations in Table I (designs).
DESIGN={4:[.600,-.145,-.336,-.078,.078,.336,.145,-.600],
        3:[.645,-.119,-.264,-.264,-.119,.645],
        2:[2**-.5,0,0,-2**-.5]}


def unit(u):
    return u/la.norm(u)


def rot(L,t):
    k=np.arange(1,2*L)
    g=np.sqrt(k*(2*L-k))/2
    return la.expm(t*(np.diag(g,-1)-np.diag(g,1)))


def weights(L):
    u=np.sqrt(1-1/L**2)
    n=np.arange(-L,L)
    return unit(10*u*np.sqrt(1-4/L**2)*(n==-3)+39.*(n==-1)-24*u*(n==1))


def table(L):
    n=np.arange(-L,L)
    v=unit(np.array(DESIGN[L]))
    y=1j**(n+1)*(rot(L,-pi/2)@v)
    assert max(abs(y.imag))<1e-13
    return y.real


def model(L,angles):
    v=weights(L)
    b=v.copy()
    b[L+1]*=-1
    u=table(L)
    def dist(t):
        w=rot(L,t)
        return np.stack([(w@v)**2,(w@u)**2,(w@b)**2,(w*w)@(v*v)])
    a=np.stack([dist(t)for t in angles])
    p=np.zeros((4,len(angles),8))
    p[:,:,4-L:4+L]=a.transpose(1,0,2)
    assert np.max(abs(p.sum(2)-1))<2e-13
    return dict(zip(['three','table','flip','mixture'],p))


def bounds(p,r):
    # Min and max TV given each bin interval, total 1, positive total within
    # [ylo,yhi]. The upper endpoints are included for conservative bounds.
    h=np.clip(r,p.lo,p.hi)
    a=h[:,:4].sum(1)
    b=1-h[:,4:].sum(1)
    y=np.clip(a,p.ylo,p.yhi)
    lo=(abs(r-h).sum(1)+abs(y-a)+abs(y-b))/2
    # TV is the largest subset excess. For a fixed subset each half
    # contributes up to its upper sum, or its available mass. The best
    # y is at the first half's clamped breakpoint (or a tied interval).
    mask=(np.arange(256)[:,None]>>np.arange(8))&1
    def part(sl):
        return p.hi[:,sl]@mask[:,sl].T,p.lo[:,sl]@(1-mask[:,sl]).T
    u,v=part(slice(0,4))
    w,z=part(slice(4,8))
    y=np.clip(u+v,p.ylo[:,None],p.yhi[:,None])
    hi=np.max(np.minimum(u,y-v)+np.minimum(w,1-y-z)-r@mask.T,axis=1)
    tv=abs(p.mid-r).sum(1)/2
    assert max(lo-tv)<1e-13 and max(tv-hi)<1e-13
    yp=r[:,:4].sum(1)
    rmse=lambda e:float(np.sqrt(np.mean(e**2)))
    return [float(lo.mean()),float(tv.mean()),float(hi.mean()),float(tv.max()),
            rmse(yp-np.clip(yp,p.ylo,p.yhi)),rmse(yp-p.positive),
            rmse(np.maximum(abs(yp-p.ylo),abs(yp-p.yhi)))]


def run(file,save):
    metrics=[]
    nearby=[]
    seen=[]
    for p in panels(file):
        if p.name not in CASES:continue
        L=CASES[p.name]
        seen.append(p.name)
        o=(table(L)@weights(L))**2
        q=p.mid[:,p.selected()].sum(1)
        print(p.name,'design overlap',round(o,8),'outside',round(1-q.mean(),7))
        for kind in ['A','B']:
            theta=grid(len(p.mid),kind)
            preds=model(L,theta)
            items={name:bounds(p,r) for name,r in preds.items()}
            print(' grid',kind)
            for name,v in items.items():
                print(' ',name,*['%.6f'%x for x in v])
                metrics.append([p.name,kind,name,*[format(x,'.9f') for x in v]])
            a,b,c,d=[items[n]for n in ('three','table','flip','mixture')]
            tests=lambda i,j:(a[i]<.1,a[4+i]<.05,max(a[i]-b[j],b[i]-a[j])<.02,a[i]<c[j],a[i]<d[j])
            print('  conditions nominal',tests(1,1),'conservative',tests(2,0))
            delta=2.15/L
            idx=[int(np.argmin(abs(theta-g)))for g in [0,pi-delta,pi+delta]]
            ss=[np.mean(r[idx,:4].sum(1)) for r in preds.values()]
            exp=[np.mean(x[idx]) for x in [p.ylo,p.positive,p.yhi]]
            print('  nearby',idx,[round(float(x),7)for x in [*exp,*ss]])
            nearby.append([p.name,kind,*idx,*[format(x,'.9f') for x in [*exp,*ss]]])
    assert set(seen)==set(CASES)
    if save:
        for name,head,rows in [
           ('metrics','panel grid state tv_lo tv tv_hi tv_max rmse_lo rmse rmse_hi',metrics),
           ('nearby','panel grid i j k plot_lo plot plot_hi three table flip mixture',nearby)]:
            with open('Spin-three-'+name+'.csv','w',newline='',encoding='ascii')as f:
                w=csv.writer(f,lineterminator='\n')
                w.writerow(head.split())
                w.writerows(rows)


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions.")
    paths=[a for a in sys.argv[1:] if a!='--save']
    run(Path(paths[0] if paths else 'Equator-bins.csv'),'--save' in sys.argv)
