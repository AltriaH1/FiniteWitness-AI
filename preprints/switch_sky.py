"""A comparison with free sky direction at the common reference clock.
Run beside check_epoch.py and the same Switch-visits.csv. Standard library.
"""
from check_epoch import (Q,T,YEAR,MINF,MAXF,V,J,L,N,DIGEST,REF,read,
    inverse_rows,dot,decode,invert,CORE)
from itertools import combinations
from collections import Counter

G=500
BAND=((Q(0),Q(2813)),(Q(-17,4),Q(17,4)),(Q(-7,4),Q(7,4)),(Q(-3,2),Q(3,2)))
SCALE=1<<52
FACS=(100,29,100,100)
WITNESS={"sgn": 1, "u": "-2595.19123736371338087839050443449535", "v": "1.07504987978691475656848540631966638", "x": "-0.140987312144220369346261162532248552", "y": "-0.128119841783959012067868301910533425"}
K=[197,293,460,502,519,529,531,545,554,749,837,1077,1080,1084,1100,1151,1283,
   1343,1347,1354,1356,1497,1574,1612,1655,1673]
S=[293,519,749,1497,1612,1655]
PAT=[1,-1,1,1,-1,1]
P=[293,519,749,1612,1655]
DAYS=[197,460,502,837,1080,1655]


def check_pivots(X,pivots,h):
    assert len(set(pivots))==len(pivots)==5
    A=[[1,*x] for x,m in X]
    M=[A[i]for i in pivots]
    tr=list(map(list,zip(*M)))
    inv=[invert(tr,[int(i==j) for i in range(5)]) for j in range(5)]
    cols=list(zip(*inv))
    vmax=0
    for row in A:
        a=[dot(row,c)for c in cols]
        assert all(dot(a,c)==v for c,v in zip(tr,row))
        vmax=max(vmax,sum(map(abs,a)))
    assert (1+vmax)*h<1
    return vmax


def check_day(X,solar,day,h):
    assert len(set(solar))==len(solar)==6
    M=[[1,*X[i][0]] for i in solar]
    b=[day[i]for i in solar]
    A=list(map(list,zip(*M)))+[b]
    z=[0]*5+[1]
    w=invert(A,z)
    assert all(dot(w,a)==v for a,v in zip(A,z))
    floor=1/sum(map(abs,w))
    assert floor>h
    return floor


SCALE=1<<52
FACS=(100,29,100,100)


def root(par,off,i):
    total=0
    while i!=par[i]:
        total+=off[i]
        i=par[i]
    return i,total


