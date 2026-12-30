"""Path prediction rules. No interface to the withheld correspondence keys.
Only the level 124 training field enters the template. Searching aliases and
choosing thresholds used development observations, as explained in Paths.md.
"""
from ma_decode import (np, L, TEST, base, inputs, getf, feature, freqpar,
                       index, fitfield, tr, centered, linear_sum_assignment)
from pathlib import Path
import io,csv,sys
from hashlib import sha256
def export(name,header,rows,save):
    buf=io.StringIO()
    w=csv.writer(buf,lineterminator='\n')
    w.writerow(header.split())
    for row in rows:
        w.writerow(['%.12g'%z if isinstance(z,(float,np.floating))else str(z) for z in row])
    b=buf.getvalue().encode('ascii')
    p=Path(name)
    if p.exists():assert p.read_bytes()==b
    elif save:
        with p.open('xb')as fp:fp.write(b)
    print(p.name,sha256(b).hexdigest())

def emit_templates(save):
    w,a,c,z,t=tr()
    m,f=inputs(124)
    rows=[]
    for j in range(7):
        rows.append([j,2**j,w[j],16*w[j],16*(w[j]-w[:j].sum())])
    export('Path-times.csv','bit binary_weight turns conditional_ns conditional_gap_ns',rows,save)
    amp=[]
    for j,name in enumerate(L):
        for g in range(8):
            amp.append([name,f[j],g+1,a[j,g].real,a[j,g].imag,c[j,g].real,c[j,g].imag,
                        z[j].mean().real,z[j].mean().imag,t[:,g].mean()])
    export('Path-coeffs.csv','line frequency channel gain_re gain_im intercept_re intercept_im common_re common_im center_ps',amp,save)
def trained():
    a=np.loadtxt('Path-times.csv',delimiter=',',skiprows=1)
    with open('Path-coeffs.csv','rt',encoding='ascii')as g:
        r=list(csv.DictReader(g))
    assert len(a)==7 and len(r)==80
    assert [(e['line'],int(e['channel'])) for e in r]==[(k,j+1)for k in L for j in range(8)]
    def cc(name):return np.array([complex(float(e[name+'_re']),float(e[name+'_im']))for e in r]).reshape(len(L),8)
    return a[:,2],cc('gain'),cc('common')[:,0],np.array([float(e['center_ps'])for e in r[:8]])

def predict128(data,f,means,T,alpha=1.,twist=None):
    # The phase reference and eight means are invariant under the unknown permutation.
    assert data.shape==(len(L),128,8)and means.shape==(8,)
    w,a,ref,trmean=T
    _,r=freqpar(f)
    corr=data.mean((1,2))/ref
    A=index(r[:,None]*(means-trmean)[None,:]*alpha/16000)*a*(corr/abs(corr))[:,None]
    z=feature(w if twist is None else w+twist,f)
    return centered(z*A[:,None,:]),centered(data)
def arrays(x):
    return x.transpose(1,0,2).reshape(128,-1)
def predict1024(data,f,tm,T):
    # This branch has no spatial labels. Its only mean-time input is a scalar.
    w,a,ref,trmean=T
    assert data.shape==(len(L),1024) and np.ndim(tm)==0
    _,r=freqpar(f)
    corr=data.mean(1)/ref
    basea=(corr/abs(corr))*index(r*(tm-trmean.mean())/16000)
    A=(feature(w,f)*a[:,None,:]*basea[:,None,None]).reshape(len(L),1024)
    return (A-A.mean(1,keepdims=True)).T,(data-data.mean(1,keepdims=True)).T

def assign(X,Y):
    # Rows = observed positions in scrambled order. Columns = template labels.
    C=(abs(X)**2).sum(1)[None,:]-2*(Y@X.conj().T).real
    j=C.argmin(1)
    i,label=linear_sum_assignment(C)
    assert np.array_equal(i,np.arange(len(X)))
    return j,label
def control(i,X,Y):
    # Destroy phase alignment but preserve every observed modulus.
    rng=np.random.Generator(np.random.PCG64(81300+i))
    return assign(X,Y*index(rng.random(Y.shape)))[1]
def solve128(i,data,f,tm,T):
    x,y=predict128(data,f,tm,T)
    X,Y=arrays(x),arrays(y)
    raw,labels=assign(X,Y)
    return np.stack([raw,labels,control(i,X,Y),assign(arrays(x[:6]),arrays(y[:6]))[1]])
def solve1024(data,f,tm,T):
    return np.stack(assign(*predict1024(data,f,tm,T)))
def results(i,t,f,m,d):
    p=solve128(i,t,f,m,d)
    q=solve1024(t.reshape(len(L),-1),f,m.mean(),d)
    return list(map(int,(p==np.arange(128)).sum(1)))+list(map(int,(q==np.arange(1024)).sum(1)))
def dev(save):
    D=trained(); rows=[]
    for i in (*TEST,124):
        m,f=inputs(i)
        v,t=getf(m)
        row=[i,*results(i,v,f,t.mean(0),D)]
        print(row,flush=True);rows.append(row)
    export('Path-development.csv','level near128 match128 phase_control harmonics_only near1024 match1024',rows,save)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    if '--fit'in sys.argv:emit_templates('--save'in sys.argv)
    if '--dev'in sys.argv:dev('--save'in sys.argv)
