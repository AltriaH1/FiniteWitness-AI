"""Replay the station geometry and two frozen tests. Python 3.10+.
Only local data are read from the ZIP. No code in the ZIP is executed.
For the exact upper and lower certificates see preprints/Twins-guide.md.
"""
from pathlib import Path
from decimal import Decimal as D,getcontext
from itertools import product
import hashlib,json,zipfile
HERE=Path(__file__).resolve().parent
getcontext().prec=68
ONE=D(1)
ZERO=D(0)
def sha(x):return hashlib.sha256(x).hexdigest()
def unpack():
    path=HERE/'preprints'/'Twins-gravity.zip'
    assert sha(path.read_bytes())=='f9a510e59d95a163b20f57e2f00239c27f65a3d6b5e726b91e2a1da65af592db'
    files={}
    with zipfile.ZipFile(path) as z:
        stem='Twins-gravity/'
        def read(n):return z.read(stem+n)
        pairs=[l.split('  ')for l in read('SHA256SUMS').decode('ascii').splitlines()]
        assert len(set(z.namelist()))==len(z.namelist())==len(pairs)+1
        assert len(set(n for _,n in pairs))==len(pairs)
        for h,n in pairs:
            files[n]=read(n)
            assert sha(files[n])==h
    v={}
    for s in ['lean_twins.json','lean_gap.json']:v.update(json.loads(files[s])['reports'])
    assert len(v)==8 and sum(len(t['accepted'])for t in v.values())==18
    assert sum(len(t.get('rejected',[]))for t in v.values())==12
    for name,t in v.items():assert sha(files[name+'.lean'])==t['sha256']
    for n in [*(s+'.lean'for s in v),'Twins-gravity.md','Twins-gravity.pdf','Twins-lab.html']:
        b=(path.parent/n).read_bytes()
        if not n.endswith('.pdf'):b=b.replace(b'\r\n',b'\n')
        assert b==files[n],n
    print('Archive and standalone files agree. Eight Lean source digests match the records.')
    return files

def data(key):
    return json.loads(files['twin_'+key+'.json'])
def mid(z):return (D(z[0])+D(z[1]))/2
def inputs(label):
    if label.startswith('ideal'):return [ONE]*12
    u=data('axes')[label]
    return [mid(u[k][i])for h in (0,2)for k in 'XYZ' for i in (h,h+1)]
def increments():
    pulse=data('pulse')
    yield 'step',[mid(pulse[c])*(k<4)for c in ('df','dg')for k in range(6)]
    W=[[mid(x) for x in row]for row in data('gram')['gram']]
    v=[ONE]*6+[D('-.001706')]*6
    prod=lambda a,b:sum(t*u for t,u in zip(a,b,strict=True))
    d=[prod(row,v)for row in W]
    length=prod(d,v).sqrt()
    yield 'radius',[D('.680')*x/length for x in d]

def observe(U,cloud,axes,target):
    # 3-D acceleration and Hessian contraction. Work in units of height.
    R=U+1
    N=sum(n for n,_ in cloud)
    assert all(n>0 and abs(sum(z*z for z in q)-1)<D('1e-55')for n,q in cloud)
    results=[]
    for j in axes:
        for sign in (1,-1):
            channel=2*j+int(sign<0)
            gravity=tide=ZERO
            for n,q in cloud:
                v=[U*x-R*(sign if j==k else 0)for k,x in enumerate(q)]
                r2=sum(x*x for x in v)
                r3=r2*r2.sqrt()
                gravity-=n*sign*v[j]/r3
                tide+=n*(3*v[j]*v[j]-r2)/(r3*r2)
            results.extend([abs(gravity*R**2/N-target[channel]),
                            abs(tide*R**3/(2*N)-target[channel+6])])
    return max(results)

def cosine(x,U):
    return (U**2+(U+1)**2-((U+1)/(x*U))**2)/(2*U*(U+1))

