"""Exact rotation sample. Enclosures are certified by depth_certificate.py.
The computation samples an infinite theorem. It is not used to prove it.
"""
import sys
from pathlib import Path
from math import comb, isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from depth_graphs import emit

a,A=18170070375845955928222797738,10**28
p,P=7755843125125070493606040,10**25
def assess(n,b):
    # The ratio in degree n-1+k has adjacent comparison
    # D(k)=n*(n-b)-(n+b-1)-(n+2b)*k-2*k*k.
    # A mode gives the largest C/A, ignoring the odd-index requirement.
    w=n-b
    if not w:return True
    r=n+2*b
    g=n*(n-b)-n-b+1
    def D(i):return g-r*i-2*i*i
    if g<=0:i=0
    else:
        i=(isqrt(r*r+8*g)-r)//4
        if D(i)>0:i+=1
    assert D(i)<=0 and (i==0 or D(i-1)>0)
    neigh=[j for j in (i-1,i,i+1) if 1<=j<=w and j%2]
    assert neigh
    def ratio(j):
        return comb(w,j),comb(n+b+j-2,b-1)
    # B/A <= 2^(1-b). If inconclusive test every odd coefficient.
    ok=True
    for j in neigh:
        c,f=ratio(j)
        if c>f:return False
        if ((f-c)<<(b-1))<f:ok=False
    if ok:return True
    for j in range(1,w+1,2):
        c,f=ratio(j)
        if c+comb(b+j-1,b-1)>f:return False
    return True

def run(end):
    rows=[];miss=[];lo=0
    for n in range(2,end+1):
        d,s=divmod(n*a,A)
        assert 0<s and s+n<A
        b=2*n-d
        predicted=(s+n)*P<p*A
        assert predicted or (p+1)*A<s*P
        actual=not assess(n,b)
        lo+=actual
        if actual!=predicted:miss.append([n,d-1-predicted,d-1-actual,s,s+n])
        if n in (10,50,199,end) or n%100==0:
            rows.append([n,lo,n-1-lo,len(miss)])
        if n%1000==0:print(rows[-1],flush=True)
    print('exceptions',miss)
    print('last',rows[-1])
    if end==10000:
        emit('Depth-rotation.csv','through smaller larger rule_misses',rows)
        emit('Depth-misses.csv','n forecast actual phase_lo_E28 phase_hi_E28',miss)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run(10000)
