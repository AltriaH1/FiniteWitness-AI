"""Exact independent counter, multi-state switches and uniform flag checks.
Python 3.10+, standard library. Run with assertions. --save only creates missing tables.
"""
import math
import itertools
import random
from clique_build import Block, Part, practical, positions, mask, vertex, prefix, subs
from clique_audit import validate
from clique_check import table

def evaluate(adj,q):
    """Clique evaluation from edges alone. Repeatedly delete a vertex
    or contract to its neighbourhood. Detect the complete prefix.
    """
    validate(adj)
    m=0
    while m<len(adj) and adj[m]&mask(m)==mask(m):m+=1
    B=1+q
    todo=[(mask(len(adj)),1)]
    z=0
    while todo:
        s,w=todo.pop()
        if s>>m:
            j=s.bit_length()-1
            todo.append((s^(1<<j),w))
            todo.append((s&adj[j],q*w))
        else:
            z+=w*B**s.bit_count()
    return z

class Weighted:
    """Use the same letters as the binary construction, with q independent
    selector copies per position. Each copy may see a different data set.
    """
    def __init__(self,b,q):
        B=q+1
        p=Part(b)
        self.b,self.q,self.p=b,q,p
        common=[mask(b.raw)]
        for row in p.letters:common.extend([u&row for u in common])
        self.z=sum(q**i.bit_count()*B**u.bit_count() for i,u in enumerate(common) if i)
        self.rows=p.selectors*q
        self.exps=[[(u&f).bit_count() for u in common] for f in self.rows]
        for col in self.exps:
            self.z+=sum(q**(1+i.bit_count())*B**u for i,u in enumerate(col))
    def add(self,w,j,v):
        """Set digit v, in the sense of turning on exactly v copies."""
        p,q,b=self.p,self.q,self.b
        B=q+1
        a=b.low+b.L*w+j
        u=p.sig[w]
        d=0
        assert 0<=v<=q
        for c in range(v):
            k=c*b.L+j
            assert self.rows[k]&(1<<(p.data+w))==0
            self.rows[k]|=1<<(p.data+w)
            for s in subs(u):
                x=self.exps[k][s]
                assert (x==a if s==u else x>a)
                d+=q**(2+s.bit_count())*B**x
                self.exps[k][s]+=1
        assert d%B**(a+1)==v*q**(2+u.bit_count())*B**a%B**(a+1)
        self.z+=d
        return d
    def write(self,adj):
        off=len(adj)
        for k,u in enumerate(self.p.letters):vertex(adj,u|(mask(k)<<off))
        for u in self.rows:vertex(adj,u|(mask(self.b.p)<<off))

