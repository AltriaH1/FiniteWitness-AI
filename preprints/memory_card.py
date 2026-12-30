"""An integer-only verifier for a two-bin separation.
Run 'python memory_card.py'. The choices are independent of the proof
using critical lists. This reads only the published table and optionally
checks the first two bins by enumerating four equally spaced error levels.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re

K=10**12
C=138048369962
S=386094517479036807499947
lo=F(98246197458002,10**15)
hi=F(98246197458011,10**15)

def table():
    s=Path(__file__).with_name('MemoryGrid.lean').read_text(encoding='utf8')
    pairs=[(int(x),int(y))for x,y in re.findall(r'\((\d+),(\d+)\)',s)]
    assert len(pairs)==120
    q=[pairs[0],*pairs[2:],pairs[1]]
    assert q[0]==(0,S) and q[-1][0]==K
    assert all(x<X and v<V for (x,v),(X,V) in zip(q,q[1:]))
    return q

def audit():
    q=table()
    count=0
    for x,V in q:
        # Scale twice the Bernstein coefficient by K^3.
        for j,(r,R)in enumerate(q):
            for t,T in q[j:j+2]:
                rhs=K*x*(r+t)+2*C*r*t+(K-r)*T+(K-t)*R
                assert 2*K*V>=rhs
                count+=1
    assert count==120*239
    b=F(C,K)
    bound=((1+b)/2-F(S,K*K))/(2-b)
    assert lo<bound<hi
    print('Integer inequalities:',count,'bound:',bound)

def example():
    D=10**13
    u=[1340728283611,2351041275008,3403061416037,2905169025344]
    assert sum(u)==D
    hist=[0]*4
    for path in product(range(4),repeat=4):
        weight=1
        for i in path:weight*=u[i]
        # The only four steps at which a first crossing is possible.
        excess=next(level+j-3 for j,level in enumerate(path) if level+j>=3)
        hist[excess]+=weight
    assert sum(hist)==D**4
    A,B=[F(k,D**4)for k in hist[:2]]
    eta=max(A-F(1,2),1-A-B)
    assert lo<eta<hi
    print('Disjoint paths:',4**4,'gap:',eta)
    print('Bracket width:',hi-lo)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    audit()
    example()
