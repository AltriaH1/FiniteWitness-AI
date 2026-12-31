"""Read the eight public switched pairs as plain adjacency data and check them.
This file and part_frontier.py suffice; none of the graph builders is imported.
"""
import json
from pathlib import Path
from part_frontier import delta, spectrum


def audit(edges,color):
    n = len(color)
    adj = [set() for _ in range(n)]
    assert len(edges)*2 == 3*n
    for x,y in edges:
        assert 0<=x<y<n and color[x]!=color[y]
        adj[x].add(y)
        adj[y].add(x)
    assert all(len(N)==3 for N in adj)
    seen = {0}
    todo = [0]
    while todo:
        for y in adj[todo.pop()] - seen:
            todo.append(y)
            seen.add(y)
    assert len(seen)==n


def replay(i,row):
    n, order, color = row['n'], row['order'], row['color']
    assert len(color)==n and set(color)=={0,1}
    left = set(map(tuple,row['edges']))
    right = (left - set(map(tuple,row['remove']))) | set(map(tuple,row['add']))
    assert len(left ^ right)==4
    for edges in left,right:
        audit(edges,color)
    if 'left' in row:
        a, b = (spectrum(n, edges, order)[0] for edges in (left,right))
        assert a==row['left'] and b==row['right']
        result = {j:x-y for j,(x,y) in enumerate(zip(a,b)) if x!=y}
    else:
        result = {int(j):x for j,x in row['differences'].items()}
    gap, width = delta(n,left,right,order,limit=200000,packed=True)
    assert all(0<=j<=n and abs(c)<=(1<<n) for j,c in result.items())
    assert gap==sum(c<<((n+2)*j) for j,c in result.items())
    print(i,n,width,sorted(result.items()),flush=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    src = Path(__file__).resolve().with_name('Partitions-witnesses.json')
    rows = json.loads(src.read_text('ascii'))
    assert len(rows)==8
    for i,row in enumerate(rows,1):
        replay(i,row)
    print('all eight raw comparisons passed')
