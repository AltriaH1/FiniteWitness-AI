"""Independent check of the frozen clock reconstruction and derived tables.

Only Python 3.10+ (standard library). Keep the original LF file endings.
Run next to Time-puzzles.zip and the public tables. This re-evaluates the
frozen fits. It does not rerun the branch search or read the raw photons.
"""
import ast, cmath, csv, hashlib, io, math, statistics, struct, zipfile
from pathlib import Path

LEVELS = list(range(35, 116, 10))
COUNT = 128
PERIOD = 40e9 / 3186579           # ns per recorded row (scale assumption)
LOCK = """44a5efcd45b6c861114158f3a7f34ad121a6f3ea18852e4e5df3cbaa4384999c  Time-sealed.csv
492a5bd29f64fffb33440777625324e1fa0a924311b07c0fc0f8c0706f6f7687  Time-free-cases.csv
07863402adf6ae848d52280f6a6e3755d1a9addfe64658080be619458644958b  Time-free-timing.csv
2a84a8452f581649ff5e33e621ad422c3483b05455e1f3b7c2133edf3df5d5e6  Time-free-guesses.csv
1f385c63d16d60ec3bfc7ca581b80ee6b2adf31963e9b15843c2cb5390403af7  Time-fixed-cases.csv
6077f7e35fb220a03cd75ba2fb79828d6a5049ffbbb016387b3c9788fb2d6da1  Time-fixed-timing.csv
2ffd437db8493719da98fc7533b937bf29be1b98ef6748d24cd5ef1ecb86fb04  Time-fixed-guesses.csv
a2ceec13050cec001c00a9467d3d1a94655875b60c4e9f7780a7c5826a323282  Time-answers.csv
77977e1fd023ff3dc6f8980e16758606da46050d818d4348ad2491b641be0ca6  Time-puzzles.zip"""
def sha(b):
    return hashlib.sha256(b).hexdigest()

def read(n):
    with Path(n + '.csv').open('r', encoding='ascii', newline='') as f:
        return list(csv.DictReader(f))

def lock():
    assert sha(('\n'.join(LOCK.splitlines()[:7])+'\n').encode()) == '4ce36531da1898bba5ece2ded40f1bb3755dc8595392076542bbd54c2191245b'
    for row in LOCK.splitlines():
        h, f = row.split('  ')
        assert sha(Path(f).read_bytes()) == h, f
    hashes = {r['file']:r['sha256'] for r in read('Time-sealed')}
    assert len(hashes) == 20
    with zipfile.ZipFile('Time-puzzles.zip') as z:
        names = [f'spectrum-{i:03}.npy' for i in LEVELS]
        assert z.namelist() == names
        result = {}
        for i,n in zip(LEVELS,names):
            assert z.getinfo(n).file_size < 240000
            d = z.read(n)
            assert sha(d) == hashes[n]
            f = io.BytesIO(d)
            assert f.read(8) == b'\x93NUMPY\x01\x00'
            l, = struct.unpack('<H', f.read(2))
            meta = ast.literal_eval(f.read(l).decode().strip())
            assert meta == dict(descr='<c16',fortran_order=False,shape=(14,1025))
            z1 = [complex(a,b) for a,b in struct.iter_unpack('<dd',f.read())]
            assert len(z1) == 14*1025
            result[i] = [z1[j:j+1025] for j in range(0,len(z1),1025)]
    assert read('Time-inputs') == read('Width-test-inputs')
    for r in read('Time-inputs'):
        assert r['sha256'] == hashes['level%03d.npz'%int(r['level'])]
    print('Predictions, answers and all nine spectra match the public lock.')
    return result

def pulses(steps):
    a = [0.]
    for v in steps:
        a.extend([y+v for y in a])
    assert len(a) == COUNT
    return a

def rms_ps(a,b):
    return 1000 * statistics.pstdev(x-y for x,y in zip(a,b,strict=True))

