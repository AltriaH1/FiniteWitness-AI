"""Independent check for the added-bit experiment. Reuses only the alternate
FITS reader and the sorted rank counter from fermi_reread.py. Enumerate the
unobserved counts and the report. Do not use the parity generating function.
"""
import csv
import hashlib
from math import comb,exp,fsum
from pathlib import Path
import sys
import numpy as np
from fermi_reread import readfile, sorted_statistics

HS=(4,32,60)
US=(-.8,0.,.8)
ACCS=(.5,2/3,.8,1.)
DEN=(comb(64,32)*2**-64)**2
HOURS=tuple(range(0,24,3))


def losses(u,h,accuracy):
    odds=exp(u/4)
    def table(n):
        return [comb(n,i)*odds**i/(1+odds)**n for i in range(n+1)]
    prior=table(64)[32]
    seen=table(h)
    missing=table(64-h)
    result=np.zeros((3,h+1))
    ideal=0.
    for y,py in enumerate(seen):
        joint=np.zeros((3,2))
        for j,pj in enumerate(missing):
            k=j+y
            i=0 if k==32 else 1+k%2
            joint[i,k%2]+=pj*accuracy
            joint[i,1-k%2]+=pj*(1-accuracy)
        forecast=joint[0,:]/joint.sum(axis=0)
        ideal+=py*((forecast-prior)**2@joint.sum(axis=0))/DEN
        for i in range(3):
            hit=int(i==0)
            a=accuracy if i!=2 else 1-accuracy
            err=a*(hit-forecast[0])**2+(1-a)*(hit-forecast[1])**2
            result[i,y]=((hit-prior)**2-err)/DEN
    return result,ideal


def histogram(t,y):
    out=np.zeros((3,3,3,61))
    for u,h,values,counts in sorted_statistics(t,y,US,HS,True):
        row=out[HS.index(h),US.index(u)]
        for key,n in zip(values,counts):
            v,g=divmod(key,65)
            v,b=divmod(v,65)
            v,e=divmod(v,65)
            state,k=divmod(v,65)
            scale=comb(g,e)
            for j in range(max(0,e-g+b),min(e,b)+1):
                row[state,k+j]+=n*comb(b,j)*comb(g-b,e-j)/scale
    assert np.max(abs(out.sum(axis=(2,3))-len(t)))<1e-7
    return out


def rows(suffix):
    with open('Fermi-parity-'+suffix+'.csv',encoding='ascii') as f:
        return list(csv.DictReader(f))


def contrast(z):
    return .5*(z[...,0]+z[...,2])-z[...,1]


def check(folder):
    table=np.zeros((4,3,3,3,61))
    ideal=np.zeros((4,3,3))
    for i,d in enumerate(ACCS):
        for j,h in enumerate(HS):
            for k,u in enumerate(US):
                a,t=losses(u,h,d)
                table[i,j,k,:,:h+1]=a
                ideal[i,j,k]=t
    theory=contrast(ideal)
    if folder is None:
        print('binomial enumeration',theory)
        return
    ref=np.zeros((8,3,3,3,61))
    for row in rows('hist'):
        loc=(HOURS.index(int(row['hour'])),HS.index(int(row['h'])),
             US.index(float(row['u'])),int(row['class']),int(row['y']))
        assert ref[loc]==0
        ref[loc]=float(row['count'])
    byhr={int(row['hour']):row for row in rows('files')}
    assert set(byhr)==set(HOURS)
    raw=[]
    counts=[]
    for r,hour in enumerate(HOURS):
        meta=byhr[hour]
        path=folder/('glg_tte_n2_230401_%02dz_v00.fit.gz'%hour)
        assert path.name==meta['file'] and hashlib.sha256(path.read_bytes()).hexdigest()==meta['sha256']
        n,t,e=readfile(path)
        assert n==int(meta['events']) and len(t)==int(meta['eligible'])
        a=histogram(t,e)
        diff=abs(a-ref[r]).max()
        assert diff<1e-7
        raw.append((table*a).sum(axis=(-1,-2)))
        counts.append(len(t))
        print(path.name,len(t),'largest count difference %.3g'%diff,flush=True)
    rates=[a/n for a,n in zip(raw,counts)]
    total=sum(counts)
    mean=sum(raw)/total
    rates.append(mean)
    jack=[contrast((sum(raw)-a)/(total-n)) for a,n in zip(raw,counts)]
    def key(row):
        i=np.argmin(abs(2*np.array(ACCS)-1-float(row['delta'])))
        assert abs(2*ACCS[i]-1-float(row['delta']))<1e-12
        return i,HS.index(int(row['h']))
    score=[]
    keys=set()
    for r in rows('scores'):
        h=8 if r['hour']=='all' else HOURS.index(int(r['hour']))
        i,j=key(r)
        v=rates[h][i,j]
        assert int(r['eligible'])==(counts+[total])[h]
        score.extend(abs(v[k]-float(r[f])) for k,f in enumerate(('minus','center','plus')))
        assert abs(contrast(v)-float(r['contrast']))<1e-9
        assert abs(theory[i,j]-float(r['ideal']))<1e-9
        keys.add((h,i,j))
    assert len(keys)==108 and max(score)<1e-9
    leave=set()
    for r in rows('leave'):
        h=HOURS.index(int(r['omitted']))
        i,j=key(r)
        assert abs(jack[h][i,j]-float(r['contrast']))<1e-9
        leave.add((h,i,j))
    assert len(leave)==96
    value=contrast(mean)
    ok=all((x*theory>0).all() for x in [value,*jack])
    numeric=(abs(value[1]-theory[1])<=np.array((.025,.025,.12))).all()
    cover=total>=150000 and sum(n>=5000 for n in counts)>=6
    decision,=rows('decision')
    assert int(decision['eligible'])==total
    for tag,b in zip(('directions','quantitative','coverage'),(ok,numeric,cover)):
        assert bool(int(decision[tag]))==bool(b)
    print('verified',total,'packets',len(score),'scores including totals, max abs',max(score))
    print('independent directions, numerical, coverage',ok,numeric,cover)


if __name__=='__main__':
    if not __debug__:raise RuntimeError()
    check(None if len(sys.argv)==1 else Path(sys.argv[1]))
