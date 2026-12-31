"""Exploratory positive-proportionality witness for graph twins."""
from tw_source import Source,DEV,TEST,side,idcode
from tw_score import target
import sys,csv,numpy as np
from pathlib import Path
from scipy.stats import hypergeom


def twins(D):
    # A transposition preserves a simple graph iff the rows agree outside
    # the two sites. Repeat the criterion with two distance labels.
    def delta(B):
        z=B@B.T
        a=z.diagonal()
        return a[:,None]+a-2*z-2*B*B
    g=(D==1)|(D==2)
    r=delta(np.where(g,D,0))==0
    for i,j in zip(*np.where(np.triu(delta(g.astype('i'))==0,1))):
        yield i,j,bool(r[i,j])


def tails(a,j):
    y=a[j]
    n=a.shape[1]
    m=a.sum(1)
    t=a[:,y].sum(1)
    return hypergeom.sf(t-1,n,m,m[j]),hypergeom.cdf(t,n,m,m[j])


def run(src):
    for f in src.names:
        c=target(src,f)
        D=((c[:,None,:]-c)**2).sum(2)
        x=src.shots(f)
        for i,j,colored in twins(D):
            pi,ni=tails(x,i)
            pj,nj=tails(x,j)
            q=np.minimum(np.maximum(pi,nj),np.maximum(pj,ni))
            q[[i,j]]=np.inf
            k=int(np.argmin(q))
            if np.maximum(pi[k],nj[k])>np.maximum(pj[k],ni[k]):
                i,j=j,i
            def table(h):
                y,z=x[h],x[k]
                return [int(((y==a)&(z==b)).sum()) for a in range(2)for b in range(2)]
            row=dict(id=idcode(f),side=side(f),n=len(x),colored=int(colored),
                subset='test' if side(f) in TEST else 'fit',
                i=i,j=j,k=k,blocks_i=int(D[i,k]),blocks_j=int(D[j,k]),
                common=int((D[i]<=2).sum()-1-int(D[i,j]<=2)),
                values_i=' '.join(map(str,table(i))),values_j=' '.join(map(str,table(j))),
                one=float(q[k]))
            yield row


def every(src):
    cases=list(run(src))
    tests=sum(2*(r['n']-2) for r in cases)
    for r in cases:
        r['corrected']=min(1.,tests*r['one'])
    return sorted(cases,key=lambda q:q['one'])


def main(archive,output):
    src=Source(archive)
    cases=every(src)
    with Path(output).open('x',encoding='ascii',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=list(cases[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(cases)
    print('twins, directions',len(cases),sum(2*(r['n']-2)for r in cases))
    for col in (0,1):
        rows=[r for r in cases if r['colored']==col]
        print('colored',col,len(rows),'rejected',sum(r['corrected']<.05 for r in rows))
        for r in rows[:6]:
            print(r['id'][:10],r['common'],r['i'],r['j'],r['k'],
                  r['blocks_i'],r['blocks_j'],r['values_i'],r['values_j'],
                  '%.4g'%r['one'],'%.4g'%r['corrected'])


if __name__=='__main__':
    main(*sys.argv[1:])
