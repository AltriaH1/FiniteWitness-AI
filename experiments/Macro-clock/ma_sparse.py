"""Read-only paired diagnostics of Zenodo 19678966. Use after ma_levels.py."""
from ma_levels import *
def array(f):
    return np.load(io.BytesIO(f),allow_pickle=False)
def stream(i,maxrows=None,block=8192):
    p=root/f'level{i:03}.npz'
    md=check_zip(p)
    assert md['indices.npy']==md['data.npy'] and md['indices.npy'][1]=='<i4'
    assert md['indptr.npy'][0][0]<15_000_000 and md['indptr.npy'][1]=='<i4'
    with zipfile.ZipFile(p)as z:
        assert array(z.read('format.npy'))==b'csr'
        n,d=array(z.read('shape.npy'))
        m=array(z.read('indptr.npy'))
        assert d==1024 and m.size==n+1 and m[0]==0 and m[-1]==md['indices.npy'][0][0]
        assert (np.diff(m)>=0).all() and np.diff(m).max()<=d
        if maxrows:n=min(n,maxrows)
        with z.open('indices.npy')as f,z.open('data.npy')as g:
            for h in (f,g):
                assert np.lib.format.read_magic(h)==(1,0)
                np.lib.format.read_array_header_1_0(h)
            for a in range(0,n,block):
                b=min(n,a+block)
                l=m[b]-m[a]
                t=np.frombuffer(g.read(4*l),'<i4')
                j=np.frombuffer(f.read(4*l),'<i4')
                assert t.size==j.size==l
                assert not l or (0<=j.min()<=j.max()<1024 and 0<t.min()<=t.max()<=499)
                idx=m[a:b+1]-m[a]
                if l:
                    bad=j[1:]<=j[:-1]
                    cuts=idx[1:-1]
                    bad[cuts[(cuts>0)&(cuts<l)]-1]=False
                    assert not bad.any()
                yield a,idx,j,t
            if n==len(m)-1:assert f.read(1)==g.read(1)==b''
def bycell(i,n=None):
    obs=np.zeros((1024,500),np.int64)
    for a,idx,j,t in stream(i,n):
        obs+=np.bincount(j*500+t,minlength=1024*500).reshape(obs.shape)
    return obs,a+len(idx)-1
def probe(i):
    t0=time.monotonic()
    obs,n=bycell(i)
    nn=obs.sum(axis=1)
    tm=obs@np.arange(500)/nn
    print('level',i,'rows',n,'avg hits',nn.sum()/n,'hits per bin',nn.min(),nn.max(),flush=True)
    print('time',np.round(np.percentile(tm,[0,25,50,75,100]),3),'ps',flush=True)
    k=0
    u=np.zeros((16,16))
    v=u.copy();w=u.copy();l0=u.copy();l1=u.copy();l2=u.copy();l3=u.copy()
    cnt=0
    for a,idx,j,t in stream(i):
        b=(len(idx)-1)//4*4
        ix=16*np.repeat(np.arange(len(idx)-1,dtype=np.int32),np.diff(idx))+j%16
        def add(w):
            return np.bincount(ix,weights=w,minlength=(len(idx)-1)*16).reshape(-1,16)[:b]
        c=add(None).astype(float);y=add(t-tm[j])
        if not b:continue
        dy=y[::2]-y[1::2];dc=c[::2]-c[1::2]
        u+=dy.T@dy;v+=c.T@c;w+=dc.T@dc
        l0+=dc.T@dy
        l1+=dy[::2].T@dy[1::2]
        l2+=y.T@y
        l3+=c.sum(axis=0)[None,:]
        cnt+=b
    a,b=np.indices(u.shape)
    kind=np.where(a==b,0,np.where(a%8==b%8,1,np.where((a%8)//4==(b%8)//4,2,3)))
    for k in (1,2,3):
        sel=kind==k
        print(k,'pairs',round(v[sel].sum()/2),'D T',round(u[sel].sum()/v[sel].sum(),4),'raw',round(l2[sel].sum()/v[sel].sum(),4),'lag',round(2*l1[sel].sum()/v[sel].sum(),4),'count ppm',round(w[sel].sum()/v[sel].sum()*1e6,2),'CT',round(l0[sel].sum()/v[sel].sum(),4))
    fold=lambda m:m.reshape(2,8,2,8).sum(axis=(0,2))
    print(np.round(fold(u)/np.maximum(fold(v),1),2))
    print('total var',round(u.sum()/cnt,3),'diag',round(np.trace(u)/cnt,3),'count Fano',round(w.sum()/nn.sum(),6),'seconds',round(time.monotonic()-t0,1),flush=True)
if __name__=='__main__':
    for i in sys.argv[1:]:probe(int(i))
