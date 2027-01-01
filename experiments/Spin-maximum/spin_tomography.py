"""Geometric reading of the perspective bar arrays in Figure S5.
No re-encoding or rendering of the figure is required.
"""
from pathlib import Path
from math import pi
import re
import numpy as np
from equator_extract import DIGEST
import pypdf
import hashlib

def source(file):
    path=Path(file)
    assert hashlib.sha256(path.read_bytes()).hexdigest()==DIGEST
    reader=pypdf.PdfReader(path)
    return reader.pages[19]['/Resources']['/XObject']['/Im10']


def faces(x):
    a=x.get_data().decode('latin1')
    number=r'(-?[0-9.]+)'
    pair=number+' '+number
    pattern=(r'(?:'+pair+' '+number+r' rg\s*|([.0-9]+) g(?=\s)\s*)|'
             r'q 1 0 0 1 '+pair+r' cm\s*0 0 m\s*'+(pair+r' l\s*')*3+r'h\s*f\s*Q')
    colors=[]
    pos=[]
    start=[]
    current=None
    for m in re.finditer(pattern,a):
        v=m.groups()
        if v[0] is not None:current=list(map(float,v[:3]))
        elif v[3] is not None:current=[float(v[3])]*3
        else:
            z=np.array(list(map(float,v[4:]))).reshape(4,2)
            z[1:]+=z[0]
            pos.append(z)
            colors.append(current)
            start.append(m.start())
    return np.array(pos),np.array(colors),np.array(start)



def groups(x):
    z,c,t=faces(x)
    edges=np.r_[0,np.flatnonzero(np.diff(t)>1000)+1,len(t)]
    assert len(edges)==28
    for g,(p,q) in enumerate(zip(edges,edges[1:])):
        yield g,z[p:q],c[p:q]


def split(z):
    a=z[:,1]-z[:,0]
    b=z[:,3]-z[:,0]
    both=(a[:,0]>1)&(b[:,0]>1)
    low=both&(a[:,1]>0)&(b[:,1]<0)
    high=both&(a[:,1]<0)&(b[:,1]>0)
    return np.where(low)[0],np.where(high)[0]


def arrange(z):
    # Identify a bar via its left vertex on the base plane. A homography
    # through the four extrema predicts the ordering of the regular grid.
    from scipy.optimize import linear_sum_assignment
    low,high=split(z)
    assert len(low)==len(high)==64
    vertices=z[low,0]
    corners=vertices[[vertices[:,0].argmin(),vertices[:,1].argmin(),
                       vertices[:,1].argmax(),vertices[:,0].argmax()]]
    U,V=np.mgrid[:8,:8].reshape(2,64)
    F=np.stack([U,V,np.ones(64)],axis=1)
    h=F[[0,56,7,63]]
    c,d=corners.T
    W=np.block([[h,np.zeros_like(h),-c[:,None]*h[:,:2]],
                [np.zeros_like(h),h,-d[:,None]*h[:,:2]]])
    q=np.linalg.solve(W,np.r_[c,d])
    xy=(F@q[:6].reshape(2,3).T)/(1+F[:,:2]@q[6:])[:,None]
    def lookup(x,y,lim):
        cost=np.linalg.norm(x[:,None,:]-y[None,:,:],axis=2)
        i,j=linear_sum_assignment(cost)
        assert np.array_equal(i,np.arange(64))
        assert cost[i,j].max()<lim,(cost[i,j].max(),np.argmax(cost[i,j]))
        return j
    lo=low[lookup(xy,vertices,.01)]
    side=np.setdiff1d(np.arange(len(z)),np.r_[low,high])
    top=[]
    for i in lo:
        same=side[np.max(abs(z[side,0]-z[i,0]),axis=1)<.002]
        assert len(same)in (0,2)
        if len(same)==0:
            top.append(z[i,0])
        else:
            v=z[same][:,[1,3],:]
            v=v[np.arange(2),abs(v[:,:,0]-z[i,0,0]).argmin(axis=1)]
            assert np.max(abs(v[0]-v[1]))<.003
            top.append(v.mean(0))
    hi=high[lookup(np.array(top),z[high,0],.003)]
    return lo,hi


def geometric(x):
    # Estimate perspective from the 64 base vertices in each panel and
    # four half-height bars on each known two-site target.
    U,V=np.mgrid[:8,:8].reshape(2,64)
    coords=np.stack([U,V,np.ones(64)],axis=1)
    groups0=[]
    control=[]
    for g,z,c in groups(x):
        lo,hi=arrange(z)
        o=z[lo[0],0]
        b=z[lo,0]-o
        t=z[hi,0]-o
        groups0.append((g,b,t,c[hi]))
        control.extend(np.c_[coords,np.zeros(64),b])
        if g%3!=0 and len(z)==144:
            sel=np.where((t-b)[:,1]>15)[0]
            assert len(sel)==4
            control.extend(np.c_[coords[sel],np.full(4,.5),t[sel]])
    data=np.array(control)
    h=data[:,:4]
    c,d=data[:,4:].T
    v=data[:,[0,1,3]]
    W=np.block([[h,np.zeros_like(h),-c[:,None]*v],
                [np.zeros_like(h),h,-d[:,None]*v]])
    q=np.linalg.lstsq(W,np.r_[c,d],rcond=None)[0]
    # Invert the rational map for height on the vertical line.
    base=coords@q[[0,1,2,4,5,6]].reshape(2,3).T
    den=1+coords[:,:2]@q[8:10]
    step=q[[3,7]]
    for g,b,t,color in groups0:
        r=t*den[:,None]-base
        u=step-t*q[10]
        H=(u*r).sum(1)/(u*u).sum(1)
        err1=np.max(abs(base/den[:,None]-b))
        err2=np.max(abs((base+H[:,None]*step)/(den+H*q[10])[:,None]-t))
        yield g,H.reshape(8,8),color.reshape(8,8,3),err1,err2


