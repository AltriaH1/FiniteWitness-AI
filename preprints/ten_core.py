"""Ten optional rows under arbitrary insertion, both signs and every site.

Python >=3.10, standard library. Verification uses only exact integer or
rational arithmetic. All indices refer to the full 1,699-row schedule.
"""
from earth_core import (D,Q,T,YEAR,L,G,N,MINF,MAXF,BALL,ERR,ZI,J,V,VAR,ZF,ZXY,SPEED,DN,
    dot,decode,inverse_rows,limit,reader,setup,labels,U,TAU,RAD,root,norm,sq,
    json,hashlib,checked)
from check_orbits import phi
from math import lcm
from itertools import product

OPTIONS=[194,240,268,299,514,662,695,725,731,839]
LEAVES='f14478b84bfaaf07ae4525d5de93329f8b8afaefb1cc275346ea0d294f041311'
CENTERS='246f8001342953570c474403dfb8839d4a1b573d6e0dc9eb2ab6a88dca12907f'
FAC=2+Q(J+L,YEAR)+4*Q(J+L,T)**2+SPEED*L*DN

def read(name,checksum):
    b=(D/name).read_bytes()
    assert hashlib.sha256(b).hexdigest()==checksum
    return json.loads(b)

def extension(p):
    # The six M labels already forced by the integer cover
    # determine the labels of every row actually included.
    X=p['X'];h=limit('bits')+ERR
    S=p['plan']['index'];pat=p['plan']['pattern']
    A=[[1,*[Q(v,N)for v in x]]for x,m in X]
    B=inverse_rows([A[i]+[j]for i,j in zip(S,pat,strict=True)])
    w=B[-1]
    z=[dot(row,[X[i][1]for i in S])for row in B]
    assert all(y*j>0 for y,j in zip(w,pat))
    assert norm(w)==1 and 0<z[5]<h
    reach=0
    for a,(x,m)in zip(A,X,strict=True):
        coef=[dot(a,c)for c in zip(*B[:5])]
        assert dot(coef,pat)==0
        ratio=max(abs(c/y)for c,y in zip(coef,w))
        bound=abs(m-dot(a,z[:5]))+ratio*(h-z[5])+h
        reach=max(reach,bound)
    print('six-label extension',float(reach))
    assert reach<1

def calendars(full=True):
    p=setup('bits')
    k=[i for i,r in enumerate(reader('Day-de440.csv','bits'))if r['absent']=='1']
    assert len(k)==606
    s=json.loads(checked('Day-small.json'))['missing']
    p['small']={a:[k[i]for i in s[a]]for a in ('index','guards','solar')}
    plan=json.loads(checked('Earth-origin.json'))['missing']
    p['plan']={**plan,'index':[k[i]for i in plan['index']]}
    if full:
        labels(p)
        extension(p)
    cases=read('Ten-leaves.json',LEAVES)
    centers=read('Ten-origin.json',CENTERS)
    fixed=set(p['small']['index'])
    opts=set(OPTIONS)
    assert not opts.intersection(k)
    parts={}
    for j,c in enumerate(cases):
        u,v,g=map(set,(c['must'],c['omit'],c['index']))
        assert u|v<=opts and u.isdisjoint(v) and g<=set(k)|u
        fixed.update(g & set(k))
        key=tuple(c['index'])
        if key not in parts:
            y=centers[','.join(map(str,key))]
            plan={**y,'index':list(key),'pattern':c['pattern']}
            parts[key]=plan,v.copy()
        plan,omit=parts[key]
        assert c['pattern']==plan['pattern']
        omit.intersection_update(v)
    assert fixed<=set(k) and len(fixed)==28 and len(parts)==len(centers)==82
    # Exact disjoint cover and realization of each displayed support.
    select={}
    for mask in range(1<<len(OPTIONS)):
        a={i for j,i in enumerate(OPTIONS) if mask>>j&1}
        r,=[c for c in cases if set(c['must'])<=a and a.isdisjoint(c['omit'])]
        key=tuple(r['index'])
        assert set(key)<=fixed|a
        select[mask]=key
    assert set(select.values())==set(parts) and len(cases)==88
    for j,i in enumerate(OPTIONS):
        assert any(select[m]!=select[m^(1<<j)] for m in select)
    # Every fixed row outside the 26 forcing rows is used by some optimum.
    print('fixed',len(fixed),sorted(fixed),'optional',OPTIONS,flush=True)
    p.update(parts=parts,select=select,fixed=fixed,absent=k)
    return p

