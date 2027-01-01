"""Check five overlapping four-level tests with integer and rational bounds."""
from fractions import Fraction as F
from itertools import combinations,product
from math import isqrt,prod
from spin_phase_certificate import S,RAD,trig,PHI


def ratio(data,i,j):
    p,q=data[i,i][0],data[j,j][0]
    hi=min(data[i,j][0],data[j,i][0])+RAD
    lo=max(data[i,j][0],data[j,i][0])-RAD
    assert min(p,q)>RAD and 0<lo<=hi
    return (F(lo,isqrt((p+RAD)*(q+RAD))+1),F(hi,isqrt((p-RAD)*(q-RAD))))


def times(x,y):
    p=[s*t for s in x for t in y]
    return min(p),max(p)


def band(data,ids,w):
    i,j,k=ids
    pairs=[(i,j),(j,k),(k,i)]
    a,b,c=[ratio(data,*p) for p in pairs]
    t=sum(data[p][1] for p in pairs)
    x,y=trig((t+256)%512-256)
    alpha=3*w*PHI/256
    def box(p,q):
        dev=F(2,S)+F(abs(q)+2,S)*alpha+alpha**2/2
        return max(-1,F(p,S)-dev),min(1,F(p,S)+dev)
    r=times(times(a,b),c)
    U,V=times(r,box(x,y)),times(r,box(y,x))
    x0=1-sum(s[1]**2 for s in (a,b,c))+2*U[0]
    x1=1-sum(s[0]**2 for s in (a,b,c))+2*U[1]
    assert x1>0
    return (max(0,x0),x1),V


def scalar(data,ids,w):
    band4=[band(data,ids[:k]+ids[k+1:],w) for k in range(4)]
    ds=[q[0]for q in band4]
    T=[q[1]for q in band4]
    ol=sum(q[i%2]*(-1)**i for i,q in enumerate(T))
    oh=sum(q[1-i%2]*(-1)**i for i,q in enumerate(T))
    o=max(ol**2,oh**2)
    def vertex(v):
        b=sum(v)**2-2*sum(x*x for x in v)
        g=prod(v)
        root=F(isqrt(g.numerator*S*S//g.denominator),S)
        return b+8*root-4*o
    # Separately concave in each nonnegative principal minor.
    return min(map(vertex,product(*ds))),ds,(ol,oh)


def verify(data):
    rows=[]
    for labels in combinations([1,2,4,5,6],4):
        step=[(scalar(data,labels,w)[0]*10**7)//1 for w in (1,2)]
        assert min(step)>0
        rows.append([''.join(map(str,labels)),*step])
    return rows


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    import sys
    from spin_phase import intervals
    rows=verify(intervals(sys.argv[1])['S10-3'])
    for row in rows:print(*row)
    if '--save' in sys.argv:
        import csv
        with open('Spin-phase-local.csv','w',encoding='ascii',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(['levels','slack_halfbin_1e7','slack_onebin_1e7'])
            w.writerows(rows)
