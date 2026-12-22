"""One-command audit. Run from the supplement directory without -O.
Provide a path to the directory containing W1.8_parity.h5, by Zhu et al.
Zenodo 14058873, CC BY 4.0. No network operations or data modification.
"""
from pathlib import Path
from fractions import Fraction as Q
import subprocess,sys,os,hashlib,copy,argparse,json

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import distance_check as dc
import ideal_bounds as ib
from parity_limits import verify as parity_verify
from phase_check import DIGEST,certify_pi
from sharp_seven import verify as seven
from scan_twenty import verify as nine

def require_hashes():
    for name,h in {
       'Phase-plan.md':'21ea034a40687ee01cddbcd4cd4771fc7f17904db0d46c72bc118ba6dc0aa24f',
       'phase_check.py':'386004014e7c9f1b4a9bb5944457124278315c9a3c778db123d9e7bea639b5b9',
       'phase_results.json':'3876124748542aebd05d856507553cdec61c048cf025b4ccb5fa513601693436'}.items():
        if hashlib.sha256((HERE/name).read_bytes()).hexdigest()!=h:
            raise RuntimeError('Check raw bytes and line endings for '+name)
    record=load('spin-lean.json')
    for s,v in record['modules'].items():
        assert hashlib.sha256((HERE/(s+'.lean')).read_bytes()).hexdigest()==v['digest']

def load(s):return json.loads((HERE/s).read_bytes())

def sub(prog,*argv):
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONUTF8='1')
    v=subprocess.run([sys.executable,'-B',prog,*map(str,argv)],cwd=HERE,stdout=subprocess.PIPE,env=env,check=True)
    return v.stdout
def selftest(rows):
    # The tests below intentionally damage witnesses in memory. A passing
    # rejection test is a regression check, never an independent proof.
    rejected=[]
    def reject(label,f):
        try:f()
        except AssertionError:rejected.append(label)
        else:raise AssertionError('accepted: '+label)
    a=load('seven_dual.json')
    a[0][1][0]=-1
    reject('indefinite real dual',lambda:seven(a))
    b=load('scan_twenty.json')
    b['matrices'].pop()
    reject('missing knot',lambda:nine(b,rows[4]))
    doc=load('phase_distance.json')
    c=copy.deepcopy(doc)
    c[0]['states'][0][2][0]=10**14
    reject('impossible detector',lambda:dc.verify(rows,c,False))
    c=copy.deepcopy(doc)
    c[0]['cuts'].pop()
    reject('missing partition',lambda:dc.verify(rows,c,False))
    c=copy.deepcopy(doc)
    c[0]['states'][0][1][0]=-1
    reject('negative weight',lambda:dc.verify(rows,c,False))
    d=load('ideal_bounds.json')
    d[0]['bisep']['curve'][-1]=ib.M
    reject('parity over budget',lambda:ib.verify(rows,d,False))
    e=load('parity_curves.json')
    e['coefficients'][0]=[0]*7
    reject('invalid compatible state',lambda:parity_verify(rows,e,False))
    print('Rejected altered inputs',rejected,flush=True)
def audit(folder,quick=False,table=None):
    if not __debug__:raise RuntimeError('Enable assertions')
    require_hashes()
    certify_pi()
    assert hashlib.sha256((folder/'W1.8_parity.h5').read_bytes()).hexdigest()==DIGEST
    replay=json.loads(sub('phase_check.py',folder))
    assert replay==load('phase_results.json')
    assert all(replay['observations']['verdict'].values())
    print('Frozen replay',replay['observations']['verdict'],flush=True)
    rows=dc.inputs(folder)
    print('Seven',seven(load('seven_dual.json')))
    print('Nine',nine(load('scan_twenty.json'),rows[4]))
    print(sub('sharp_audit.py').decode().strip())
    par=parity_verify(rows,load('parity_curves.json'),False)
    distances=dc.verify(rows,load('phase_distance.json'),False)
    ideal=ib.verify(rows,load('ideal_bounds.json'),False)
    assert max(h-l for q in ideal for l,h in q)<Q(6,10**8)
    assert max(h-l for u,v,l,h in distances[10:])<Q(5,10**9)
    # Outward-rounded decimal intervals in signed expectation units.
    def endpoint(x,high):
        assert x>=0
        m=10**10
        n=(x.numerator*m+(x.denominator-1 if high else 0))//x.denominator
        return f'{n//m}.{n%m:010d}'
    columns=['arbitrary_all','arbitrary_biseparable','ideal_all','ideal_biseparable','ideal_min_CGME']
    out=['ns,'+','.join(k+'_'+s for k in columns for s in ('lo','hi'))]
    for i,((u,v,l,h),z) in enumerate(zip(distances,ideal)):
        a,b,g=z
        assert l<=b[1] and u<=a[1] and v<Q(1,20)
        vals=[(u,v),(max(l,u),h),a,b,g]
        out.append(str(5*i)+','+','.join(endpoint(q,k) for pair in vals for k,q in enumerate(pair)))
    csv=('\n'.join(out)+'\n').encode('ascii')
    if table:table.write_bytes(csv)
    print('Certified 21 times, CSV SHA-256',hashlib.sha256(csv).hexdigest(),flush=True)
    if (HERE/'phase_intervals.csv').exists():
        assert csv==(HERE/'phase_intervals.csv').read_bytes()
    selftest(rows)
    if not quick:
        for prog,args in [('arc_audit.py',[folder]),('distance_audit.py',[folder]),
             ('parity_states.py',[folder]),('phase_audit.py',[folder,'phase_results.json'])]:
            r=sub(prog,*args).decode().strip().splitlines()
            print(prog,'passed',r[0],r[-1],flush=True)
    return csv

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('--quick',action='store_true',help='Omit independent numerical replays')
    p.add_argument('--save-table',type=Path)
    a=p.parse_args()
    audit(a.folder.resolve(),a.quick,a.save_table)
