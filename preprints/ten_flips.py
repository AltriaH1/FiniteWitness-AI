"""Nested insertions can reverse the winner nine times, or eight with the Sun down.
Verify the sharp bounds in the continuous station model. Python 3.10+ standard library.
"""
from ten_response import *
from earth_light import zen,sun,sphere,sin_bounds,below,southern
from check_orbits import invert,linear_data
from functools import lru_cache
from math import factorial

# These decimal pairs give exact rational points on the scaled unit sphere.
DAY=sphere(('-0.394876352999','0.128303104666'))
NIGHT=sphere(('-0.288710186862','-0.515212699541'))
CAL=sphere(('-0.24393310211606','-0.48167444792012'))
def loadmaps(p):
    # Check cached display values against the exact polynomials separately.
    meta=read('Ten-response.json','692e61e7b189ed962e5296e771193a64725af53b6287fc33d3b9ca93781a6288')
    idx=[tuple(map(int,s.split(',')))for s in meta['index']]
    assert idx==[p['select'][m]for m in range(1024)] and meta['options']==OPTIONS
    ans={}
    for key,j in meta['response'].items():
        ix=tuple(map(int,key.split(',')))
        a=[Q(str(x)) for x in j['b']]
        assert len(a)==len(MONO)
        e=Q(1,10000)  # quadratic value remainder, microseconds
        d=Q(12,1000)  # affine value remainder, microseconds
        o=Q(24,1000)  # affine first derivative remainder
        if 'fits' in p:
            data=p['fits'][ix]
            delta=sum(U**len(m)*abs(data['gap'][m]-x) for m,x in zip(MONO,a))
            assert delta<Q(1,10**10)
            assert data['eps']+delta<e and data['value']+delta<d
            assert data['direction']+2*delta<o
        ans[ix]=dict(a=a[0],g=a[1:4],v=a,eps=e,err=d,der=o)
    assert set(ans)==set(p['parts'])
    p['maps']=ans
    return ans

def compare(opt):
    # edge i>j when Delta_i > lambda Delta_j on the entire observer ball.
    c=[z['a'] for z in opt];A=[z['g']for z in opt]
    D=[z['err'] for z in opt]
    v=[root(U**2*sq(a)-b*b)for a,b in zip(A,c)]
    H=[0]*len(c)
    for i in range(len(c)):
        for j in range(len(c)):
            if i==j:continue
            for w in (Q(1),v[i]/v[j]):
                margin=c[i]-w*c[j]-D[i]-w*D[j]
                if margin>0 and margin**2>U**2*sq([x-w*y for x,y in zip(A[i],A[j])]):
                    H[i]|=1<<j
                    break
    return H

def patterns(q,H,depth):
    # x holds positive-gap supports. y holds negative-gap supports.
    # These are bit sets, not the 10-bit masks of included dates.
    # A tie can be assigned to the positive side everywhere. Removing
    # ties can only decrease the number of changes after this assignment.
    n=len(H)
    P=[sum(1<<j for j in range(n)if H[j]>>i&1)for i in range(n)]
    found=set()
    @lru_cache(None)
    def walk(m,side,x,y,left):
        if left>len(OPTIONS)-m.bit_count():return
        if m==1023:
            found.add((x,y))
            return
        for i in range(10):
            if m>>i&1:continue
            w=m|(1<<i)
            r=q[w];t=1<<r
            if not y&(P[r]|t)and left>=int(side!=1):
                walk(w,1,x|t,y,left-int(side!=1))
            if not x&(H[r]|t)and left>=int(side!=0):
                walk(w,0,x,y|t,left-int(side!=0))
    walk(0,1,1<<q[0],0,depth)
    walk(0,0,0,1<<q[0],depth)
    return found

def noon(p,opt,x,y):
    # A necessary pair of opposite signs forces the Sun above +14
    # degrees at date 837 alone. Evaluate on |u|=1.
    i=837
    assert i in p['fixed']
    axes=[[int(j==k) for k in range(3)]for j in range(3)]
    b=[-dot(zen(p,i,v),p['sun'][i])/500 for v in axes]
    # From the near-orthogonality check in setup().
    from earth_core import K
    high=Q('1.004')
    assert K**2*(1+Q(1,10**8))<high**2
    req=high*(RAD+sin_bounds('14')[1]*(root(sq(p['sun'][i]))+RAD))/500
    best=-10
    for j,t in enumerate(opt):
        if not x>>j&1:continue
        for k,u in enumerate(opt):
            if not y>>k&1:continue
            A=t['g'];B=u['g']
            if A[0]*B[1]==A[1]*B[0]:continue
            v,w=invert([[A[k],-B[k]]for k in range(2)],[-z for z in b[:2]])
            if min(v,w)<=0:continue
            # v*gap_j - w*gap_k >= 0 at sites with this sign pattern.
            leftover=[a*v-c*w+z for a,c,z in zip(A,B,b)]
            bound=w*(u['a']-u['err'])-v*(t['a']+t['err'])-root(sq(leftover))
            best=max(best,bound)
    assert best>req,(x,y,float(best))
    return best