def fit_half(z, time, aliases, pred):
    """Fit each complex affine response on alternating scrambled rows.
    For every other row, rank ALL 128 paths by squared residual.
    The delays and the training labels come from the frozen whole-file
    fit. This consistency test is post hoc, not a new blind experiment.
    """
    ib,g,p,r,h = aliases
    b = ib + z[0][0].real / 2
    G = g + z[10][0].real
    P = p + z[6][0].real
    rates = [k*b for k in (2,3,4,6,8,9)] + [P,-2*P,r+z[8][0].real,h+z[9][0].real,G,2*G,3*G,4*G]
    X = [[] for j in range(COUNT)]
    Y = [[] for j in range(COUNT)]
    margins = []
    for held in (0,1):
        train = list(range(1-held, COUNT, 2))
        for j in range(COUNT):
            X[j].clear()
            Y[j].clear()
        for line,rate in zip(z,rates,strict=True):
            ph = [cmath.exp(math.tau*1j*rate*t) for t in time]
            avg = sum(ph[pred[j]] for j in train) / len(train)
            dx = [t-avg for t in ph]
            ss = math.fsum(abs(dx[pred[j]])**2 for j in train)
            assert ss > 0
            for ch in range(8):
                y = line[1+ch::8]
                mean = sum(y[j] for j in train) / len(train)
                slope = sum(dx[pred[j]].conjugate()*(y[j]-mean) for j in train) / ss
                for j in range(COUNT):
                    X[j].append(slope*dx[j]+mean)
                    Y[j].append(y[j])
        for j in range(held, COUNT, 2):
            losses = [sum(abs(a-b)**2 for a,b in zip(m,Y[j])) for m in X]
            best = losses.pop(pred[j])
            margins.append(min(losses)-best)
    return sum(x>0 for x in margins),min(margins),statistics.median(margins),PERIOD/b

def selected(rows,i,flag):
    return [r for r in rows if int(r['level']) == i and int(r.get('random',0)) == flag]

def assess(z):
    answer = read('Time-answers')
    time0 = pulses([float(r['conditional_ns']) for r in read('Path-times')])
    plot = [a+float(r['offset_fit_ns']) for a,r in zip(time0,read('Axis-residual'),strict=True)]
    comparison = {(int(r['level']),r['method'],int(r['control'])):r for r in read('Time-scores')}
    assert len(comparison) == 36
    axes = {}
    for mode in ('free','fixed'):
        base = 'Time-'+mode+'-'
        cases = read(base+'cases')
        guesses = read(base+'guesses')
        timing = read(base+'timing')
        assert len(cases)==18
        for i in LEVELS:
            a = selected(answer,i,0)
            assert [int(r['observed']) for r in a] == list(range(COUNT))
            truth = [int(r['truth']) for r in a]
            assert sorted(truth) == list(range(COUNT))
            for ctl in (0,1):
                case, = selected(cases,i,ctl)
                v = comparison[i,mode,ctl]
                ok = bool(int(case['accepted']))
                assert ok == bool(int(v['accepted'])) == (not ctl and i>=95)
                gs, ts = [selected(x,i,ctl) for x in (guesses,timing)]
                assert bool(gs) == bool(ts) == (ok or (not ctl and i==85 and mode=='fixed'))
                if not gs:
                    assert v['correct']==v['first']==v['plot_rms_ps']==''
                    continue
                assert [int(r['observed']) for r in gs]==list(range(COUNT))
                assert [int(r['bit']) for r in ts]==list(range(7))
                for a1,b1 in [('initial','first'),('final','correct')]:
                    pred = [int(r[a1]) for r in gs]
                    assert sorted(pred) == list(range(COUNT))
                    assert sum(x==y for x,y in zip(pred,truth)) == int(v[b1]) == (128 if ok else 0)
                t = pulses([float(r['final_fraction']) for r in ts])
                axis = [x*PERIOD for x in t]
                err = rms_ps(axis,plot)
                assert abs(err-float(v['plot_rms_ps']))<1e-5
                print(mode, i, 'accepted',ok,'correct',v['correct'],'plot ps %.6f'%err)
                if mode=='free':
                    assert all(x<y for x,y in zip(t,t[1:]))
                    aliases = tuple(int(case[k]) for k in ['ib','g','p','r','h'])
                    assert aliases==(784,1265,2092,-2531,10)
                    hits,margin,med,tau=fit_half(z[i],t,aliases,pred)
                    print('  alternate-half nearest',hits,'min/median margin %.6g %.6g'% (margin,med),
                          'turn %.9f ns'%tau, 'vs 124 ps %.3f'%rms_ps(axis,time0))
                    for old in axes:
                        print('  vs',old,'ps %.3f'%rms_ps(axis,axes[old]))
                    axes[i] = axis

