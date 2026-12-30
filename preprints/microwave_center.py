"""Audit the randomization center in Section 22.
Run after microwave_order.py --fetch --save. Both versions use the exact
same permutations. The original script uses -1/(m-1), a valid but
slightly off-center statistic. The permutation mean is -1/m.
"""
import csv
import itertools
import numpy as np
from microwave_order import series

def exact_rank(x):
    y=np.sort(x)
    return (np.searchsorted(y,x,'left').astype(np.int64)
            +np.searchsorted(y,x,'right').astype(np.int64)-len(x))

def audit():
    for x in ([1,2],[1,2,2,3],[1,3,1,4,2,2,3,5]):
        a=exact_rank(x)
        z=list(itertools.permutations(a.tolist()))
        tot=sum(sum(i*j for i,j in zip(v,v[1:]))for v in z)
        assert tot*len(a)==-len(z)*int(a@a)
    with open('Microwave-order.csv',encoding='utf8')as h:
        orig={int(r['T_mK']):r for r in csv.DictReader(h)}
    assert len(orig)==14
    for t,rows,_ in series():
        r=orig[int(t)]
        u=exact_rank(rows[:,2])
        m=len(u)
        assert m<=5000 and u.sum()==0 and np.abs(u).max()<m
        norm=int(u@u)
        cross=int(u[:-1]@u[1:])
        assert norm==int(r['SS']) and cross==int(r['lag'])
        rng=np.random.default_rng([261230,t])
        cnt=[0,0]
        for start in range(0,9999,100):
            v=rng.permuted(np.tile(u,(min(100,9999-start),1)),axis=1)
            C=np.einsum('ij,ij->i',v[:,:-1],v[:,1:])
            for j,scale in enumerate((m-1,m)):
                cnt[j]+=int(np.count_nonzero(
                    np.abs(C*scale+norm)>=abs(cross*scale+norm)))
        assert cnt[0]==int(r['e_corr'])
        print(int(t),*cnt,(cnt[1]+1)/10000,flush=True)
        if t in (38,40,43,45,47):assert cnt[1]==0
        else:assert 28*(cnt[1]+1)>=100
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    audit()
