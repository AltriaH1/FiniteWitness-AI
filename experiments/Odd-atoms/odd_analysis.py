"""Replay both locked analyses and write auditable counts.

With no arguments reads Odd-rows.csv in the current directory and checks
tables there. --save writes those tables. --source LUH reads and verifies
the two original files. No nonstandard library or random seed is used.
"""
from collections import Counter,defaultdict
from pathlib import Path
from math import log,exp,fsum,pi,sqrt
from statistics import stdev
import argparse
import csv
import io
import hashlib
from odd_score import score,features,mean_score,TOTALS,selftest
from odd_boundary import QA,QB,test,selftest as boundary_test
from odd_check import FILES

ANGLES=[0.,.141539,.200334,.283794,.348165,pi/2]


def emit(name,header,rows,save):
    stream=io.StringIO()
    wr=csv.writer(stream,lineterminator='\n')
    wr.writerow(header.split())
    wr.writerows([[format(v,'.11g') if isinstance(v,float) else v for v in row] for row in rows])
    f=Path('Odd-'+name+'.csv')
    table=stream.getvalue().encode('ascii')
    if save:f.write_bytes(table)
    if not f.exists():raise FileNotFoundError(f)
    # Treat platform-dependent last-place changes as a numerical check.
    existing=list(csv.reader(io.StringIO(f.read_text(encoding='ascii'))))
    ours=list(csv.reader(io.StringIO(stream.getvalue())))
    assert len(existing)==len(ours)
    for a,b in zip(existing,ours):
        assert len(a)==len(b)
        for x,y in zip(a,b):
            if x!=y:assert abs(float(x)-float(y))<2e-9*max(1,abs(float(y)))


