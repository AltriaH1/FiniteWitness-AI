"""Match the number of training and test shots without changing the decoder.
Run from the Tweezer-grid directory. The optional cache stores only model
outputs, never test coordinates, and is not needed to evaluate the file.
"""
from tw_predict import *
from tw_repeat import crossed
import csv


def matrices(src):
    stream=np.random.default_rng(711209)
    for name in src.select(TEST):
        x=src.shots(name)
        rows=stream.permutation(len(x))
        trial=stream.permutation(x.shape[1])
        yield name,rows,np.ascontiguousarray(x[rows][:,trial])


def measure(src,limit,destination,cache=None):
    start=time.time()
    if Path(destination).exists():
        raise FileExistsError(destination)
    assert limit in (500,1000,2000)
    if cache:
        Path(cache).mkdir(exist_ok=True)
    models=train((x[:,:limit],c)for x,c in crossed(src))
    print('fit',limit,round(time.time()-start,1),flush=True)
    with Path(destination).open('x',encoding='ascii',newline='')as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(['id','position'])
        for n,(name,rows,x) in enumerate(matrices(src)):
            X=step(x[:,:limit])
            L={k:m.decision_function(X)for k,m in models.items()}
            if cache:
                np.savez(Path(cache)/f'B{limit}-{n}.npz',**L)
            p=solve(fields(L,len(x)),side(name))[np.argsort(rows)]
            w.writerow([idcode(name),encode(p)])
            fp.flush()
            if n%5==4:
                print('done',limit,n+1,round(time.time()-start,1),flush=True)


if __name__=='__main__':
    measure(Source(sys.argv[1]),int(sys.argv[2]),sys.argv[3],*sys.argv[4:])
