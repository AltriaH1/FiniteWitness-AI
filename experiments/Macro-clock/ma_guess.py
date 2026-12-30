"""Predict each task without access to any correspondence labels.
No source-file reads here. The two problems are solved independently.
"""
import sys
from ma_rule import (np,L,TEST,base,export,trained,solve128,solve1024)

def problem(i,n):
    if n==128:kind='temporal';m=8
    elif n==1024:kind='all';m=1
    else:raise ValueError(n)
    a=np.load(base/'puzzle'/f'{kind}-{i:03}.npy',allow_pickle=False)
    l=len(L)
    assert a.ndim==1 and len(a)==l+m+1024*l
    z=a[l+m:]
    f=a[:l].real
    if n==128:return z.reshape(l,128,8),f,a[l:l+m].real
    return z.reshape(l,1024),f,float(a[l].real)
def answers():
    D=trained()
    for n in (1024,128):
        guesses=[]
        for i in TEST:
            z,f,t=problem(i,n)
            if n==1024:g=solve1024(z,f,t,D)
            else:g=solve128(i,z,f,t,D)
            guesses.extend([i,j,*v]for j,v in enumerate(g.T))
        names='level observed nearest assigned'
        if n==128:names+=' phase_random first_six'
        export(f'Path-guess{n}.csv',names,guesses,True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    answers()
