"""Count all cliques in a graph given only by hex adjacency rows.

Python 3.10+, standard library. The graph must be simple and undirected.
The first row is vertex zero. The low bit of every row refers to vertex
zero. The empty clique counts once. The input supplies no decomposition.
"""
from pathlib import Path
import argparse

def parse(b):
    a=b.decode('ascii').splitlines()
    return [int(x,16) for x in a]

def validate(a):
    n=len(a)
    for i,z in enumerate(a):
        if z<0 or z>>n or (z>>i)&1:raise ValueError('bad row')
        for j in range(i):
            if ((z>>j)^(a[j]>>i))&1:raise ValueError('asymmetric')
    return sum(v.bit_count() for v in a)//2

def count(a):
    """Enumerate by largest vertex. Stop when the remaining vertices
    induce a clique, then every subset works. The complete initial
    segment is recognized directly from the input edges.
    """
    validate(a)
    k=0
    while k<len(a) and (a[k]&((1<<k)-1))==((1<<k)-1):
        k+=1
    low=(1<<k)-1
    todo=[(1<<len(a))-1]
    total=0
    while todo:
        vertices=todo.pop()
        total+=1<<(vertices&low).bit_count()
        while vertices>>k:
            j=vertices.bit_length()-1
            vertices^=1<<j
            todo.append(vertices&a[j])
    return total

def brute(a):
    """Exhaustive pairs in each subset. Intended for tiny inputs."""
    validate(a)
    return sum(all((a[j]>>k)&1 for j in range(len(a)) if (s>>j)&1
                   for k in range(j) if (s>>k)&1) for s in range(1<<len(a)))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('rows',type=Path,nargs='?',default=Path('Cliques-sqrt2.hex'))
    p.add_argument('--sqrt2',action='store_true',help='Verify the first 1000 significant binary digits.')
    args=p.parse_args()
    a=parse(args.rows.read_bytes())
    z=count(a)
    print('vertices',len(a),'edges',validate(a),'bits',z.bit_length())
    print(z)
    if args.sqrt2:
        if not z*z<=1<<1999<(z+1)**2:raise ValueError('wrong count')
        print('Exact integer square test passed.')

if __name__=='__main__':main()