def upper(p):
    r=p['maps'];keys=sorted(r)
    data=[r[k]for k in keys]
    q=[keys.index(p['select'][m])for m in range(1024)]
    H=compare(data)
    n=sum(d.bit_count()for d in H)
    assert not patterns(q,H,10)
    z=patterns(q,H,9)
    assert z
    h=min(noon(p,data,x,y)for x,y in z)
    print('strict scaled comparisons',n,'necessary nine-change patterns',len(z),
          'row 837 lower projection',float(h))
    return n,z

def evaluate(p,u):
    v=[Q(1),*u,*[u[i]*u[j]for i,j in MONO[4:]]]
    ans={}
    for k,r in p['maps'].items():
        h=dot(v,r['v'])
        assert abs(h)>r['eps']
        ans[k]=h
    return [ans[p['select'][i]]for i in range(1024)]

def chains(p,u,must,expect):
    z=evaluate(p,u)
    s=[(0,(),1)]
    total=[{0:1}]
    for m in range(1,1024):
        counts={}
        opt=[]
        for i in range(10):
            if not m>>i&1:continue
            j=m^(1<<i)
            cost=int(z[m]*z[j]<0)
            for a,c in total[j].items():
                counts[a+cost]=counts.get(a+cost,0)+c
            opt.append((s[j][0]+cost,s[j][1]+(i,),0))
        val,seq,_=max(opt)
        assert val==max(counts)
        s.append((val,seq,counts[val]))
        total.append(counts)
    assert sum(total[-1].values())==factorial(10)
    assert s[-1][0]==must and sum(y<0 for y in z)==expect
    seq=s[-1][1];m=0;path=[0]
    for i in seq:m|=1<<i;path.append(m)
    assert sum(z[i]*z[j]<0 for i,j in zip(path,path[1:]))==must
    print('fast',expect,'nearest (us)',float(min(map(abs,z))),'histogram',dict(sorted(total[-1].items())))
    print('sequence',[OPTIONS[i]for i in seq])
    print('values',[round(float(z[i]),6)for i in path])
    return path,z

def lower(p):
    chains(p,DAY,9,385)
    chains(p,NIGHT,8,94)
    _,z=chains(p,POINT,7,672)
    assert z[0]<0 and [k for i,k in enumerate(OPTIONS)if z[1<<i]>0]==[240,514,839]
    print('singles',[round(float(z[1<<j]),6)for j in range(10)])
    chains(p,CAL,6,80)

def geometry(p,u,dark,el):
    # At these lower witnesses every branch clears the horizon. One of
    # the 28 fixed rows also excludes low-cost southern directions.
    assert sq(u)==1
    if 'X'not in p:p['X']=linear_data({'earth':p['old'],'de':p['t']},p['base'])[0]
    p['cap']=limit('bits')
    if 'fits'not in p:check(p)
    d=sin_bounds(dark)[1]
    h=sin_bounds(el)[1]
    centers=[(p['base'][2],0)]
    for s in (-1,1):
        fits=[a['states'][s]for a in p['fits'].values()]
        n=fits[0]['n']
        spread=max(root(sq([x-y for x,y in zip(n,f['n'])]))+DN*f['rad']for f in fits)
        centers.append((n,spread))
    a=1;b=1
    for i in range(len(p['t'])):
        z=zen(p,i,u);r=sun(p,i,u);Z=root(sq(z));R=root(sq(r))
        a=min(a,-dot(z,r)/(Z*R))
        b=min(b,*(dot(z,n)/Z-w for n,w in centers))
    print('dark, altitude lower sines',float(a),float(b))
    assert a>d and b>h
    for s,w in southern(p).items():
        j=next((i for i in sorted(p['fixed'])if below(zen(p,i,u),*w)),None)
        print('southern witness',s,j)
        assert j is not None

def verify():
    p=calendars()
    responses(p)
    loadmaps(p)
    upper(p)
    lower(p)
    geometry(p,NIGHT,12,15)
    geometry(p,POINT,6,5)
    geometry(p,CAL,12,19)
    print('All comparisons certified for nested insertions.')

if __name__=='__main__':verify()
