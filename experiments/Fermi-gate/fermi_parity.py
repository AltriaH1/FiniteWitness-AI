"""Frozen parity extension. See Fermi-parity.md. Local files only.
The parity bit is a specified retrospective channel. The time/energy
records are from the spacecraft. Tie and bit probabilities are integrated.
"""
from math import comb
from pathlib import Path
import csv
import sys
import numpy as np
from fermi_gate import N,TARGET,P0,C,packets,gate,predictor,prob

KEEP=(4,32,60)
TILTS=(-.8,0.,.8)
DELTAS=(0.,1/3,.6,1.)
HOURS=tuple(range(0,24,3))


def kernel(h,q,d):
    # Rows index K=32, K even but different, K odd.
    out,prior,_=predictor(h,q)
    forecast=np.zeros((3,h+1))
    ideal=0.
    for y,g in enumerate(out):
        p_y=prob(h,y,q)
        # The sign +1 reports even parity.
        for sign in (1,-1):
            den=1+sign*d*(-1)**y*(1-2*q)**(N-h)
            post=g*(1+sign*d)/den
            ideal+=p_y*den*.5*(post-prior)**2/P0**2
            for j in range(3):
                pr=(1+sign*d*(-1 if j==2 else 1))*.5
                hit=int(j==0)
                forecast[j,y]+=pr*((hit-prior)**2-(hit-post)**2)/P0**2
    return forecast,ideal


def bins(g,e,b,a,cls,h):
    # Accumulate the joint empirical mass of the three classes and Y,
    # averaging uniformly over selections within a tied channel.
    flat=np.zeros(3*(h+1))
    for j in range(int(np.minimum(e,b).max())+1):
        ix=(j<=e)&(j<=b)&(b-j<=g-e)
        if not ix.any():continue
        w=C[e[ix],j]*C[(g-e)[ix],b[ix]-j]/C[g[ix],b[ix]]
        pos=cls[ix]*(h+1)+a[ix]+j
        flat+=np.bincount(pos,weights=w,minlength=len(flat))
    assert abs(flat.sum()-len(g))<1e-7
    return flat.reshape(3,h+1)


def observe(t,bins_in):
    order=np.sort(bins_in,axis=1)
    delay=t[:,1:-1]-t[:,0,None]
    spans=t[:,65]-t[:,0]
    out=np.zeros((len(DELTAS),len(KEEP),len(TILTS)))
    tab=[]
    for k,u in enumerate(TILTS):
        q=gate(u)
        early=delay<spans[:,None]*q
        counts=early.sum(axis=1)
        cls=np.where(counts==TARGET,0,1+counts%2)
        for j,h in enumerate(KEEP):
            cut=order[:,N-h,None]
            gt,eq=bins_in>cut,bins_in==cut
            g=eq.sum(axis=1)
            e=(eq&early).sum(axis=1)
            a=(gt&early).sum(axis=1)
            b=h-gt.sum(axis=1)
            mass=bins(g,e,b,a,cls,h)
            tab.extend((u,h,l,s,v) for l,z in enumerate(mass)
                       for s,v in enumerate(z) if v>0)
            for i,d in enumerate(DELTAS):
                F,_=kernel(h,q,d)
                out[i,j,k]=(mass*F).sum()
    return out,tab


def contrasts(x):
    return (x[:,:,0]+x[:,:,2])/2-x[:,:,1]


def save(tag,head,rows):
    with open('Fermi-parity-'+tag+'.csv','w',newline='',encoding='ascii') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head.split(','))
        w.writerows(rows)


def evaluate(root,write):
    ideal=np.array([[[kernel(h,gate(u),d)[1] for u in TILTS] for h in KEEP] for d in DELTAS])
    ref=contrasts(ideal)
    print('theory',ref,flush=True)
    if root is None:return
    full=[]
    meta=[]
    hist=[]
    scores=[]
    for h in HOURS:
        inp=root/('glg_tte_n2_230401_%02dz_v00.fit.gz'%h)
        info,t,b=packets(inp)
        meta.append([h,*info])
        val,rows=observe(t,b)
        hist.extend([h,*r] for r in rows)
        full.append(val)
        print('hour',h,len(t),flush=True)
    counts=np.array([row[4] for row in meta])
    n=counts.sum()
    assert n>0 and len(set(row[-1] for row in meta))==8
    test=n>=150000 and (counts>=5000).sum()>=6
    ag=np.sum(full,axis=0)
    pred=contrasts(ag/n)
    jack=np.array([contrasts((ag-row)/(n-size)) for row,size in zip(full,counts)])
    valid=all(np.array_equal(np.sign(v),np.sign(ref)) for v in [pred,*jack])
    quantify=bool(np.all(abs(pred[1]-ref[1])<=np.array([.025,.025,.12])))
    for tag,size,row in zip([*HOURS,'all'],[*counts,n],[*full,ag]):
        if not size:continue
        value=row/size
        con=contrasts(value)
        for i,d in enumerate(DELTAS):
            for j,h in enumerate(KEEP):
                scores.append((tag,size,d,h,*value[i,j],con[i,j],ref[i,j]))
    print('observed',pred)
    print('coverage, directions, quantitative',test,valid,quantify)
    if write:
        save('files','hour,file,events,whole_packets,eligible,tied_times,sha256',meta)
        save('hist','hour,u,h,class,y,count',hist)
        save('scores','hour,eligible,delta,h,minus,center,plus,contrast,ideal',scores)
        save('decision','eligible,coverage,directions,quantitative',[[n,int(test),int(valid),int(quantify)]])
        save('leave','omitted,delta,h,contrast',[(h,d,k,jack[r,i,j])
             for r,h in enumerate(HOURS) for i,d in enumerate(DELTAS) for j,k in enumerate(KEEP)])


if __name__=='__main__':
    if not __debug__:raise RuntimeError()
    evaluate(None if len(sys.argv)==1 else Path(sys.argv[1]),'--save' in sys.argv)
