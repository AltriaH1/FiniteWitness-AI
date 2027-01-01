"""Compare the classical information fraction and the spin projection exactly.

Uses only Python's standard library. No quantum library and no amplitudes read
from the classical count evaluation. --save writes Prism-projection.csv.
"""
from fractions import Fraction as F
from collections import defaultdict
from math import comb,factorial
import csv
import sys


def optical(n,g):
    # Expand (a-b)^n (a+b)^g by applying one creation operator at a time.
    c=[1]
    for b in [-1]*n+[1]*g:
        c=[x+b*y for x,y in zip(c+[0],[0]+c)]
    return [F(x*x*factorial(r)*factorial(n+g-r),
              factorial(n)*factorial(g)*(1<<(n+g))) for r,x in enumerate(c)]


def dicke(n,g):
    # Unnormalized amplitudes after N Hadamards applied to a Dicke state.
    N=n+g
    psi=[int(i.bit_count()==n) for i in range(1<<N)]
    count=sum(psi)
    assert count==comb(N,n)
    for j in range(N):
        b=1<<j
        for i in range(1<<N):
            if not i&b:psi[i],psi[i+b]=psi[i]+psi[i+b],psi[i]-psi[i+b]
    assert sum(x*x for x in psi)==count<<N
    q=[0]*(N+1)
    for i,x in enumerate(psi):q[i.bit_count()]+=x*x
    assert [F(v,count<<N) for v in q]==optical(n,g)
    return psi


def raw(n,g):
    N=n+g
    psi=dicke(n,g)
    obs=defaultdict(lambda:[0,0,0])
    for word in range(1<<(N+n)):
        noise=word>>n
        k=(word&((1<<n)-1)).bit_count()
        row=obs[k,word.bit_count()]
        row[0]+=1
        row[1]+=(-1)**((noise&((1<<n)-1)).bit_count())
        row[2]+=psi[noise]
    assert all(a==b*comb(N,n) for _,b,a in obs.values())
    return obs


def check(n,g,obs,tag):
    proj=defaultdict(lambda:[0,0,0])
    for (k,z),(count,parity,amp) in obs.items():
        x=proj[tag[k],z]
        x[0]+=count
        x[1]+=parity
        x[2]+=amp
    size=1<<(2*n+g)
    rank=comb(n+g,n)
    fraction=sum(F(q*q*rank,count*size) for count,q,a in proj.values())
    prob=sum(F(a*a,count*size*rank) for count,q,a in proj.values())
    assert prob==fraction and 0<=prob<=1
    return prob


def sweep(n,g):
    table=raw(n,g)
    bits=range(n+1)
    full=check(n,g,table,list(bits))
    plain=check(n,g,table,[0]*(n+1))
    tag=check(n,g,table,[k%2 for k in bits])
    assert full==1 and plain==F(comb(n+g,n),comb(2*n+g,n))
    assert tag>=F(comb(n+g,g),comb(2*n+g,g))>=F(1,1<<g)
    best=F(-1)
    count=0
    for j in range(1<<n):
        code=[((2*j)>>k)&1 for k in bits]
        ans=check(n,g,table,code)
        if ans>best:
            best=ans
            witness=''.join(map(str,code))
            count=0
        if ans==best:count+=1
    assert best>=tag
    return [n,g,1<<(2*n+g),1<<n,str(plain),str(tag),str(best),float(best),count,witness]


def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    data=[]
    for n in range(1,9):
        for g in range(1,19-2*n):
            ans=sweep(n,g)
            data.append(ans)
            if n==g or n==8:print(n,g,'binary peak %.9f'%ans[-3],ans[-1])
    if '--save' in sys.argv:
        with open('Prism-projection.csv','w',encoding='utf8',newline='') as out:
            writer=csv.writer(out,lineterminator='\n')
            writer.writerow('n g basis_strings binary_maps untagged parity best fraction optimizers example'.split())
            writer.writerows(data)
    print('models, computational strings, binary partitions, cases improving parity')
    print(len(data),sum(v[2] for v in data),sum(v[3] for v in data),sum(v[5]!=v[6] for v in data))


if __name__=='__main__':main()
