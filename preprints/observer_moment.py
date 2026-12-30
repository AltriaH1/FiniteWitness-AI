"""Main verifier for the phase-error, physical delay and moment bounds.
Use with check_insertions.py and earth_horizon.py. All proof limits are
rational, floating point is only used to print or export display tables.
"""
from observer_parallax import *

def moment(p,k,r):
    f,v,n=p['base']
    M=r['B'];w=M[-1]
    S=[p['t'][i][2]for i in k]
    R=[p['t'][i][1][:2]for i in k]
    assert sum(w)==0 and norm(w)==1
    assert all(dot(w,v)==0 for v in zip(*R))
    sol=[dot(row,S)for row in M]
    a=sol[1]/YEAR
    c=[sol[3+i]/G for i in (0,1)]
    # The two linear solutions are physical northern directions.
    assert a>0 and 0<sol[-1]<Q(1,6)
    for sign in (-1,1):
        fp=f+sign*a
        h=[(f*n[i]+sign*c[i])/fp for i in (0,1)]
        assert sq(h)<1 and MINF<fp<MAXF and abs(v+sign*sol[2])<3
    b=[x-a*y for x,y in zip(c,n)]
    def q(vec):return dot(w,[dot(x,vec)**2 for x in R])*10**6/D0
    xx=q([1,0]);yy=q([0,1]);xy=(q([1,1])-xx-yy)/2
    # Strict negativity on a COMMON cone, |y| <= 4|x|/5,
    # by convexity of q(1,t) between the endpoints.
    assert xx<0<yy and xx*yy-xy**2<0
    for d in (-1,1):assert q([1,Q(4*d,5)])<0
    assert abs(n[1])<Q(4,5)*abs(n[0])
    assert abs(xx+yy)<Q('.01124')
    ref=q(n[:2])-xx-yy
    both=-q(b)/(f*f-a*a)
    assert ref<0<both
    # Explicitly evaluate the two fitted curvature terms.
    terms=[]
    for d in (-1,1):
        fp=f+d*a
        n1=[(f*n[i]+d*c[i])/fp for i in (0,1)]
        terms.append(fp/(2*f)*(q(n1)-xx-yy))
    assert ref-sum(terms)==both
    return [xx,xy,yy,b[0],b[1],a,ref,both]

def amplitude(C):
    # Lower bound for an adverse station, upper bound for all stations.
    for i,(x,y)in enumerate([('45.14','45.19'),('94.33','94.41'),
                              ('45.26','45.31'),('94.45','94.52')]):
        lo,hi=[max(t['thresholds'][i][a]for t in C.values())for a in range(2)]
        assert Q(x)<lo<hi<Q(y)
    assert min(t['s'][0]for t in C.values())>Q('1.726')
    assert max(t['s'][1]for t in C.values())<Q('1.894')
    assert max(t['strain']for t in C.values())<Q('6.13')

def compare_sky(p,records):
    vals={k:records[i][3:7]for i,k in enumerate(p['fits'])}
    results=[]
    for row,(k,r)in zip(records,p['fits'].items(),strict=True):
        lo,hi,a,b=vals[k]
        assert Q('-.140')<lo<hi<Q('-.085')
        assert Q('.000415')<a<b<Q('.00575')
        pred=moment(p,k,r)
        e0=max(abs(pred[-2]/v-1)for v in (lo,hi))
        e1=max(abs(pred[-1]/v-1)for v in (a,b))
        assert e0<Q('.01') and e1<Q('.145')
        results.append(row+pred+[e0,e1])
    for j in [8,9,10,14,15,16,17]:
        print('display',j,*[float(f(t[j] for t in results))for f in (min,max)])
    # Uniform for a distance >= 2.20 kpc, across every mask at four sites.
    for point in (DAY,NIGHT,POINT,CAL):
        v=evaluate(p,point)
        bound=min(abs(y)-p['maps'][p['select'][m]]['eps'] for m,y in enumerate(v))
        assert bound>Q('.079') and bound>Q('.140')/Q('2.20')
        print('minimum common phase-error range at site',float(bound),flush=True)
    # Reached by a common pattern on the 18 contacts. Sigma changes sign
    # between the two fits. A constant phase translation is immaterial.
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['contacts','cos_lo','cos_hi','ref_lo','ref_hi','both_lo','both_hi',
                'direction_bound','XX','XY','YY','bX','bY','da','flat_reference',
                'flat_both','ref_error','both_error'])
    for keys,*x in sorted(results):
        w.writerow([keys,*[format(float(t),'.12g') for t in x]])
    raw=out.getvalue().encode('ascii')
    f=D/'Moment-check.csv'
    if f.exists():assert f.read_bytes()==raw
    else:
        with f.open('xb')as fp:fp.write(raw)
    print(f.name,len(raw),hashlib.sha256(raw).hexdigest())

def run():
    p=calendars()
    # Load the polynomial archive by its public hash. check_insertions.py
    # separately regenerates and proves these enclosures.
    loadmaps(p)
    check(p)
    C=seasonal_bounds(p)
    amplitude(C)
    compare_sky(p,parallax(p,C))
    print('Four-row support, seasonal slope and both spherical models verified.')

if __name__=='__main__':run()
