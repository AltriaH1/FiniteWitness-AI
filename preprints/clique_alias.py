"""Exhaustive spectra through ten vertices. Python 3.10+, no dependencies.

Keep one representative per canonical adjacency matrix, then allow two
arbitrary additional vertices of largest degrees. This is an independent
route from the small truth-table enumeration in clique_jets.py.
"""
from collections import defaultdict
from itertools import product,permutations
from math import comb
from clique_jets import frequency,responses,small_graphs
from clique_check import table
from clique_build import positions,vertex,mask
from clique_audit import validate

def colors(adj):
    """Canonical partition refinement. Colors are consecutive integers."""
    cells=[mask(len(adj))]
    while True:
        new=[]
        for cell in cells:
            d={}
            for i in positions(cell):
                k=tuple((adj[i]&C).bit_count() for C in cells)
                d[k]=d.get(k,0)|(1<<i)
            new.extend(d[k] for k in sorted(d))
        if len(new)==len(cells):return new
        cells=new

def canonical(adj):
    # Minimize the adjacency code over ALL permutations within equal cells.
    def order(blocks):
        ids=sum(blocks,())
        t=0
        for j,x in enumerate(ids):
            for y in ids[:j]:t=(t<<1)|((adj[x]>>y)&1)
        return t
    C=colors(adj)
    return min(order(B) for B in product(*(permutations(positions(c)) for c in C)))

def grow(prev):
    out={}
    for a in prev:
        for t in range(1<<len(a)):
            g=a.copy()
            vertex(g,t)
            out[canonical(g)]=g
    return list(out.values())

def extend(graphs,n):
    """If A,B are the old vertices nonadjacent to two added vertices,
    the three new terms are x I_A, x I_B, and, for nonadjacent new
    vertices, x^2 I_(A intersect B). Evaluate x as 2^(n+1) for packing.
    """
    l=n-2
    b=n+1
    out={}
    for g in graphs:
        assert l==len(g)
        P=[1]
        for s in range(1,1<<l):
            t=s&(s-1)
            P.append(P[t]+(P[t&~g[(s-t).bit_length()-1]]<<b))
        # Give the two new vertices the highest degrees (ties allowed).
        # Both must have degree at least the max degree on the old sites.
        lim=l-max((x.bit_count() for x in g),default=0)
        order=sorted(range(1<<l),key=int.bit_count)
        z=P[-1]
        for i,A in enumerate(order):
            a=A.bit_count()
            if a>lim+1:break
            left=z+(P[A]<<b)
            if a==lim+1:
                for B in order[:i+1]:
                    key=left+(P[B]<<b)
                    if key not in out:out[key]=(g,A,B,1)
            else:
                for B in order[:i+1]:
                    key=left+(P[B]<<b)
                    if key not in out:out[key]=(g,A,B,1)
                    key+=P[A&B]<<(2*b)
                    if key not in out:out[key]=(g,A,B,0)
    def unpack(x):
        return tuple((x>>(b*i))&mask(b) for i in range(n+1))
    return {unpack(x):g for x,g in out.items()}

def edges(spec):
    h,A,B,e=spec
    adj=h.copy()
    L=mask(len(h))
    vertex(adj,L^A)
    vertex(adj,(L^B)|(e<<len(h)))
    validate(adj)
    E=[(1<<i)|(1<<j) for i,r in enumerate(adj) for j in range(i) if r>>j&1]
    return adj,E

def record(n,tables,V,counts,collisions):
    seen=[{} for _ in range(7)]
    for p,a in sorted(V.items()):
        for r,x in enumerate(responses(p)):
            if r in (3,4,5) and x in seen[r] and not tables[r]:
                tables[r]=n
                for label,c in zip('AB',[seen[r][x],p]):
                    adj,E=edges(V[c])
                    assert tuple(frequency(mask(n),E))==c
                    collisions.append([n,['pair','slope','quadratic'][r-3],label,
                        ' '.join(map(str,c)), ' '.join(map(str,adj)),
                        ' '.join(map(str,x)),len(E)])
            seen[r][x]=p
    totals=[len(d) for d in seen]
    print('n',n,totals,flush=True)
    counts.append([n]+totals)

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    C=[[]]
    out=[]
    found=[0]*7
    collisions=[]
    for n in range(2,11):
        if n>2:C=grow(C)
        print('base',n-2,'graphs',len(C),flush=True)
        V=extend(C,n)
        if n<=7:assert set(small_graphs(n))==set(V)
        record(n,found,V,out,collisions)
    assert found[3:6]==[9,9,8]
    table('extended','n at_one at_two at_half two_and_half two_and_slope quadratic full',out)
    table('aliases','n observable label coefficients adjacency value edges',collisions)

if __name__=='__main__':main()
