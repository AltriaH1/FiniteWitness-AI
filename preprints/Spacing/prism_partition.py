"""Exact maximization over all partitions of a finite clean count alphabet.

No assumption of contiguous groups. Test the score translation, tilted
second moment and lossless conditions independently in the same run.
Requires only the standard library. Python 3.10 or newer, assertions on.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb
import csv
import sys


def C(n,k):
    return comb(n,k) if 0<=k<=n else 0


def poly(N,d,k):
    return sum((-1)**j*C(k,j)*C(N-k,d-j) for j in range(d+1))


@lru_cache(None)
def layer(N,d):
    p=[C(N,i) for i in range(N+1)]
    # Unnormalized signed counts, evaluated in the low-degree form.
    h=[poly(N,d,k) for k in range(N+1)]
    assert sum(b*x*x for b,x in zip(p,h))==(C(N,d)<<N)
    return p,h


def evaluate(n,g):
    N=n+g
    p,h=layer(N,n)
    F0=F(C(N,n),C(N+n,n))
    universe=(1<<(n+1))-1
    weights=[C(n,k) for k in range(n+1)]
    def bits(t):return [k for k in range(n+1) if t&(1<<k)]
    @lru_cache(None)
    def block(t):
        x=bits(t)
        den=[0]*(n+N+1)
        amp=den.copy()
        for k in x:
            a=weights[k]
            for r,y in enumerate(p):
                den[k+r]+=a*y
                amp[k+r]+=a*y*h[r]
        return sum(F(j*j,i) for i,j in zip(den,amp) if i)/((1<<(n+N))*p[n])

    @lru_cache(None)
    def best(t,connected=False):
        # Map number of cells to the maximum sum over exact covers, a
        # witness partition and number of label-free exact maximizers.
        if t==0:return [(F(0),(),1)]
        out=[None]*(t.bit_count()+1)
        bit=t&-t
        sub=t
        while sub:
            if sub&bit and (not connected or sub&(sub+bit)==0):
                gain=block(sub)
                tail=best(t^sub,connected)
                for i,row in enumerate(tail,1):
                    if row is None:continue
                    a,w,c=row
                    v=a+gain
                    prev=out[i]
                    if prev is None or v>prev[0]:out[i]=(v,(sub,)+w,c)
                    elif v==prev[0]:out[i]=(v,prev[1],prev[2]+c)
            sub=(sub-1)&t
        return out

    # The pair inequality is checked for every subset of size two.
    overlaps={}
    for t in range(1,n+1):
        z=sum(min(p[i],p[i-t])*(h[i]-h[i-t])**2 for i in range(t,N+1))
        overlaps[t]=F(z,p[n]<<N)
        assert overlaps[t]>0
        for k in range(n+1-t):
            x,y=1<<k,1<<(k+t)
            cost=block(x)+block(y)-block(x|y)
            assert cost>=min(weights[k],weights[k+t])*overlaps[t]/(2<<n)
    ans=best(universe,False)
    restricted=best(universe,True)
    assert ans[1][0]==F0 and ans[-1]==restricted[-1] and ans[-1][0]==1
    cert=[]
    for i in range(1,n+2):
        gain,witness,ties=ans[i]
        value=restricted[i][0]
        assert value<=gain
        if i>1:assert gain>ans[i-1][0]
        assert (gain==1)==(i==n+1)
        assert sum(witness)==universe and sum(block(t) for t in witness)==gain
        word=''.join('ABCDEFGHIJKLMNO'[next(j for j,t in enumerate(witness) if (t>>k)&1)]
                     for k in range(n+1))
        cert.append([n,g,i,str(gain),float(gain),ties,word,str(value),float(value)])
    block.cache_clear()
    best.cache_clear()
    return cert


def overlap_audit(n,g):
    N=n+g
    d=min(n,g)
    f,H=layer(N,n)
    for h in range(1,min(n,N-d)+1):
        B=N-h
        neg=d!=n and h%2==1
        j=d-int(not neg)
        b,v=layer(B,j)
        scale=2 if neg else -2*h
        _,dpoly=layer(N,d)
        tau=-1 if neg else 1
        diff=[dpoly[r+h]-tau*dpoly[r] for r in range(B+1)]
        assert sum(p*x*y for p,x,y in zip(b,v,diff))==scale*b[j]*(1<<B)
        assert all(a*a==(H[i+h]-H[i])**2 for i,a in enumerate(diff))
        # Cauchy bound with the exact translated mass ratio.
        A=sum(min(f[r+h],f[r])*z*z for r,z in enumerate(diff))
        L=sum(F((b[r]*x)**2,min(f[r+h],f[r])) for r,x in enumerate(v))
        assert A>0 and A*L>=(scale*b[j]*(1<<B))**2
        # With exp(t)=2 the tilted second moment has integer arithmetic.
        left=sum(z*val*val*(4**(B-r)) for r,(z,val) in enumerate(zip(b,v)))
        right=b[j]*sum(C(j,k)*C(B-j,k)*9**k*5**(B-2*k)
                       for k in range(min(j,B-j)+1))
        # Multiply both sides of the expectation by 4^B C(B,j).
        assert left==right

def run():
    if not __debug__:raise RuntimeError('Enable assertions')
    for n in range(1,18):
        for g in range(1,19):
            overlap_audit(n,g)
    print('Integer overlap, translation and moment checks complete.')
    table=[]
    for n in [2,3,4,5,6,7,8,9]:
        for g in sorted({1,2,n,2*n}):
            rows=evaluate(n,g)
            table+=rows
            if n in (5,9):print('n,g',n,g,'one bit',rows[1][6],rows[1][4],'intervals only',rows[1][-1])
    if '--save' in sys.argv:
        with open('Prism-optimal.csv','w',newline='',encoding='utf8') as out:
            w=csv.writer(out,lineterminator='\n')
            w.writerow('n g symbols exact fraction ties label_word best_contiguous_exact best_contiguous'.split())
            w.writerows(table)
    print('Strictly better than contiguous in',sum(r[3]!=r[7]for r in table),'of',len(table),'cells.')


if __name__=='__main__':run()
