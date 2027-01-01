"""Adversarial re-encoding of every display bin. Standard library only.
The supplementary stress assumes each bin was read up to one code too high
or too low. All score intervals are worst-case over normalized probabilities.
"""
from fractions import Fraction as F
from pathlib import Path
import csv
import json
import sys
from spin_axis_three import density,CAP,sp,NAMES
from spin_axis_distances import probabilities


def boxes(b,slop):
    return [range(max(0,i-slop),min(256,i+1+slop)+1)for i in b]


def minimum(box,w):
    # Rows lie in the unit simplex. Fill the cheapest coordinates first.
    start=[min(i)for i in box]
    d=256-sum(start)
    assert d>=0
    for i in sorted(range(len(w)),key=w.__getitem__):
        a=min(d,max(box[i])-start[i])
        start[i]+=a
        d-=a
    assert d==0
    return F(sum(a*b for a,b in zip(w,start)),256*10000)


def envelope(box,w,q,flag):
    # At the vertices, all probabilities are integer multiples of 1/256.
    # After fixing the two outside entries (when applicable), the objective
    # is a sum of univariate terms. Minimize them by dynamic programming.
    out=[]
    if flag:
        box0=box[1:-1]
        z=sorted({256-i-j for i in box[0]for j in box[-1]})
        w=w[1:-1]
        q=q[1:-1]
    else:box0,z=box,[256]
    for m in z:
        d={0:F(0)}
        for r,t,v in zip(box0,w,q):
            c={x:F(t*x,10000)-abs(x-m*v)/2 for x in r}
            y={}
            for s,a in d.items():
                for x,b in c.items():
                    if s+x not in y or a+b<y[s+x]:y[s+x]=a+b
            d=y
        if m in d:out.append(d[m]/256)
    return min(out)


def main(path,save=False):
    if not __debug__:raise RuntimeError('Enable assertions')
    fits=json.loads(Path(__file__).with_name('Spin-axis-fit.json').read_bytes())
    trials=json.loads(Path(__file__).with_name('Spin-axis-three.json').read_bytes())
    with path.open(encoding='ascii',newline='')as f:
        src=list(csv.reader(f))[1:]
    def obs(L):
        rows=[z for z in src if z[0]==NAMES[L]]
        assert [int(z[1])for z in rows]==list(range(90))
        return [list(map(int,z[2:10]))for z in rows]
    results=[]
    def emit(label,L,k,d,mode,x):
        print(label,L,k,d,mode,format(float(x),'.9f'))
        results.append([label,NAMES[L],L,k,d,mode,x])
    for (L,k),A in sp.read().items():
        for d in (0,1):
            m=[0]*(4-L)
            e=sum(minimum(boxes(b,d),m+w+m)for b,w in zip(obs(L),A))/90
            emit('fixed',L,k,d,'gap',e-F(sp.TARGET[L,k],10000))
    for tag,L in (('full8',4),('full6',3),('flag6',3)):
        T=fits[str(L)]['operator_weights']
        R=density(L,trials[tag])
        flag=tag=='flag6'
        pad=[0 if flag else 10000]*(4-L)
        for d in (0,1):
            a=h=F(0)
            for r,(b,w) in enumerate(zip(obs(L),T)):
                weight=pad+w+pad
                box=boxes(b,d)
                a+=minimum(box,weight)
                h+=envelope(box,weight,probabilities(R,L,r),flag)
            # Deliberately use the unscaled sphere ceiling also for flagged
            # rows. The sharper 6126 bound uses the original bin widths.
            cap=F(CAP[L],10000)
            emit(tag,L,2,d,'gap',a/90-cap)
            emit(tag,L,2,d,'paired',h/90-cap-F(1,10**9))
    if save:
        with open('Spin-axis-stress.csv','w',newline='',encoding='ascii')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('weights panel L k extra_codes quantity lower_bound'.split())
            w.writerows(results)


if __name__=='__main__':
    a=[n for n in sys.argv[1:]if n!='--save']
    main(Path(a[0]if a else 'Equator-bins.csv'),'--save'in sys.argv)
