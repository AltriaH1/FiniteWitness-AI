"""Development-only information-flow and identity checks."""
from tw_hide import *
from tw_hide_score import scores
from tw_source import PIN


def check(src):
    count=0
    for f in src.select(DEV):
        x,c=src.training(f)
        assert np.array_equal(observed(src,f)[1],c)
    for d in DEV:
        f=src.select((d,))[0]
        x,c=src.training(f)
        for mode in TASKS:
            for phase in range(TASKS[mode]):
                t,b=views(mode,phase,d,x,c)
                assert np.array_equal(t,hidden_grid(mode,phase,d))
                if mode.startswith('gap'):
                    r=(int(mode[3])+1)//2
                    for j in [0,len(t)//2,len(t)-1]:
                        # Delete absolutely everything outside the allowed band.
                        v=np.abs(c-t[j]).max(1)
                        allowed=(v>=r)&(v<=r+1)
                        for u in (x,shuffled(x,c)):
                            arr=annuli(u[allowed],c[allowed],d,r)
                            o=summaries(arr[0][j:j+1],arr[1],arr[2][j:j+1],arr[3][j:j+1])
                            for k in range(3):
                                key=3 if k==2 and u is not x else k
                                assert np.allclose(b[key][j],o[k][0],atol=2e-6,rtol=2e-6)
                            count+=1
                else:
                    # Replace the original file by just unmasked rows in reverse order.
                    a,e=project(x,c,t,d)
                    _,z=views(mode,phase,d,a[::-1],e[::-1])
                    assert all(np.array_equal(v,w)for v,w in zip(b,z))
                    count+=1
                y=references(c,t,d)
                log=np.tile((y.astype(int)*2-1)[:,None],(1,4))
                assert scores(y,log)['all_right']==1
                if y.any() and not y.all():
                    assert scores(y,log)['joint']==1
    print('withholding checks',count,'on development files')


if __name__=='__main__':
    check(Source(sys.argv[1]))
