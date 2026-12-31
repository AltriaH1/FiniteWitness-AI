"""Pre-specified noise and weight comparisons on the same recorded shots.
The two additive laws have the same first five moments and are both exactly
balanced in parity. A script-imposed channel, averaged over all eight outputs.
"""
from pathlib import Path
import sys
from fractions import Fraction as F
from math import comb
import numpy as np
from prism_counter import N,MAX,CODE,P0,target,count_table,model,ORDERS
from prism_data import data,save

def taps(a):
    return [4*comb(7,i)+a*(-1)**i*(comb(6,i)- (comb(6,i-1) if i else 0)) for i in range(8)]


def weighted(table,d,coeff):
    # Direct integer sums, including the actual reading distribution.
    w=target(d)
    base=sum(w[k]*comb(64,k) for k in range(65))
    prior=F(base,2**64)
    num=[sum(int(v)*w[k] for k,v in enumerate(y))for y in table.T]
    den=[sum(map(int,y))for y in table.T]
    def conv(seq):
        out=[0]*(MAX+len(coeff))
        for j,t in enumerate(coeff):
            for i,x in enumerate(seq):out[i+j]+=x*t
        return out
    num,den=map(conv,(num,den))
    assert sum(den)==sum(coeff)*2**64 and sum(num)==base*sum(coeff)
    post=[F(x,y) if y else F(0) for x,y in zip(num,den)]
    ideal=sum(y*(p-prior)**2 for p,y in zip(post,den))/sum(den)/P0**2
    ans=np.zeros((N+1,MAX+1))
    p=float(prior)
    for i,c in enumerate(coeff):
        u=np.array(post[i:i+MAX+1],float)
        ans+=c/sum(coeff)*((2*np.array(w)[:,None]-p-u)*(u-p))/float(P0**2)
    return ans,float(ideal)

def noise():
    a=taps(3)
    b=taps(0)
    assert a==[7,13,111,125,125,111,13,7] and b==[4,28,84,140,140,84,28,4]
    for t in (a,b):
        assert sum(t[::2])==sum(t[1::2])==256 and t==t[::-1]
    for k in range(6):assert sum(j**k*(x-y) for j,(x,y) in enumerate(zip(a,b)))==0
    tab=count_table('O')
    return {(c,d):weighted(tab,d,t) for c,t in (('U',a),('V',b)) for d in ORDERS}


def compare(root,label,write=False):
    kernels=model()
    special=noise()
    # For each comparison take the observed gains, then the ratio.
    pairs=[('weights',kernels['O',1,0],kernels['M',1,0]),
           ('weights_plus_one',kernels['O',1,1],kernels['M',1,1])]
    pairs.extend(('noise_d%d'%d,special['U',d],special['V',d]) for d in ORDERS)
    sections=[]
    rows=[]
    for member,sha,n,hist in data(root,label):
        vals=[]
        for tag,(L,p),(R,q) in pairs:
            i=1 if tag.startswith('weights') else 0
            left=np.sum(hist[0]*L)
            right=np.sum(hist[i]*R)
            vals.append([left,right])
            rows.append((member,sha,n,tag,left/n,right/n,p,q))
        sections.append((member,n,np.array(vals)))
    total=sum(n for _,n,_ in sections)
    assert total>0 and len(sections)>=2
    coverage=total>=2000000 and len(sections)>=10
    sums=sum(x for _,_,x in sections)
    pooled=sums/total
    jack=np.array([(sums-x)/(total-n) for _,n,x in sections])
    allvals=np.concatenate([pooled[None],jack])
    bounds=[]
    for j,(tag,(_,p),(_,q)) in enumerate(pairs):
        left,right=pooled[j]
        positive=bool(np.min(allvals[:,j,:])>0)
        ratios=np.divide(allvals[:,j,0],allvals[:,j,1],out=np.full(len(allvals),np.nan),
                         where=allvals[:,j,1]!=0)
        v=ratios[0]
        lo,hi=ratios[1:].min(),ratios[1:].max()
        if tag=='weights':main=positive and min(v,lo)>30
        elif tag=='weights_plus_one':main=positive and min(v,lo)>.85 and max(v,hi)<1.40
        elif tag=='noise_d3':main=positive and min(v,lo)>4
        else:main=None
        if tag=='noise_d3':numeric=bool(right>0 and abs(v-p/q)<=2)
        elif tag=='noise_d4':numeric=bool(right>0 and abs(v-p/q)<=p/q*.25)
        elif tag=='weights':numeric=bool(right>0 and abs(v-p/q)<=5)
        elif tag=='weights_plus_one':numeric=bool(right>0 and abs(v-p/q)<=.05)
        else:numeric=None
        def flag(b):return '' if b is None else int(b)
        bounds.append((tag,total,len(sections),int(coverage),left,right,v,lo,hi,p/q,
                       flag(main),flag(numeric)))
        print(label,tag,'gain, reference, ratio, omission range, predicted',
              *['%.8g'%x for x in [left,right,v,lo,hi,p/q]],flag(main),flag(numeric),flush=True)
    print('total',total,len(sections),'coverage',coverage,flush=True)
    if write:
        save(label,'comparisons','member,member_sha256,shots,contrast,left,right,model_left,model_right',rows)
        save(label,'results','contrast,shots,members,coverage,left,right,ratio,omit_min,omit_max,prediction,main,numerical',bounds)
    return bounds


if __name__=='__main__':
    if not __debug__:raise RuntimeError('keep assertions enabled')
    compare(Path(sys.argv[1]),sys.argv[2],'--save' in sys.argv)
