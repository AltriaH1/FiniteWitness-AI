"""Apply fixed axis scores to the PDF display bins, retaining all outcomes.
No measured probabilities are provided by this file. Generate Equator-bins.csv
with equator_extract.py on Vaartjes et al., arXiv:2410.07641.
"""
from fractions import Fraction as F
from pathlib import Path
import csv
import sys
from spin_axis_certificate import read,TARGET

NAMES={4:'S7-U3',3:'S9-U3',2:'S10-3'}


def fill(w,mass,high):
    z=F(0)
    for x in sorted(w,reverse=high):
        a=min(mass,1)
        z+=x*a
        mass-=a
    assert not mass
    return z


def row(w,b,marker,tol=F(1,20000)):
    weight=lambda q:sum(t*u for t,u in zip(w,q))
    total=256-sum(b)
    assert len(w)==len(b)==8 and 0<=min(b)<=max(b)<=255 and 0<=total<=8
    b0=sum(b[:4])
    a=max(0,total-4,(marker-tol)*256-b0)
    h=min(4,total,(marker+tol)*256-b0)
    assert a<=h
    # The canonical projection used for the previous scan comparison.
    c=F(min(h,max(a,F(total,2))))
    mid=weight(b)+c*sum(w[:4])/4+(total-c)*sum(w[4:])/4
    def extreme(upper):
        # For the half-sum refinement all slope changes are at integers.
        z=[a,h]+[F(i)for i in range(5)if a<=i<=h]
        f=[fill(w[:4],u,upper)+fill(w[4:],total-u,upper)for u in z]
        return weight(b)+(max(f)if upper else min(f))
    vals=[weight(b)+fill(w,total,False),extreme(False),mid,extreme(True),
          weight(b)+fill(w,total,True)]
    assert vals==sorted(vals)
    return [F(x,256*10000)for x in vals]


def evaluate(path,save=False):
    with path.open('r',encoding='ascii',newline='')as f:
        src=list(csv.reader(f))[1:]
    tables=read()
    results=[]
    for (L,k),t in tables.items():
        obs=[z for z in src if z[0]==NAMES[L]]
        assert len(obs)==len(t)==90 and [int(z[1])for z in obs]==list(range(90))
        def calc(v,z):
            p=[0]*(4-L)
            return row(p+v+p,list(map(int,z[2:10])),F(z[10]))
        data=[calc(v,z)for v,z in zip(t,obs)]
        a=[sum(v)/len(v)for v in zip(*data)]
        ceiling=F(TARGET[L,k],10000)
        res=[*a,ceiling,a[0]-ceiling,a[1]-ceiling]
        print(NAMES[L],k,*['%.9f'%float(v)for v in res],flush=True)
        results.append([NAMES[L],L,k,*res])
    if save:
        with open('Spin-axis-result.csv','w',newline='',encoding='ascii')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('panel L k lo_bins lo_marker projected hi_marker hi_bins cap gap_bins gap_marker'.split())
            w.writerows(results)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    paths=[a for a in sys.argv[1:]if a!='--save']
    evaluate(Path(paths[0]if paths else 'Equator-bins.csv'),'--save'in sys.argv)
