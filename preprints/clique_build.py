"""Build actual graphs with a prescribed number of cliques (empty included).

Python 3.10+. Run without -O. See clique_audit.py for a second counter.
No external libraries. A row is a bit mask of neighbours, zero-based.
"""
from dataclasses import dataclass
from functools import lru_cache
import argparse
from pathlib import Path

def mask(k):
    return (1<<k)-1

def positions(z):
    while z:
        u=z&-z
        yield u.bit_length()-1
        z-=u

def subs(z):
    t=z
    while True:
        yield t
        if not t:
            return
        t=(t-1)&z

def ceil_log(x):
    assert x>0
    return (x-1).bit_length()

@dataclass(frozen=True)
class Block:
    low: int
    ell: int
    L: int
    @property
    def size(self):
        return 1<<self.ell
    @property
    def d(self):
        return self.ell.bit_length()
    @property
    def high(self):
        return self.low+self.L*self.size
    @property
    def raw(self):
        return self.high+self.d+self.size-1
    @property
    def p(self):
        return self.ell+2*self.d
    @property
    def charge(self):
        return (1+self.L)<<self.p

@dataclass(frozen=True)
class Plan:
    m: int
    seed: int
    h: int
    blocks: tuple
    @property
    def end(self):
        return self.blocks[-1].high if self.blocks else self.seed
    @property
    def satellites(self):
        return self.seed+sum(b.p+b.L for b in self.blocks)
    @property
    def price(self):
        return self.satellites+self.m-self.end+2
    @property
    def budget(self):
        return self.seed+sum(b.charge for b in self.blocks)
    def check(self,n):
        assert 0<=self.seed<=self.h<=self.m
        a=self.seed
        for b in self.blocks:
            assert b.low==a and a>=b.d and b.raw<=self.h
            assert b.L>=1 and b.ell>=0
            a=b.high
        R=n-self.m-self.satellites
        assert self.m-a+2<=R and (self.budget<<self.h)+R<=1<<self.m
        return R

