"""Integer prediction from 23 post-rise voltage means.
Input preparation via sn_reset.py. For timing stress tests reread
the compressed prefix members. No classification uses a label, an
absolute time or an earlier voltage at test time at nominal alignment.
"""
import numpy as np, sys
from sn_five_score import table,write
from sn_clock import pack,stream
from sn_reset import data,PRE,ND,U

W=np.array([394633,64494,72204,430614,147873,-1244970,-1241094,-1076511,
            -521802,173634,494928,745639,718701,752577,601278,632355,
            420996,200151,130371,-20430,-407151,-616815,-851675],dtype=np.int64)
assert len(W)==23 and W.sum()==0 and np.arange(23)@W==0
SZ=500
def score(w):
    assert w.shape[-1]==23
    assert int(abs(w).max())*int(abs(W).sum())<2**61
    return -(w@W)

def coeffs():
    a,b,v,r=data('64')
    k=a[:,3]
    c=v-r
    F=[(z,z+5)for z in range(2,116,5)]
    t=np.array([(x+y)/2 for x,y in F])
    f=np.median(c[k>=7],axis=0)
    w0=lambda j:np.array([f[x+PRE+j:y+PRE+j].mean()for x,y in F])
    slope=(w0(1)-w0(-1))/2
    X=np.array([np.ones(23),t,w0(0),slope,t*slope,w0(1)+w0(-1)-2*w0(0)]).T
    def direction(v):
        Y=v[:,PRE+2:PRE+117].reshape(len(a),23,5).mean(axis=2)
        d=Y[k==3].mean(axis=0)-Y[k>=7].mean(axis=0)
        d=d-X@np.linalg.lstsq(X,d,rcond=None)[0]
        return d/np.linalg.norm(d)
    s=direction(v)+direction(c)
    s/=np.linalg.norm(s)
    A=np.rint(1000000*s).astype(np.int64)
    y=-A[:-2].sum()
    z=-np.arange(21)@A[:-2]
    A[-1]=z-21*y
    A[-2]=y-A[-1]
    T=3*A
    T[[0,11,22]]+=np.array([-20000,40000,-20000])
    assert np.array_equal(T,W)
    print('integer filter regenerated, dot products before threshold',X.T@A/1000000)

def stress(which,a,table1,save):
    if which=='64':
        seq=stream('64')
        lo=8
    else:
        from sn_five_fetch import blocks
        seq=((j,l,w)for j,l,w,_ in blocks())
        lo=80
    pos=0
    allscores=[]
    for j,l,w in seq:
        while pos<len(a) and a[pos,0]==j:
            r=a[pos]
            idx=np.r_[r[2],r[8:]]-lo
            h=table1[pos,:,3]+r[6]-r[4]
            assert h[0]==r[6]
            z=200+h[:,None]+np.arange(-24,23*SZ+24)[None,:]
            assert z.min()>=0 and z.max()<30000
            x=w[idx[:,None],z].astype(np.int64)
            assert abs(x).max()<10**7
            prefix=np.column_stack((np.zeros(len(x),np.int64),np.cumsum(x,axis=1)))
            edge=np.arange(0,24*SZ,SZ)[None,:]+np.arange(49)[:,None]
            A=np.diff(prefix[:,edge],axis=2)
            S=score(A)
            allscores.append(S)
            pos+=1
    assert pos==len(a)
    values=np.stack(allscores).reshape(-1,49)
    if save:
        pack('Echo-'+which+'-shift.csv.gz',' '.join('v'+str(z)for z in range(49)),values)
    return values

def run(which,save,raw):
    a=table('Reset-'+which+'-pairs.csv.gz')
    table1=table('Reset-'+which+'-meta.csv.gz').reshape(len(a),1+ND,-1)
    H=stress(which,a,table1,save)if raw else table('Echo-'+which+'-shift.csv.gz')
    J=H.reshape(len(a),1+ND,49)
    X=table('Reset-'+which+'-bins.csv.gz')
    X=X[:,PRE+2:PRE+117].reshape(len(X),23,5).sum(axis=2)
    assert np.array_equal(H[:,24],score(X))
    idx=J[:,0,24]
    rawlo,rawhi=J[:,0].min(axis=1),J[:,0].max(axis=1)
    # Independent registration error for all six cutouts, attenuation
    # in [0,1], and arbitrary convex weights on the five template rows.
    tarlo=rawlo-np.maximum(0,J[:,1:].max(axis=(1,2)))
    tarhi=rawhi-np.minimum(0,J[:,1:].min(axis=(1,2)))
    med=idx-np.median(J[:,1:,24],axis=1).astype(np.int64)
    k=a[:,3]
    out=[]
    for g in ['all','first','last','high','low',*range(1,11)]:
        m={'all':np.ones(len(a),bool),'first':a[:,0]<552,'last':a[:,0]>=552,
           'high':a[:,1]>=6,'low':a[:,1]<6}.get(g,a[:,1]==g)
        for z in [*range(2,9),34,78]:
            u=m&(np.isin(k,[3,4]if z==34 else [7,8]) if z>8 else k==z)
            t=[g,z,int(u.sum()),*(int((v[u]>0).sum()) for v in [idx,med,rawlo,rawhi,tarlo,tarhi]),
               int(np.min(idx[u]))if u.any()else '',int(np.max(idx[u]))if u.any()else '',
               int(np.min(tarlo[u]))if u.any()else '',int(np.max(tarhi[u]))if u.any()else '']
            if g=='all':print(*t)
            out.append(t)
    write('Echo-'+which+'-table.csv','group delay count positive subtract_positive shift_low_positive shift_high_positive worst_low_positive worst_high_positive min max minimum_bound maximum_bound',out,save)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    coeffs()
    run(sys.argv[1],'--save'in sys.argv,'--raw'in sys.argv)
