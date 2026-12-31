"""Retrospective check for residual links at isolated two-site components.
Use only raw discordant end readings. No attempt to infer quantum coherence.
"""
from tw_exchange import *
import math
from fractions import Fraction


def convolution(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            r[i+j]+=u*v
    return r


def strat(x,y,z,width):
    # Condition on each block's discordance set and both residual margins.
    poly=[1]
    observed=0
    denom=1
    lo=0
    for t in range(0,len(x),width):
        a=slice(t,t+width)
        p,q,h=x[a],y[a],z[a]
        sel=p!=q
        i=p[sel];k=h[sel]
        n=len(k)
        s=int(k.sum())
        l=int(i.sum())
        f=max(0,s+l-n)
        g=min(s,l)
        observed+=int((i&k).sum())
        terms=[math.comb(l,j)*math.comb(n-l,s-j)for j in range(f,g+1)]
        assert sum(terms)==math.comb(n,s)
        lo+=f
        denom*=sum(terms)
        if len(terms)>1 or terms[0]!=1:
            poly=convolution(poly,terms)
    assert sum(poly)==denom
    return Fraction(sum(poly[observed-lo:]),denom)


def analyse(src,cases):
    meta={idcode(f):f for f in src.names}
    for t in cases:
        if t['common']!=0:
            continue
        f=meta[t['id']]
        x=src.shots(f)
        c=target(src,f)
        i,j,k=[t[h]for h in ('i','j','k')]
        dist=lambda a,b:int(((c[a]-c[b])**2).sum())
        assert dist(i,j) in (1,2)
        a=x[i];b=x[j];h=x[k]
        sel=a!=b
        tab=np.array([[((a==p)&sel&(h==q)).sum()for q in range(2)]for p in range(2)])
        S=tab.ravel()
        odds=S[0]*S[3]/(S[1]*S[2])
        record=dict(id=t['id'],side=side(f),i=i,j=j,k=k,d2ik=dist(i,k),d2jk=dist(j,k),
                    counts=' '.join(str(v) for v in S),odds=float(odds))
        for width in (2,5,10,25,100,500,len(a)):
            exact=strat(a,b,h,width)
            record['p'+(str(width) if width<len(a)else 'all')]=float(exact)
        full=hypergeom.sf(int(S[-1])-1,int(S.sum()),int(S[2]+S[3]),int(S[1]+S[3]))
        assert abs(full/record['pall']-1.)<1.e-8
        yield record


def main(archive,out):
    src=Source(archive)
    cases=every(src)
    ds=list(analyse(src,cases))
    print('Directions, all widths',sum(2*(r['n']-2)*7 for r in cases if r['common']==0))
    with Path(out).open('x',encoding='ascii',newline='')as fp:
        w=csv.DictWriter(fp,fieldnames=list(ds[0]),lineterminator='\n')
        w.writeheader()
        for r in ds:
            w.writerow(r)
            print(r['id'][:10],r['counts'],round(r['odds'],3),
                  ['%.4g'%r[k] for k in r if k.startswith('p')])


if __name__=='__main__':
    main(*sys.argv[1:])