def matrix(t,i):
    a,R,m=t[i]
    return [1,a/YEAR,4*(a/T)**2,R[0]/G,R[1]/G]

def errors(z):
    return ((TAU+VAR*L+(1+VAR)*z*ZF)/YEAR,
        Q(4,T**2)*(2*J+L+TAU)*(L+TAU),
        (2*RAD+VAR*2*L+(1+VAR)*z*ZXY)/G)

def dual(t,plan):
    ix=plan['index'];col=plan['pattern']
    assert len(ix)==len(col)==len(set(ix))==6 and set(col)=={-1,1}
    M=[matrix(t,i)+[s]for i,s in zip(ix,col)]
    B=inverse_rows(M);op=max(map(norm,B))
    w=B[-1]
    assert all(a*b>0 for a,b in zip(w,col)) and norm(w)==1
    z=max(abs(t[i][1][2])for i in ix)+RAD
    eps=sum(errors(z))
    rho=op*eps
    assert rho<1
    # First possible loss of a sign along M+lambda E. At this point
    # ||w'||_1=1 since w'.col=1. Thus ||w'-w||_1<=rho. The vertical
    # secant coefficients are COMMON to all six observations.
    b0=abs(dot(w,[t[i][1][2]for i in ix]))+rho*z+RAD
    e1=(TAU+VAR*L+(b0+VAR*z)*ZF)/YEAR
    e2=errors(z)[1]
    assert Q(142,100)**2>2
    e34=(Q(142,100)*RAD+VAR*2*L+(b0+VAR*z)*ZXY)/G
    margin=min(abs(g)-e1*abs(a)-e2*abs(b)-e34*max(abs(c),abs(d))
               for _,a,b,c,d,g in zip(*B))
    assert margin>0,(ix,float(margin))
    return dict(B=B,eps=eps,op=op,rho=rho,minw=margin,inv=op/(1-rho),z=z)

def phase_vector(raw,clock):
    # Supply a single exact denominator for all geocentric phases.
    f,v,n=clock
    d=lcm(*(x.denominator for x in n))
    a,b,c=[int(z*d)for z in n]
    m=d*10**9
    g=f/m;h=4*v/(T*m)**2
    k=lcm(g.denominator,h.denominator)
    G,H=int(k*g),int(k*h)
    out=[]
    for t,x,y,z in raw:
        s=t*d+x*a+y*b+z*c
        out.append(s*(G+s*H))
    return out,k

def prepare(p):
    raw=[]
    for t,R,m in p['t']:
        a=[x*10**9 for x in (t,*R)]
        assert all(x.denominator==1 for x in a)
        raw.append(list(map(int,a)))
    p['raw']=raw
    p['orig']=phase_vector(raw,p['base'])
    p['emin']=sum(errors(max(abs(R[2])for d,R,m in p['t'])+RAD))

def gradient(p,i,trial):
    t,R,m=p['t'][i]
    W=p['mat'][i]
    def vector(f,v,n):
        rate=f+8*v*(t+dot(R,n))/T**2
        return [rate*(d+dot(n,x)) for d,*x in zip(*W)]
    return [x-y for x,y in zip(vector(*p['base']),vector(*trial))]

