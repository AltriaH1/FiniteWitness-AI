"""Two visits decide the closest wrong cycle count on nested sky caps.
Run with assertions enabled in the directory containing check_epoch.py,
epoch_bend.py, epoch_cross.py, switch_sky.py, Switch-visits.csv and
Switch-sweep.json and Switch-stress.json. Python 3.10+, standard library.
"""
from epoch_bend import (Calendar,ANGLES,D,SPEED,MAXZ,NS,G,cos_sin,root_up,
    decode,read,dot,Q,YEAR,N,J,L,V,T,MINF,MAXF,REF,Counter,combinations,json,hashlib)
from check_epoch import CORE,inverse_rows,root
import switch_sky as epoch_free
from epoch_cross import branch
from epoch_bend import UNIT

PIVOTS=[280,1204,1697]
RANGES=[(23,239),(45,224),(67,211),(89,200),(110,188),(133,175),(155,163)]
SCALE=1000*(1<<48)


def classify(X,k,labels,p,h):
    # In this cover the last two coordinates do not need to be bisected.
    # Project their bounding box into each tested difference.
    den=SCALE*N
    ids=[k.index(i)for i in PIVOTS]
    tests={s:[a[i]for i in PIVOTS]for s,a in labels.items()}
    edges=[]
    for i,j in combinations(range(len(k)),2):
        x,y,z,w=[a-b for a,b in zip(X[k[i]],X[k[j]])]
        sl=2*h*den+p*(abs(z)+abs(w))*SCALE
        assert sl.denominator==1
        edges.append((i,j,x,y,int(sl)))
    edges.sort(key=lambda t:100*abs(t[2])+29*abs(t[3]))

    def test(l,u,b,c):
        par=list(range(len(k)));off=[0]*len(k)
        for i,j,x,y,sl in edges:
            a1,a2=x*l,x*u
            b1,b2=y*b,y*c
            left=min(a1,a2)+min(b1,b2)-sl
            right=max(a1,a2)+max(b1,b2)+sl
            if right-left>=2*den:continue
            lo=-((-left)//den);hi=right//den
            if lo>hi:return 'empty'
            if lo<hi:continue
            r,t=root(par,off,i)
            g,e=root(par,off,j)
            if r==g:
                if t-e!=lo:return 'cycle'
            else:
                par[r]=g
                off[r]=lo+e-t
        values=[root(par,off,i)for i in ids]
        for label,pat in tests.items():
            if len({(q,a-m)for (q,a),m in zip(values,pat)})==1:return label
        return None

    stats=Counter()
    def walk(l,u,b,c,d):
        kind=test(l,u,b,c)
        if kind:
            stats[kind]+=1
            stats['depth']=max(stats['depth'],d)
            return
        assert d<48
        if 100*(u-l)>=29*(c-b):
            assert (l+u)%2==0
            m=(l+u)//2
            walk(l,m,b,c,d+1);walk(m,u,b,c,d+1)
        else:
            assert (b+c)%2==0
            m=(b+c)//2
            walk(l,u,b,m,d+1);walk(l,u,m,c,d+1)
    walk(0,2813*SCALE,-17*SCALE//4,17*SCALE//4,0)
    return stats


def extrapolate(X,labels):
    # Integer extrapolation with a leftover in the two sky columns.
    M=[[1,*X[i][:2]]for i in PIVOTS]
    B=inverse_rows(M)
    out=[]
    for i,u in enumerate(X):
        w=[dot([1,*u[:2]],c)for c in zip(*B)]
        assert sum(w)==1
        v=[(u[j]-dot(w,[X[a][j]for a in PIVOTS]))/N for j in (2,3)]
        dev=max(abs(y[i]-dot(w,[y[j]for j in PIVOTS]))for y in labels.values())
        out.append((dev,1+sum(map(abs,w)),root_up(dot(v,v))))
    return out


def integer_guard(full,guards):
    rows,_,Y,d,s,_=read()
    assert full.ids==list(range(1699))
    group=[i for i,r in enumerate(rows)if r['absent']=='1']
    k=KEEP
    assert len(k)==len(set(k))==31 and set(k)<=set(group)
    labels={'c':[0]*len(d),'d':d,'s':s}
    assert all(len({(x[i]-y[i])for i in PIVOTS})>1 for x,y in combinations(labels.values(),2))
    X=[a+[round(Q(u,G*NS)*N)for u in r[1:3]] for a,r in zip(Y,full.raw,strict=True)]
    extra=extrapolate(X,labels)
    f,v,n=decode(REF)
    assert max(MAXF-f,f-MINF)*YEAR<=2813 and V+abs(v)<=Q(17,4)
    count=0
    for j,(q,h)in enumerate(RANGES):
        p=Q(q,1000);H=Q(h,1000)
        t=ANGLES[j];m=ANGLES[j+1]
        chord=root_up(2*(1-cos_sin(m)[0]))
        assert G*MAXF*chord<p
        # Coefficients are rounded to nearest, not truncated.
        err=(2813+Q(17,4)+2*p)/(2*N)
        err+=(MAXF*MAXZ+Q(8*V*(J+L)*L,T**2))*chord
        key,w=guards[j]
        assert w[5]==t and key in ('d','s')
        cost=full.upper(key,w)
        assert cost+err+2*DELTA<H
        bound=max(a+H*b+p*c for a,b,c in extra)
        assert bound<1
        stats=classify(X,k,labels,p,H)
        count+=sum(stats.values())-stats['depth']
        print('guard',j+1,'cost+err',round(float(cost+err),8),'reach',
              round(float(bound),8),dict(stats),flush=True)
    print('guard leaves',count)
    # This particular comparison clock is in every cap beyond the last mark.
    assert dot(n,decode(epoch_free.WITNESS)[2])>=cos_sin(ANGLES[-1])[0]
    assert Q(1555,10000)+Q(1,1000)+2*DELTA<Q(157,1000)
    epoch_free.verify(KEEP)


def verify_sweep(data,code,cal,pad=Q(0)):
    parts=[]
    margin=[]
    for l,r,k,i,x,y,other in data['cert']:
        assert l==x[5] and r==y[5] and l<r and i in (0,1)
        assert x[0]==y[0]==2*i-1
        gap=cal.interval(k,x,y,other,(l+r)//2)
        assert gap>pad
        margin.append(gap)
        parts.append((l,r,k))
    for l,r in data['gaps']:
        assert l<r
        parts.append((l,r,'?'))
    end=0
    group=[]
    for a,b,k in sorted(parts):
        assert a==end
        end=b
        if group and group[-1][2]==k:
            group[-1][1]=b
        else:group.append([a,b,k])
    assert end==ANGLES[-1]
    assert ''.join(q[2]for q in group)==WORDS[code]
    print(code,len(margin),'closed intervals. Minimum margin',float(min(margin)))
    return group


PAIR=[462,839]
WORDS={'00':'d?s','10':'s','01':'d?s','11':'s?d?s'}


def endpoints(mask):
    rows,_,_,d,s,_=read()
    assert mask in WORDS
    assert [rows[i]['expid']for i in PAIR]==['73357826','102411853']
    assert all(rows[i]['absent']=='0'for i in PAIR)
    group=[i for i,r in enumerate(rows)if r['absent']=='1']
    switches={j for j,w in zip(PAIR,mask)if w=='1'}
    little=set(KEEP)|switches
    big=set(range(len(d)))-set(PAIR)|switches
    assert little<=big
    return group,sorted(little),sorted(big)


def large(mask):
    group,low,hi=endpoints(mask)
    cal=Calendar('bits')
    cal.ids=hi
    cal.pos={v:j for j,v in enumerate(hi)}
    cal.raw=[cal.raw[i]for i in hi]
    cal.Y=[cal.Y[i]for i in hi]
    cal.labels={k:[m[i]for i in hi]for k,m in cal.labels.items()}
    return cal


def atan_span(t):
    # Alternating partial sums. Upper sum ends in positive term.
    assert 0<t<1
    y=sum((-1)**j*t**(2*j+1)/(2*j+1)for j in range(17))
    return y-t**35/35,y


def degrees(r):
    # Machin's identity. Display rounding has no role in any comparison.
    a,b=atan_span(Q(1,5))
    c,d=atan_span(Q(1,239))
    e,f=atan_span(Q(r,UNIT))
    return 360*e/(16*b-4*c),360*f/(16*a-4*d)


def crossing(cal,items,lo,hi,first,second,rx):
    # Reuse the small-contact suggestions from the adjoining intervals.
    left=next(q for q in items if q[1]==lo)
    right=next(q for q in items if q[0]==hi)
    assert first==left[2] and second==right[2] and first!=second
    trials={first:right[-1],second:left[-1]}
    found={}
    support=set()
    for k,z in trials.items():
        assert sorted(t[0]for t in z)==[-1,1]
        i=next(j for j,t in enumerate(z)if t[0]==(1 if k=='d'else -1))
        h,slope,x=branch(cal,k,z[i],lo,hi)
        # A support bound on the smaller calendar suffices for the
        # unused sign. Its other rows need not be slack.
        if k=='s':
            assert cal.lower(k,z[1-i],hi)>h[1]
        else:
            assert branch(cal,k,z[1-i],lo,hi)[0][0]>h[1]
        found[k]=(z[i],slope,x[3])
        support.update(abs(j)-1 for t in z for j in t[-1])
    # The value derivative with respect to cos(theta) is the cap
    # multiplier. The cosine decreases, so the second winner needs
    # the larger multiplier.
    u,a,j=found[first];v,b,k=found[second]
    assert a[1]<b[0]
    assert found['d'][0][0]==1 and found['s'][0][0]==-1
    print('cross',lo,hi,first,second,'slope gap >=',float(b[0]-a[1]))
    def sign(t):
        z=branch(cal,first,u,t,t)[0]
        y=branch(cal,second,v,t,t)[0]
        if z[1]<y[0]:return -1
        assert y[1]<z[0]
        return 1
    assert type(rx)is int and lo<rx<rx+1<hi and sign(rx)<0<sign(rx+1)
    dl=degrees(rx)[0];dh=degrees(rx+1)[1]
    z=round(dl*10**7)
    assert (2*z-1)<2*10**7*dl<2*10**7*dh<2*z+1
    print('bracket',rx,rx+1,'angle',format(z/10**7,'.7f'),flush=True)
    return rx,support

KEEP=[197,280,293,311,366,375,377,458,460,502,519,531,749,837,838,
      1077,1080,1100,1156,1204,1324,1343,1347,1354,1485,1497,1574,1612,1655,1696,1697]
CUT={'00':[52819976917],'10':[],'01':[56374754387],'11':[29060484556,55388829256]}
SHA='cc12e8ce50c23b5908105581e9486bf213bcf7fb3499ff2a6fc7793788a9225d'


DELTA=Q(14,100000)
STRESS='df6047d4c9d7274e874921855f093497a45e41e3c9094abe14e9e8c0151e6c55'


def stress():
    # A model-free bound on the error of the signed comparison phase.
    # All integer-cover guards have already been padded by twice this amount.
    raw=(D/'Switch-stress.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==STRESS
    data=json.loads(raw)
    assert set(data)==set(WORDS)
    f,v,n=decode(REF)
    # One instantiation: errors common to the two physical clocks,
    # plus an additive error of 0.01 s (converted at f0) on their difference.
    # Rotate the whole cap, including its centre, by chord <= 5e-6.
    dr=Q(2,1000)+L*Q(5,10**6)
    drift=Q(16*V*(J+L+2),T**2)
    timing=max(MAXF-f,f-MINF)+drift
    total=timing+2*(MAXF+drift)*dr+f/100
    print('model discrepancy',float(total),'cap',float(DELTA))
    assert dr<1 and total<DELTA
    for mask,roots in CUT.items():
        cal=large(mask);p=data[mask]
        small=set(endpoints(mask)[1])
        assert not p['gaps']
        assert all(abs(i)-1 in small for r in p['cert']for t in r[-1]for i in t[-1])
        for c in roots:
            width=2000000000 if c<40000000000 else 250000000
            l,r=c-width,c+width
            p['gaps'].append([l,r])
            # Outward bound on the displacement from the *exact* crossing.
            slack=Q(23,100)if width>10**9 else Q(29,1000)
            assert degrees(c+1)[1]-degrees(l)[0]<slack
            assert degrees(r)[1]-degrees(c)[0]<slack
        groups=verify_sweep(p,mask,cal,2*DELTA)
        assert p['gaps']==[q[:2]for q in groups if q[2]=='?']
    print('PASS. Outside the excluded windows the winner is unchanged.')


def verify():
    if not __debug__:raise RuntimeError('Enable assertions')
    raw=(D/'Switch-sweep.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==SHA
    data=json.loads(raw)
    assert set(data)==set(WORDS)==set(CUT)
    integer_guard(Calendar('bits'),data['11']['guards'])
    for mask,word in WORDS.items():
        cal=large(mask)
        rows,small,big=endpoints(mask)
        assert set(KEEP)<=set(rows) and set(KEEP).isdisjoint(PAIR)
        assert len(big)-len(small)==1699-len(KEEP)-2
        p=data[mask]
        items=p['cert']
        # All lower witnesses live in every permitted subcalendar.
        need={abs(i)-1 for q in items for tr in q[-1]for i in tr[-1]}
        assert need<=set(small)
        groups=verify_sweep(p,mask,cal)
        assert word[-1]=='s'
        assert len(p['gaps'])==word.count('?')==len(CUT[mask])
        for j,r in enumerate(CUT[mask]):
            a,b,t=groups[2*j+1]
            assert t=='?'
            _,support=crossing(cal,items,a,b,word[2*j],word[2*j+2],r)
            assert support<=need
    print('PASS',len(KEEP),'compulsory,',1699-len(KEEP),'optional. Both bits matter.')
    stress()


if __name__=='__main__':verify()
