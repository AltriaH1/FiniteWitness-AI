"""Bounded prefix replay for Photon-five.md. No outcome analysis.
Needs the validated development inputs of sn_sample.py and sn_extend.py.
Use --fetch to request missing suffixes from Zenodo at the existing cadence.
Use --save to write the full integrity manifest. Never use provisional rows
for analysis. All data remain credited to the team of Zenodo 10600595.
"""
import sys, csv, io, struct, time, zlib, hashlib, contextlib, shutil
from pathlib import Path
import numpy as np
from sn_sample import Store, names, labels
from datetime import datetime

targets = (10240000,10944512)
thin = 'e068aa9ad813d9a0667642cf74ce2b79f8e436ac3189cd9faa878acfcf72adaf'
out = Path('Five-prefixes.csv')
def sha(b): return hashlib.sha256(b).hexdigest()
def rows(file):
    with Path(file).open(encoding='ascii',newline='') as f:
        r=list(csv.DictReader(f))
    assert len(r)==1096
    return r

def blocks(fetch=False,verify=True):
    if not __debug__: raise RuntimeError('Enable assertions')
    assert sha(Path('Thin-prefixes.csv').read_bytes())==thin
    p=rows('Order-prefixes.csv')
    q=rows('Thin-prefixes.csv')
    public=rows(out) if verify else None
    st=Store(fetch)
    lab=labels(st)
    for k in range(1,11):
        idx=st.names(k)
        for j in range(max(4,(k-1)*110),110*k):
            tag=int(lab[j])
            info=idx[names(j)]
            a=info.header_offset
            s=info.compress_size
            old,mid=p[j-4],q[j-4]
            ts=datetime(*info.date_time).isoformat()
            assert info.file_size==120000128 and info.compress_type==8
            for x in (old,mid):
                assert [int(x[i]) for i in ('id','label','zip','start')]==[j,tag,k,a]
            assert mid['member_time']==ts
            u,v=int(old['size']),int(mid['size'])
            assert 0<u<v<targets[0]<targets[-1]<s
            b=st.part(k,a,a+u)
            assert sha(b)==old['sha256']
            b+=st.part(k,a+u,a+v)
            assert sha(b)==mid['sha256']
            assert b[:4]==b'PK\x03\x04'
            flag,meth=struct.unpack_from('<HH',b,6)
            crc,compressed,uncompressed,nf,ne=struct.unpack_from('<IIIHH',b,14)
            assert (flag,meth,crc,compressed,uncompressed)==(0,8,info.CRC,s,info.file_size)
            assert b[30:30+nf]==names(j).encode('ascii')
            need=128+208*30000*4
            for t in targets:
                with contextlib.redirect_stdout(io.StringIO()):
                    b+=st.part(k,a+len(b),a+t)
                assert len(b)==t
                gz=zlib.decompressobj(-15)
                raw=gz.decompress(b[30+nf+ne:],need)
                if len(raw)>=need:break
            assert len(raw)==need and not gz.eof
            assert raw[:10]==b'\x93NUMPY\x01\x00v\x00'
            assert raw[10:128].strip()==b"{'descr': '<i4', 'fortran_order': False, 'shape': (30000000,), }"
            arr=np.frombuffer(raw,offset=128,dtype='<i4').reshape(208,30000)[80:208]
            d=dict(id=j,label=tag,zip=k,start=a,size=t,sha256=sha(b),member_time=ts,
                   input_sha256=sha(memoryview(arr).cast('B')))
            if verify:assert {k:str(x)for k,x in d.items()}==public[j-4]
            yield j,tag,arr,d

def acquire(fetch=False,write=False):
    if fetch and shutil.disk_usage('.').free<10*1024**3:
        raise OSError('Insufficient free space')
    log=[];start=time.monotonic()
    for j,tag,arr,r in blocks(fetch,False):
        assert arr.shape==(128,30000) and j==4+len(log)
        log.append(r)
        if (j-3)%16==0 or j in (4,1099):
            print('validated',len(log),'of 1096, seconds',round(time.monotonic()-start,1),flush=True)
    assert len(log)==1096
    text=io.StringIO()
    w=csv.DictWriter(text,fieldnames=list(log[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(log)
    buf=text.getvalue().encode('ascii')
    if out.exists():assert out.read_bytes()==buf
    elif write:
        with out.open('xb')as dst:dst.write(buf)
    print('complete, SHA256',sha(buf),'compressed bytes',sum(r['size'] for r in log),flush=True)
if __name__=='__main__':acquire('--fetch'in sys.argv,'--save'in sys.argv)
