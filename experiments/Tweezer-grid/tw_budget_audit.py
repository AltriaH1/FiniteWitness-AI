"""Recompute all sensitivity scores with no training code or project imports.
Call in this directory with Figure3_and_S15.zip as the only argument.
"""
import io,csv,hashlib,sys,zipfile
import numpy as np
from scipy.spatial.distance import pdist


def rows(name):
    with open('Tweezer-'+name+'.csv',encoding='ascii',newline='')as fp:
        return list(csv.DictReader(fp))


def display(file):
    d=rows('shot-table')
    data={(row['id'],row['fit']):row for row in d}
    assert len(data)==len(d)==150
    trials=[('relabel','thousand','2000to1000'),
            ('cross','matched_init',None),('cross','matched_later',None),
            ('match1000','position','1000'),('match500','position','500')]
    inputs={name:rows(name) for name,_,_ in trials}
    summary=[]
    with zipfile.ZipFile(file)as z:
        paths=sorted(p for p in z.namelist() if p.endswith('independent_set_sizes.npz')
            and '__MACOSX' not in p and int(p.split('/')[1].split('x')[0]) in (12,14,17,19))
        assert len(paths)==50 and all(len(r)==50 for r in inputs.values())
        for i,p in enumerate(paths):
            side=int(p.split('/')[1].split('x')[0])
            key=hashlib.sha256(('Tweezer labels, 31 Dec 2026/'+p).encode()).hexdigest()
            with np.load(io.BytesIO(z.read(p)),allow_pickle=False)as f:
                a=np.stack((f['xs'],f['ys']+side-26),axis=1)
            if a.min()<0 or a.max()>=side:a-=a.min(0)
            a=a[sorted(range(len(a)),key=lambda j:hashlib.sha256(f'{key}/{j}'.encode()).digest())]
            t=pdist(a,'sqeuclidean')<=2
            s=[]
            for name,col,fit in trials:
                r=inputs[name][i]
                assert key==r['id']
                y=np.frombuffer(r[col].encode(),dtype=np.uint8).astype(int).reshape(a.shape)-65
                assert 0<=y.min()<=y.max()<side and len(set(map(tuple,y)))==len(y)
                hits=max(np.count_nonzero((v==y).all(1))
                    for j in (a,a[:,::-1]) for v in (j,side-1-j,
                    np.column_stack((j[:,0],side-1-j[:,1])),
                    np.column_stack((side-1-j[:,0],j[:,1]))))
                q=pdist(y,'sqeuclidean')<=2
                score=2*(q&t).sum()/(q.sum()+t.sum())
                if fit is not None:
                    diag=data[key,fit]
                    assert hits==int(diag['correct']) and abs(float(diag['F1'])-score)<1.e-12
                    assert int(diag['total'])==int(t.sum())
                s.append([hits,hits==len(a),hits/len(a),score])
            summary.append(s)
    arr=np.array(summary)
    for i,(name,col,fit) in enumerate(trials):
        v=arr[:,i]
        print(name,col,*v[:,:2].sum(0).astype(int),*np.round(v[:,2:].mean(0),6))
        if fit is not None:
            d0=[a for a in d if a['fit']==fit]
            print('  long links in two initial masks',
                  *[sum(int(x[k])for x in d0)for k in ('far','far2')])
    print('change (-,0,+)',np.unique(np.sign(arr[:,3,0]-arr[:,0,0]),return_counts=True))


if __name__=='__main__':display(sys.argv[1])
