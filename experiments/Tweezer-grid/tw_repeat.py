"""Post-evaluation replay. Alter training and test row order, preserve
simultaneous shots but rearrange time independently in each file.
Also let the original estimator see only the first 1,000 common trials
of the new order. No held-out coordinates go into any prediction.
"""
from tw_predict import *
import csv


def crossed(src):
    stream=np.random.default_rng(6123127)
    for name in src.select(DEV):
        x,c=src.training(name)
        rows=stream.permutation(len(x))
        trial=stream.permutation(x.shape[1])
        yield np.ascontiguousarray(x[rows][:,trial]),c[rows]


def again(archive,destination,short=False):
    start=time.time()
    src=Source(archive)
    stream=np.random.default_rng(711209)
    if Path(destination).exists():
        raise FileExistsError(destination)
    models=train(crossed(src))
    print('fit',round(time.time()-start,1),flush=True)
    with Path(destination).open('x',newline='',encoding='ascii') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(['id','neworder']+(['thousand']if short else []))
        for i,name in enumerate(src.select(TEST)):
            x=src.shots(name)
            rows=stream.permutation(len(x))
            trial=stream.permutation(x.shape[1])
            array=np.ascontiguousarray(x[rows][:,trial])
            def test(v):
                p=predict(models,v,side(name))
                return encode(p[np.argsort(rows)])
            w.writerow([idcode(name),test(array)]+([test(array[:,:1000])]if short else []))
            fp.flush()
            if (i+1)%5==0:
                print('record',i+1,round(time.time()-start,1),flush=True)


if __name__=='__main__':
    again(sys.argv[1],sys.argv[2],'--short' in sys.argv)
