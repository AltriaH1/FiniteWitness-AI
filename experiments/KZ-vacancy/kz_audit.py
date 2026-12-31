"""Check the release directly from all 35,254 raw images, independent of project code.
Use from the directory containing the KZ-L*-*.csv and KZ-sensitivity.csv tables.
No archive code or intermediate measurement cache is imported. Assertions required.
"""
from pathlib import Path
import csv,hashlib,io,math,sys,zipfile
from collections import defaultdict
from fractions import Fraction
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.stats import t


def table(path):
    with open(path,newline='',encoding='ascii')as f:return list(csv.DictReader(f))


def eq(u,v):
    assert math.isclose(float(u),float(v),rel_tol=5.e-10,abs_tol=1.e-13),(u,v)


def pixels(buf):
    # All frames in this release contain integer pixels.
    s=buf.strip()
    w=1+s.split(b'\n',1)[0].count(b',')
    x=np.fromstring(s.replace(b'\n',b','),sep=',',dtype=np.int32)
    assert x.size==w*(1+s.count(b'\n')) and x.min()>=0
    return x.reshape((-1,w))


def detect(images,L):
    # Sum exact integers in the initial exposures, use no nominal shifts.
    a=np.sum(images,axis=0,dtype=np.int64)
    b=sliding_window_view(np.pad(a,1,mode='edge'),(3,3)).sum(axis=(2,3))
    top=sliding_window_view(np.pad(b,3,mode='edge'),(7,7)).max(axis=(2,3))
    peaks=sorted([(-b[i,j],i,j) for i,j in zip(*np.where(b==top))])
    return sorted((i,j)for _,i,j in peaks[:L])


def signal(images,p):
    # Twice the net flux of the central nine pixels, using the middle
    # two of 32 perimeter pixels for the background at each position.
    result=[]
    for i,j in p:
        z=images[:,i-4:i+5,j-4:j+5]
        a=2*z[:,3:6,3:6].sum(axis=(1,2),dtype=np.int64)
        ring=np.concatenate((z[:,0,:],z[:,-1,:],z[:,1:-1,0],z[:,1:-1,-1]),axis=1)
        c=np.sort(ring,axis=1)[:,15:17].sum(1)
        result.append(a-9*c)
    return np.asarray(result).T