NAMES='S7-7 S7-5 S7-3 S7-U5 S7-U3 S9-5 S9-3 S9-U3 S10-3'.split()
PEAKS=[.943,.956,.952,.949,.955,.955,.958,.954,.939]


def targets():
    v=np.zeros((9,8))
    for k,i,j in [(0,0,7),(1,0,5),(5,1,6),(6,1,4),(8,2,5)]:
        v[k,[i,j]]=[1,-1]
    v[2,[0,3,6]]=[np.sqrt(7),-np.sqrt(8),1]
    v[3]=[.665,.072,-.199,.117,-.117,.199,.072,-.665]
    v[4]=[.600,-.145,-.336,-.078,.078,.336,.145,-.600]
    v[7,1:7]=[.645,-.119,-.264,-.264,-.119,.645]
    return v/np.linalg.norm(v,axis=1)[:,None]


def palette(G):
    # Use paired faces under transposition, except real endpoints.
    # Component values are in thousandths of the PDF colour scale.
    pairs=set()
    for g,h,c,_,_ in G:
        col=np.rint(1000*c).astype(int)
        for i,j in np.ndindex(8,8):
            if g%3 and h[i,j]<1e-5:continue
            if col[i,j,0]>col[j,i,0]:
                pairs.add(tuple(np.r_[col[i,j],col[j,i]]))
    assert len(pairs)==109
    cur=np.array([677,697,618,669,699,630])
    rank=0
    idx={}
    steps=[]
    while pairs:
        v=min(pairs,key=lambda w:(np.linalg.norm(cur-w),w))
        pairs.remove(v)
        dist=np.linalg.norm(cur-v)
        # Nearest multiples of observed local color steps. Two changes of
        # speed near the first and last quartile are visible in the gaps.
        k=len(steps)
        stride=25 if k<=30 else 13.5 if k<=78 else 16 if k<94 else 21
        delta=round(dist/stride)
        assert delta>0 or k==0
        rank+=delta
        idx[v[:3]]=rank+.5
        idx[v[3:]]=-rank-.5
        steps.append((rank,dist,delta))
        cur=np.array(v)
    assert rank==127 and len(idx)==218
    return idx,np.array(steps)


def decode(g,h,c,idx):
    rgb=np.rint(1000*c).astype(int)
    phase=np.zeros((8,8))
    for i,j in np.ndindex(8,8):
        if g%3 and h[i,j]<1e-5:continue
        v=tuple(rgb[i,j])
        if v==tuple(rgb[j,i]):
            assert abs(idx[v]) in (.5,127.5)
            phase[i,j]=0 if idx[v]==.5 else pi
        else:
            phase[i,j]=idx[v]*pi/128
    return h*np.exp(1j*phase)


def normstates(R):
    H=(R+R.conj().T)/2
    H/=np.trace(H).real
    v,Q=np.linalg.eigh(H)
    p=v.clip(0)
    return H,(Q*(p/p.sum()))@Q.conj().T,v


def fidelity(R,t,theta):
    u=t*np.exp(1j*np.asarray(theta)[...,None]*np.arange(8))
    return np.einsum('...i,ij,...j->...',u.conj(),R,u).real


def curves(x):
    # Whitespace includes a line break in the row-eight dash setting.
    a=' '.join(x.get_data().decode('latin1').split())
    pattern=(r'(\S+) (\S+) (\S+) (\S+) re\s*W n\s*0.122 0.467 0.706 RG'
             r'\s*1.5 w 2 J\s*q 1 0 0 1 (\S+) (\S+) cm\s*0 0 m([^S]*)\s*S\s*Q'
             r'\s*0 J \[5.55 2.4\]0 d\s*q 1 0 0 1 (\S+) (\S+) cm')
    for m in re.finditer(pattern,a,re.S):
        x0,y0,w,h,px,py=map(float,m.groups()[:6])
        assert abs(px-x0)<.001 and abs(float(m[9])-y0)<.001
        p=np.array([[0.,0.]]+[[float(s),float(t)] for s,t in
                  re.findall(r'(-?[\d.]+) (-?[\d.]+) l',m[7])])
        xp=p[:,0]*.6/w
        yp=(py-y0+p[:,1])/h
        assert np.all(np.diff(xp)>0) and xp[-1]>=.6
        yield xp,yp,(float(m[8])-px)*.6/w


def rms(x):
    return np.mean(x*x)**.5
