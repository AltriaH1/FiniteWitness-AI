"""Second proof of the switch, independent of check_epoch.py.
Use only the CSV, rational arithmetic and an arc-intersection search.
"""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from pathlib import Path
import csv,hashlib,sys


FILE=Path(__file__).with_name('Switch-visits.csv')
Y=F('31558149.504')
T=250000000
S=2**48
N=10**9
H=F(6,25)
D=N*S
h=int(H*D)
ANCHORS=(4,1244,1697)
CORE=(4,311,366,375,377,458,460,554,837,842,905,1024,1080,1156,1216,1244,1291,1324,1351,1405,1485,1497,1612,1696,1697)


def load():
    assert Y==86400*F('365.25636') and H*D==h
    assert hashlib.sha256(FILE.read_bytes()).hexdigest()=='ba661468d293c7576a4c7a474b965f45dd6d4780c45885546cb169f288ac4220'
    with FILE.open(encoding='ascii')as f:
        data=list(csv.DictReader(f))
    x=F('-0.191256819538464101584567122201274285')
    y=F('-0.0893124085991249501904226803844236176')
    a,b=x.as_integer_ratio()
    c,d=y.as_integer_ratio()
    n=[2*a*b*d*d,2*c*d*b*b,(b*d)**2-(a*d)**2-(b*c)**2]
    k=(b*d)**2+(a*d)**2+(b*c)**2
    assert sum(u*u for u in n)==k*k
    s=[];days=[];ss=[]
    for j,r in enumerate(data):
        t=int(r['t_ns'])
        p=[int(r[q+'_ns']) for q in 'xyz']
        z=t*k+sum(u*v for u,v in zip(n,p))
        s.append(F(z,10**9*k))
        days.append(t//86400000000000)
        ss.append(days[-1]+(10*t-Y*10**9)//(10*Y*10**9))
        assert j==int(r['row']) and days[-1]==int(F(r['utc_mjd']))-59500
    assert len(s)==1699 and all(u<v for u,v in zip(s,s[1:]))
    return s,days,ss,data


def table(s):
    # Always round downward, independently of the nearest-integer table.
    return [(int((x*N)//Y),int((4*x*x*N)//(T*T))) for x in s]


def lagrange(x,p):
    v=[]
    for i,u in enumerate(p):
        b=F(1)
        for j,z in enumerate(p):
            if i!=j:b*=(x-z)/(u-z)
        v.append(b)
    return v


def value(times,y,contacts,omitted=()):
    # A quadratic cancels under third divided differences.
    w=[]
    x=[times[i]for i in contacts]
    for i,u in enumerate(x):
        a=F(1)
        for j,v in enumerate(x):
            if i!=j:a/=u-v
        w.append(a)
    assert all(sum(k*u**p for k,u in zip(w,x))==0 for p in (0,1,2))
    num=sum(k*y[j]for k,j in zip(w,contacts))
    assert num!=0
    radius=abs(num)/sum(map(abs,w))
    target=[y[j]-(radius if k*num>0 else -radius)for k,j in zip(w,contacts)]
    def at(z):
        return sum(a*b for a,b in zip(lagrange(z,x[:3]),target[:3]))
    assert at(x[3])==target[3]
    r=[abs(at(t)-m)for t,m in zip(times,y)]
    assert [i for i,q in enumerate(r)if q==radius]==list(contacts)
    assert [i for i,q in enumerate(r)if q>radius]==list(omitted)
    A=at(F(0));B=(at(Y)-at(-Y))/2
    C=(at(F(T,2))+at(-F(T,2)))/2-A
    assert 364<B<368 and abs(C)<F(1,10)
    print('divided differences',contacts,float(radius),float(B),float(C))
    return radius


def extension(X,patterns):
    # Evaluate the required 3x3 areas directly.
    def area(i,j,k):
        x,y=X[i];a,b=X[j];c,d=X[k]
        return (a-x)*(d-y)-(b-y)*(c-x)
    a,b,c=ANCHORS
    r=area(a,b,c)
    assert r>0
    for i in range(len(X)):
        p=area(i,b,c);q=area(a,i,c);s=area(a,b,i)
        assert p+q+s==r
        for y in patterns:
            v=abs(r*y[i]-p*y[a]-q*y[b]-s*y[c])
            assert v+H*(abs(p)+abs(q)+abs(s)+r)<r


def intersect(arcs,u,v):
    # |A + x|<=h (mod D), where x is in [u,v] and A in each arc.
    if v-u+2*h>=D:return arcs
    pieces=[]
    for a,b in arcs:
        m=-((h-a-u)//D)
        n=(b+v+h)//D
        for k in range(m,n+1):
            lo=max(a,k*D-h-v)
            hi=min(b,k*D+h-u)
            if lo<=hi:pieces.append((lo,hi))
    return pieces


def arc_proof(X,labels,k,end,bmax,depth=45):
    # For each possible origin date j work in the gauge |A|<=h.
    # A is the single unknown residual at j, not an independent offset
    # for each other time. Empty closed-arc intersections reject the box.
    assert set(ANCHORS)<=set(k)
    def diff(i,j):return X[i][0]-X[j][0],X[i][1]-X[j][1]
    order=list(ANCHORS)+[i for i in k if i not in ANCHORS]
    band=[]
    for j in order:
        z=sorted([diff(i,j)for i in order if i!=j],key=lambda q:abs(q[0])+abs(q[1]))
        band.append((z,[diff(i,j)for i in ANCHORS]))
    def rel(a):return a[1]-a[0],a[2]-a[0]
    templates={rel([y[i]for i in ANCHORS]):s for s,y in zip('0ds',labels)}
    assert len(templates)==3
    hist=Counter()
    def check(l,r,b,c):
        for ij,base in band:
            arcs=[(-h,h)]
            for x,y in ij:
                if abs(x)*(r-l)+abs(y)*(c-b)>=D-2*h:continue
                u=x*l if x>0 else x*r
                v=x*r if x>0 else x*l
                u+=y*b if y>0 else y*c
                v+=y*c if y>0 else y*b
                arcs=intersect(arcs,u,v)
                if not arcs:return 'infeasible'
            ok=[]
            for lo,hi in arcs:
                a=[]
                for x,y in base:
                    u=min(x*l,x*r)+min(y*b,y*c)
                    v=max(x*l,x*r)+max(y*b,y*c)
                    m=-((h-lo-u)//D)
                    n=(hi+v+h)//D
                    if m!=n:break
                    a.append(m)
                if len(a)<3 or rel(a)not in templates:break
                ok.append(templates[rel(a)])
            if len(ok)==len(arcs):return ''.join(sorted(set(ok)))
        return None
    def walk(l,r,b,c,d):
        s=check(l,r,b,c)
        if s:
            hist[s]+=1;hist['depth']=max(d,hist['depth'])
            return
        assert d<depth,(l/S,r/S,b/S,c/S)
        if (r-l)*3>(c-b):
            assert (l+r)%2==0
            p=(l+r)//2
            walk(l,p,b,c,d+1)
            walk(p,r,b,c,d+1)
        else:
            assert (b+c)%2==0
            p=(b+c)//2
            walk(l,r,b,p,d+1)
            walk(l,r,p,c,d+1)
    walk(0,int(end*S),-int(bmax*S),int(bmax*S),0)
    print('independent cover',dict(hist),flush=True)
    return hist


def run(k=CORE,fmax=5505,vmax=F(6)):
    if not __debug__:raise RuntimeError('Enable assertions')
    t,a,s,data=load()
    assert all(data[i]['absent']=='1'for i in k)
    assert {460,837,842,1696,1080,458,1324,1497,1612}<=set(k)
    u=value(t,s,(458,1324,1497,1612))
    w=value(t,a,(460,837,842,1696),(462,1698))
    x=value(t,a,(460,837,842,1698),(462,))
    y=value(t,a,(462,837,1080,1696),(1698,))
    z=value(t,a,(462,837,1080,1698))
    assert w<x<u<y<z
    X=table(t)
    pat=[[0]*len(t),a,s]
    extension(X,pat)
    assert F(fmax+vmax,N)<F(1,100000)
    arc_proof(X,pat,k,fmax,vmax)
    print('All tests passed.')


if __name__=='__main__':run()
