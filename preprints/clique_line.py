"""Nine- and eleven-site hard particles on a line.
No physical data. Exact combinatorial counts, one-sided ideal readout,
and a minimality check for connected, equal-radius exclusion on a line.
Python 3.10+ with assertions. No search packages required.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
from clique_check import table

ROWS=[
 (6,1,(0,2,7,9,10,12,14,17,19),(0,4,5,7,9,14,16,17,21)),
 (24,2,(0,6,27,33,36,39,45,48,54,66,75),(0,8,12,16,20,28,48,56,64,68,84))
]

def direct(x,r):
    """Return configurations by particle number from all subsets."""
    return [[s for s in combinations(x,k) if all(b-a>r for a,b in zip(s,s[1:]))]
            for k in range(len(x)+1)]

def add(p,q):
    return tuple((p[i] if i<len(p) else 0)+(q[i-1] if 1<=i<=len(q) else 0)
                 for i in range(max(len(p),len(q)+1)))

def sequence(x,r):
    return tuple(sum(y+r<v for y in x[:i]) for i,v in enumerate(x))

def polynomial(seq):
    P=[(1,)]
    for a in seq:P.append(add(P[-1],P[a]))
    return P[-1]

def moments(p,z):
    Z,M,L=[sum(z**j*c*j**i for j,c in enumerate(p)) for i in range(3)]
    m=Fraction(M,Z)
    return Z,m,Fraction(L,Z)-m*m

def count_until(m):
    # Every connected line has a nondecreasing sequence of counts of
    # earlier sites outside the exclusion interval. The latest predecessor
    # is inside that interval. Any superfluous sequences do not compromise
    # the lower bound on the minimum size.
    out=[{} for _ in range(m+1)]
    totals=[0]*(m+1)
    def visit(seq,P):
        n=len(seq)
        totals[n]+=1
        out[n][P[-1]]=seq
        if n<m:
            for j in range(seq[-1] if n else 0,max(n,1)):
                visit(seq+(j,),P+[add(P[-1],P[j])])
    visit((),[(1,)])
    return totals,out

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    counts,P=count_until(11)
    spectra=[]
    for n in range(1,12):
        keys=[{moments(p,z)[:2] for p in P[n]} for z in [1,2]]
        assert counts[n]==comb(2*n-2,n-1)//n
        if n<9:assert len(keys[0])==len(P[n])
        if n<11:assert len(keys[1])==len(P[n])
        spectra.append([n,counts[n],len(P[n]),len(keys[0]),len(keys[1])])
    checks=[]
    for r,z,A,B in ROWS:
        vals=[]
        for tag,x in [('A',A),('B',B)]:
            n=len(x)
            assert all(0<b-a<r for a,b in zip(x,x[1:]))
            sep=min(abs(b-a-r) for a,b in combinations(x,2))
            assert sep>0
            seq=sequence(x,r)
            p=polynomial(seq)
            cfg=direct(x,r)
            assert p in P[n] and p+(0,)*(n+1-len(p))==tuple(map(len,cfg))
            Z,mu,var=moments(p,z)
            assert len(cfg[4])==(tag=='B')
            shots=''
            if tag=='B':
                h=Fraction(Z-z**4,Z)
                shots=1
                while 20*h**shots>1:shots+=1
                assert 20*h**(shots-1)>1
            checks.append([tag,n,' '.join(map(str,x)),r,sep,z,' '.join(map(str,p)),Z,
                           str(mu),str(var),str(Fraction(len(cfg[4])*z**4,Z)),shots])
            vals.append((Z,mu,var))
        assert vals[0][:2]==vals[1][:2]
        assert vals[1][2]-vals[0][2]==Fraction(2*z**4,vals[0][0])
        assert shots=={1:131,2:53}[z]
        print(n,'sites',vals,'first four-particle event at 95% by',shots,'ideal draws')
    table('line','tag n positions radius guard activity coefficients partition mean variance prob_four ideal_draws',checks)
    table('line-check','n sequences polynomials value_mean_1 value_mean_2',spectra)

if __name__=='__main__':main()
