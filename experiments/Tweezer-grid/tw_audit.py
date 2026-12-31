"""Second implementation of the primary measurements.
Reconstruct row order, lattice symmetries and pair comparisons without
importing the estimator or either scorer. Supply the original archive
and the two committed predictions followed by the two score sheets.
"""
import csv,hashlib,io,json,sys,zipfile
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.spatial.distance import pdist


def table(file):
    with Path(file).open(encoding='ascii',newline='') as fp:
        return list(csv.DictReader(fp))


def equal(v,x):
    if np.isnan(v):
        assert np.isnan(float(x))
    else:
        assert abs(v-float(x))<2.e-8, (v,x)


def variants(y,d):
    p=y.copy()
    for _ in range(4):
        yield p
        yield p[:,::-1]
        p=np.column_stack([d-1-p[:,1],p[:,0]])


def raw(x,y,d,code,mode,r):
    k=np.frombuffer(code.encode('ascii'),dtype=np.uint8).astype(int)-65
    k=k.reshape(y.shape)
    good=max(((k==v).all(1)).sum()for v in variants(y,d))
    equal(good,r[mode+'hit'])
    equal(int(good==len(k)),r[mode+'exact'])
    equal(good/len(k),r[mode+'accuracy'])
    u=pdist(y,metric='sqeuclidean')
    v=pdist(k,metric='sqeuclidean')
    for name,ds in zip(('king','axial','diagonal','second','knight'),((1,2),(1,),(2,),(4,),(5,))):
        a=np.isin(u,ds)
        b=np.isin(v,ds)
        equal(2*(a&b).sum()/(a.sum()+b.sum()),r[mode+name+'_F1'])
    if not mode:
        y01=u<=2
        t=np.corrcoef(x)[np.triu_indices(len(x),1)]
        if np.isfinite(t).all():
            order=np.argsort(np.round(t,12),kind='stable')
            lower=order[:y01.sum()]
            amb=np.isclose(t,t[lower[-1]],rtol=0,atol=2e-12).sum()
            assert abs(y01[lower].mean()-float(r['pearson_F1']))<=max(1.e-8,(amb-1)/y01.sum())


def check(archive,predictions,binary,sa,sb):
    file=zipfile.ZipFile(archive)
    paths=sorted(p for p in file.namelist() if p.endswith('independent_set_sizes.npz')
        and '__MACOSX' not in p and int(p.split('/')[1].split('x')[0]) in [12,14,17,19])
    assert len(paths)==50
    rec={}
    keys={}
    for name,p,a in zip(paths,table(predictions),table(sa),strict=True):
        d=int(a['side'])
        key=hashlib.sha256(('Tweezer labels, 31 Dec 2026/'+name).encode()).hexdigest()
        assert p['id']==a['id']==key
        with np.load(io.BytesIO(file.read(name)),allow_pickle=False) as f:
            pos=np.column_stack([f['xs'],f['ys']+d-26])
            if pos.min()<0 or pos.max()>=d:
                pos-=pos.min(0)
            x=f['rydberg_populations']
        order=sorted(range(len(pos)),key=lambda j:hashlib.sha256(f'{key}/{j}'.encode()).digest())
        y=pos[order]
        g=max(tuple(sorted(map(tuple,q)))for q in variants(y,d))
        keys[key]=g
        rec[key]=(d,set(map(tuple,y)))
        raw(x[order],y,d,p['position'],'',a)
        raw(x[order],y,d,p['shuffled'],'null_',a)
    aa=table(sa)
    for a in aa:
        for b in aa:
            assert (keys[a['id']]==keys[b['id']])==(a['geometry']==b['geometry'])
    bb=table(sb)
    assert len(bb)==250
    cursor=0
    vals=np.fromfile(binary,dtype='<i4').reshape((-1,4))
    for i,r in enumerate(bb):
        mode=['half','quarter','gap3','gap5','gap7'][i//50]
        assert r['task']==mode and r['id']==aa[i%50]['id']
        assert r['layout']==aa[i%50]['geometry']
        d,s=rec[r['id']]
        v=int(r['id'][:8],16)
        pts=[]
        for j in range(d):
            for k in range(d):
                if mode=='half':
                    take=(j+k+v)%2==0
                elif mode=='quarter':
                    take=(2*(j%2)+k%2)==v%4
                else:
                    take=2*min(j,k,d-1-j,d-1-k)+1>=int(mode[-1])
                if take:
                    pts.append((j,k)in s)
        y=np.array(pts)
        equal(len(y),r['cells'])
        equal(y.sum(),r['atoms'])
        u=vals[cursor:cursor+len(y)]
        cursor+=len(y)
        for j,h in enumerate(('geometry','means','joint','shuffled')):
            delta=u[y,j][:,None]-u[~y,j][None,:]
            auc=(np.mean(delta>0)+.5*np.mean(delta==0)) if delta.size else np.nan
            equal(auc,r[h])
        b=(u[:,2]>=0)
        equal((b==y).sum(),r['correct'])
        equal(int((b==y).all()),r['all_right'])
        equal((b&y).sum(),r['atom_hit'])
        equal((~b&~y).sum(),r['hole_hit'])
    assert cursor==len(vals)
    print('Validated',len(aa),'placements and controls,',len(set(keys.values())),
          'layouts,',len(bb),'mask evaluations,',cursor,'target questions')


if __name__=='__main__':
    check(*sys.argv[1:])
