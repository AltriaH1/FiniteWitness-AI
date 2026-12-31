"""Small exact checks for Almost all cube intersection sizes are missing.
Python 3.10+, standard library. No samples enter any asymptotic proof.
"""
import csv
import io
import itertools as it
import math
import random
import sys
from pathlib import Path

def table(name, fields, rows):
    buf=io.StringIO()
    w=csv.writer(buf,lineterminator='\n')
    w.writerow(fields.split())
    w.writerows(rows)
    b=buf.getvalue().encode('ascii')
    p=Path(name+'.csv')
    if p.exists():
        assert p.read_bytes()==b,p
    elif '--save' in sys.argv:
        with p.open('xb') as f:
            f.write(b)
    print(p.name, len(rows), 'rows')

def allowed(u):
    a=[0]
    for c in u:
        a.extend([x+c for x in a])
    return sum(1<<i for i,x in enumerate(a) if x in (0,1))

def small(k):
    """Exact for k <= 5. Above half, every coefficient is ternary
    by pairing points along one coordinate. Close the masks under
    intersections above half. At or below half supply witnesses.
    """
    N=1<<k
    M=(1<<N)-1
    row={}
    for w in it.product([-1,0,1],repeat=k):
        row.setdefault(allowed(w),w)
    terms={M:()}
    stack=[M]
    hi=[u for u in row if u.bit_count()>N//2 and u!=M]
    for x in stack:
        for y in hi:
            z=x&y
            if z.bit_count()>N//2 and z not in terms:
                terms[z]=terms[x]+(row[y],)
                stack.append(z)
    cert={}
    for s,w in terms.items():
        cert.setdefault(s.bit_count(),w)
    print('k',k,'row masks',len(row),'distinct dense intersections',len(terms))
    if k<=5:
        # Pairwise meets, plus one more row if necessary.
        pair={}
        for x,y in it.combinations_with_replacement(row,2):
            z=x&y
            pair.setdefault(z,(x,y))
            if z.bit_count()<=N//2:
                cert.setdefault(z.bit_count(),(row[x],row[y]))
        missing=set(range(1,N//2+1))-set(cert)
        for u in pair:
            if not missing:break
            for z in row:
                m=(u&z).bit_count()
                if m in missing:
                    missing.remove(m)
                    cert[m]=tuple(row[i] for i in (*pair[u],z))
        assert not missing
    # Check the witnesses using a second direct evaluation.
    out=[]
    for m,rows in sorted(cert.items()):
        hit=0
        for x in it.product([0,1],repeat=k):
            if all(sum(a*b for a,b in zip(w,x)) in (0,1) for w in rows):
                hit+=1
        assert hit==m
        out.append([k,m,int(2*m>N),';'.join(' '.join(map(str,w)) for w in rows)])
    return out

def exponents(t,n):
    subsets=range(1,1<<t)
    v=[sum(n[b-1] for b in subsets if a&b) for a in subsets]
    # Invert the subset sums to recover the ordered multiplicities.
    h=v[-1]
    sums=[h-e for e in reversed([0]+v)]
    assert sums[0]==0
    for bit in range(t):
        for a in subsets:
            if a>>bit&1:
                sums[a]-=sums[a^(1<<bit)]
    assert sums[1:]==list(n)
    return v

def star(t,n):
    v=exponents(t,n)
    # Number of free outer variables after each choice of core.
    h=sum(n)
    return (1<<h)+sum(1<<(h-x) for x in v)

def check_stars():
    for t in [1,2,3]:
        for n in it.product(range(3),repeat=(1<<t)-1):
            if sum(n)>9:continue
            family=[b for b,c in enumerate(n,1) for _ in range(c)]
            total=0
            for a in range(1<<t):
                mask=sum(1<<j for j,b in enumerate(family) if a&b)
                total+=sum((w&mask)==0 for w in range(1<<len(family)))
            assert total==star(t,n)
    for t in range(1,9):
        for mult in [list(range(1,1<<t)), [1<<j for j in range((1<<t)-1)]]:
            v=exponents(t,mult)
        assert len(set(v))==len(v)
    print('Direct stars and inversion through eight core bits passed.')

def leading(k):
    """Number of two-centre stars with positive multiplicities,
    up to exchange of the centres, and with distinct exponents.
    """
    h=k-2
    tie=sum(h-2*i for i in range(1,(h-1)//2+1))
    return (math.comb(h,3)-tie)//2

def quarter():
    out=[]
    for k in range(3,401):
        h=k-2
        a=leading(k)
        out.append([k,a,'%.9f'%(a/k**3)])
        if k<=40:
            seen=set()
            for i in range(1,h+1):
                for j in range(i+1,h-i+1):
                    for b in range(1,h-i-j+1):
                        m=star(2,[i,j,b])<<(h-i-j-b)
                        assert m.bit_count()==4 and m not in seen
                        seen.add(m)
            assert a==len(seen)
    print('two-centre stars',[(k,leading(k)) for k in (10,20,40,100,400)])
    return out

def check_forms(y, extras):
    """Enumerate actual binary inputs for a saturated rank-two stratum.
    Base name -1 always means zero. The two pivot coordinates are
    explicitly included as the first two rows.
    """
    row=[(y[0],1,0),(y[1],0,1),*extras]
    n=max(b for b,_,_ in row)+1
    cnt=[0]*4
    for bits in it.product([0,1],repeat=n):
        a=bits+(0,)
        for i,j in it.product([0,1],repeat=2):
            u,v=i-a[y[0]],j-a[y[1]]
            if all(a[b]+x*u+z*v in (0,1) for b,x,z in row):
                cnt[abs(u)+2*abs(v)]+=1
    assert cnt[0]==1<<n
    if not all(cnt):return False
    P,Q,R=[{b for b,x,z in row if (x!=0)+2*(z!=0)==s} for s in (1,2,3)]
    e=[len(P|R)-1,len(Q|R)-1,len(P|Q)-(1 if R or P&Q else 2)]
    assert cnt[1:]==[1<<(n-x) for x in e]
    i,j,h=sorted(e)
    mult=[h-j,h-i,i+j-h]
    assert min(mult)>=0 and h<=n
    assert sum(cnt)==star(2,mult)<<(n-h)
    return True

def audit_quarter():
    forms=[(b,x,z) for b in (-1,0,1) for x,z in it.product((-1,0,1),repeat=2) if x or z]
    total=good=0
    for y in it.product((-1,0,1),repeat=2):
        for m in range(4):
            for extra in it.combinations(forms,m):
                total+=1
                good+=check_forms(y,extra)
    print('saturated presentations',total,'all four syndromes',good)
    rng=random.Random(181002729)
    for _ in range(3000):
        extra=[(rng.randrange(-1,5),rng.choice([-1,0,1]),rng.choice([-1,0,1]))
               for _ in range(rng.randrange(1,10))]
        check_forms((rng.randrange(-1,5),rng.randrange(-1,5)),extra)
    print('3000 further presentations tested.')

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    a=[]
    for k in range(1,7):
        b=small(k)
        print([p[1]for p in b])
        a.extend(b)
    table('Slices-small','k size above_half extra_rows',a)
    check_stars()
    table('Slices-stars','k count count_over_cube_of_k',quarter())
    audit_quarter()
if __name__=='__main__':main()
