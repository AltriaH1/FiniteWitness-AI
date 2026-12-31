"""Verify the 24 named test archives. With --fetch, retrieve missing files
from the public HEASARC daily directories. No implicit network transfers or
overwriting. Run in this experiment directory alongside both file manifests.
"""
import csv
import hashlib
from pathlib import Path
import sys
import urllib.request


def inventory():
    dates={'A':('2022/07/01','n5_220701'),'B':('2025/07/01','nb_250701'),
           'C':('2023/04/01','n2_230401')}
    seen=set()
    for table in ['Fermi-inputs.csv','Fermi-parity-files.csv']:
        with open(table,encoding='ascii') as f:
            for row in csv.DictReader(f):
                key=row.get('test','C')
                hour=int(row['hour'])
                name=row['file']
                assert hour in range(0,24,3) and (key,hour) not in seen
                seen.add((key,hour))
                day,part=dates[key]
                assert name=='glg_tte_%s_%02dz_v00.fit.gz'%(part,hour)
                url='https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/daily/'+day+'/current/'+name
                yield url,name,row['sha256']
    assert len(seen)==24


def run(dest,fetch):
    inputs=list(inventory())
    if fetch:dest.mkdir(exist_ok=True,parents=True)
    for url,name,digest in inputs:
        file=dest/name
        if file.exists():
            raw=file.read_bytes()
        elif not fetch:
            raise FileNotFoundError(str(file)+' missing. Use --fetch to download the originals.')
        else:
            print('retrieving',name,flush=True)
            with urllib.request.urlopen(url,timeout=180) as r:
                assert r.status==200
                raw=r.read(100_000_001)
            if len(raw)>100_000_000 or hashlib.sha256(raw).hexdigest()!=digest:
                raise ValueError(name+' differs from the tested file')
            with open(file,'xb') as f:f.write(raw)
        if hashlib.sha256(raw).hexdigest()!=digest:
            raise ValueError(name+' hash mismatch')
        print('OK',name,len(raw),flush=True)
    print('verified all 24 compressed files')


if __name__=='__main__':
    if not __debug__ or len(sys.argv) not in (2,3) or (len(sys.argv)>2 and sys.argv[2]!='--fetch'):
        raise SystemExit('python fermi_files.py INPUT_DIRECTORY [--fetch]')
    run(Path(sys.argv[1]),'--fetch' in sys.argv)
