"""One date chooses the nearest wrong clock. Exact certificate, Python 3.10+.
Run next to Switch-visits.csv with assertions enabled. No external packages.
This is a phase-sampling design experiment. No measured phases are in the table.
"""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations
import csv
import hashlib


D=Path(__file__).resolve().parent
DIGEST='ba661468d293c7576a4c7a474b965f45dd6d4780c45885546cb169f288ac4220'
REF={"sgn":1,"u":"306.297325047504412978093463936892037","v":"1.07532332808884428714512298469608395","x":"-0.191256819538464101584567122201274285","y":"-0.0893124085991249501904226803844236176"}
T=250000000
YEAR=Q('365.25636')*86400
L=510
J=125000000
V=3
MINF=Q(1,430)
MAXF=Q(1,400)
BAND=((Q(0),Q(5505)),(Q(-6),Q(6)))
N=10**10
H=Q(24,100)
SCALE=1<<48
PIVOT=[4,1244,1697]
CORE=[4,311,366,375,377,458,460,554,837,842,905,1024,1080,1156,1216,1244,1291,1324,1351,1405,1485,1497,1612,1696,1697]
P=462
R=1698


def dot(x,y):
    assert len(x)==len(y)
    return sum(a*b for a,b in zip(x,y))


def stereo(x,y,sgn):
    assert sgn in (1,-1)
    g = 1+x*x+y*y
    return (2*x/g,2*y/g,sgn*(2-g)/g)


def decode(s):
    f = Q(1,415)+Q(s['u'])/T
    v = Q(s['v'])
    n = stereo(Q(s['x']),Q(s['y']),s['sgn'])
    assert dot(n,n)==1 and abs(v)<=V and Q(1,430)<=f<=MAXF
    return f,v,n


def invert(A,b):
    # Exact elimination of a small linear system.
    n=len(A)
    assert len(b)==n and all(len(row)==n for row in A)
    M = [list(map(Q,row))+[Q(c)] for row,c in zip(A,b)]
    for i in range(n):
        j=next(k for k in range(i,n) if M[k][i])
        M[i],M[j]=M[j],M[i]
        M[i]=[a/M[i][i] for a in M[i]]
        for k in range(n):
            if i!=k:
                M[k]=[a-M[k][i]*z for a,z in zip(M[k],M[i])]
    return [row[-1] for row in M]


def inverse_rows(mat):
    tr=list(map(list,zip(*mat)))
    def row(j):
        v=[int(i==j) for i in range(len(mat))]
        a=invert(tr,v)
        assert all(dot(a,y)==b for y,b in zip(tr,v))
        return a
    return list(map(row,range(len(mat))))