def tot(rows,name):
    return math.fsum(float(r[name]) for r in rows)

def moments(z):
    five = ['3','6','p','-2p','r']
    tab = read('Width-test')
    assert len(tab)==270
    chosen = [r for r in tab if r['mode'] in five]
    main = [r for r in chosen if r['offset']=='0']
    assert len(main)==45
    x,y,u = [tot(main,f) for f in ('den','num','num_same')]
    assert x>0 and .6<=y/x<=1.4 and abs(y-u)<.25*x
    offsets = [tot([r for r in chosen if int(r['offset'])==o],'num')/x for o in (-14,14)]
    assert max(map(abs,offsets))<.25
    print('width ratio %.9f, same-half %.9f, offsets %.7f %.7f'%(y/x,u/x,*offsets))
    for key,labels in [('level',list(map(str,LEVELS))),('mode',five)]:
        ratios = []
        for v in labels:
            keep = [r for r in main if r[key]==v]
            a,b = [tot(keep,f) for f in ('den','num')]
            assert a>0 and b>0 and x-a>0 and y-b>0
            ratios.append(b/a)
        print(key,[round(q,5) for q in ratios])
        if key=='mode':
            assert all(.35<=v<=1.65 for v in ratios)
    P,W,T = (read('Twin-test'+t) for t in ('-power','-width',''))
    assert len(P)==126 and len(W)==162 and len(T)==9
    ab,ac,v = [],[],[]
    for i in LEVELS:
        g = 2*z[i][10][0].real
        r = z[i][8][0].real
        b = g+r-1
        assert .0078<=b<=.0086
        data,=selected(T,i,0)
        assert abs(float(data['beat'])-b)<1e-8
        ab.append(g)
        ac.append(r)
        v.append(b)
    mean,sd = statistics.mean(v),statistics.pstdev(v)
    assert .0081<=mean<=.00835 and sd<min(map(statistics.pstdev,(ab,ac)))
    print('beat mean %.9g sd %.9g, conditional rate difference %.4f Hz'%(mean,sd,tot(T,'beat_Hz')/9))
    for idx,m in enumerate(('2g','r')):
        sel=[r for r in P if r['mode']==m]
        parts=[r for r in W if r['mode']==m and int(r['group'])==idx+1]
        ratios=[]
        for label in ('power_','projection_'):
            a,b=(tot(sel,label+g) for g in 'AB')
            ratios.append(a/b if not idx else b/a)
        assert ratios[0]<5<=ratios[1]  # first forecast fails, second passes
        assert tot(parts,'gain_power')>0 and (-1)**idx*tot(parts,'gain_cross')>0
        print(m,'raw %.4f projected %.3f slope %.8f/ps'%(ratios[0],ratios[1],tot(parts,'gain_cross')/tot(parts,'gain_power')))
    print('labelled comparison',int(tot(T,'match')),'of',9*128)
    print('OK. The raw grouped-power threshold fails in both directions.')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    spectra=lock()
    assess(spectra)
    moments(spectra)
