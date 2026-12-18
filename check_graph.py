"""Exact check of the 11-vertex counterexample. Standard Python, no LP library.
Weights and prices have been multiplied by 3. All assertions use integers.
"""
from itertools import combinations
from collections import Counter
def verify():
    # (u,v,3z). The vertex ordering here is by increasing lower endpoint.
    edges=[(0,2,1),(0,5,3),(0,6,1),(0,8,1),(1,8,3),(2,6,2),(2,9,3),
           (3,6,3),(3,7,3),(4,7,1),(4,8,2),(4,10,3),(5,7,2)]
    assert len({(a,b) for a,b,k in edges})==len(edges)==13
    assert all(0<=a<b<11 and k>=0 for a,b,k in edges)
    V=set(range(11))
    loads=[sum(k for a,b,k in edges if i in (a,b)) for i in range(11)]
    assert max(loads)<=6 and sum(k for a,b,k in edges)==28
    # Check ALL induced-set constraints directly, including disconnected sets.
    hist=Counter()
    for j in range(2,12):
        for w in combinations(range(11),j):
            slack=3*(j-1)-sum(k for a,b,k in edges if a in w and b in w)
            assert slack>=0
            hist[slack]+=1
    assert sum(hist.values())==2**11-12
    price=[1,0,1,0,1,0,1,2,2,0,0]
    family=[({0,2,3,5,6,7,9},1),({1,8},1),({4,10},2),({0,5},1),({3,6},1),({2,9},1)]
    assert all(w<=V and len(w)>=2 and p>0 for w,p in family) and min(price)>=0
    assert 2*sum(price)+sum((len(w)-1)*p for w,p in family)==28
    for a,b,_ in edges:
        assert price[a]+price[b]+sum(p for w,p in family if {a,b}<=w)==3
    # Independently check the paper's short forest certificate by finding
    # each connected component from scratch and counting its edges.
    for weight,count in [(1,10),(2,9)]:
        arc={(a,b) for a,b,k in edges if k in (3,weight)}
        assert len(arc)==count
        unseen=V.copy()
        while unseen:
            part={min(unseen)}
            while True:
                t=part|{x for a,b in arc if a in part or b in part for x in (a,b)}
                if t==part:break
                part=t
            assert sum(a in part and b in part for a,b in arc)==len(part)-1
            unseen-=part
    print('11 vertices, 13 edges. Triple loads:',loads)
    print('Subsets:',sum(hist.values()),'tight:',hist[0],'optimum 28/3.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    verify()
