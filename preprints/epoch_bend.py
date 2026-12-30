"""Exact clock bounds on nested sky caps, using only Switch-visits.csv.
The radius coordinate r equals tan(theta/2); integer tag r*10^12.
"""
from check_epoch import (Q,J,L,V,YEAR,T,MINF,MAXF,REF,N,H,
    decode,stereo,read,dot,invert)
from collections import Counter
from itertools import product,combinations
from math import isqrt,lcm
from pathlib import Path
import json,hashlib

D=Path(__file__).resolve().parent
UNIT=10**12
XY=10**14
NS=10**9
G=500
MAXZ=Q(1,6)
SPEED=MAXF+Q(8*V*(J+L),T**2)
ANGLES=[0,8726867791,17455064928,26185921569,34920769492,43660942909,52407779283,61162620150]


def cos_sin(r):
    x=Q(r,UNIT)
    assert 0<=r<=ANGLES[-1]
    return (1-x*x)/(1+x*x),2*x/(1+x*x)


def root_up(x):
    assert x>=0
    u=10**26
    a=isqrt((x*u*u)//1)
    return Q(a+1,u)


def state(x):
    # Encode all Q_i as numerators over the same denominator.
    f,v,n=x
    k=lcm(*(u.denominator for u in n))
    z=[int(k*u)for u in n]
    g=k*NS
    a=f.numerator*v.denominator*T**2*g
    b=4*v.numerator*f.denominator
    den=f.denominator*v.denominator*T**2*g*g
    return (k,*z,a,b,den)


def evaluate(rows,trial):
    k,i,j,l,a,b,d=state(trial)
    y=[]
    for t,x,q,z in rows:
        u=t*k+x*i+q*j+z*l
        y.append(u*(a+b*u))
    return y,d


def plane(t):
    x=Q(t,XY)
    return x


class Calendar:
    def __init__(self,code):
        tab,_,_,day,sid,_=read()
        self.ids=[i for i,r in enumerate(tab)if code=='bits'or r['absent']=='1']
        self.raw=[tuple(int(tab[i][a+'_ns']) for a in ('t','x','y','z'))for i in self.ids]
        self.labels={'d':[day[i]for i in self.ids],'s':[sid[i]for i in self.ids]}
        self.pos={k:i for i,k in enumerate(self.ids)}
        self.f0,self.v0,self.n0=self.base=decode(REF)
        assert self.n0[2]>0
        self.Y,self.D=evaluate(self.raw,self.base)
        assert all(abs(q[3])<=MAXZ*NS for q in self.raw)
        assert (code,len(self.raw))in (('bits',1699),('missing',606))
        self.cache={}
        self.sums={}

    def clock(self,trial):
        # Stored projected frequency offset, drift change and stereographic coordinates.
        b,u,v,x,y,r,t=trial
        assert b in (-1,1) and all(type(z)is int for z in (u,v,x,y,r))
        f=self.f0+b*Q(u,UNIT)/YEAR
        w=self.v0+b*Q(v,UNIT)
        n=self.n0 if r==0 else stereo(plane(x),plane(y),1)
        c,s=cos_sin(r)
        assert MINF<=f<=MAXF and abs(w)<=V and b*(f-self.f0)>0
        assert dot(n,n)==1 and dot(n,self.n0)>=c and n[2]>Q(3,4)
        return f,w,n

    def upper(self,tag,trial):
        b=trial[0]
        key=(tag,*trial[:6])
        if key in self.cache:return self.cache[key]
        q=self.clock(trial)
        y,d=evaluate(self.raw,q)
        g=d*self.D
        a=[k*g+b*(v*d-x*self.D)for k,v,x in zip(self.labels[tag],self.Y,y,strict=True)]
        h=Q(max(a)-min(a),2*g)
        self.cache[key]=h
        return h

    def interpolation(self,k,trial0,trial1):
        assert trial0[0]==trial1[0] and trial0[5]<trial1[5]
        a,b,n=self.clock(trial0)
        f,v,m=self.clock(trial1)
        # Interpolate f,v,n_x,n_y, intercept. The positive z coordinate is
        # concave in n_x,n_y. Normalize the error by lambda*(1-lambda).
        du=[x-y for x,y in zip(n,m)]
        ds=L*root_up(dot(du,du))
        dz=dot(du[:2],du[:2])/(2*Q(3,4)**3)
        total=SPEED*MAXZ*dz+abs(a-f)*ds+Q(4,T**2)*(V*ds**2+2*abs(b-v)*(J+L)*ds)
        return self.upper(k,trial0),self.upper(k,trial1),total/4

    def dual(self,k,trial):
        b=trial[0]; idx=trial[-1]
        key=(k,*trial[:6],*idx)
        if key in self.sums:return self.sums[key]
        f,v,n=self.clock(trial)
        ids=[self.pos[abs(i)-1]for i in idx]
        assert len(set(ids))==len(ids) in (4,5,6)
        pat=[1 if i>0 else -1 for i in idx]
        R=[tuple(Q(u,NS)for u in self.raw[i][1:])for i in ids]
        s=[Q(self.raw[i][0],NS)+dot(n,x)for i,x in zip(ids,R)]
        A=[[1]*len(ids),s,[u*u for u in s]]
        tangents=[]
        if len(ids)==5:
            x,y,z=self.n0;u,j,w=n
            tangents=[(j*z-w*y,w*x-u*z,u*y-j*x)]
        if len(ids)==6:
            x,y,z=n
            tangents=[(z,0,-x),(0,z,-y)]
        for e in tangents:
            A.append([dot(q,e)*(f+8*v*u/T**2)for q,u in zip(R,s)])
        A.append(pat)
        w=invert(A,[0]*(len(ids)-1)+[1])
        # For an arbitrary lower certificate only zero moments and unit
        # variation matter. A negative trial weight is not an assumption.
        g=sum(map(abs,w));w=[a/g for a in w]
        assert sum(map(abs,w))==1 and all(dot(row,w)==0 for row in A[:-1])
        F=dot(w,[self.labels[k][i]+b*Q(self.Y[i],self.D) for i in ids])
        P=[dot(w,list(col)) for col in zip(*R)]
        W=[8*dot(w,[a*t for a,t in zip(col,s)])/T**2 for col in zip(*R)]
        self.sums[key]=F,n,P,W
        return self.sums[key]

    def lines(self,k,trial,r):
        # Upper support to a spherical cap via a nonnegative multiplier.
        # For fixed representer this gives a LOWER affine function of
        # the cap cosine, valid at every radius in the domain.
        F,n,P,W=self.dual(k,trial)
        b=trial[0]
        c,s=cos_sin(r)
        assert s>0
        cap=cos_sin(ANGLES[-1])[0]
        assert 8*(1-cap)<Q(1,16)
        rem=Q(4*V*L**2,16*T**2)
        y=[]
        for f,v in product((MINF,MAXF),(-V,V)):
            a=[b*(f*p+v*h)for p,h in zip(P,W)]
            normal=dot(a,self.n0)
            perp=root_up(dot(a,a)-normal*normal)
            lam0=max(0,c*perp/s-normal)
            lam=Q(round(lam0*10**15),10**15)
            assert lam>=0
            z=[u+lam*m for u,m in zip(a,self.n0)]
            intercept=F+dot(a,n)-root_up(dot(z,z))-rem
            y.append((intercept,lam))
        return y

    def lower(self,k,trial,r):
        c,s=cos_sin(r)
        return min(a+b*c for a,b in self.lines(k,trial,max(r,1)))

    def interval(self,k,w0,w1,others,mid):
        r0,r1=w0[5],w1[5]
        c0,c1=cos_sin(r0)[0],cos_sin(r1)[0]
        k2='ds'[int(k=='d')]
        assert k in ('d','s') and k!=k2 and r0<=mid<=r1
        assert sorted(q[0]for q in others)==[-1,1]
        a,b,e=self.interpolation(k,w0,w1)
        lines=[line for t in others for line in self.lines(k2,t,mid)]
        return min(min(x+y*c0-a,x+y*c1-b)-e for x,y in lines)
