"""Fetch the three explicitly named CC BY 4.0 archives from Zenodo.
Uses the Python standard library. Will not replace existing files.
Reference: Morvan et al., doi:10.5281/zenodo.11663206.
"""
import hashlib
from pathlib import Path
import sys
import urllib.request
from prism_check import FILES


def run(folder):
    folder.mkdir(exist_ok=True,parents=True)
    for base,h in FILES.values():
        file=folder/(base+'.tar.gz')
        if file.exists():
            if hashlib.sha256(file.read_bytes()).hexdigest()!=h:raise ValueError(file)
        else:
            u='https://zenodo.org/api/records/11663206/files/'+file.name+'/content'
            print('retrieving',file.name,flush=True)
            with urllib.request.urlopen(u,timeout=180) as r:
                b=r.read(60_000_001)
            if hashlib.sha256(b).hexdigest()!=h:raise ValueError(file)
            with open(file,'xb') as out:out.write(b)
        print('verified',file.name,flush=True)


if __name__=='__main__':
    if len(sys.argv)!=3 or sys.argv[1]!='--fetch':
        raise SystemExit('python prism_fetch.py --fetch ARCHIVE_DIRECTORY')
    run(Path(sys.argv[2]))
