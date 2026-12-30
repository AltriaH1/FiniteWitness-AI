"""Create two independently scrambled correspondence tasks from later shots.
Run this only after the rule and thresholds have been fixed. Uses system
randomness for arbitrary labels. For reproduction Path-keys.csv from the
original run can be placed next to this file instead of redrawing labels.
"""
from ma_field import TEST,L,base,raw,field,np
from pathlib import Path
import sys,random,hashlib,csv
from ma_rule import export
def cases(i,sub):
    if sub not in ('temporal','all'):raise ValueError(sub)
    return base/'puzzle'/f'{sub}-{i:03}.npy'
def dig(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def store(p,z):
    if p.exists():assert np.array_equal(np.load(p,allow_pickle=False),z)
    else:
        with p.open('xb')as f:np.save(f,z,allow_pickle=False)
def shuffle(replay):
    if replay:
        d={}
        with open('Path-keys.csv',encoding='ascii')as fh:
            for r in csv.DictReader(fh):
                t=int(r['level']),int(r['size'])
                g=d.setdefault(t,[])
                assert int(r['observed'])==len(g)
                g.append(int(r['true']))
        assert len(d)==2*len(TEST)
    keys=[];digests=[]
    for i in TEST:
        def draw(n):
            if replay:k=d[(i,n)]
            else:k=random.SystemRandom().sample(range(n),n)
            assert sorted(k)==list(range(n))
            keys.extend([i,n,q,v]for q,v in enumerate(k))
            return np.array(k,dtype=int)
        p=draw(128);q=draw(1024)
        m,f=field(raw(i,100000,60000))
        # Reduction is permutation-equivariant. Discard individual time
        # marginals and counts. Only the ten complex timing components,
        # frequencies and one global or eight spatial means go to the rule.
        z=m[2:2+len(L)]
        mu=m[1].real.mean(0)
        a=cases(i,'temporal');b=cases(i,'all')
        store(a,np.r_[f,mu,z[:,p,:].ravel()])
        store(b,np.r_[f,mu.mean(),z.reshape(len(f),-1)[:,q].ravel()])
        digests.extend([[a.name,dig(a)],[b.name,dig(b)]])
        print('prepared',i,flush=True)
    export('Path-keys.csv','level size observed true',keys,True)
    digests.append(['Path-keys.csv',dig(Path('Path-keys.csv'))])
    export('Path-folds.csv','file sha256',digests,True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    (base/'puzzle').mkdir(exist_ok=True)
    shuffle(Path('Path-keys.csv').exists())
