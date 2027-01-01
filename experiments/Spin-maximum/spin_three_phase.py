"""Post-hoc orientation checks for the failed phase-zero prediction.

This script never refits to any measured observations. The integer convention
is selected by comparing Table I with the PDF's own ideal vector path.
Run after equator_extract.py using the same PDF in the current directory.
Requires numpy, scipy and pypdf, plus the scripts listed in Spin-three-data.md.
"""
from pathlib import Path
import sys
import csv
import numpy as np
from math import pi
from equator_scores import sweep,gridref
from spin_three_scans import CASES,model,grid,bounds,panels


def shifts(file):
    out={}
    for name,k,p,e,ref,*_ in sweep(file):
        if name not in CASES:continue
        L=CASES[name]
        m=gridref(ref)[0]
        t=2*pi*np.arange(m)/m
        pos=np.rint(ref[0]*m).astype(int)
        # Each candidate shift is a whole step of the simulation grid.
        pos=pos[None,:]+np.arange(m)[:,None]
        ideal=model(L,t)['table'][:,:4].sum(1)
        x=ideal[pos%m]
        diff=np.sqrt(((x-ref[1])**2).mean(axis=1))
        near=np.flatnonzero(diff<diff.min()+1e-10)
        j=min(near,key=lambda i:abs(i-m//2))
        out[name]=(m,int(j))
        print(name,'ties',near,'on',m,'use',j,'sim RMSE',round(diff[j],8),
              'next distinct',round(min(d for d in diff if d>diff[j]+1e-10),8))
        assert diff[j]<.0002
    return out


def run(file,bins,save):
    offset=shifts(file)
    data=[]
    st=[]
    for p in panels(bins):
        if p.name not in CASES: continue
        L=CASES[p.name]
        m,j=offset[p.name]
        for label,delta in [('half',pi),('ideal',2*pi*j/m)]:
            for kind in ['A','B']:
                theta=grid(len(p.mid),kind)+delta
                results=model(L,theta)
                tv={}
                for name,r in results.items():
                    v=bounds(p,r)
                    tv[name]=v[1]
                    data.append([p.name,label,m,j,kind,name,*[format(x,'.9f')for x in v]])
                a=bounds(p,results['three'])
                print(p.name,label,kind,'TVs',*[round(x,6)for x in tv.values()],
                      'RMSE',round(a[5],6),'max',round(a[3],6))
                x=2.15/L
                def closest(target):
                    d=abs(np.angle(np.exp(1j*(theta-target))))
                    # Earliest in case of a tie.
                    return int(np.flatnonzero(d<=d.min()+1e-12)[0])
                idx=[closest(target)for target in [0,pi-x,pi+x]]
                values=[np.mean(v[idx]) for v in (p.ylo,p.positive,p.yhi)]
                for r in results.values():
                    values.append(np.mean(r[idx,:4].sum(1)))
                st.append([p.name,label,kind,*idx,*[format(x,'.9f')for x in values]])
                if label=='ideal' and kind=='A':
                    print('  nearest',idx,*[round(x,7)for x in values])
    if save:
        for n,cols,rows in [
         ('profiles','panel convention denominator ideal_shift grid state tv_lo tv tv_hi tv_max rmse_lo rmse rmse_hi',data),
         ('triples','panel convention grid i j k plot_lo plot plot_hi three table flip mixture',st)]:
            with open('Spin-three-'+n+'.csv','w',newline='',encoding='ascii')as f:
                w=csv.writer(f,lineterminator='\n')
                w.writerow(cols.split())
                w.writerows(rows)


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions.")
    paths=[Path(f)for f in sys.argv[1:]if f!='--save']
    if not paths:paths=[Path('2410.07641.pdf'),Path('Equator-bins.csv')]
    assert len(paths)==2
    run(*paths,'--save'in sys.argv)