def proof_plan(m):
    """The asymptotic schedule with h=ceil(log2 m). Returns a
    degenerate schedule for small inputs if necessary.
    """
    if m<=1:return Plan(m,0,m,())
    height=ceil_log(m)
    L=max(1,height//max(1,ceil_log(height)))
    seed=height.bit_length()
    H=m-10*height
    if H<seed:return Plan(m,0,m,())
    a=seed
    bs=[]
    while (r:=H-a)>=10*height:
        e=ceil_log((r+L)//(L+1))
        length=(r-e.bit_length())//(1<<e)-1
        if length<1:break
        b=Block(a,e,length)
        bs.append(b)
        a=b.high
    return Plan(m,seed,H,tuple(bs))

@lru_cache(maxsize=64)
def practical(m):
    """Pick a short sufficient schedule. This search within a family
    of plans does not assert optimality over all graphs.
    """
    best=Plan(m,0,m,())
    if m<=9:return best
    for seed in range(1,ceil_log(m).bit_length()+1):
        # Remaining width -> (vertex price, budget, list of pairs).
        dp=[]
        for r in range(m-seed+1):
            z=(r,0,())
            for ell in range(1,min(r.bit_length(),1<<seed)):
                q=1<<ell
                d=ell.bit_length()
                length=(r+1-d)//q-1
                if length<1:break
                v,c,js=dp[r-length*q]
                p=ell+2*d
                z=min(z,(v+p+length,c+((length+1)<<p),((ell,length),)+js))
            dp.append(z)
            slack=m-r-seed
            if seed+z[1]>(1<<slack)//2:continue
            if m-r+z[0]+2>=best.price:continue
            a=seed
            bs=[]
            for ell,L in z[2]:
                b=Block(a,ell,L)
                bs.append(b)
                a=b.high
            best=Plan(m,seed,m-slack,tuple(bs))
    return best

def prefix(m):
    return [mask(m)^(1<<x) for x in range(m)]

def vertex(rows,nei):
    """Append one vertex with specified neighbours among previous ones."""
    i=len(rows)
    assert 0<=nei<1<<i
    for k in positions(nei):rows[k]|=1<<i
    rows.append(nei)
    return i

def powers(rem,m,s):
    """Split terms to obtain exactly s powers of two, exponents at most m."""
    assert s<=rem
    a=[m]*(rem>>m)+list(positions(rem&mask(m)))
    assert len(a)<=s
    ones=0
    while ones+len(a)<s:
        j=a.pop()
        if j:a.extend([j-1,j-1])
        else:ones+=1
    a=a+[0]*ones
    assert len(a)==s and sum(1<<v for v in a)==rem
    return a

class Part:
    """One block. First compute all contributions with no data switches.
    Refresh only cliques whose common neighbourhood changes on a flip.
    """
    def __init__(self,b):
        self.b=b
        base=b.low-b.d
        assert base>=0
        start=base
        own=[]
        for x in [b.L<<k for k in range(b.ell)]+[1]*(2*b.d):
            own.append(mask(x)<<start)
            start+=x
        self.cut=start
        start+=b.L-1
        self.data=start
        assert start+b.size==b.raw
        self.sig=[]
        self.letters=[mask(start)^o for o in own]
        for u in range(b.size):
            signature=mask(b.ell)^u
            for k in range(b.d):
                signature|=1<<(b.ell+2*k+((u.bit_count()>>k)&1))
            self.sig.append(signature)
            for k in positions(signature):
                self.letters[k]|=1<<(start+u)
        self.selectors=[mask(self.cut+j) for j in range(b.L)]
        common=[mask(b.raw)]
        for y in self.letters:
            common.extend([v&y for v in common])
        self.unselected=sum(1<<u.bit_count() for u in common[1:])
        self.exponents=[[(u&f).bit_count() for u in common] for f in self.selectors]
        self.z=self.unselected+sum(1<<e for col in self.exponents for e in col)
    def flip(self,u,j):
        """Turn one previously zero entry on, after testing its valuation."""
        b=self.b
        assert 0<=j<b.L and 0<=u<b.size
        entry=1<<(self.data+u)
        assert not (self.selectors[j]&entry)
        self.selectors[j]|=entry
        q=self.exponents[j]
        delta=0
        a=b.low+b.L*u+j
        for t in subs(self.sig[u]):
            assert (q[t]==a if t==self.sig[u] else q[t]>a)
            delta+=1<<q[t]
            q[t]+=1
        assert delta&-delta==1<<a
        self.z+=delta
        return delta
    def write(self,rows):
        off=len(rows)
        for t,v in enumerate(self.letters):
            vertex(rows,v|(mask(t)<<off))
        for v in self.selectors:
            vertex(rows,v|(mask(self.b.p)<<off))

def realize(plan,n,N):
    """Realize any target in a whole proved interval with n vertices."""
    m=plan.m
    R=plan.check(n)
    assert 2<<m<=N<4<<m
    rows=prefix(m)
    pieces=[Part(b) for b in plan.blocks]
    z=(1<<m)+mask(plan.seed)+sum(p.z for p in pieces)
    for i in range(plan.seed):
        x=((N-z)>>i)&1
        z+=x<<i
        vertex(rows,mask(i+x))
    for p in pieces:
        b=p.b
        for u in range(b.size):
            for j in range(b.L):
                i=b.low+u*b.L+j
                if ((N-z)>>i)&1:z+=p.flip(u,j)
        p.write(rows)
        assert not (N-z)&mask(b.high)
    assert len(rows)==n-R and R<=N-z<3<<m
    for j in powers(N-z,m,R):vertex(rows,mask(j))
    return rows

def simple(n,N):
    """The elementary initial segment. May also work on larger targets."""
    assert n+1<=N<=1<<n
    for m in range(min(n,N.bit_length()-1),-1,-1):
        s=n-m
        z=N-(1<<m)
        if s<=z and (z>>m)+(z&mask(m)).bit_count()<=s:
            rows=prefix(m)
            for j in powers(z,m,s):vertex(rows,mask(j))
            return rows
    raise ValueError('Outside the elementary range')

def dump(rows):
    w=(len(rows)+3)//4
    return (''.join(f'{row:0{w}x}\n' for row in rows)).encode('ascii')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target',type=lambda s:int(s,0))
    parser.add_argument('--vertices',type=int)
    parser.add_argument('--save-as',type=Path)
    a=parser.parse_args()
    N=a.target
    if N<2:parser.error('Choose a target of at least two.')
    m=N.bit_length()-2
    plan=practical(m)
    n=a.vertices if a.vertices is not None else min(N-1,m+plan.price)
    if n>=m+plan.price and plan.budget*(1<<plan.h)+n-m-plan.satellites<=1<<m:
        rows=realize(plan,n,N)
    elif 0<n<N<=1<<n:
        rows=simple(n,N)
    else:
        parser.error('Choose a valid vertex count or omit --vertices.')
    print(n,'vertices',sum(x.bit_count() for x in rows)//2,'edges')
    if a.save_as:
        with a.save_as.open('xb')as f:f.write(dump(rows))
    else:print(dump(rows).decode('ascii'),end='')

if __name__=='__main__':main()
