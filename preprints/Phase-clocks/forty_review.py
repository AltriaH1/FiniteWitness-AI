"""Second all-cut test for the 41-point witness.
Reconstruct products using intervals, and bound each linear form by
independent lower endpoints. Use Python with assertions enabled.
"""
import json
from fractions import Fraction as F
from pathlib import Path
from math import comb,floor,ceil
from itertools import chain

# Use 4,000 times finer units than the primary program. A cut
# coordinate in the certificate is still specified in 10^-9.
FAC=4000
S=10**9*FAC
E=39000000*FAC

def up(a,b):
    z=F(a,b)
    y=ceil(z)
    assert y-1<z<=y
    return y

def down(a,b):
    z=F(a,b)
    y=floor(z)
    assert y<=z<y+1
    return y
q=41

def audit(script,a):
    b=40-a
    card=iter(script)
    stats=[0,0,0]
    edges=[(i,a+1+j) for i in range(a+1) for j in range(b+1)]
    n=len(edges)
    assert len(set(edges))==n
    groups={k:[(i,j) for i,j in edges if i+j==k+a+1] for k in range(41)}
    def line(box,weights):
        # Dimensional units S for each factor, S^2 for each product.
        # Add planes constructed as a product of two signed differences.
        # The chosen signs make this product nonnegative, so subtract it.
        v=[0]*q
        terms={(i,):0 for i in range(42)}
        terms.update({z:0 for z in edges})
        dn=0
        for h,w in weights:
            assert type(h)==type(w)==int and 0<=h<4*n+2*q and w>0
            if h>=4*n:
                k=(h-4*n)%q
                v[k]+=w if h<4*n+q else -w
                continue
            i,j=edges[h%n]
            typ=h//n
            r,s=[(0,0),(1,1),(0,1),(1,0)][typ]
            A,B=box[i][r],box[j][s]
            coeff=w if r==s else -w
            dn-=coeff*A*B
            terms[(i,)]+=coeff*B
            terms[(j,)]+=coeff*A
            terms[(i,j)]-=coeff
        for k,z in enumerate(v):
            for pair in groups[k]:terms[pair]+=z
            dn-=S**2*z
        for key,c in terms.items():
            w=c
            for i in key:w*=box[i][int(c<0)]
            dn+=w
        assert dn>0
        centered=sum((q*t-sum(v))**2 for t in v)
        assert (q*dn)**2>centered*(E*S)**2
        stats[1]+=1

    def descend(box):
        stats[0]+=1
        order=dict.fromkeys(chain([0,40,a,b],*( (u,40-u) for u in range(1,21))))
        # Distinct summands of a single convolution coefficient
        # have disjoint coordinate pairs. Read all products first.
        for _ in range(12):
            start=box.copy()
            for k in order:
                edge=groups[k]
                C=[(box[i][0]*box[j][0],box[i][1]*box[j][1]) for i,j in edge]
                bot=(S-E)*S-sum(c[1] for c in C)
                top=(S+E)*S-sum(c[0] for c in C)
                if top<0 or bot>0:return
                for (i,j),(l,h) in zip(edge,C):
                    for r,s in ((i,j),(j,i)):
                        lo,hi=box[r];p,t=box[s]
                        if p>0 and hi*p>top+l:hi=up(top+l,p)
                        if bot+h>0:
                            if t==0:return
                            if lo*t<bot+h:lo=down(bot+h,t)
                        if lo>hi:return
                        box[r]=(lo,hi)
            if box==start:break
        item=next(card)
        if type(item[0])==list:
            line(box,item)
            return
        i,k=item
        assert type(k)==type(i)==int
        k*=FAC
        assert 0<=i<42
        l,h=box[i]
        assert l<k<h
        stats[2]+=1
        left=box.copy()
        left[i]=(l,k)
        descend(left)
        box[i]=(k,h)
        descend(box)
    initial=[(0,up(S*(S+E),S-E))]*(a+1)+[(0,S+E)]*(b+1)
    initial[0]=(S,S)
    initial[a]=(0,S)
    initial[a+1]=(S-E,S+E)
    descend(initial)
    assert next(card,None) is None
    assert len(script)==stats[1]+stats[2]
    return stats

def verify(doc):
    if not __debug__:raise RuntimeError('Assertions required')
    assert doc['tolerance']*FAC==E
    t=[audit(doc[str(a)],a) for a in range(2,21,2)]
    assert [sum(h) for h in zip(*t)]==[356,157,173]
    # Odd degrees have a root, so H >= 1/(q^2-1), by the same
    # nonnegative-coefficient comparison as in the six-site proof.
    assert all(q*comb(q,j)>=comb(q,j+1) for j in range(0,q,2))
    H=F(E,S)**2/q
    assert H<F(1,q*q-1)
    u=F(36,10**6)
    assert H>u and (H-u)**2>4*H*u*u
    print('recomputed all cuts and all 157 linear leaves')
if __name__=='__main__':
    verify(json.loads(Path('clock_forty.json').read_bytes()))
