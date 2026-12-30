"""Exact small finite tests of the probability reductions in Memory-threshold.
These do not prove any assertion about all stationary or infinite processes.
Run with Python 3.10+ and assertions enabled. No other files are required.
"""
from collections import Counter
from itertools import product,permutations,combinations_with_replacement
from fractions import Fraction as F
from math import factorial

def stationary():
    # Each word is extended periodically with uniform random time origin.
    # Errors range from -2 to 2. i+error is negative before -2, and a
    # running record at i never needs indices earlier than i-4.
    count=0
    for n in range(1,7):
        for w in product(range(-2,3),repeat=n):
            count+=1
            scores=Counter()
            jumps=[]
            for t in range(n):
                def value(i):return i+w[(t+i)%n]
                o=next(value(i)for i in range(-2,3)if value(i)>=0)
                scores[o]+=1
                old=max(value(i)for i in range(-5,0))
                jumps.append(max(0,value(0)-old))
            assert sum(jumps)==n
            for j in range(6):
                assert scores[j]==sum(v>j for v in jumps)
            for m in (1,2,3):
                a=sum(v for j,v in scores.items()if j<m)
                c=sum(v for j,v in scores.items()if j>=2*m)
                loss=sum(abs(v-(2*m if v>=m else 0))for v in jumps)
                assert loss==2*(a+c)-n
                if not loss:assert n%(2*m)==0
    return count

def short_range():
    # At adjacent sites, average over priority orders in the union of
    # the windows and the one or two selected fair bits. Multiply by 4.
    for k in range(1,8):
        jumps=Counter()
        for p in permutations(range(k+1)):
            a=min(range(k),key=p.__getitem__)
            b=min(range(1,k+1),key=p.__getitem__)
            for x,y in product((0,1),repeat=2):
                if a==b:y=x
                left=x
                right=(y-1)%2
                jumps[1+right-left]+=1
        N=4*factorial(k+1)
        assert jumps[1]*(k+1)==N and jumps[0]==jumps[2]
        assert F(jumps[1]+jumps[2],N)-F(1,2)==F(1,2*(k+1))

def windows():
    # Independently enumerate nondecreasing sequences on a small grid.
    # Evaluate the paid mark by summing hits at their own index. Compare
    # to overlapping forward windows and check the signed tail identity.
    b=F(138048369962,10**12)
    S=F(386094517479036807499947,10**24)
    count=0
    for core in combinations_with_replacement([F(i,6)for i in range(6)],7):
        x=core+(F(1),)
        w=[F(1)]
        for q in x:w.append(w[-1]*(1-q))
        n=len(x)
        def reach(i):return w[min(i,n)]
        def hit(i):return x[i]if i>=0 else F(0)
        for m in range(1,5):
            count+=1
            A=sum(w[i]*(x[i]-hit(i-m))for i in range(n))
            B=sum(w[i]*(hit(i-m)-hit(i-2*m))for i in range(n))
            r=[1-reach(i+m)/w[i]for i in range(n)]+[F(1)]*m
            u=[q/z if z else 0 for q,z in zip(x,r)]
            a=[w[i]*u[i]for i in range(n)]
            v=[F(0)]*m+[reach(i+m)*u[i]for i in range(n)]
            assert A==sum(a[i]*r[i]**2 for i in range(n))
            assert B==sum(v[i+m]*r[i]*r[i+m]for i in range(n))
            assert b*A+B<=S
            for j in range(n):
                gap=sum(a[j:])-sum(v[j:])
                assert gap==w[j]-sum(v[j:j+m])>=0
                if j<m:assert gap>=F(m-j,m)*w[j]
    return count

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    print('Periodic words:',stationary())
    short_range()
    print('Overlapping priority windows of sizes 1 through 7 passed')
    print('Monotone law and width pairs:',windows())
