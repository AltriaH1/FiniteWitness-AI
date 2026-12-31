"""Score the primary held-out masks or development-only smoke tests."""
from collections import defaultdict
import csv,sys
from pathlib import Path
from tw_hide import (Source,TASKS,VERSIONS,TEST,side,idcode,seed_phase,hidden_grid,
                     observed,references,np,SCALE)
from tw_score import geom
from sklearn.metrics import roc_auc_score

# Minimum mean joint AUC, and minimum advantages over geometry, means,
# and an independently refit model on unsynchronized measurements.
LIMIT={'half':(.90,.30,.04,.025),'quarter':(.975,.35,.03,.02),
       'gap3':(.75,.20,.05,.04),'gap5':(.62,.10,.025,.02),
       'gap7':(.56,.04,.00,.00)}


def unpack(archive,predictions,sizes=TEST):
    src=Source(archive)
    with Path(predictions).open('rb') as fp:
        for mode in TASKS:
            for f in src.select(sizes):
                phase=seed_phase(f,mode)
                t=hidden_grid(mode,phase,side(f))
                n=len(t)
                a=fp.read(n*len(VERSIONS)*4)
                L=np.frombuffer(a,dtype='<i4').reshape(n,len(VERSIONS))
                _,c=observed(src,f)
                y=references(c,t,side(f))
                yield mode,f,phase,c,t,y,L
        assert fp.read()==b''


def scores(y,L):
    out={}
    for name,v in zip(VERSIONS,L.T):
        out[name]=float(roc_auc_score(y,v)) if y.any() and not y.all() else np.nan
    u=L[:,2]
    a=(u>=0)
    out['correct']=int((a==y).sum())
    out['all_right']=int((a==y).all())
    out['atom_hit']=int((a&y).sum())
    out['hole_hit']=int((~a&~y).sum())
    out['brier']=float(np.mean((1/(1+np.exp(-u/SCALE))-y)**2))
    return out


def summary(archive,predictions,sizes=TEST):
    for mode,f,phase,c,t,y,L in unpack(archive,predictions,sizes):
        yield dict(id=idcode(f),side=side(f),geometry=geom(c,side(f)),task=mode,phase=phase,
                   cells=len(t),atoms=int(y.sum()),**scores(y,L))


def metric(rows,field):
    grouped=defaultdict(list)
    for r in rows:
        if np.isfinite(r[field]):
            grouped[r['geometry']].append(r[field])
    return np.mean([np.mean(vals) for vals in grouped.values()])


def report(rows):
    for mode in TASKS:
        sel=[r for r in rows if r['task']==mode]
        vals=[metric(sel,f) for f in VERSIONS]
        g,m,j,s=vals
        seen=sum(np.isfinite(r['joint'])for r in sel)
        ok=all(v>=h for v,h in zip([j,j-g,j-m,j-s],LIMIT[mode]))
        print(mode,len(sel),'ranked',seen,'auc',np.round(vals,6),'pass',ok,
              'all sites',int(sum(r['all_right']for r in sel)))


def main(archive,predictions,out):
    rows=list(summary(archive,predictions))
    with Path(out).open('x',encoding='ascii',newline='') as fp:
        writer=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        for r in rows:
            writer.writerow({k:(f'{v:.9f}' if isinstance(v,(float,np.floating)) else v)
                             for k,v in r.items()})
    report(rows)


if __name__=='__main__':
    main(*sys.argv[1:])
