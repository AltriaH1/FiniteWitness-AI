"""Read the shuffled labels only after the predictions have been sealed.
Checks every assignment, including those flagged by the model as unreliable.
Uses only the Python standard library. Work in a directory with LF endings.
"""
from pathlib import Path
from math import sqrt,fsum
from hashlib import sha256
import csv,io,sys
def read(file):
    with Path(file).open('r',encoding='ascii',newline='')as f:return list(csv.DictReader(f))
def calc(steps):
    return [sum(t for k,t in enumerate(steps)if (i>>k)&1)for i in range(128)]
def rms(x):
    m=fsum(x)/len(x)
    return sqrt(fsum((v-m)**2 for v in x)/len(x))
def table(tag,mode,levels,keys):
    P=tag+'-'+mode+'-'
    case=read(P+'cases.csv')
    times=read(P+'timing.csv')
    ans=read(P+'guesses.csv')
    assert [(int(x['level']),int(x['random']))for x in case]==[(i,j)for i in levels for j in range(2)]
    # Use the low-occupancy row count and stated recording duration as a scale.
    ns=4.e10/3186579
    lengths=[float(x['conditional_ns'])for x in read('Path-times.csv')]
    plot=[a+float(v['offset_fit_ns'])for a,v in zip(calc(lengths),read('Axis-residual.csv'))]
    assert len(lengths)==7 and len(plot)==128
    out=[]
    for x in case:
        i=int(x['level'])
        j=int(x['random'])
        accept=int(x['accepted'])
        rows=lambda arr:[r for r in arr if int(r['level'])==i and int(r['random'])==j]
        a=rows(ans)
        t=rows(times)
        assert bool(a)==bool(t) and (a or not accept)
        offsets=''
        if mode=='free' and x['ib']:
            offsets=int([int(x[k])for k in ('ib','g','p','r','h')]==[784,1265,2092,-2531,10])
        raw=final=error=''
        if a:
            assert [int(v['observed'])for v in a]==list(range(128))
            for col in ('initial','final'):assert sorted(int(v[col])for v in a)==list(range(128))
            assert [int(v['bit'])for v in t]==list(range(7))
            if j==0:
                raw,final=[sum(int(r[k])==b for r,b in zip(a,keys[i]))for k in ('initial','final')]
                ep=calc([ns*float(r['final_fraction'])for r in t])
                error=rms([v-w for v,w in zip(ep,plot)])*1000
        out.append([i,mode,j,accept,raw,final,offsets,error])
    return out
def score(tag):
    levels=tuple(range(35,116,10))if tag=='Time'else (124,120,110,100,90,80,70,60,50,40,30)
    sealed=read(tag+'-sealed.csv')
    for r in sealed:
        if r['file']in (tag+'-answers.csv',tag+'-puzzles.zip'):
            p=Path(r['file'])
            if p.suffix=='.csv'or p.exists():assert sha256(p.read_bytes()).hexdigest()==r['sha256']
    A=read(tag+'-answers.csv')
    keys={}
    for i in levels:
        q=[r for r in A if int(r['level'])==i]
        k=[int(r['truth'])for r in q]
        assert [int(r['observed'])for r in q]==list(range(128))==sorted(k)
        keys[i]=k
    S=[]
    for mode in ('free','fixed'):
        S.extend(table(tag,mode,levels,keys))
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow('level method control accepted first correct offsets_match plot_rms_ps'.split())
    for r in S:
        w.writerow([*r[:-1],('%.6f'%r[-1])if r[-1]!=''else ''])
    print(out.getvalue())
    if tag=='Time':
        primary=[r for r in S if r[0]>=105 and r[1]=='free' and not r[2]]
        high=[r for r in S if r[0]>=85 and r[1]=='fixed' and not r[2]]
        ok=len(primary)==2 and all(r[3]and r[5]>=122 and r[6]and r[7]<250 for r in primary)and any(r[5]==128 for r in primary)
        condition=len(high)==4 and sum(bool(r[3]and r[5]>=122 and r[7]<250) for r in high)>=3
        select=all(not r[3]or (not r[2]and r[5]>=115)for r in S)
        print('primary',bool(ok),'conditional',bool(condition),'rejection',bool(select))
    p=Path(tag+'-scores.csv')
    b=out.getvalue().encode('ascii')
    if p.exists():assert p.read_bytes()==b
    elif '--save'in sys.argv:
        with p.open('xb')as f:f.write(b)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    if len(sys.argv)<2 or sys.argv[1]not in ('Try','Time'):raise SystemExit('choose Try or Time')
    score(sys.argv[1])
