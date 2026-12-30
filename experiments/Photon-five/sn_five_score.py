"""Locked contrasts for Photon-five.md. Python, NumPy.
Usage: python sn_five_score.py 64 [--save] for development tables,
       python sn_five_score.py new [--save] after complete acquisition.
Inputs for the new run are prepared by sn_five_rows.py.
"""
import math, csv, io, sys
from pathlib import Path
import numpy as np

def table(path):
    return np.loadtxt(path,delimiter=',',dtype=np.int64,skiprows=1,ndmin=2)

def write(name,header,rows,save):
    f=io.StringIO()
    w=csv.writer(f,lineterminator='\n')
    w.writerow(header.split())
    w.writerows(rows)
    b=f.getvalue().encode('ascii')
    p=Path(name)
    if p.exists():assert p.read_bytes()==b,name
    elif save:
        with p.open('xb')as s:s.write(b)

def inputs(which):
    assert which in ('64','new')
    fresh=which=='new'
    base='Five-new-'if fresh else 'Clock-64-'
    r=table(base+'rises.csv.gz')
    b=table(base+'features.csv.gz')[:,:3]
    y=table(('Five-new-'if fresh else 'Tail-64-')+'hyst.csv.gz')
    assert r.shape[1]==7 and y.shape[1]==4
    size,start=(128,80) if fresh else (64,8)
    assert b.shape==(1096*size,3)
    assert np.array_equal(b[:,0],np.repeat(np.arange(4,1100),size))
    assert np.array_equal(b[:,2],np.tile(np.arange(start,start+size),1096))
    assert np.all(b[:,1].reshape(1096,size)==b[::size,1,None])
    def index(v):
        ix=(v[:,0]-4)*size+v[:,2]-start
        assert np.array_equal(v[:,:3],b[ix]) and np.all(ix[:-1]<=ix[1:])
        return ix
    i=index(r)
    j=index(y)
    assert np.all(r[:,4]==r[:,5]-r[:,6])
    assert np.all(r[:,4]*8633>=45000000)
    return b,r,i,y,j

def slotinfo(b,r,i,y,j):
    def count(ids):return np.bincount(ids,minlength=len(b))
    hit=count(i[abs(r[:,3]-3320)<=200])
    assert hit.max()==1
    for name,ids,onset,center in [('rise',i,r[:,3],3334),
                                 ('hyst',j,y[:,3],3335),
                                 ('large',i[r[:,4]*8633>=200000000],
                                  r[r[:,4]*8633>=200000000,3],3334)]:
        tau=(onset-center)*19
        k=(tau+16000)//32000
        late=(k>=6)&(k<=15)&(abs(tau-32000*k)<=19*24)
        row=ids[late]
        slots=k[late]
        use=count(row)[row]==1
        yield name,hit,row,slots,use

def logB(x,y):
    return x*math.log(69/60)+y*math.log(31/40)

def over(x,y):
    x,y=int(x),int(y)
    return 69**x*31**y>1000*60**x*40**y

def cut(u):
    assert len(u)==10
    return tuple(int(sum(q))for q in (u[:3],u[3:5],u[5:8],u[8:]))

def score(c):
    l,d,r,e=c
    z=[(l,d),(r,d),(r,e),(l+r,d+e)]
    logs=[logB(x,y)for x,y in z]
    assert [over(x,y)for x,y in z]==[u>math.log(1000)for u in logs]
    return [*['%.8f'%a for a in logs],('%.8f'%(2*(l+r)/(3*(d+e)))) if d+e else 'NA']

def ratio(c,num,den):
    l,d,r,e=c
    return bool(d+e and 2*den*(l+r)>3*num*(d+e))

def bet(occ):
    l,d,r,e=occ
    return sum(occ)>=2500 and all(over(x,y)for x,y in ((l,d),(r,d),(r,e))) and ratio(occ,5,4)

def run(which,save):
    b,r,i,y,j=inputs(which)
    out=[];blocks=[];first=[]
    allgroups={}
    for name,hit,row,slots,single in slotinfo(b,r,i,y,j):
        files,labels,traces=b[row].T
        H=hit[row]
        groups=[('pooled',single),('first_half',single&(files<552)),('second_half',single&(files>=552)),
                ('hit',single&(H==1)),('miss',single&(H==0)),('all_counts',np.ones(len(row),bool))]
        for label in range(1,11):groups.append(('p'+str(label),single&(labels==label)))
        for group,q in groups:
            u=list(map(int,np.bincount(slots[q]-6,minlength=10)))
            c=cut(u)
            v=score(c)
            out.append([name,group,sum(c),*u,*c,*v])
            if group in ('pooled','first_half','second_half','miss','hit','all_counts'):
                print(name,group,c,v,flush=True)
            allgroups[name,group]=c
        for f in range(4,1100):
            use=single&(files==f)
            u=np.bincount(slots[use]-6,minlength=10)
            blocks.append([name,f,b[(f-4)*(128 if which=='new'else 64),1],*u])
        # First eligible observation within each file and each comparison.
        for tag,left,right in [('LD',(6,7,8),(9,10)),('RD',(11,12,13),(9,10)),
                               ('RE',(11,12,13),(14,15)),('both',(6,7,8,11,12,13),(9,10,14,15))]:
            q=single&np.isin(slots,left+right)
            z,idx=np.unique(files[q],return_index=True)
            x=int(np.isin(slots[q][idx],left).sum())
            first.append([name,tag,x,len(z)-x,'%.8f'%logB(x,len(z)-x)])
    c=allgroups['rise','pooled']
    if which=='64':assert c==(627,276,566,248)
    A=bet(c) and all(ratio(allgroups['rise',p+'_half'],23,20)for p in ('first','second'))
    B=all(ratio(allgroups[q,'pooled'],5,4)for q in ('hyst','large'))
    m=allgroups['rise','miss']
    C=sum(m)>=160 and ratio(m,23,20)
    print(which,'late primary',A,'alternate extractions',B,'central misses',C)
    if which=='new':print('late primary and both cross-checks',A and B and C)
    base='Five-'+which+'-'
    head=' '.join('s'+str(j)for j in range(6,16))
    write(base+'counts.csv','method group total '+head+' L D R E LD RD RE pooled ratio',out,save)
    write(base+'blocks.csv','method file label '+head,blocks,save)
    write(base+'first.csv','method comparison first second lnB',first,save)
    return out

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run(sys.argv[1],'--save'in sys.argv)
