"""Public study design and ZIP tables for Zenodo 19678966.
Download only with --fetch, never load external code. Requires requests and NumPy.
"""
import csv, io, zipfile, os, zlib, time, hashlib, sys, struct, re, json
from pathlib import Path
import requests
import numpy as np
root=Path('Macro-19678966')
api='https://zenodo.org/api/records/19678966'
def sha(b):return hashlib.sha256(b).hexdigest()
class Archive:
    def __init__(self,go=False):
        self.go=go
        self.last=0.
        self.s=requests.Session()
        self.s.trust_env=False
        meta=root/'record.json'
        if not meta.exists() and go:
            root.mkdir(parents=True,exist_ok=True)
            b=self.get(api,0,50000,0)
            assert json.loads(b)['id']==19678966
            with meta.open('xb')as f:f.write(b)
        m=json.loads(meta.read_bytes())
        assert m['id']==19678966
        self.files={e['key']:e for e in m['files']}
        assert len(self.files)==10
    def get(self,url,i,j,size):
        if not self.go:raise FileNotFoundError(url)
        hd={'Accept-Encoding':'identity'}
        if size:hd['Range']=f'bytes={i}-{j-1}'
        for m in range(3):
            time.sleep(max(0,self.last+3.25-time.monotonic()))
            self.last=time.monotonic()
            try:
                with self.s.get(url,headers=hd,timeout=(15,90),stream=True)as r:
                    if r.status_code==429:raise RuntimeError('Rate limited')
                    r.raise_for_status()
                    if size:assert r.status_code==206 and r.headers['Content-Range']==f'bytes {i}-{j-1}/{size}'
                    b=r.raw.read(j-i+1)
                    if size:assert len(b)==j-i
                    else:assert 0<len(b)<=j-i
                    return b
            except requests.RequestException as err:
                print('retry',i,type(err).__name__,flush=True)
                if m==2:raise
                time.sleep(8*2**m)
    def file(self,name):
        assert name in ('dataloading.py','README.txt','mpn.npy','dB.npy','lookUpTable_flat.npy')
        f=self.files[name]
        p=root/(name+'.txt' if name.endswith('.py') else name)
        if p.exists():b=p.read_bytes()
        else:
            assert 0<f['size']<62000000
            b=self.get(api+'/files/'+name+'/content',0,f['size'],0)
        assert len(b)==f['size'] and 'md5:'+hashlib.md5(b).hexdigest()==f['checksum']
        if not p.exists():
            with p.open('xb')as out:out.write(b)
        if name.endswith('.npy'):return np.load(io.BytesIO(b),allow_pickle=False)
        return b.decode('utf-8-sig')
    def part(self,k,i,j):
        assert k in range(1,6)
        name=f'event_mat_{k}.zip'
        size=self.files[name]['size']
        assert 0<=i<j<=size and j-i<=8*1024**2
        p=root/f'event{k}_{i}_{j}.part'
        if p.is_file():b=p.read_bytes()
        else:
            b=self.get(api+'/files/'+name+'/content',i,j,size)
            with p.open('xb')as f:f.write(b)
        assert len(b)==j-i
        return b
    def index(self,k):
        j=self.files[f'event_mat_{k}.zip']['size']
        last=self.part(k,j-24576,j)
        class Tail(io.BytesIO):
            def seek(self,w,whence=0):
                if whence==0:w-=j-len(last)
                return super().seek(w,whence)+j-len(last)
            def tell(self):
                return super().tell()+j-len(last)
        with zipfile.ZipFile(Tail(last))as z:ls=z.infolist()
        assert 0<len(ls)<100
        return ls
def main():
    if not __debug__:raise RuntimeError('enable assertions')
    s=Archive('--fetch'in sys.argv)
    if '--docs'in sys.argv:
        for f in ('README.txt','dataloading.py','mpn.npy','dB.npy'):
            print(f,s.file(f),flush=True)
    if '--index'in sys.argv:
        for k in range(1,6):
            ls=s.index(k)
            print(k,len(ls),[(v.filename,v.header_offset,v.compress_type,v.file_size,v.compress_size)for v in ls[:3]+ls[-2:]],flush=True)
if __name__=='__main__':main()
