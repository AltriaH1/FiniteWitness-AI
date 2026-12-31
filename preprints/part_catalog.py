"""Optional external cross-check on House of Graphs data, NumPy >=1.24.
Download the twelve named graph6 files from
https://houseofgraphs.org/meta-directory/cubic (cubic bipartite, girth >= 4).
File prefix https://houseofgraphs.org/data/cubics/bipartite/
The program reads local data only. It contains no graph generator.
"""
from collections import Counter
import csv
import gzip
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np

INPUTS = [
    (6, 1, 'Generated_graphs.6b.04.g6', 'dbf6d96304b0b21ce5dc3a962a4216e565be50ed3d38c6d5ef51353f4a9b6d07'),
    (8, 1, 'Generated_graphs.8b.04.g6', 'c9773725fba6c2a633917d5a16be3693d802aab9958d1e6b10cee09b07b502ca'),
    (10, 2, 'Generated_graphs.10b.04.g6', 'ac1d2edc6fa955bc442b9d27314744207ddaadf78e2c8ccba4f1bcfe62681a1d'),
    (12, 5, 'Generated_graphs.12b.04.g6', '3d0dddd46c4bd4fb95d7ad236a7c250b6753e6f05bf67f2092c71e4ae9e921ea'),
    (14, 13, 'Generated_graphs.14b.04.g6', '6c8c129211b9d089c955afcd028b27aad147ac64293ea74cc142ae5ef7588945'),
    (16, 38, 'Generated_graphs.16b.04.g6', 'e520dbfec6960262e99f99e80c7c515cbafb0face486c976e6bbf4d8e7757ddb'),
    (18, 149, 'Generated_graphs.18b.04.g6', '97a0d0c7e60f3781540d61f266ea0d9b9fb61f455607f662e0aea59fe001c473'),
    (20, 703, 'Generated_graphs.20b.04.g6', '22ca7238b6c10558661fe74c7515a9e4eb1deb183183627d6865dc9a8cfefc23'),
    (22, 4132, 'Generated_graphs.22b.04.g6', '2e8a2f30cbdc6044d8be94e897f30509e6e9b737bfa9f7859d51f9cafa8cced4'),
    (24, 29579, 'Generated_graphs.24b.04.g6.gz', 'fba63ad1eda80ea89e953593185c32dec31097df9d1be3d944e84305bf8cac77'),
    (26, 245627, 'Generated_graphs.26b.04.g6.gz', 'c4f52344a9aaa9993e3210a1001544ebe1aa7f2c1da77dc8283782e4771ffe06'),
    (28, 2291589, 'Generated_graphs.28b.04.g6.gz', '825baad46aed642a7793d385ccc167f5ba3d3e7b4018319fdbb9c78c7a985c09'),
]


def classify(chunk, n):
    # Upper triangle, column by column. Do not assume a coloring in the input.
    length = n*(n-1)//2
    record = (length+5)//6 + 2
    data = np.frombuffer(chunk,dtype=np.uint8).reshape(-1,record)
    assert np.all(data[:,0]==n+63) and np.all(data[:,-1]==10)
    codes = data[:,1:-1]-63
    assert codes.max() < 64
    bits = np.unpackbits(codes[:,:,None], axis=2)[:,:,2:].reshape(len(data),-1)
    assert not bits[:,length:].any()
    u,v = np.tril_indices(n,-1)
    A = np.zeros((len(data),n,n),dtype=np.uint8)
    A[:,u,v] = A[:,v,u] = bits[:,:length]
    assert np.all(A.sum(axis=2)==3)
    # Codegrees use the full matrix. Each square has two opposite pairs.
    B = A @ A
    C = B[:,u,v]
    twins = (C==3).sum(axis=1)
    twice = 3*twins + (C==2).sum(axis=1)
    assert not (twice%2).any()
    # BFS in bitsets. Demand that the two reachability masks stabilize,
    # disjointly cover every vertex and each contain n/2 vertices.
    keys = np.left_shift(np.uint32(1),np.arange(n,dtype=np.uint32))
    adj = A @ keys
    even = np.ones(len(data),dtype=np.uint32)
    odd = np.zeros_like(even)
    def step(bits):
        return np.bitwise_or.reduce(np.where((bits[:,None]&keys)!=0,adj,np.uint32(0)),axis=1)
    for _ in range(n//2):
        odd = step(even)
        new = step(odd)
        if np.array_equal(new,even):
            break
        even = new
    assert not (odd & even).any() and np.all((odd|even)==(1<<n)-1)
    assert np.all(((even[:,None]&keys)!=0).sum(axis=1)==n//2)
    assert np.array_equal(step(even),odd)
    unique,counts=np.unique((twice//2)*100 + twins,return_counts=True)
    return Counter({(int(v)//100,int(v)%100,int(n==6)):int(c) for v,c in zip(unique,counts)})


def predicted(N):
    from part_period import count, accepts
    result = set()
    for U in range(N//3+1):
        for t in range(N//3-U+1):
            for k in range((N-3*t-3*U)//4+1):
                w = N-3*U-3*t-4*k
                for e in range(2):
                    for j in range(6):
                        if accepts(e,j,w,k,t):
                            result.add((6*k+5*t+3*e+j+9*U, 2*t+e+6*U, U))
    assert len(result) == count(N)
    return result


def check(root):
    available = {}
    rows = []
    frequencies = []
    for n, expected, name, digest in INPUTS:
        path = root/name
        assert sha256(path.read_bytes()).hexdigest()==digest
        N = n//2
        counts = Counter()
        record = (n*(n-1)//2+5)//6 + 2
        with (gzip.open if name.endswith('.gz') else open)(path,'rb') as stream:
            while chunk := stream.read(4096*record):
                counts.update(classify(chunk,n))
        assert sum(counts.values())==expected
        for v,c in sorted(counts.items()):
            frequencies.append([N,*v,c])
        all_triples = set(counts)
        for a in range(3,N//2+1):
            all_triples.update(tuple(r+s for r,s in zip(x,y))
                               for x in available[a] for y in available[N-a])
        available[N] = all_triples
        claim = predicted(N)
        row = [N, expected, len(counts), len(all_triples), len(claim),
               len(claim-all_triples),len(all_triples-claim)]
        print(*row,flush=True)
        assert all_triples == claim
        rows.append(row)
    if '--save' in sys.argv:
        for dest,columns,content in [
            ('Partitions-catalog.csv','N,source_graphs,connected_triples,union_triples,predicted,missing,extra',rows),
            ('Partitions-frequencies.csv','N,squares,twin_pairs,complete_components,graphs',frequencies)]:
            with open(dest,'w',newline='',encoding='ascii') as out:
                w = csv.writer(out,lineterminator='\n')
                w.writerow(columns.split(','))
                w.writerows(content)
    print(sum(x[1] for x in rows),'catalog records verified.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    check(Path(sys.argv[1]))