def branch(p,d,plan,s,omit):
    ix=plan['index'];col=plan['pattern']
    cap=limit('bits')
    f0,v0,n0=p['base']
    trial=decode(plan[str(s)+'/1'])
    f,v,n=trial
    g0,k0=p['orig'];g,k=phase_vector(p['raw'],trial)
    common=k*k0
    t=p['t']
    e=[m*common+s*(x*k-y*k0)for (_,_,m),x,y in zip(t,g0,g,strict=True)]
    for i in ix:
        a,r,m=t[i]
        assert Q(e[i],common)==m+s*(phi(a,r,*p['base'])-phi(a,r,*trial))
    low=min(e[i]for i in ix);hi=max(e[i]for i in ix)
    a=Q(hi+low,2*common);h=Q(hi-low,2*common)
    err=max(abs(Q(e[i],common)-a-j*h) for i,j in zip(ix,col))
    jump=TAU*abs(f-f0)+RAD*root(sq([f*x-f0*y for x,y in zip(n,n0)]))+Q(16*V*(J+L),T**2)*(TAU+RAD)
    rad=d['inv']*(jump+err)+BALL
    assert (f-f0)*s*YEAR>rad
    assert MINF+rad/YEAR<f<MAXF-rad/YEAR and abs(v)+rad<V
    xy=[(abs(f*x)+rad/G)/(f-rad/YEAR)for x in n[:2]]
    assert n[2]>ZI and sq(xy)<1-ZI**2 and sum(xy)<1
    assert h>rad and h+rad<cap
    # Fixed-point proof in sup norm. Coarse noncontact slack everywhere,
    # followed when necessary by a row-specific interpolation bound.
    bound=FAC*rad+jump
    scale=bound*common
    skip=set(ix)|omit
    assert len(ix)==len(set(ix))==6 and skip.isdisjoint(p['fixed']-set(ix))
    tight=0
    coarse=common
    minimum=1
    for i,b in enumerate(e):
        if i in skip:continue
        slack=min(hi-b,b-low)
        if slack*scale.denominator>scale.numerator:
            coarse=min(coarse,slack)
            continue
        tight+=1
        for j,gap in [(1,hi-b),(-1,b-low)]:
            # If A' is the exact contact secant at the site and B=M^-1,
            # M Dy = displacement + old residual - (A'-M) Dy.
            r=matrix(t,i)+[j]
            coef=[dot(r,c) for c in zip(*d['B'])]
            cost=jump+rad*p['emin']+norm(coef)*(jump+err+d['eps']*rad)
            if gap<=cost*common:
                # The same station displacement u enters every contact
                # and the extra row. Combine their linear terms first.
                g=gradient(p,i,trial)
                g6=[gradient(p,vv,trial) for vv in ix]
                mvec=[x-dot(coef,vv)for x,vv in zip(g,zip(*g6))]
                rem=Q(8*V,T**2)*(TAU+RAD)**2
                cost=U*root(sq(mvec))+rem+rad*p['emin']+norm(coef)*(rem+err+d['eps']*rad)
            bnd=Q(gap,common)-cost
            assert bnd>0,(ix,s,i,j,float(bnd),float(norm(coef)))
            minimum=min(minimum,bnd)
    minimum=min(minimum,Q(coarse,common)-bound)
    assert minimum>0
    return dict(a=a,h=h,f=f,v=v,n=n,trial=trial,rad=rad,error=err,gap=minimum,tight=tight)

def check(p):
    prepare(p)
    out={}
    for key,(plan,omit)in p['parts'].items():
        d=dual(p['t'],plan)
        data={s:branch(p,d,plan,s,omit)for s in (-1,1)}
        out[key]=dict(plan=plan,states=data,**d)
    vals=list(out.values())
    states=[r for a in vals for r in a['states'].values()]
    print('branches',len(states),'max rho',float(max(r['rho']for r in vals)),
          'min weight',float(min(r['minw']for r in vals)))
    print('max ball',float(max(r['rad']for r in states)),
          'tight tests',sum(r['tight']for r in states),
          'min slack lower bound',float(min(r['gap']for r in states)))
    p['fits']=out
    return out

if __name__=='__main__':
    check(calendars())
    print('Verified both signs for every permitted schedule and station.')
