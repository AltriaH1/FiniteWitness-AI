"""Matched tests of naturally occurring one-site gaps.

No post-evolution value is consulted for inclusion or pairing.
For assignment, both alternatives use the same masked final data.
All site indices are zero based and all averaging is within a run.
"""
from pathlib import Path
from collections import defaultdict
import csv,json,sys
import numpy as np
from scipy.stats import binomtest,t as student


def ends(j,L,r):
    return [i for i in (j-r,j+r) if 0<=i<L]


def signs(j,L,r):
    return [s for s in (-1,1) if 0<=j+s*(r+1)<L]


def phase(y,j,r):
    """Average signed dark contrast at distances r and r+1.
    Odd minus even, divided by two, over complete arms.
    """
    u=signs(j,y.shape[-1],r)
    assert len(u)
    i=[j+r*s for s in u]
    k=[j+(r+1)*s for s in u]
    return (-1)**(r+1)*(y[...,i]-y[...,k]).mean(axis=-1)/2


def assign(y,i,j):
    # Always cover the center and both neighbors of EACH candidate.
    assert abs(i-j)>=6
    z=np.array(y,dtype=float)
    u=np.arange(z.shape[1])
    z[:,(abs(u-i)<=1)|(abs(u-j)<=1)]=np.nan
    score=phase(z,i,2)-phase(z,j,2)
    assert np.isfinite(score).all()
    return float(score[0]-score[1])


def nearest(ids,left,right,allowed):
    """Greedy matching by file index gap. Only pre-frame labels in allowed."""
    edges=sorted((abs(int(ids[a])-int(ids[b])),a,b)
                 for a in left for b in right if allowed(a,b))
    used=set()
    for _,a,b in edges:
        if a in used or b in used:continue
        used.update((a,b))
        yield a,b


def values(r,mode):
    z=r['obs']
    a=z[:,:,:,1]/r['ref']
    w=z[:,:,:,2]
    v=w/np.maximum(np.median(w[:,0],axis=0),1)
    cfg=json.loads(str(r['spec']))
    if mode=='wide':dark=v<.4
    elif mode=='nominal':dark=r['old']<=cfg['threshold']
    elif mode=='centered':dark=z[:,:,:,0]<=cfg['threshold']
    else:dark=a<{'low':.24,'high':.40}.get(mode,.32)
    valid=np.full(len(a),bool(r['ok']))
    if mode=='strict':
        valid&=np.all((a[:,0]<.22)|(a[:,0]>.58),axis=1)
    if mode=='limits':
        valid&=r['ids']<cfg['nfile_tot']
    return dark[:,0],dark[:,1].astype(float),a[:,0],valid


def witness(y,j,control):
    """Two distinct intact shots per term. Average analytically over pairs."""
    L=y.shape[-1]
    z=np.concatenate((y[None,:],control),axis=0)
    near=z[:,[j-1,j+1]].mean(axis=1)
    far=phase(z,j,3)
    v=np.column_stack([near,far])
    A=v[:1]-v[1:]
    b=(1-control[:,j])[:,None]
    D=A.mean(0)
    R=(b*A).mean(0)
    m=len(A)
    W=(D[0]*R[1]-D[1]*R[0])*m/(m-1)
    return dict(near=D[0],far=D[1],res_near=R[0],res_far=R[1],
                bright=b.mean(),W=W)


def evaluate(path,mode='main'):
    with np.load(path,allow_pickle=False)as f:
        r={k:f[k] for k in f.files}
    cfg=json.loads(str(r['spec']))
    L=cfg['L']
    run=cfg['run']
    ids=r['ids']
    g,y,pre,ok=values(r,mode)
    assert g.shape==y.shape==(len(ids),L) and (np.diff(ids)>0).all()
    bsize={'short':50,'long':200,'run':1000000}.get(mode,100)
    b=ids//bsize
    full=ok&(g.sum(1)==0)
    one=ok&(g.sum(1)==1)
    center=g.argmax(1)
    speed=float(run.split('/')[-2] if '/Straight/' in run else run.split('/')[-2].split('_')[1])
    base=dict(mode=mode,L=L,run=run,speed=speed,angle=cfg['theta'])
    matched=[];assignment=[];static=[]
    for v in np.unique(b):
        ix=one&(b==v);iy=full&(b==v)
        cases=np.flatnonzero(ix)
        ctrl=np.flatnonzero(iy)
        meta=dict(**base,block=int(v))
        if len(ctrl)>=8:
            for a in cases:
                j=int(center[a])
                if j in (0,L-1):continue
                row=witness(y[a],j,y[ctrl])
                static.append(dict(**meta,id=ids[a],j=j,controls=len(ctrl),**row))
        for a,c in nearest(ids,cases,ctrl,lambda a,c:True):
            j=int(center[a])
            deltay=y[a]-y[c]
            signal=pre[a]-pre[c]
            out=dict(**meta,id=ids[a],control=ids[c],j=j)
            for k in range(1,min(12,L-1)+1):
                q=ends(j,L,k)
                out['d'+str(k)]=float(deltay[q].mean())if q else ''
            for k in (2,4,6):
                out['r'+str(k)]=phase(deltay,j,k)
            out['pre2']=phase(signal,j,2)
            out['pre4']=phase(signal,j,4)
            out['center_dark']=int(y[a,j])
            matched.append(out)
        for a,c in nearest(ids,cases,cases,lambda a,c:a<c and abs(center[a]-center[c])>=6):
            j,k=map(int,[center[a],center[c]])
            value=assign(y[[a,c]],j,k)
            control=assign(pre[[a,c]],j,k)
            assignment.append(dict(**meta,a=ids[a],b=ids[c],j=j,k=k,
                                   margin=value,sign=int(np.sign(value)),pre_margin=control))
    desc=dict(**base,frames=len(ids),overlimit=int((ids>=cfg['nfile_tot']).sum()),
              dy=r['shift'][0],dx=r['shift'][1],spread=float(r['spread']),
              min_signal=r['ref'].min(),usable=int(ok.sum()),full=int(full.sum()),
              single=int(one.sum()),multi=int((ok&(g.sum(1)>1)).sum()),
              center_dark=int(y[one][g[one]].sum()),
              pairs=len(matched),locations=len(assignment),interior=len(static))
    return desc,matched,assignment,static,r['hashes'].ravel().tolist()