def read():
    raw=(D/'Switch-visits.csv').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==DIGEST
    rows=list(csv.DictReader(raw.decode('ascii').splitlines()))
    assert len(rows)==1699 and all(int(r['row'])==i for i,r in enumerate(rows))
    assert len(set(r['expid']for r in rows))==len(rows)
    assert rows[P]['expid']=='73357826' and rows[R]['expid']=='281815789'
    fixed={i for i,r in enumerate(rows)if r['absent']=='1'}
    assert len(fixed)==606 and len(set(CORE))==len(CORE)==25
    assert set(PIVOT)<=set(CORE)<=fixed and fixed.isdisjoint({P,R})
    f,v,n=decode(REF)
    assert MINF<f<MAXF and abs(v)<V
    assert (MAXF-MINF)*YEAR<=BAND[0][1] and 2*V<=BAND[1][1]
    assert (MAXF-MINF)*YEAR>2*368
    assert max(MAXF-f,f-MINF)*YEAR<=BAND[0][1] and V+abs(v)<=BAND[1][1]
    A=[];X=[];day=[];sid=[]
    err=Q(0)
    for row in rows:
        t=Q(int(row['t_ns']),10**9)
        z=tuple(Q(int(row[k+'_ns']),10**9)for k in 'xyz')
        assert abs(t)+1<J and dot(z,z)<(L-Q(1,1000))**2
        s=t+dot(z,n)
        d=int(Q(row['utc_mjd']))-59500
        season=(t/YEAR-Q(1,10))//1
        assert d==(t//86400) and (t-2)//86400==d==(t+2)//86400
        assert ((t-2)/YEAR-Q(1,10))//1==season==((t+2)/YEAR-Q(1,10))//1
        day.append(d);sid.append(d+season)
        a=[1,s/YEAR,4*(s/T)**2]
        x=[round(b*N)for b in a[1:]]
        err=max(err,sum(abs(u-Q(q,N))*interval[1] for u,q,interval in zip(a[1:],x,BAND)))
        A.append(a);X.append(x)
    assert err<Q(1,10**6)
    return rows,A,X,day,sid,err


def force_everywhere(X,labels):
    # The 3 by 3 system is inverted exactly. A possible lift whose anchor
    # values match one template must use that template on any further row.
    A=[[1,*x]for x in X]
    B=inverse_rows([A[i]for i in PIVOT])
    W=[]
    for row in A:
        w=[dot(row,b)for b in zip(*B)]
        assert sum(w)==1
        W.append(w)
    for name,k in labels.items():
        y=[k[i]for i in PIVOT]
        upper=max(abs(m-dot(w,y))+H*(1+sum(map(abs,w)))for m,w in zip(k,W))
        print('extension',name,float(upper))
        assert upper<1


def root(par,off,i):
    total=0
    while i!=par[i]:
        total+=off[i]
        i=par[i]
    return i,total


def cover(X,labels):
    # Unknown c = (YEAR |delta frequency|, signed change in v).
    # X_i/N is rounded; H already allows for the resulting row error.
    n=len(CORE);den=N*SCALE
    slack=2*H*den
    assert slack.denominator==1
    slack=int(slack)
    edges=[]
    for i,j in combinations(range(n),2):
        a,b=X[CORE[i]];c,d=X[CORE[j]]
        edges.append((i,j,a-c,b-d))
    edges.sort(key=lambda e:10*abs(e[2])+3*abs(e[3]))
    stats=Counter()
    piv=[CORE.index(j)for j in PIVOT]
    tests={k:[a[i]for i in PIVOT]for k,a in labels.items()}

    def test(l,u,b,c):
        par=list(range(n));off=[0]*n
        for i,j,x,y in edges:
            a1,a2=x*l,x*u
            b1,b2=y*b,y*c
            left=min(a1,a2)+min(b1,b2)-slack
            right=max(a1,a2)+max(b1,b2)+slack
            lo=-((-left)//den);hi=right//den
            if lo>hi:return 'empty'
            if lo<hi:continue
            h,t=root(par,off,i)
            g,r=root(par,off,j)
            if h==g:
                if t-r!=lo:return 'cycle'
            else:
                par[h]=g
                off[h]=lo+r-t
        values=[root(par,off,i)for i in piv]
        for label,k in tests.items():
            if len({(p,a-x)for (p,a),x in zip(values,k)})==1:return label
        return None

    def walk(l,u,b,c,h):
        done=test(l,u,b,c)
        if done:
            stats[done]+=1
            stats['depth']=max(h,stats['depth'])
            return
        assert h<44
        if 100*(u-l)>=32*(c-b):
            assert (l+u)%2==0
            m=(l+u)//2
            walk(l,m,b,c,h+1);walk(m,u,b,c,h+1)
        else:
            assert (b+c)%2==0
            m=(b+c)//2
            walk(l,u,b,m,h+1);walk(l,u,m,c,h+1)
    box=[x*SCALE for v in BAND for x in v]
    assert all(v.denominator==1 for v in box)
    walk(*map(int,box),0)
    print('cover',dict(stats),flush=True)
    return stats


def lift(A,y,tag,idx,skip=()):
    assert set(idx)<=set(CORE)|{P,R} and not set(idx).intersection(skip)
    f0,v0,_=decode(REF)
    signs=([-1,1,-1,1] if tag!='sidereal'else [1,-1,1,-1])
    assert idx==sorted(idx) and len(set(idx))==4
    M=[A[i]+[j]for i,j in zip(idx,signs)]
    x=invert(M,[y[i] for i in idx])
    w=inverse_rows(M)[-1]
    assert all(a*b>0 for a,b in zip(w,signs))
    assert sum(map(abs,w))==1
    a,f,v,h=x
    assert 0<h<H and 364<f<368 and abs(v)<Q(1,10)
    assert MINF<f0-f/YEAR and f0+f/YEAR<MAXF and abs(v0)+abs(v)<V
    e=[m-dot(row,x[:3])for row,m in zip(A,y)]
    assert all(e[i]==s*h for i,s in zip(idx,signs))
    assert max(abs(z)for i,z in enumerate(e) if i not in skip and i not in idx)<h
    print(tag,'cycles',format(float(h),'.15g'),'seconds',format(float(h/f0),'.12g'),
          'shifts/yr',round(float(f),8),'dv',round(float(v),8))
    return x


def solutions(A,d,s):
    # Each row set below is compulsory in its class. Its candidate is
    # feasible even on the largest calendar in that class.
    return {'sidereal':lift(A,s,'sidereal',[458,1324,1497,1612]),
            '00':lift(A,d,'00',[460,837,842,1696],[P,R]),
            '01':lift(A,d,'01',[460,837,842,R],[P]),
            '10':lift(A,d,'10',[P,837,1080,1696],[R]),
            '11':lift(A,d,'11',[P,837,1080,R])}


def robustness(A,d,s,ans,err):
    sid=ans['sidereal'][3]
    D00,D01,D10,D11=(ans[k][3]for k in ('00','01','10','11'))
    assert D00<D01<sid<D10<D11
    # Every signed branch can use the nominal winning coefficients,
    # with the reference sky itself. At least one sign fits anywhere in the band for |v0|<=2.9.
    speed=MAXF+Q(8*V*(J+L),T**2)
    steering=Q(292,10**6)*speed*L
    ds=1+Q(2,5000)+L*Q(292,10**6)
    def date_error(a):
        return (Q(a,YEAR)+Q(16*V*(J+L),T**2))*ds
    cheap=sid+date_error(370)
    assert cheap+steering+date_error(5505)+err<H
    # For any competitor at most this expensive the template is forced.
    # A very long baseline then bounds its frequency without fitting it.
    i,j=PIVOT[0],PIVOT[-1]
    f0,v0,n0=decode(REF)
    for y in (d,s):
        upper=(abs(y[j]-y[i])+2*H+abs(A[j][2]-A[i][2])*BAND[1][1])/abs(A[j][1]-A[i][1])
        assert upper<370
    gap=min(sid-D01,D10-sid)
    penalty=steering+2*date_error(370)
    assert gap>penalty
    print('smaller class margin',float(gap/f0),'s')
    print('remaining under joint perturbations',float((gap-penalty)/f0),'s')
    return gap,penalty


def verify():
    if not __debug__:raise RuntimeError('Enable assertions')
    rows,A,X,day,sid,err=read()
    ans=solutions(A,day,sid)
    labels={'constant':[0]*len(X),'day':day,'sidereal':sid}
    force_everywhere(X,labels)
    robustness(A,day,sid,ans,err)
    cover(X,labels)
    print('PASS',len(rows)-len(CORE),'optional dates. 400 to 430 s, |v0| <= 2.9.')
    print('The winning nonconstant lift is day+season iff exposure',rows[P]['expid'],'is present in the calendar.')


if __name__=='__main__':verify()
