"""Finite checks, tables and a witness for the clique spectrum.
Python 3.10+. Run with assertions. --save writes only missing files.
"""
from pathlib import Path
import itertools as it
import sys,io,csv,hashlib,math,random
from clique_build import (Block, Part, Plan, practical, proof_plan, mask,
                          positions, subs, vertex, prefix, dump, realize, simple)
from clique_audit import count, brute, validate, parse

D=Path(__file__).resolve().parent
def record(name,b):
    p=D/name
    if p.exists():
        assert p.read_bytes()==b,name
    elif '--save' in sys.argv:
        with p.open('xb')as f:f.write(b)
    print(name,len(b),'bytes',hashlib.sha256(b).hexdigest()[:16],flush=True)

def table(name,fields,rows):
    s=io.StringIO()
    csv.writer(s,lineterminator='\n').writerows([fields.split()]+rows)
    record('Cliques-'+name+'.csv',s.getvalue().encode('ascii'))

def uniform_spectrum(n,r):
    """All labelled uniform hypergraphs. Bit x indicates the subset x."""
    a=[]
    for h in it.combinations(range(n),r):
        e=sum(1<<i for i in h)
        a.append(sum(1<<x for x in range(1<<n) if x&e!=e))
    out={}
    def visit(j,k):
        if j==len(a):
            z=k.bit_count()
            out[z]=out.get(z,0)+1
        else:
            visit(j+1,k)
            visit(j+1,k&a[j])
    visit(0,mask(1<<n))
    assert sum(out.values())==1<<math.comb(n,r)
    assert min(out)==sum(math.comb(n,i) for i in range(r)) and max(out)==1<<n
    return out

def spectra():
    sizes=[]
    for r,last in [(2,7),(3,6),(4,6)]:
        for n in range(r,last+1):
            obs=uniform_spectrum(n,r)
            top=min(obs)
            while top+1 in obs:top+=1
            print('uniform',r,n,'values',len(obs),'initial',min(obs),top,flush=True)
            sizes.extend([[r,n,z,obs[z],int(z<=top)] for z in sorted(obs)])
    table('uniform','rank vertices total labelled_examples initial',sizes)

def tiny_count():
    rng=random.Random(9173)
    for n in range(11):
        for _ in range(18):
            rows=[]
            for i in range(n):
                vertex(rows,rng.randrange(1<<i))
            assert count(rows)==brute(rows)
    for n in range(1,33):
        for z in range(n+1,min(1<<n,max(n+1,1<<(n//2)))+1):
            if n>16 and z>20*n:break
            a=simple(n,z)
            assert len(a)==n and count(a)==z

def block_run():
    """Every input, arbitrary flip orders, compared with adjacency counts.
    For a fixed residue modulo 2^a there are 2^k higher choices.
    """
    info=[]
    rng=random.Random(127)
    for e,L in [(0,3),(1,2),(1,4),(2,2),(2,3),(3,1)]:
        a=e.bit_length()
        b=Block(a,e,L)
        k=L*b.size
        seen=set()
        pk=0
        start=Part(b).z
        for X in range(1<<k):
            p=Part(b)
            order=list(positions(X))
            rng.shuffle(order)
            for t in order:
                delta=p.flip(*divmod(t,L))
                # Higher-bit changes can be large and highly nonlocal.
                pk=max(pk,delta.bit_length()-1-a-t)
            rows=prefix(b.raw)
            p.write(rows)
            actual=count(parse(dump(rows)))-(1<<b.raw)
            assert actual==p.z and (p.z-start)&mask(a)==0
            seen.add(((actual-start)>>a)&mask(k))
        assert len(seen)==1<<k
        info.append([e,L,a,k,b.raw,b.p+L,len(seen),pk])
    table('switches','ell length low bits core satellites distinct_residues max_extra_digits',info)

def large_examples():
    rng=random.Random(948289)
    out=[]
    for bits in (8,16,32,48,64,100,128,192,256,384,512,768,1000):
        plan=practical(bits-2)
        n=plan.m+plan.price
        assert plan.check(n)==plan.m-plan.end+2
        for label,z in [('first',1<<(bits-1)),('last',mask(bits)),
                ('alternating',(2<<bits)//3),('radical',math.isqrt(1<<(2*bits-1))),
                ('random',(1<<(bits-1))+rng.getrandbits(bits-1))]:
            assert z.bit_length()==bits
            rows=realize(plan,n,z)
            b=dump(rows)
            assert len(rows)==n
            assert count(parse(b))==z
            if label=='radical' and bits==1000:
                assert n==1071 and validate(rows)==564257 and plan.budget==62763
                assert z*z<=1<<1999<(z+1)**2
                record('Cliques-sqrt2.hex',b)
            out.append([bits,n,plan.seed,plan.end,plan.satellites,
                        plan.h,n-plan.m-plan.satellites,label,validate(rows),z,
                        hashlib.sha256(b).hexdigest()])
    table('examples','bits vertices seed end switches working slots target edges count sha256',out)

def costs():
    """These checks use symbolic powers for the size of the clique.
    Do not allocate a graph with 2^h vertices.
    """
    out=[]
    for h in [16,24,32,48,64,96,128,192,256,384,512,768,1024,1536,2048,4096,8192]:
        m=1<<h
        p=proof_plan(m)
        a=p.seed
        assert 0<=p.h<=m
        for b in p.blocks:
            assert a==b.low and b.raw<=p.h
            assert b.low>=b.d and b.L>=1
            a=b.high
        assert p.budget.bit_length()<=m-p.h
        R=m-a+2
        assert R.bit_length()<=p.h
        ratio=2*p.price*math.log2(h)/(h*h)
        out.append([h,len(p.blocks),p.satellites,R,p.price,'%.9f'%ratio])
    table('costs','log2_core blocks switches padding overhead ratio_to_leading',out)

def main():
    if not __debug__:raise RuntimeError('Run with assertions.')
    tiny_count()
    spectra()
    block_run()
    large_examples()
    costs()
    print('All graph and spectrum checks passed.')

if __name__=='__main__':main()