def digits(q):
    out=[]
    for e,L in [(0,2),(1,2),(2,1)]:
        B=1+q
        b=Block(e.bit_length(),e,L)
        k=L*b.size
        start=Weighted(b,q).z
        seen=set()
        for d in itertools.product(range(B),repeat=k):
            p=Weighted(b,q)
            # Even when processing in reverse order, each local congruence holds.
            for t in reversed(range(k)):p.add(t//L,t%L,d[t])
            adj=prefix(b.raw)
            p.write(adj)
            z=evaluate(adj,q)-B**b.raw
            assert z==p.z and (z-start)%B**b.low==0
            seen.add((z-start)//B**b.low%B**k)
        assert len(seen)==B**k
        out.append([q,e,L,k,b.raw,b.p+q*b.L,len(seen)])
    return out

def split(x,m,s,q):
    B=q+1
    assert s<=x and (s-x)%q==0
    coins=[]
    for j in range(m):
        x,v=divmod(x,B)
        coins.extend([j]*v)
    coins.extend([m]*x)
    assert len(coins)<=s
    ones=0
    while ones+len(coins)<s:
        j=coins.pop()
        if j:coins.extend([j-1]*B)
        else:ones+=1
    assert len(coins)+ones==s
    return coins+[0]*ones

def realize_q(q,pl,n,N):
    m=pl.m
    B=q+1
    assert B**(m+1)<=N<B**(m+2)
    assert (N-1-n*q)%(q*q)==0
    pieces=[Weighted(b,q) for b in pl.blocks]
    z=B**m+sum(p.z for p in pieces)+sum(q*q*B**i for i in range(pl.seed))
    rows=prefix(m)
    for i in range(pl.seed):
        v=(N-z)//B**i*pow(q*q,-1,B)%B
        for c in range(q):vertex(rows,mask(i+int(c<v)))
        z+=v*q*q*B**i
        assert (N-z)%B**(i+1)==0
    for p in pieces:
        b=p.b
        for w in range(b.size):
            unit=q**(2+p.p.sig[w].bit_count())
            for j in range(b.L):
                i=b.low+b.L*w+j
                v=(N-z)//B**i*pow(unit,-1,B)%B
                z+=p.add(w,j,v)
                assert (N-z)%B**(i+1)==0
        p.write(rows)
    s=n-len(rows)
    assert (N-z)%q==0 and (N-z)//q%B**pl.end==0
    for j in split((N-z)//q,m,s,q):vertex(rows,mask(j))
    return rows

def examples(q):
    rng=random.Random(12953+q)
    out=[]
    B=1+q
    for m in (46,98,254):
        pl=practical(m)
        assert pl.blocks and pl.budget*2**pl.h<=2**m
        charge=q*q*pl.seed+sum((1+q*q*b.L)*B**b.p for b in pl.blocks)
        assert 2*charge*B**pl.h<=q*B**m
        for extra in [0,7]:
            s=q*(m-pl.end)+q+1+extra
            n=m+pl.seed*q+sum(b.p+q*b.L for b in pl.blocks)+s
            unit=q*q
            lo=B**(m+1)
            lo+=(1+n*q-lo)%unit
            hi=B**(m+2)-1
            hi-=(hi-1-n*q)%unit
            for target in [lo,hi,lo+unit*rng.randrange((hi-lo)//unit+1)]:
                g=realize_q(q,pl,n,target)
                assert len(g)==n and evaluate(g,q)==target
                out.append([q,m,len(pl.blocks),pl.end,n,s,validate(g),target])
    return out

def edges(V,r):
    return [sum(1<<i for i in e) for e in itertools.combinations(positions(V),r)]

def direct(V,H,q):
    return sum(q**s.bit_count() for s in subs(V) if all((s&e)!=e for e in H))

def forced(n,r,q):
    return sum(math.comb(n,i)*q**i for i in range(r))

def test_flag(A,V,C,H,G,q,r):
    f=V+1
    assert all(e&C for e in H)
    assert all((e&V)==e and e&C==0 for e in G)
    graph=H+[f|e for e in edges(V,r-1) if e&C]+[f|e for e in G]
    assert all(e.bit_count()==r for e in graph)
    Z=direct(V|f,graph,q)
    extra=direct(V^C,G,q)-forced((V^C).bit_count(),r-1,q)
    x=direct(A,H,q)
    base=(q+1)**((V^A).bit_count())*x+q*forced(V.bit_count(),r-1,q)
    assert Z==base+q*extra
    assert (Z-forced(V.bit_count()+1,r,q))%q**r==0
    assert (base-Z)%q**r==0

def flags(q):
    out=[]
    rng=random.Random(73003)
    for r in [3,4,5]:
        a=r+1
        A=mask(a)
        V=mask(a+2)
        for c in [0,1,2,r]:
            C=mask(c)
            high=[e for e in edges(A,r) if e&C]
            low=edges(V^C,r-1)
            for i in range(32):
                H=[e for e in high if i==1 or (i>1 and rng.randrange(2))]
                G=[e for e in low if i==1 or (i>1 and rng.randrange(2))]
                test_flag(A,V,C,H,G,q,r)
            out.append([q,r,V.bit_count()+1,a,c,len(high),len(low),32])
    return out

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    d,a,b=[],[],[]
    for q in (1,2,3,4,6):
        d+=digits(q)
        a+=examples(q)
        b+=flags(q)
        print(q,'states',sum(x[-1] for x in d if x[0]==q),'digit patterns checked')
    table('digits','activity ell length digits core satellites distinct',d)
    table('states','activity core blocks end n slots edges value',a)
    table('flags','activity rank vertices high cover high_options low_options checks',b)
    print('OK',sum(x[-1] for x in d),'patterns',len(a),'targets',sum(x[-1] for x in b),'flag identities')

if __name__=='__main__':main()
