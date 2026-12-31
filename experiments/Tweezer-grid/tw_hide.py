"""Fit a separate four-way comparison for each type of missing region.
No predictions from the unlabelled-array task are used here.
"""
import os
for _ in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS',
          'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[_]='1'
import sys,hashlib,time
from pathlib import Path
import numpy as np
from tw_source import Source,side,DEV,TEST,idcode
from tw_veil import (query,project,near_features,references,data_matrix,classifier)
from tw_rim import annuli,summaries,outer

TASKS={'half':2,'quarter':4,'gap3':1,'gap5':1,'gap7':1}
VERSIONS=('geometry','means','joint','shuffled')
SCALE=10000


def seed_phase(f,mode):
    # One newly selected phase for each held-out member of the archive.
    return int(idcode(f)[:8],16)%TASKS[mode]


def hidden_grid(mode,phase,d):
    if mode.startswith('gap'):
        return outer(d,(int(mode[3])+1)//2)[0]
    return query(d,mode,phase)


def observed(src,f):
    # Masker. The predictor below receives only the output of its filters.
    x=src.shots(f)
    a,b=src.ordered(f,['xs','ys'])
    d=side(f)
    c=np.stack([a,b+d-26],axis=1)
    if c.min()<0 or c.max()>=d:
        c-=c.min(0)
    assert c.min()>=0 and c.max()<d and len(np.unique(c,axis=0))==len(c)
    return x,c[src.order(f,len(c))]


def shuffled(x,c):
    # Stable even if the hidden locations or their number change.
    return np.vstack([np.random.default_rng(24995+100*i+j).permutation(row)
                      for (i,j),row in zip(c,x)])


def views(mode,phase,d,x,c):
    if mode.startswith('gap'):
        r=(int(mode[3])+1)//2
        target,offsets,H,V=annuli(x,c,d,r)
        blocks=summaries(target,offsets,H,V)
        scratch=summaries(*annuli(shuffled(x,c),c,d,r))
    else:
        target=query(d,mode,phase)
        a,b=project(x,c,target,d)
        blocks=near_features(a,b,target,d)
        scratch=near_features(shuffled(a,b),b,target,d)
    # Geometry and single-site means do not change after shuffling.
    for j in (0,1):
        assert np.allclose(blocks[j],scratch[j],rtol=.00001,atol=.00001)
    return target,blocks+(scratch[2],)


def matrix(g,h):
    return data_matrix(g,h) if h<3 else np.column_stack([g[0],g[1],g[3]])


def train(source,mode):
    data=[[]for _ in VERSIONS]
    labels=[]
    for f in source.select(DEV):
        x,c=source.training(f)
        for phase in range(TASKS[mode]):
            t,blocks=views(mode,phase,side(f),x,c)
            labels.append(references(c,t,side(f)))
            for stack,b in zip(data,blocks):
                stack.append(b)
    Y=np.concatenate(labels)
    columns=tuple(np.vstack(stack)for stack in data)
    return [classifier().fit(matrix(columns,j),Y) for j in range(len(VERSIONS))]


def encode(models,blocks):
    logits=[model.decision_function(matrix(blocks,j))for j,model in enumerate(models)]
    a=np.rint(SCALE*np.column_stack(logits))
    assert np.isfinite(a).all() and np.max(np.abs(a))<2**31
    return a.astype('<i4').tobytes()


def deliver(src,mode,models,sizes,fp):
    for f in src.select(sizes):
        x,c=observed(src,f)
        phase=seed_phase(f,mode)
        t,blocks=views(mode,phase,side(f),x,c)
        assert np.array_equal(t,hidden_grid(mode,phase,side(f)))
        fp.write(encode(models,blocks))
    fp.flush()


def main(archive,output):
    start=time.time()
    src=Source(archive)
    with Path(output).open('xb')as fp:
        for mode in TASKS:
            models=train(src,mode)
            print('trained',mode,round(time.time()-start,1),flush=True)
            deliver(src,mode,models,TEST,fp)
            print('committed locally',mode,round(time.time()-start,1),flush=True)


if __name__=='__main__':
    main(*sys.argv[1:])
