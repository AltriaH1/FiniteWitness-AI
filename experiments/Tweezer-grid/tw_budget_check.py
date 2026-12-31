"""Inspect the failure on the same 1,000 observations under two fits.
This post-evaluation diagnostic may read the reference coordinates.
"""
from tw_budget import *
from tw_score import quality, target, decode, read_predictions
from tw_pairs import labels
from tw_geometry import distances
from scipy.special import expit
from scipy.spatial import procrustes


def replay(s,folder):
    fit2=train(crossed(s))
    for j,(name,perm,x) in enumerate(matrices(s)):
        feats=step(x[:,:1000])
        pred={k:v.decision_function(feats)for k,v in fit2.items()}
        np.savez(Path(folder)/f'B2000to1000-{j}.npz',**pred)
        if j%10==9:print(j+1,flush=True)


def metrics(L,c,d):
    F=fields(L,len(c))
    Y=labels(c)
    y=Y<=2
    i,j=np.triu_indices(len(c),1)
    v,u,o,g,w,t=F
    z=v[i,j]
    a=z.argsort()[::-1][:int(y.sum())]
    pair_recall=y[a].mean()
    axis_rate=((u[i,j][y]>0)==(Y[y]==1)).mean()
    A=expit(1.75*(v-1.65))
    B=expit(1.5*(t-1.75))*expit(1-v)
    q=(A+.38*B)@(A+.38*B)
    H=v+1.55*np.log(.12+q)
    reliable=H>2.8
    strong=(t>2.4)&(q>.44)&~reliable
    def nums(selection,out):
        ix=selection[i,j]
        return int(ix.sum()),int((ix&out).sum()),int((ix&(Y>=16)).sum())
    r,err,far=nums(reliable,Y>2)
    s,miss,far2=nums(strong,(Y<4)|(Y>5))
    p,D=initial(F,d)
    return dict(rank=pair_recall,axis=axis_rate,score=np.median(z[y]),
                recall=r-err,total=int(y.sum()),keep=r,wrong=err,far=far,
                strong=s,misclassified=miss,far2=far2,mds_error=procrustes(c,p)[2])


def results(s,folder):
    old=read_predictions(s,TEST,'Tweezer-relabel.csv')
    new={t:read_predictions(s,TEST,'Tweezer-match%d.csv'%t) for t in (500,1000)}
    for j,(name,perm,x) in enumerate(matrices(s)):
        c=target(s,name)
        d=side(name)
        for variant in ('2000to1000',1000,500):
            pred=old[j]['thousand'] if isinstance(variant,str) else new[variant][j]['position']
            pos=decode(pred,len(c),d)
            acc=quality(pos,c,d)
            with np.load(Path(folder)/f'B{variant}-{j}.npz',allow_pickle=False)as data:
                row=metrics(data,c[perm],d)
            yield dict(id=idcode(name),side=d,n=len(c),fit=variant,correct=acc['hit'],
                       exact=acc['exact'],accuracy=acc['accuracy'],F1=acc['king_F1'],**row)


if __name__=='__main__':
    archive,folder,dest=sys.argv[1:4]
    s=Source(archive)
    if '--cached' not in sys.argv[4:]:
        replay(s,folder)
    rows=list(results(s,folder))
    with Path(dest).open('x',encoding='ascii',newline='') as fp:
        out=csv.DictWriter(fp,list(rows[0]),lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