def output(rows,dest):
    if not rows:return
    with Path(dest).open('x',newline='',encoding='ascii')as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader(); w.writerows(rows)


def pooled(folder,L,mode='main'):
    res=[[] for _ in range(5)]
    paths=sorted((Path(folder)/str(L)).glob('*.npz'))
    assert len(paths)=={15:8,23:14,31:14}[L],(L,len(paths))
    for path in paths:
        a,c,d,g,h=evaluate(path,mode)
        assert a['L']==L
        res[0].append(a)
        for dest,x in zip(res[1:],[c,d,g,h]):dest.extend(x)
    return res


def swap(w):
    """Exact upper tail from all fair pair swaps, via a shifted convolution."""
    b=np.rint(np.asarray(w)*4).astype(int)
    assert np.allclose(b,np.asarray(w)*4) and abs(b).max()<=4
    p=np.array([1.])
    for k in abs(b):
        if k:
            q=np.zeros(len(p)+2*k)
            q[:-2*k]=.5*p
            q[2*k:]+=.5*p
            p=q
    return float(p[len(p)//2+b.sum():].sum())


def win(x):
    z=np.sign(x)
    h=int((z>0).sum());n=int((z!=0).sum())
    return h,n-h,len(z)-n,float((z+1).mean()/2),(
        float(binomtest(h,n,.5,alternative='greater').pvalue) if n else 1.)


def clusters(rows,key,level='block'):
    """Shot-weighted contrast, clustered standard error and one-sided t tail."""
    z=defaultdict(list)
    for row in rows:
        u=(row['run'],row['block'])if level=='block' else row['run']
        z[u].append(row[key])
    n=len(rows);m=len(z)
    avg=float(np.mean([r[key]for r in rows]))
    if m<2:return m,avg,float('nan'),float('nan')
    se=(sum((sum(xs)-avg*len(xs))**2 for xs in z.values())*m/(m-1))**.5/n
    p=float(student.sf(avg/se,m-1))if se else float('nan')
    return m,avg,se,p


def report(res,brief=False):
    a,m,d,g,h=res
    assert len(h)==len(set(h)), 'Check duplicate raw frames'
    print(a[0]['L'],a[0]['mode'],*[sum(r[k]for r in a)for k in
          ('frames','usable','full','single','center_dark','pairs','locations','interior')])
    if min(len(m),len(d),len(g))==0:return
    for k in (2,4,6):
        key='r'+str(k)
        print('r',k,*clusters(m,key)[:3],'swap',swap([r[key]for r in m]))
    print('loc',*win([r['margin']for r in d]))
    print('projection',*clusters(g,'W'))
    if brief:return
    print('run clusters',*clusters(g,'W','run'))
    print('pre',*clusters(m,'pre2'),'location',*win([r['pre_margin']for r in d]))
    print('D1:D12',np.round([np.mean([r['d'+str(i)]for r in m if r['d'+str(i)]!=''])
                             for i in range(1,13)],5))
    print('projection terms',np.round([np.mean([r[k]for r in g])
          for k in ('near','far','res_near','res_far')],6))


if __name__=='__main__':
    folder,L=sys.argv[1],int(sys.argv[2])
    res=pooled(folder,L)
    report(res)
    if len(sys.argv)>3:
        for label,rows in zip(('flow','effects','location','projection'),res):
            output(rows,sys.argv[3]+'-'+label+'.csv')
