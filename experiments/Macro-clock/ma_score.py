"""Open correspondence labels only AFTER saving and fixing the predictions."""
from ma_guess import problem
from ma_rule import (np,L,TEST,export,trained,predict128)
import sys
def scores(save=False):
    d=trained()
    K=np.loadtxt('Path-keys.csv',delimiter=',',skiprows=1,dtype=int)
    N={n:np.loadtxt(f'Path-guess{n}.csv',delimiter=',',skiprows=1,dtype=int)for n in (128,1024)}
    rows=[];powers=[];modes=[]
    for i in TEST:
        counts=[];truth={}
        for n in (128,1024):
            g=N[n][N[n][:,0]==i]
            key=K[(K[:,0]==i)&(K[:,1]==n)]
            assert np.array_equal(g[:,1],np.arange(n)) and np.array_equal(key[:,2],g[:,1])
            y=truth[n]=key[:,3]
            assert np.array_equal(np.sort(y),np.arange(n))
            for col in g[:,3:].T:assert np.array_equal(np.sort(col),np.arange(n))
            counts.extend((g[:,2:]==y[:,None]).sum(0).tolist())
        z,f,t=problem(i,128)
        z=z[:,np.argsort(truth[128]),:]
        flat,ff,tm=problem(i,1024)
        assert np.array_equal(f,ff)and abs(tm-t.mean())<1.e-10
        assert np.array_equal(flat[:,np.argsort(truth[1024])],z.reshape(len(f),-1))
        x,y=predict128(z,f,t,d)
        def dist(u):return float((abs(u)**2).sum())
        E=dist(y)
        P=dist(x)
        miss=dist(x-y)
        first=lambda u:dist(u[[1,3]])
        drift=[first(predict128(z,f,t,d,alpha=r)[0]-y) for r in (-1,0,1,2)]
        # Whole-turn alternatives keep all of the first six tones exactly.
        W=[dist(predict128(z,f,t,d,twist=a*h)[0]-y)for a in np.eye(7)for h in (-1,1)]
        gain=1-miss/E
        rows.append([i,*counts,gain,miss/P])
        powers.append([i,E,P,miss,*drift,*W])
        for j,h in enumerate(L):
            u=x[j];v=y[j]
            proj=np.vdot(u,v)/np.vdot(u,u).real
            modes.append([i,h,f[j],dist(v),dist(u),dist(v-u),proj.real,proj.imag])
        print(i,*counts,'gain %.5f'%gain)
    r=np.array(rows)
    hi=r[r[:,0]>=80]
    ok=(hi[:,2]>=122).sum()>=4 and hi[:,2].sum()>=608 and r[:,3].max()<=8
    h=r[r[:,0]>=110]
    more=bool((h[:,6]>=360).all())
    A=np.array(powers)
    drift=A[(r[:,0]>=20)&(r[:,0]<=60),4:8].sum(0)
    H=A[r[:,0]>=80]
    diffs=H[:,8:].sum(0)-H[:,3].sum()
    transfer=drift[2]<np.min(drift[[0,1,3]])
    slips=np.min(diffs)>0
    export('Path-recovery.csv','level near128 match128 phase_control harmonics_only near1024 match1024 variance_gain rel_mse',rows,save)
    export('Path-powers.csv','level Y2 X2 loss neg zero pos twice '+' '.join(a+str(i)for i in range(7)for a in ('minus','plus')),powers,save)
    export('Path-modes.csv','level name frequency Y2 X2 loss ratio_real ratio_imag',modes,save)
    print('primary',bool(ok),'temporal',int(hi[:,2].sum()),'of 640','scrambled max',int(r[:,3].max()))
    print('secondary 1024',more,'shift',bool(transfer),np.round(drift,3),'cycles',bool(slips),np.round(diffs,3))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    scores('--save'in sys.argv)
