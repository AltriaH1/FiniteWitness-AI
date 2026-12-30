"""Only the anonymous spectra enter here. No access to answers or
template tables. All frequencies are in cycles per shot. Set one BLAS thread.
"""
from pathlib import Path
import sys,csv,io,hashlib,zipfile
import numpy as np

def save(name,fields,rows):
    s=io.StringIO()
    w=csv.writer(s,lineterminator='\n')
    w.writerow(fields.split())
    for row in rows:
        w.writerow(['%.12g'%v if isinstance(v,(float,np.floating)) else str(v)for v in row])
    a=s.getvalue().encode('ascii')
    p=Path(name)
    if p.exists():assert p.read_bytes()==a,(name,'different bytes')
    else:
        with p.open('xb')as f:f.write(a)
    print(name,hashlib.sha256(a).hexdigest(),flush=True)
def get(archive,i):
    n=f'spectrum-{i:03}.npy'
    u=archive.getinfo(n)
    assert u.file_size<240000
    q=np.load(io.BytesIO(archive.read(n)),allow_pickle=False)
    assert q.shape==(14,1025)and q.dtype==np.complex128
    f=q[:,0].real
    return q[:,1:].reshape(14,128,8),f
def routes(z,i,scramble):
    if not scramble:return z
    # Preserve the phase relations of all the lines of one family.
    rng=np.random.default_rng(78013+i)
    v=z.copy()
    for rows in (slice(0,6),slice(6,8),slice(8,9),slice(9,10),slice(10,14)):
        v[rows]=z[rows][:,rng.permutation(128),:]
    return v
def run(tag,mode):
    if mode=='free':
        from ma_delay import free as solve
    elif mode=='fixed':
        from ma_fixed import fixed as solve
    else:raise ValueError(mode)
    answers=[];cases=[];turns=[]
    with zipfile.ZipFile(tag+'-puzzles.zip')as a:
        for n in a.namelist():
            i=int(n[9:12])
            z,f=get(a,i)
            for flag in (0,1):
                u=solve(routes(z,i,flag),f)
                sent=int(u.get('accept',False))
                fields='median support next origin score later B candidates'.split()
                cases.append([i,flag,sent,*[u.get(k,'')for k in fields],*u.get('aliases',['']*5)])
                if 'labels'in u:
                    for j,k in enumerate(u['labels']):
                        answers.append([i,flag,j,u['before'][j],k])
                    for j,t in enumerate(u['times']):
                        turns.append([i,flag,j,u['initial'][j],t])
                print('processed',mode,i,flag,flush=True)
    save(tag+'-'+mode+'-cases.csv','level random accepted median support next origin score later B candidates ib g p r h',cases)
    save(tag+'-'+mode+'-timing.csv','level random bit initial_fraction final_fraction',turns)
    save(tag+'-'+mode+'-guesses.csv','level random observed initial final',answers)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    if len(sys.argv)!=3 or sys.argv[1]not in ('Try','Time'):raise SystemExit('choose Try or Time and free or fixed')
    run(sys.argv[1],sys.argv[2])