def six(P,table,U):
    a=list(map(mid,table['solution'] if 'solution'in table else table['point']))
    cloud=[]
    for j,x in enumerate(a[:6]):
        t=cosine(x,U)
        v=[ZERO]*3
        v[j//2]=t*(-1)**j
        v[(j//2+1)%3]=(1-t*t).sqrt()*(-1)**j
        cloud.append((1,v))
    for num,(u,v,w)in zip(P['counts'],product([1,-1],repeat=3),strict=True):
        first=a[6]+u*a[8]-w*a[10]+u*v*a[11]
        second=a[7]+v*a[9]-u*a[8]-u*v*a[11]
        cloud.append((num,[u*first.sqrt(),v*second.sqrt(),w*(1-first-second).sqrt()]))
    assert sum(n for n,_ in cloud)==P['N']==table['N']
    return cloud

def square(row,pair,U):
    # The first four points are the two near-field pairs. The other
    # signed groups on the axes are coupled with matching multiplicities.
    N=row['N']
    ids=['XYZ'.index(k)for k in pair]
    other=3-sum(ids)
    pts=[]
    plane=[[ZERO]*3 for _ in range(7)]
    for l,j in zip(pair,ids,strict=True):
        t,s,x,y=map(mid,row['projection'][l])
        i=0 if j==ids[0]else 2
        plane[i][j]=cosine(x,U)
        plane[i+1][j]=-cosine(y,U)
        plane[4][j]=t+s;plane[5][j]=t-s;plane[6][j]=t
    k,b=divmod(N-4,2)
    for n,v in zip([1,1,1,1,k,k,b],plane):
        v[other]=(1-sum(x*x for x in v)).sqrt()
        if n:pts.append((n,v))
    assert sum(n for n,_ in pts)==N
    return pts,ids

def check():
    records=[]
    for key,row in data('plane').items():
        U=1750 if key.endswith('-1751')else 175
        for pair in ('XY','XZ','YZ'):
            pts,ids=square(row[pair],pair,U)
            bound=observe(U,pts,ids,inputs(key))
            records.append(bound)
            print(key,pair,'max error %.5g'%bound)
    assert max(records)<D('1e-12')
    sq=max(records)
    records=[]
    for key,row in data('six').items():
        U=1750 if key.endswith('-1751')else 175
        pts=six(data('seeds')[key],row,U)
        bound=observe(U,pts,range(3),inputs(key))
        records.append(bound)
        print(key,'XYZ max error %.5g'%bound)
    for key,d in increments():
        param,fit=('step','step_fit')if key=='step'else ('euclid','radius')
        pts=six(data(param),data(fit),1750)
        t=[x+y for x,y in zip(inputs('GRGM1200A-1751'),d)]
        bound=observe(1750,pts,range(3),t)
        records.append(bound)
        print(key,'XYZ max error %.5g'%bound)
    assert max(records)<D('1e-18')
    print('Checked 12 squares and 8 six-station placements. Maxima %.6g and %.6g'%(sq,max(records)))

def readings():
    known=data('points')
    for key,target in [('central-1750-ideal',914355),('square-0',914355)]:
        d=known[key]
        assert d['N']==target
        pts=[]
        for n,x,*rest in d['cosines']:
            a=D(x)
            b=D(rest[0])if rest else ZERO
            pts.append((n,[a,b,(1-a*a-b*b).sqrt()]))
        assert sum(n for n,_ in pts)==target
        axes=[0,1]if 'axes'in d else [0]
        err=observe(1750,pts,axes,[ONE]*12)
        assert err<D('1e-48')
        print(key,target,'max error %.5g'%err)
    table=data('six')
    count=0
    for k,row in data('plane').items():
        vals={s:row[s]['N']for s in 'XYZ'}
        for pair in ('XY','XZ','YZ'):
            m=max(vals[s]for s in pair)
            assert row[pair]['N']==m
            for j in pair:
                assert D(m)-D(row[j]['W'][1])>max(D(z)**2 for z in row[j]['t'])
            count+=1
        y=table[k]
        assert 100*y['N']>=100*row['XYZ']['at_least']>=105*max(vals.values())
        assert D(y['sum_bound'][1])<0
        print(k,vals,'six',y['N'])
    assert len(table)==6 and count==12
    assert [table[k]['N']for k in ['ideal-1751','ideal-1760']]==[1007508,10444]
    assert data('radius')['N']==data('step_fit')['N']==1006841
    assert D(data('radius')['negative'][1])<0
    print('All 12 four-site and 4 six-site comparisons in SquarePlan.md pass.')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Keep assertions enabled')
    files=unpack()
    readings()
    check()
    print('This is a rounded Cartesian replay. Extract the ZIP for the inequality and existence proofs.')
