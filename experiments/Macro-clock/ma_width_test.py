"""A signed time-derivative test. Uses the published path delays.
Run python ma_width_test.py dev, then python ma_width_test.py test.
No model fit, data-dependent rejection or clipped denominator.
The transfer step uses only levels 35,45,...,115. Check definitions
in Width-protocol.md. The old development fields are not needed for test.
"""
from ma_width import reduced,regress,trained,freqpar,TAU,np,L,base,sys,raw
from ma_field import field
from ma_check import matrix
from ma_rule import export
from ma_levels import Archive,read
DEV=tuple(range(30,121,10))
NEW=tuple(range(35,116,10))
OFF=(0,-14,14)
SEL=[1,3,6,7,8]
def data(i):
    ar=Archive()
    t,h=read(ar,i)
    meta=dict(npz_size=str(t.stat().st_size),sha256=h)
    M=matrix(i,meta).reshape(100000,128,8)
    _,f=field(M)
    T=trained()
    allrows=[]
    for k in OFF:
        D=reduced(M,f+k/100000)
        a,b,y,n=regress(D,f,T)
        om=freqpar(f)[1]*TAU/16000
        x=a.real*om**2
        z=b.imag*om
        u=y.imag*om
        allrows.append([x[SEL],z[SEL],u[SEL]])
        for j,s in enumerate(L):
            yield [i,k,s,f[j],om[j],a[j].real,b[j].real,b[j].imag,y[j].imag,n[j].real,x[j],z[j],u[j]]
    v=np.array(allrows)
    print(i,'on',np.round(v[0].sum(1),4),'off',np.round(v[1:,1].sum(1),4),flush=True)
    yield np.array(allrows),[i,t.stat().st_size,h]

def summary(arr):
    # arr: level x {0,-14,+14} x {den,num,same} x line
    a=arr[:,0]
    den,num,same=a.sum(0)
    A,B,C=den.sum(),num.sum(),same.sum()
    U=a.sum(2)
    bad=arr[:,1:,1].sum((0,2))
    byline=num/den
    print('pooled',A,B,C,'ratio',B/A,C/A)
    print('offset leakage / on prediction',bad/A)
    print('individual lines',byline,'all denominators',den)
    print('individual levels',U[:,1]/U[:,0])
    print('leave one level out',(B-U[:,1])/(A-U[:,0]))
    print('leave one line out',(B-num)/(A-den))
    ok=(A>0 and .6*A<=B<=1.4*A and max(abs(bad))<.25*A and
         sum((U[:,0]>0)&(U[:,1]>0))>=7)
    agree=(den>0)&(byline>=.35)&(byline<=1.65)
    composite=bool(np.all(den>0) and np.count_nonzero(agree)>=4)
    stable=bool(A>0 and abs(B-C)<.25*A and
                np.all(A>U[:,0])and np.all(B>U[:,1])and np.all(A>den)and np.all(B>num))
    print('primary',bool(ok),'line check',composite,'stability',stable)
    return ok,composite,stable
def run(name):
    lev={'dev':DEV,'test':NEW}[name]
    rows=[];ans=[];inputs=[]
    for i in lev:
        r=list(data(i))
        v,info=r.pop()
        assert len(r)==30
        rows.extend(r)
        ans.append(v)
        inputs.append(info)
    summary(np.stack(ans))
    export('Width-'+name+'-inputs.csv','level npz_size sha256',inputs,'--save'in sys.argv)
    export('Width-'+name+'.csv','level offset mode frequency omega phase_power cross_real cross_imag same_imag auto den num num_same',rows,'--save'in sys.argv)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    run(sys.argv[1])
