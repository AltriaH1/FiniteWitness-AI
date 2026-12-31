"""Score predictions, detect repeated geometries and check overlapping shots.
Do not run this module on evaluation cases before freezing the predictions.
"""
import csv,hashlib,sys
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
from tw_source import Source,TEST,side,idcode
from tw_pairs import labels,unit


def d4(p,d):
    for e in (p,p[:,::-1]):
        for v in ([0,0],[1,0],[0,1],[1,1]):
            yield np.where(v,d-1-e,e)


def decode(s,n,d):
    a=np.array([ord(c)-65 for c in s],dtype=int).reshape((n,2))
    assert a.min()>=0 and a.max()<d and len(np.unique(a,axis=0))==n
    return a


def align(p,c,d):
    def merit(a):
        return (((a==c).all(1)).sum(),-((a-c)**2).sum())
    return max(d4(p,d),key=merit)


def target(src,f):
    # The square uses the same rigid grid origin as in the development files.
    d=side(f)
    x,y=src.ordered(f,['xs','ys'])
    a=np.stack([x,y+d-26],axis=1)
    # A global frame shift cannot change the geometry of an array.
    if a.min()<0 or a.max()>=d:
        a=a-a.min(0)
    assert a.min()>=0 and a.max()<d and len(np.unique(a,axis=0))==len(a)
    return a[src.order(f,len(a))]


def rotations(c,d):
    for a in d4(c,d):
        v=a[:,0]*d+a[:,1]
        o=np.argsort(v)
        yield v[o].astype('>u2').tobytes(),o


def geom(c,d):
    key=min(k for k,o in rotations(c,d))
    return hashlib.sha256(bytes([d])+key).hexdigest()[:18]


def shots_by_frame(x,c,d):
    key=min(k for k,o in rotations(c,d))
    for k,o in rotations(c,d):
        if k==key:
            yield Counter(
                row.tobytes() for row in np.packbits(x[o].T,axis=1))


def quality(p,c,d):
    a=align(p,c,d)
    gap=np.abs(a-c)
    good=(gap==0).all(1)
    scores=dict(hit=int(good.sum()),accuracy=float(good.mean()),
                exact=int(good.all()),rmse=np.sqrt((gap*gap).sum()/len(c)))
    g=labels(c)
    h=labels(a)
    for k,t in [('king',(1,2)),('axial',(1,)),('diagonal',(2,)),
                ('second',(4,)),('knight',(5,))]:
        ref=np.isin(g,t)
        got=np.isin(h,t)
        both=int((ref&got).sum())
        scores[k+'_correct']=both
        scores[k+'_pred']=int(got.sum())
        scores[k+'_true']=int(ref.sum())
        scores[k+'_F1']=2*both/max(1,int(got.sum()+ref.sum()))
    return scores


def simple(x,c):
    """Give baselines the true number of links but no labels for ranking."""
    q=x.astype(float)
    m=q.mean(1)
    C=q@q.T/q.shape[1]-np.outer(m,m)
    R=unit(C)
    inv=unit(np.linalg.inv(R+.04*np.eye(len(c))))
    root=.5*(m[:,None]+m-np.sqrt(np.maximum(0,(m[:,None]-m)**2-4*C)))
    pt=np.triu_indices(len(c),1)
    y=labels(c)<=2
    out={}
    for k,j in [('pearson',-R),('partial',inv),('floor',-root)]:
        rank=np.argsort(-j[pt],kind='stable')[:y.sum()]
        out[k+'_F1']=float(y[rank].mean())
    return out


def read_predictions(src,sizes,file):
    with Path(file).open(encoding='ascii',newline='') as fp:
        rows=list(csv.DictReader(fp))
    assert [r['id'] for r in rows]==[idcode(f) for f in src.select(sizes)]
    return rows


def analyze(src,file,sizes=TEST):
    results=[]
    groups=defaultdict(list)
    for f,r in zip(src.select(sizes),read_predictions(src,sizes,file)):
        d=side(f)
        x=src.shots(f)
        c=target(src,f)
        g=geom(c,d)
        fr=list(shots_by_frame(x,c,d))
        earlier=groups[g]
        overlap=max([sum((a&b).values()) for a in fr for b in earlier] or [0])
        earlier.extend(fr)
        row=dict(id=r['id'],side=d,geometry=g,n=len(c),shots=x.shape[1],
                 repeated=x.shape[1]-len(fr[0]),overlap=overlap)
        for mode in ('position','shuffled'):
            v=quality(decode(r[mode],len(c),d),c,d)
            row.update({('null_' if mode=='shuffled' else '')+k:q for k,q in v.items()})
        row.update(simple(x,c))
        results.append(row)
    return results


def write_results(rows,out):
    with Path(out).open('x',encoding='ascii',newline='') as fp:
        writer=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        for r in rows:
            writer.writerow({k:(f'{v:.10f}' if isinstance(v,(float,np.floating)) else v)
                             for k,v in r.items()})


def report(rows):
    grouped=defaultdict(list)
    for r in rows:
        grouped[r['geometry']].append(r)
    def avg(k):
        return np.mean([np.mean([r[k] for r in g]) for g in grouped.values()])
    print(len(rows),'records',len(grouped),'geometries')
    for k in ('accuracy','exact','king_F1','axial_F1','diagonal_F1','second_F1','knight_F1',
              'pearson_F1','partial_F1','floor_F1','null_accuracy','null_king_F1','null_exact'):
        print(k,f'{avg(k):.7f}')
    print('pass',avg('accuracy')>=.9 and avg('exact')>=.40 and avg('king_F1')>=.95
          and avg('king_F1')-avg('pearson_F1')>=.15 and avg('null_accuracy')<=.10)


def main(archive,predictions,out):
    rows=analyze(Source(archive),predictions)
    write_results(rows,out)
    report(rows)


if __name__=='__main__':
    main(*sys.argv[1:])
