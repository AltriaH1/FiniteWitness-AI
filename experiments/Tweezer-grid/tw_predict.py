"""Estimate unlabelled sites. This entry point does not ask for any
evaluation coordinates, post-processed outcomes, or common-site masks."""
import os
for _ in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS',
          'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[_]='1'
from pathlib import Path
import sys,time
import numpy as np
from tw_source import Source,DEV,TEST,side,idcode
from tw_pairs import step
from tw_fit import examples,fit
from tw_geometry import (fields,initial,elastic,orient,rotate,snap,hungarian,scores)
from tw_opt import neighbours,roundtrip
from tw_patch import patches
from tw_strip import strips

TASKS=('king','one','two','axis','short','four')


def solve(F,d,full=True):
    """Three initial embeddings, short annealing, a second stage and
    coherent displacements. Seeds do not depend on filename or array ID."""
    W=scores(F)
    N=neighbours(d)
    best=(-np.inf,None)
    for offset in (0.,1.,-.6):
        p,D=initial(F,d,offset)
        p=elastic(F,p,D,d)
        p=rotate(p,orient(F,p))
        p=hungarian(snap(F,p,d),d)
        z,r=roundtrip(p,d,W,N,2204,5.,70)
        if r>best[0]:
            best=r,z
    z,r=roundtrip(best[1],d,W,N,5,8.,180)
    if r>best[0]:
        best=r,z
    p,r=patches(best[1],d,W,N)
    p,r=strips(p,d,W,N)
    for k,temp in enumerate((11.,6.,8.) if full else ()):
        z,v=roundtrip(p,d,W,N,673+59*k,temp,130)
        z,v=patches(z,d,W,N)
        z,v=strips(z,d,W,N)
        if v>r+1e-5:
            p,r=z,v
    # A final single-site adjustment, giving priority to short links.
    p,_=roundtrip(p,d,scores(F,4.,.5),N,0,0.,1)
    assert p.min()>=0 and p.max()<d and len(np.unique(p,axis=0))==len(p)
    return p


def train(records):
    X,y=examples(records)
    return {k:fit(X,y,k) for k in TASKS}


def predict(models,x,d):
    X=step(x)
    assert np.isfinite(X).all()
    L={k:m.decision_function(X) for k,m in models.items()}
    return solve(fields(L,len(x)),d)


def permute(x):
    # Reinitialize in every array. Preserve each row's marginal exactly.
    return np.random.default_rng(8027481).permuted(x,axis=1)


def encode(p):
    return ''.join(chr(65+int(j)) for j in p.ravel())


def run(src,sizes,models,dest):
    start=time.time()
    with Path(dest).open('x',encoding='ascii',newline='') as fp:
        fp.write('id,position,shuffled\n')
        for i,name in enumerate(src.select(sizes)):
            x=src.shots(name)
            d=side(name)
            a=predict(models,x,d)
            b=predict(models,permute(x),d)
            fp.write(f'{idcode(name)},{encode(a)},{encode(b)}\n')
            fp.flush()
            print('Committed locally',i+1,round(time.time()-start,2),flush=True)


def main(file,dest):
    src=Source(file)
    if Path(dest).exists():
        raise FileExistsError(dest)
    models=train(src.training(f) for f in src.select(DEV))
    run(src,TEST,models,dest)


if __name__=='__main__':
    main(*sys.argv[1:])
