"""Read one named member at a time via verified ranges. Never execute data.
Use --fetch to access the public archive. Outputs (if --save) stay local.
"""
from ma_archive import *
import shutil

def member(a,i):
    d=a.file('dB.npy')
    assert len(d)==125 and i in range(125)
    v=f'event_mat_{d[i]}dB_1.npz'
    k,q=[(k,h)for k in range(1,6)for h in a.index(k)if h.filename==v][0]
    assert q.compress_type==8 and q.flag_bits==8 and 0<q.file_size<550000000 and 0<q.compress_size<q.file_size
    return k,q
def read(a,i,keep=False):
    k,q=member(a,i)
    t=root/f'level{i:03}.npz'
    if t.exists():
        h=hashlib.sha256();crc=0
        with t.open('rb') as fp:
            for b in iter(lambda:fp.read(4*1024**2),b''):
                h.update(b);crc=zlib.crc32(b,crc)
        assert t.stat().st_size==q.file_size and crc==q.CRC
        return t,h.hexdigest()
    if not keep:raise FileNotFoundError(t)
    assert shutil.disk_usage(root).free>8*1024**3
    pos=q.header_offset;step=8*1024**2
    decomp=zlib.decompressobj(-15)
    h=hashlib.sha256();crc=0
    import tempfile
    with tempfile.NamedTemporaryFile(dir=root,delete=False,prefix='incomplete-',suffix='.tmp')as tf:
        stop=pos+q.compress_size+30+len(q.filename)+128
        while pos<stop:
            lim=min(pos+step,stop)
            buf=a.part(k,pos,lim)
            if pos==q.header_offset:
                assert buf[:4]==b'PK\x03\x04'
                flag,method=struct.unpack_from('<HH',buf,6)
                nf,ne=struct.unpack_from('<HH',buf,26)
                assert (flag,method)==(8,8) and buf[30:30+nf]==q.filename.encode('ascii') and ne<100
                buf=buf[30+nf+ne:]
            while buf:
                out=decomp.decompress(buf,8*1024**2)
                tf.write(out);assert tf.tell()<=q.file_size
                h.update(out);crc=zlib.crc32(out,crc)
                if decomp.eof:break
                buf=decomp.unconsumed_tail
            pos=lim
            if not (pos-q.header_offset)%(step*12):print('level',i,pos-q.header_offset,q.compress_size,flush=True)
        assert decomp.eof and tf.tell()==q.file_size and crc==q.CRC
        dr=decomp.unused_data
        assert dr[:4]==b'PK\x07\x08' and struct.unpack_from('<III',dr,4)==(q.CRC,q.compress_size,q.file_size)
    tmp=Path(tf.name).resolve()
    assert tmp.parent==root.resolve() and tmp.name.startswith('incomplete-')and not t.exists()
    tmp.rename(t)
    return t,h.hexdigest()
def check_zip(t):
    with zipfile.ZipFile(t)as z:
        assert len(z.infolist())<=7
        md={}
        for f in z.infolist():
            assert f.filename in ('indices.npy','indptr.npy','format.npy','shape.npy','data.npy','_is_array.npy','row.npy','col.npy')
            assert 0<f.file_size<1500*1024**2 and f.filename not in md and f.compress_type in (0,8)
            with z.open(f)as src:
                maj,minr=np.lib.format.read_magic(src)
                assert maj==1 and minr==0
                sh,order,ty=np.lib.format.read_array_header_1_0(src)
                assert not order and ty.kind in 'Sbiuf' and len(sh)<=1 and ty.itemsize<=16
                assert (sh[0] if sh else 1)*ty.itemsize+src.tell()==f.file_size
                md[f.filename]=(sh,ty.str)
        return md
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    a=Archive('--fetch'in sys.argv)
    for i in [int(s)for s in sys.argv[1:]if s.isdigit()]:
        t,h=read(a,i,'--save'in sys.argv)
        print('done',i,t.stat().st_size,h,check_zip(t),flush=True)
    if '--lut'in sys.argv:
        u=a.file('lookUpTable_flat.npy')
        print(u.shape,u.dtype,sha((root/'lookUpTable_flat.npy').read_bytes()),np.nanmin(u),np.nanmax(u),np.isnan(u).sum())
if __name__=='__main__':main()
