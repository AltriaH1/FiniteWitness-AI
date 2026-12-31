"""Build an offline, standalone demonstration from public derived records."""
from pathlib import Path
import csv,json,re,sys

def read(label):
    with open('KZ-'+label+'.csv',encoding='ascii',newline='')as fp:
        return list(csv.DictReader(fp))

def build(target):
    sample={(r['run'],r['id']):r['dark_after']for r in read('signals')}
    result={}
    first=None
    for L in (23,31):
        table=[]
        for r in read(f'L{L}-location'):
            run=r['run']
            assert re.fullmatch('[a-zA-Z0-9=._/]+',run)
            a,b=[sample[run,r[k]]for k in 'ab']
            assert re.fullmatch('[01]+',a+b)
            if L==23 and run.endswith('/2.5/0013')and r['a']=='84':first=len(table)
            table.append([run]+[int(r[k])for k in ('a','b','j','k')]+[a,b,float(r['margin'])])
        result[L]=table
    assert first is not None
    base=Path('KZ-template.txt').read_text(encoding='utf8')
    out=base.replace('__FWPAIRS__',json.dumps(result,separators=(',',':'))).replace('__FWINDEX__',str(first))
    assert '__FW' not in out
    with Path(target).open('x',encoding='utf8',newline='\n')as fp:fp.write(out)
    print(target,len(out.encode()),first+1)

if __name__=='__main__':build(sys.argv[1])