def read(base,save):
    if base is not None:
        for fn,d in FILES.items():
            assert hashlib.sha256((base/fn).read_bytes()).hexdigest()==d
        name=base/'ccd_image_evaluation_results.csv'
        with name.open(newline='',encoding='utf-8-sig') as f:
            data=[tuple(int(r[k]) for k in ('img number','scenario','N_+','N_-'))
                  for r in csv.DictReader(f)]
        emit('rows','image scenario plus minus',data,save)
        h=Counter((s,p+m,p-m) for _,s,p,m in data)
        used=0
        with (base/'extended_data_figure_5.csv').open(newline='') as src:
            s=1
            for r in csv.reader(src):
                if r[0].startswith('theta'):
                    s+=1
                    assert abs(float(r[0].split('=')[1])-ANGLES[s-2])<5e-6
                elif r[0].startswith('N='):
                    n=int(r[0][2:])
                    for j,a in enumerate(r[1:]):
                        if a:
                            assert h[s,n,2*j-12]==int(a)
                            used+=1
        assert s==7 and used==288
    else:
        with open('Odd-rows.csv',newline='') as f:
            data=[tuple(map(int,row)) for row in list(csv.reader(f))[1:]]
    assert len(data)==len(set(i for i,*_ in data))==26712
    a=defaultdict(list)
    for i,s,p,m in sorted(data):
        assert 1<=s<=7 and min(p,m)>=0
        a[s].append((i,p,m))
    assert all(len(a[s])==3816 for s in range(1,8))
    return {s:[(i,p,m,p+m,8*j//len(v)) for j,(i,p,m) in enumerate(v)] for s,v in a.items()}


def small(a,save):
    cells=[]
    ledger=[]
    for s,v in a.items():
        n1=sum(n==1 for _,p,m,n,b in v)
        even=sum(n%2==0 for _,p,m,n,b in v)
        keep=sum(n in TOTALS for _,p,m,n,b in v)
        other=len(v)-n1-even-keep
        ledger.append([s,len(v),even,n1,other,keep,keep if s>=2 else 0])
    emit('ledger','scenario all even single odd_at_least_15 odd_3_to_13 eligible_for_scan',ledger,save)
    ht={s:Counter((n,p) for i,p,m,n,b in a[s] if n in TOTALS) for s in range(2,8)}
    for n in TOTALS:
        for k in range(n+1):
            cells.append([n,k,n-k,score(n,k),*[ht[s][n,k] for s in range(2,8)]])
    emit('cells','n plus minus W S2 S3 S4 S5 S6 S7',cells,save)
    scan=[]
    for s,t in enumerate(ANGLES,2):
        total=sum(ht[s].values())
        pol=[0.]*3
        for n in TOTALS:
            pre=[ht[2][n,k]for k in range(n+1)]
            z=[ht[s][n,k]for k in range(n+1)]
            count=sum(z)
            raw=fsum((-1)**k*x for k,x in enumerate(z))/count
            actual=fsum(score(n,k)*x for k,x in enumerate(z))/count
            if s==7:
                ideal=(pre[n//2]+pre[n//2+1])/sum(pre)
            else:
                ideal=fsum(mean_score(n,k,t)*x for k,x in enumerate(pre))/sum(pre)
            scan.append([s,t,n,count,raw,actual,ideal,actual-ideal])
            for j,k in enumerate((raw,actual,ideal)):pol[j]+=k*count/total
        scan.append([s,t,'pool',total,*pol,pol[1]-pol[2]])
    emit('rotations','scenario radians n count plus_parity W predicted_W gap',scan,save)
    obs=[(n,p,b,*features(n,p)) for _,p,m,n,b in a[7] if n in TOTALS]
    stats=[]
    def result(key,sub):
        cols=list(zip(*sub))
        n=len(sub)
        assert n
        edge=sum(cols[6])
        neighbor=sum(cols[7])
        d=fsum(cols[4])/n
        stats.append([key,n,fsum(cols[3])/n,stdev(cols[3])/sqrt(n),d,
                      exp(fsum(cols[5])),edge,neighbor,edge/(edge+neighbor),exp(fsum(cols[8]))])
        return d
    mean=result('all',obs)
    low=result('3-7',[r for r in obs if r[0]<9])
    high=result('9-13',[r for r in obs if r[0]>7])
    for n in TOTALS:result(n,[r for r in obs if r[0]==n])
    leave=[]
    for j in range(8):
        leave.append(result('omit'+str(j+1),[r for r in obs if r[2]!=j]))
        result('only'+str(j+1),[r for r in obs if r[2]==j])
    emit('primary','subset count W iid_se_W D e_primary edge neighbor edge_rate e_endpoint',stats,save)
    passed=[stats[0][5]>=200 and min([mean,low,high,*leave])>0,
            stats[0][8]>.6 and stats[0][9]>=200,abs(scan[-1][-1])<=.15]
    print('Odd decisions',passed,'W',round(stats[0][2],9),'prediction',round(scan[-1][-2],9))
    assert passed==[True,False,False]
    # After viewing the data. Relax the final probability to 1/2 +/- eps.
    stress=[]
    for j in range(0,61):
        eps=j/400
        y=fsum(log(1+(d-4*eps*(n-1)/(n+1))/4) for n,p,b,w,d,*tail in obs)
        stress.append([eps,exp(y)])
    emit('stress','epsilon e_value',stress,save)
    print('Last grid bias keeping e >= 200',max(e for e,v in stress if v>=200))
    # A diagnostic of the primary product, not a random-error model.
    logs=sorted((r[5] for r in obs),reverse=True)
    for j in range(len(logs)+1):
        if fsum(logs[j:])<log(200):
            print('Fewest deleted shots to push the primary product below 200',j)
            break

def boundary(a,save):
    out=[]
    def classify(key,qa,s,name,rows):
        h=Counter(min(p,m) for _,p,m,n,b in rows)
        triple=[h[t]for t in (1,2,3)]
        frac,ev=test(triple,qa)
        out.append([key,s,name,*triple,sum(triple),frac,qa,ev])
        return frac,ev
    decisions=[]
    for key,qa in [('A',QA),('B',QB)]:
        for s in range(2,8):
            rows=[r for r in a[s] if min(r[1:3]) in [1,2,3] and
                  (r[3]>=21 if key=='A' else max(r[1:3])>=20)]
            p,e=classify(key,qa,s,'all',rows)
            if s==7:
                pp,_=classify(key,qa,s,'low_plus',[r for r in rows if r[1]<r[2]])
                pm,_=classify(key,qa,s,'low_minus',[r for r in rows if r[1]>r[2]])
                for l,h in [(21,39),(40,79),(80,10**6)]:
                    classify(key,qa,s,str(l)+'-'+(str(h) if h<10**6 else 'up'),[r for r in rows if l<=r[3]<=h])
                for j in range(8):
                    classify(key,qa,s,'omit'+str(j+1),[r for r in rows if r[4]!=j])
                    classify(key,qa,s,'only'+str(j+1),[r for r in rows if r[4]==j])
                print('Boundary',key,len(rows),p,e)
                decisions.append(p>qa and e>=200 and
                               (key=='B' or (pp is not None and pm is not None and min(pp,pm)>qa)))
    assert decisions==[False,False]
    emit('boundary','test scenario group ones twos threes selected share_two limit e_value',out,save)


def main():
    if not __debug__:raise RuntimeError('Enable Python assertions')
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path)
    parser.add_argument('--save',action='store_true')
    args=parser.parse_args()
    selftest()
    boundary_test()
    a=read(args.source,args.save)
    small(a,args.save)
    boundary(a,args.save)
    print('Checked 7 x 3816 records and both protocols.')


if __name__=='__main__':main()
