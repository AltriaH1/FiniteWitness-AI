"""Check the annual occultation lists in this revision, offline in Python 3.10+.

Read both ZIPs in memory without extracting or running their contents.
This checks files, the disclosed dates, a seven-bit calendar calculation
and the sky score table. It does not audit the source observatories.
"""
from pathlib import Path
import statistics,io,hashlib,zipfile,csv,json
ROOT=Path(__file__).resolve().parent/'preprints'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def check(t,why):
    if not t:
        raise ValueError(why)

def open_bundle(name,digest):
    data=(ROOT/(name+'.zip')).read_bytes()
    check(sha(data)==digest,'ZIP digest. Download the matching revision of '+name)
    with zipfile.ZipFile(io.BytesIO(data))as z:
        names=z.namelist()
        check(len(set(names))==len(names)and z.testzip()is None,'archive')
        out={k.split('/')[1]:z.read(k)for k in names if k.startswith(name+'/')and k.count('/')==1}
        check(len(out)==len(names),'archive paths')
        records=out.pop('SHA256SUMS').decode('ascii').splitlines()
        check(len(out)==len(records),'inventory length')
        check({k:sha(v)for k,v in out.items()}==dict(tuple(reversed(r.split('  ')))for r in records),'inventory')
        print(name,'verified',len(out),'members')
        return out

def csvtable(b):
    return list(csv.DictReader(io.StringIO(b.decode('ascii'))))

def solve(peaks):
    # Round to 128 bins, find the unique gap exceeding a half turn, then
    # read the unwrapped group mean against all 20 putative center phases.
    a=[((n+16)//32)%128 for n in peaks]
    b=sorted(a)
    cuts=[i for i in range(9)if (b[i]-b[i-1])%128>64]
    check(len(set(a))==9 and len(cuts)==1,'distinct bins in an open semicircle')
    y=[(x-b[cuts[0]])%128+b[cuts[0]]for x in a]
    def score(j):
        num=93*sum(y)-9*128*(50+45*j)
        den=93*9*128
        return abs((num+den//2)%den-den//2)
    choices=sorted((score(j),j)for j in range(20))
    check(choices[0][0]<choices[1][0],'tied centers')
    first=1806+9*choices[0][1]
    return [first+sorted(y).index(t)for t in y]

def main():
    p=open_bundle('StarLists-predictions','f248e27d57dd40e310e7b9d7ea2d2fe657437dbf51b78d73fd6b32c29dc9cebe')
    r=open_bundle('StarLists-results','e555afbab4bcbb62aadfff431b759d920a057b7ce46d13d7fdfa446af6a98bb2')
    for n in p:
        if n!='README.md':check(p[n]==r[n],n)
    for a,b in [('StarLists-year-scores.csv','year-scores.csv'),('StarLists-star-errors.csv','star-errors.csv'),
                ('StarLists-lab.html','StarLists-lab.html'),('Star-lists.md','Star-lists.md'),
                ('StarLists-calendar.png','calendar.png'),('StarLists-chords.png','chords.png'),
                ('StarLists-sky.png','sky.png'),('FiveBits.lean','FiveBits.lean'),('FourOverlaps.lean','FourOverlaps.lean')]:
        content=(ROOT/a).read_bytes()
        if not a.endswith('.png'):content=content.replace(b'\r\n',b'\n')
        check(content==r[b],a)
    dt=csvtable(r['year-scores.csv'])
    key={t['bag']:int(t['observed_year'])for t in dt}
    check(len(key)==180 and sorted(key.values())==list(range(1806,1986)),'calendar key')
    score=0
    for label,start,target in [('test',1896,82),('early',1806,49)]:
        calls=json.loads(p[label+'-calls.json'])['learned']
        groups=json.loads(p[label+'-blocks.json'])
        keys=sum(groups.values(),[])
        check(len(groups)==10 and all(len(g)==9 for g in groups.values()),'group sizes')
        check(sorted(key[k]for k in keys)==list(range(start,start+90)),'coverage')
        j=sum(key[k]==calls['grouped'][k]for k in keys)
        u=sum(key[k]==calls['unrestricted'][k]for k in keys)
        check(j==90 and u==target,'date score')
        for g in groups.values():
            dates=solve([calls['peak'][k][0]for k in g])
            score+=sum(d==key[k]for d,k in zip(dates,g))
        print(start,'to',start+89,'with groups',j,'of 90, without groups',u,'of 90')
    check(score==180,'compressed dates')
    print('Later seven-bit calculation',score,'of 180')
    sky=csvtable(r['star-errors.csv'])
    errors=sorted(float(t['axis_error_deg'])for t in sky if t['sample']=='primary')
    check(len(sky)==8306 and len(errors)==1582,'star selection')
    q=9*(len(errors)-1)/10
    p90=errors[int(q)]+(q-int(q))*(errors[int(q)+1]-errors[int(q)])
    med=statistics.median(errors)
    check(abs(med-2.915692)<.000002 and abs(p90-7.442508)<.000002,'axis quantiles')
    print('Primary axes',len(errors),'median %.4f deg, 90th percentile %.4f deg'%(med,p90))
    print('For independent rebuilding from VizieR see the README in StarLists-results.zip.')
if __name__=='__main__':main()
