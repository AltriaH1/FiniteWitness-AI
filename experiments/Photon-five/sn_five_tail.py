"""Prespecified early reconstruction, masked-control and second-height checks.
Requires sn_five_score.py and the frozen tail template, on complete tables.
The 64 replay compares to the old fitted estimates. No use of the proposed
period is made before fitting the pre-trigger and masked segments.
"""
from sn_five_score import inputs, table, write
from sn_template import fit, bank, model
from sn_earlier import mask, pack, start
import sys
from pathlib import Path
import numpy as np

def bins(which,kind):
    pre='Tail-64-'if which=='64'else 'Five-new-'
    return table(pre+kind+'.csv.gz')

def window(which,kind,recompute,save):
    pre='Tail-64-'if which=='64'else 'Five-new-'
    filename=pre+kind+'-fit.csv.gz'
    if not recompute:
        return np.loadtxt(filename,delimiter=',',skiprows=1)
    x=bins(which,'base'if kind=='reverse'else kind)
    y=184.924-.008633*x/100
    if kind=='reverse':y=y[:,::-1]
    r=fit(y,bank(model()))
    rounded=np.round(r,10)
    if which=='64':
        cmp=np.loadtxt(filename,delimiter=',',skiprows=1)
        assert np.array_equal(cmp[:,0],rounded[:,0])
        assert np.max(np.abs(cmp-rounded))<2e-9
    elif save:
        t=[[int(a[0]),*['%.10f'%v for v in a[1:]]]for a in r]
        pack(filename,'age shift rms sd maximum',t)
        return np.loadtxt(filename,delimiter=',',skiprows=1)
    return rounded

def run(which,save,recompute=False):
    b,r,i,_,_=inputs(which)
    events=np.bincount(i,minlength=len(b))
    ctr=abs(r[:,3]-3320)<=200
    assert len(np.unique(i[ctr]))==sum(ctr)
    hit=np.zeros(len(b),dtype=np.int64)
    amp=np.zeros(len(b),dtype=np.int64)
    hit[i[ctr]]=r[ctr,3]
    amp[i[ctr]]=r[ctr,4]
    H=hit>0
    raw=bins(which,'features' if which=='new'else 'extra')
    assert np.array_equal(raw[:,:3],b)
    st=raw[:,3]
    assert np.array_equal(st,[start(j,k) for j,l,k in b])
    af=window(which,'base',recompute,save)
    tf=window(which,'test',recompute,save)
    rev=window(which,'reverse',recompute,save)
    use=mask(af)
    a=af[:,0].astype(int)
    lag=(a+3334)*19
    k=(lag+16000)//32000
    d=lag-32000*k
    e=(a+3334+800)%1600-800
    mid=use&(a>=800)&(a<=7900)
    def near(s):
        return tuple(int(sum(q)) for q in (s,s&(abs(d)<=180*19),s&(abs(e)<=180)))
    u,p,q=near(use)
    v,g,w=near(mid)
    gate1=u>=400 and 10*p>=9*u and 10*q<=4*u
    gate2=v>=200 and 10*g>=9*v and 10*w<=v
    def counts(tag,rng):
        sel=use&np.isin(k,rng)&tag
        return int(sum(sel)),int(sum(sel&H))
    groups={'all':b[:,1]>0,'high':b[:,1]>=6}
    rates=[]
    for name,z in list(groups.items())+[(str(j),b[:,1]==j) for j in range(1,11)]:
        for t in range(2,9):
            rates.append((name,t,*counts(z,[t])))
    def early(z,strict):
        d2,h2=counts(z,[2]);d3,h3=counts(z,[3])
        dl,hl=counts(z,[5,6,7])
        print('gate',strict,'slot -2,-3,-5..-7',d2,h2,d3,h3,dl,hl,flush=True)
        if strict:return min(d2,d3)>0 and 20*h2<=3*d2 and 20*h3>=11*d3
        return min(d2,d3)>=65 and 10*h2<=3*d2 and 10*h3>=4*d3 and dl>0 and 10*hl>=7*dl
    gate3=early(groups['all'],False)
    strict=early(groups['all'],True)
    high=early(groups['high'],True)
    print('early clocks',near(use),near(mid),'reverse accepted',int(mask(rev).sum()))
    if which=='64':assert (u,p,q,v,g,w)==(847,822,128,582,578,0)
    onset=(r[:,3]-3334)*19
    last=(onset+16000)//32000
    close=abs(onset-last*32000)<=24*19
    heights=[]
    P=True
    for tag in ('earlier','later'):
        marks=[]
        for js in ([3],[4],[6,7],[2],[5],[6],[7]):
            if tag=='earlier':
                y=amp[use&H&np.isin(k,js)]
            else:
                y=r[close&H[i]&np.isin(last,js),4]
            m2=int(np.median(y)*2) if len(y) else 0
            heights.append([tag,'+'.join(map(str,js)),len(y),m2,'%.7f'%(m2*.008633/2)])
            marks.append((len(y),m2))
        (x,o),(y,m),(z,n)=marks[:3]
        ok=min(x,y,z)>=40 and (m-o)*8633>30000000 and (n-m)*8633>10000000
        print('marks',tag,marks[:3],ok,flush=True)
        P=P and ok
    print('early transfer',gate1,gate2,gate3,'stricter all high',strict,high,'height pass',P)
    # Pseudo-censoring has its own decision, including nominal negatives.
    age=st-hit
    pos=(events==1)&H&(age>=0)&(age<=7500)
    neg=events==0
    ok=mask(tf)
    correct=ok&(abs(tf[:,0]-age)<=180)
    tp,pp,fp,nn=[int(sum(q))for q in (pos&correct,pos,neg&ok,neg)]
    B=pp>=20000 and nn>=5000 and tp*100>=85*pp and fp*200<=nn
    dual=neg&ok&use&(abs(tf[:,0]-a-st)<=180)
    agree=int(sum(dual))
    print('pseudo-censor',tp,pp,fp,nn,'pass',B,'of flagged negatives agreeing',agree,flush=True)
    if which=='64':assert (tp,pp,fp,nn,agree)==(45170,45602,93,13044,85)
    pre='Five-'+which+'-'
    write(pre+'marked.csv','position slots n twice_median_code median_mV',heights,save)
    write(pre+'early.csv','group slot_before n central',rates,save)
    write(pre+'quality.csv','n near old n_mid near_mid old_mid reverse tp pp fp nn repeat',
          [[u,p,q,v,g,w,int(mask(rev).sum()),tp,pp,fp,nn,agree]],save)
    write(pre+'candidates.csv','file label row age slot d19 shift rms sd central rise80',
         [[*b[t],a[t],k[t],d[t],*['%.7f'%s for s in af[t,1:4]],hit[t],amp[t]]
          for t in np.flatnonzero(use)],save)
    return gate1 and gate2 and gate3,strict and high,P,B

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run(sys.argv[1],'--save'in sys.argv,'--fit'in sys.argv)