def get_raw(z,run,L,seen,export):
    paths=defaultdict(dict)
    for f in z.namelist():
        if f.startswith(run+'/') and f.endswith('.csv'):
            first,kind=f.rsplit('/',1)[1].split('_',1)
            assert kind not in paths[int(first)]
            paths[int(first)][kind]=f
    ids=sorted(paths)
    def collect(key):
        a=[]
        for j in ids:
            b=z.read(paths[j][key])
            tag=hashlib.sha256(b).digest()
            assert tag not in seen
            seen.add(tag)
            a.append(pixels(b))
        return np.stack(a)
    imgs=collect('after_rearrange.csv')
    p=detect(imgs,L)
    a=signal(imgs,p)
    del imgs
    b=signal(collect('after.csv'),p)
    # The published 0.32 threshold is exactly 8/25 in this check.
    m=np.sort(a,axis=0)
    base=m[(len(a)-1)//2]+m[len(a)//2]
    assert (base>=36*200).all()
    g=(50*a<8*base)
    y=(50*b<8*base)
    assert not (50*a==8*base).any() and not (50*b==8*base).any()
    q=(2*a)/base
    out={}
    for idx,j in enumerate(ids):
        u=tuple(map(int,g[idx]));v=tuple(map(int,y[idx]))
        out[j]=(u,v,q[idx])
        if export:
            words=lambda u:''.join(map(str,u))
            export.writerow((L,run,j,words(u),words(v)))
    return out


def pairlist(u,v,ok):
    pool=sorted((abs(i-j),i,j)for i in u for j in v if ok(i,j))
    taken=set()
    pairs=[]
    for _,i,j in pool:
        if taken.isdisjoint([i,j]):
            pairs.append((i,j))
            taken.update([i,j])
    return pairs


def value(y,j,r):
    terms=[]
    for s in (1,-1):
        a=j+s*r;b=a+s
        if 0<=b<len(y):
            terms.append((y[b]-y[a])*(1 if r%2==0 else -1))
    return sum(terms)/(2*len(terms))


def determinant(hole,controls,j):
    # Explicit pairs of distinct controls. No plug-in covariance routine.
    a=(hole[j-1]+hole[j+1])*.5
    b=value(hole,j,3)
    vx=np.array([(p[j-1]+p[j+1])*.5-a for p in controls])
    vy=np.array([value(p,j,3)-b for p in controls])
    bright=np.array([1-p[j]for p in controls])
    ix,jx=np.triu_indices(len(vx),1)
    ans=((bright[ix]-bright[jx])*(vy[ix]*vx[jx]-vx[ix]*vy[jx])).sum()
    return ans/(len(vx)*(len(vx)-1))


def tail(x):
    # Exact integer numerator and denominator, converted once at the end.
    q=[1]
    for y in x:
        a=abs(y)
        r=[0]*(len(q)+a)
        for j,t0 in enumerate(q):
            r[j]+=t0
            r[j+a]+=t0
        q=r
    thr=(sum(map(abs,x))+sum(x))//2
    assert sum(q)==2**len(x)
    return float(Fraction(sum(q[thr:]),2**len(x)))


def check_length(archive,L,seen,export):
    get=lambda tag:table(f'KZ-L{L}-{tag}.csv')
    flow=get('flow')
    eff=get('effects');loc=get('location');prj=get('projection')
    E={(r['run'],int(r['id']),int(r['control'])):r for r in eff}
    A={(r['run'],int(r['a']),int(r['b'])):r for r in loc}
    W={(r['run'],int(r['id'])):r for r in prj}
    assert len(E)==len(eff) and len(A)==len(loc) and len(W)==len(prj)
    blocks=defaultdict(list)
    scores={n:[]for n in [2,4,6]}
    wins=[]
    for row in flow:
        run=row['run']
        assert int(row['L'])==L
        raw=get_raw(archive,run,L,seen,export)
        assert len(raw)==int(row['frames'])==int(row['usable'])
        assert sum(sum(a)==0 for a,_,_ in raw.values())==int(row['full'])
        assert sum(sum(a)==1 for a,_,_ in raw.values())==int(row['single'])
        for v in sorted({i//100 for i in raw}):
            group=sorted(i for i in raw if i//100==v)
            u=[i for i in group if sum(raw[i][0])==0]
            j={i:raw[i][0].index(1)for i in group if sum(raw[i][0])==1}
            for i,k in pairlist(j,u,lambda i,k:True):
                h=E.pop((run,i,k))
                assert int(h['j'])==j[i]
                for r in scores:
                    f=value(raw[i][1],j[i],r)-value(raw[k][1],j[i],r)
                    eq(f,h['r'+str(r)])
                    scores[r].append(round(4*f))
                for r in range(1,13):
                    cell=[c for c in range(L)if abs(j[i]-c)==r]
                    y=[raw[i][1][c]-raw[k][1][c] for c in cell]
                    if y:eq(sum(y)/len(y),h['d'+str(r)])
                    else:assert not h['d'+str(r)]
            for i,k in pairlist(j,j,lambda i,k:i<k and abs(j[i]-j[k])>=6):
                h=A.pop((run,i,k))
                assert (j[i],j[k])==(int(h['j']),int(h['k']))
                for ch,key in [(1,'margin'),(2,'pre_margin')]:
                    contrast=0.
                    for ind,sign in [(i,1),(k,-1)]:
                        z=[p if min(abs(t0-j[i]),abs(t0-j[k]))>=2 else None
                           for t0,p in enumerate(raw[ind][ch])]
                        contrast+=sign*(value(z,j[i],2)-value(z,j[k],2))
                    eq(contrast,h[key])
                    if ch==1:wins.append(int(np.sign(contrast)))
            if len(u)>=8:
                for i,w in j.items():
                    if 0<w<L-1:
                        h=W.pop((run,i))
                        a=determinant(raw[i][1],[raw[q][1]for q in u],w)
                        eq(a,h['W'])
                        blocks[run,v].append(a)
    assert not (E or A or W)
    summary,=[r for r in table('KZ-sensitivity.csv') if int(r['L'])==L and r['mode']=='main']
    print('L',L,'raw unique frames so far',len(seen),'effects',len(eff),'locations',len(loc),'projection',len(prj))
    for r,x in scores.items():
        e=sum(x)/len(x)/4
        p=tail(x)
        eq(e,summary[f'r{r}'])
        assert math.isclose(p,float(summary[f'r{r}_p']),rel_tol=1.e-10)
        print(r,e,p)
    num=wins.count(1);neg=wins.count(-1)
    p=tail([1]*num+[-1]*neg)
    assert math.isclose(p,float(summary['margin_p']),rel_tol=1.e-10)
    eq(.5+.5*sum(wins)/len(wins),summary['margin_acc'])
    print('assignment',num,neg,wins.count(0),p)
    avg=math.fsum(x for b in blocks.values()for x in b)/len(prj)
    se=math.sqrt(sum((math.fsum(b)-len(b)*avg)**2 for b in blocks.values())*
                 len(blocks)/(len(blocks)-1))/len(prj)
    p=t.cdf(-avg/se,len(blocks)-1)
    eq(avg,summary['W']);eq(se,summary['W_se']);eq(p,summary['W_p'])
    print('projection',avg,se,p,flush=True)


def main(file,output=None):
    assert __debug__
    with open(file,'rb')as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()=='a896c2dc4cab4cef918bac21f3db151dd7b9ebb28002816c2b409e0e6e18cf9d'
    seen=set()
    dest=Path(output).open('x',encoding='ascii',newline='')if output else None
    wr=csv.writer(dest,lineterminator='\n')if dest else None
    if wr:wr.writerow(['L','run','id','dark_before','dark_after'])
    try:
        with zipfile.ZipFile(file)as z:
            data=z.read('Kibble_Zurek_Data/Experimental_Data.zip')
        with zipfile.ZipFile(io.BytesIO(data))as inner:
            for L in (15,23,31):check_length(inner,L,seen,wr)
    finally:
        if dest:dest.close()
    assert len(seen)==35254
    print('All held-out scores verified from the original images.')


if __name__=='__main__':main(*sys.argv[1:])
