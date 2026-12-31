"""Fetch the two original CC0 items from LUH, DOI 10.25835/b77m3ufp."""
from pathlib import Path
import hashlib
import urllib.request
import sys
from odd_check import FILES

SITE='https://data.uni-hannover.de/dataset/1542ae0f-ca27-49cf-8fcd-e00ba8182d2e/resource/'
URLS={'ccd_image_evaluation_results.csv':'54cc76e7-43ae-466c-bcf5-4b63f7ead456/download/ccd_image_evaluation_results.csv',
      'extended_data_figure_5.csv':'9842545f-c41a-4e02-9876-5c1777aab115/download/ext_dat_fig_5.csv'}


def fetch(path):
    path.mkdir(parents=True,exist_ok=True)
    for f,url in URLS.items():
        dst=path/f
        if dst.exists():raw=dst.read_bytes()
        else:
            with urllib.request.urlopen(SITE+url,timeout=65) as response:
                raw=response.read(2_000_000)
        if hashlib.sha256(raw).hexdigest()!=FILES[f]:raise ValueError('Digest mismatch '+f)
        if not dst.exists():
            with dst.open('xb') as out:out.write(raw)
        print(f,'verified',len(raw))


if __name__=='__main__':
    if len(sys.argv)!=3 or sys.argv[1]!='--fetch':
        raise SystemExit('Usage: python odd_fetch.py --fetch LUH')
    fetch(Path(sys.argv[2]))
