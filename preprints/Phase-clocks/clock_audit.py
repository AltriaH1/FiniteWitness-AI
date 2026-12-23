"""Independent verification of six-site product separation.
Reconstruct each physical rational corner with a different traversal and
evaluate the quadratic scores at vertices and midpoints. No solver.
"""
from pathlib import Path
import argparse,json
from fractions import Fraction as F
from math import comb

def test(data):
    if not __debug__:raise RuntimeError('Assertions must be enabled')
    todo=[((F(0),F(1),F(0)),(F(0),F(0),F(1)),(F(1,2),F(0),F(1,2)))]
    def avg(x,y):
        return tuple((u+v)/2 for u,v in zip(x,y))
    def score(a,x,k):
        p=(0,)*k+a+(0,)*(4-k)
        return 7*sum(u*(2*v-u) for u,v in zip(x,p))-1
    vlist=data['vectors']
    assert all(len(u)==7 and all(type(z)==int for z in u) for u in vlist)
    vec=[tuple(F(z,10**10) for z in u) for u in vlist]
    L=F(1)
    bound=F(98312,10000000)
    count=0
    for tag in data['tree']:
        t=todo.pop()
        if tag==[]:
            a,b,c=t
            u,v,w=avg(a,b),avg(b,c),avg(a,c)
            todo.extend([(u,v,w),(w,v,c),(u,b,v),(a,u,w)])
            continue
        assert len(tag)==3 and all(type(n)==int and 0<=n<len(vec) for n in tag)
        count+=1
        for k in range(5):
            vals=[score(a,vec[j],k) for a,j in zip(t,tag)]
            L=min(L,*vals)
            for i in range(3):
                j=(i+1)%3
                s=score(avg(t[i],t[j]),avg(vec[tag[i]],vec[tag[j]]),k)
                L=min(L,2*s-(vals[i]+vals[j])/2)
    assert not todo and L>=bound
    # Odd cuts. For a zero at -x put u=(1-x)/(1+x).
    # The needed ratio is u*((1+u)^7+(1-u)^7)/((1+u)^7-(1-u)^7).
    # In 7u*even - odd, coefficients are nonnegative.
    assert all(7*comb(7,k)>=comb(7,k+1) for k in range(0,7,2))
    assert F(1,48)>L
    print('Leaves, H and error bound',count,float(L),float(L/24))
    assert L>24*F(409,10**6)
    return L
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--file',type=Path,default=Path('clock_seven.json'))
    x=p.parse_args()
    test(json.loads(x.file.read_bytes()))