def classify(n,edges,tests,box,margin):
    par=list(range(n))
    off=[0]*n
    scale=N*SCALE
    centers=[a+b for a,b in box]
    widths=[b-a for a,b in box]
    w0,w1,w2,w3=widths
    c0,c1,c2,c3=centers
    for i,j,x,y,z,w in edges:
        width=margin+abs(x)*w0+abs(y)*w1+abs(z)*w2+abs(w)*w3
        if width>=2*scale:continue
        mid=x*c0+y*c1+z*c2+w*c3
        lo=-((width-mid)//(2*scale))
        hi=(mid+width)//(2*scale)
        if lo>hi:return 'empty'
        if lo<hi:continue
        u,a=root(par,off,i)
        v,b=root(par,off,j)
        if u==v:
            if a-b!=lo:return 'cycle'
        else:
            par[u]=v
            off[u]=lo+b-a
    for label,challenge in tests.items():
        if len({(p,a-m)for j,m in challenge for p,a in [root(par,off,j)]})==1:return label
    return None


def cover(X,k,tests,h):
    y=[X[i][0] for i in k]
    edges=[(i,j,*[a-b for a,b in zip(y[i],y[j])]) for i,j in combinations(range(len(k)),2)]
    edges.sort(key=lambda e:sum(abs(v)*w for v,w in zip(e[2:],(20,3,10,10))))
    hist=Counter()
    margin=4*h*N*SCALE
    assert margin.denominator==1
    margin=int(margin)
    def walk(box,d):
        kind=classify(len(k),edges,tests,box,margin)
        if kind:
            hist[kind]+=1
            hist['depth']=max(d,hist['depth'])
            return
        assert d<48
        j=max(range(4),key=lambda j:(box[j][1]-box[j][0])*FACS[j])
        l,r=box[j]
        assert (l+r)%2==0
        m=(l+r)//2
        for u in [(l,m),(m,r)]:
            walk(box[:j]+[u]+box[j+1:],d+1)
    box=[tuple(int(x*SCALE)for x in t)for t in BAND]
    assert all(a==b*SCALE for v,t in zip(box,BAND)for a,b in zip(v,t))
    walk(box,0)
    return dict(hist)


def phase(t,r,f,v,n):
    s=t+dot(r,n)
    return f*s+4*v*(s/T)**2


def rows_from(tab,sid):
    f,v,n=decode(REF)
    trial=decode(WITNESS)
    assert trial[0]<f
    assert max(MAXF-f,f-MINF)*YEAR<BAND[0][1]
    assert V+abs(v)<BAND[1][1]
    for j in range(2):assert G*(MAXF+abs(f*n[j]))<BAND[2+j][1]
    X=[];cost=[];margin=Q(0)
    for a,m in zip(tab,sid,strict=True):
        t=Q(int(a['t_ns']),10**9)
        r=[Q(int(a[j+'_ns']),10**9)for j in 'xyz']
        assert dot(r,r)<L**2 and abs(t)<J
        coeff=[t/YEAR,4*(t/T)**2,r[0]/G,r[1]/G]
        y=[round(b*N) for b in coeff]
        err=sum(abs(b-Q(z,N))*u[1]for b,z,u in zip(coeff,y,BAND,strict=True))
        err+=(MAXF+abs(f*n[2]))*abs(r[2])
        err+=Q(4,T**2)*(V+abs(v))*(2*abs(t)*L+L**2)
        margin=max(margin,err)
        X.append((y,m))
        cost.append(m+phase(t,r,*trial)-phase(t,r,f,v,n))
    h=(max(cost)-min(cost))/2
    assert h<Q(1555,10000) and margin<Q(1,1000)
    print('upper',float(h),'linear approximation bound',float(margin))
    return X


def extend_sidereal(X,h):
    # On the six assigned rows the signed deficits have weighted sum
    # h-h0. Inverting the same six equations controls every other row.
    A=[[1,*[Q(u,N) for u in x]]for x,j in X]
    M=[A[i]+[j]for i,j in zip(S,PAT)]
    B=inverse_rows(M);w=B[-1]
    z=[dot(row,[X[i][1]for i in S])for row in B]
    assert all(y*j>0 for y,j in zip(w,PAT))
    assert sum(map(abs,w))==1 and 0<z[5]<h
    reach=Q(0)
    for a,(x,m)in zip(A,X,strict=True):
        coef=[dot(a,c)for c in zip(*B[:5])]
        assert dot(coef,PAT)==0
        ratio=max(abs(c/p)for c,p in zip(coef,w))
        bound=abs(m-dot(a,z[:5]))+ratio*(h-z[5])+h
        reach=max(reach,bound)
    print('six-row extension',float(reach))
    assert reach<1


def verify(K=K):
    if not __debug__:raise RuntimeError('Enable assertions')
    tab,A,x,day,sid,err=read()
    X=rows_from(tab,sid)
    h=Q(157,1000)
    assert len(set(K))==len(K) and set(P+S+DAYS)<=set(K)
    assert all(tab[i]['absent']=='1' for i in K)
    assert len(set(sid[i]for i in K))>1
    print('all-sky test uses',len(K),'visits')
    print('zero mass',float(check_pivots(X,P,h)),'day floor',float(check_day(X,DAYS,day,h)))
    extend_sidereal(X,h)
    tests={'constant':[(K.index(i),0)for i in P],
           'day':[(K.index(i),day[i])for i in DAYS],
           'sidereal':[(K.index(i),sid[i])for i in S]}
    print('cover',cover(X,K,tests,h))
    print('PASS. Only the sidereal template can attain the upper bound or less.')


if __name__=='__main__':verify()
