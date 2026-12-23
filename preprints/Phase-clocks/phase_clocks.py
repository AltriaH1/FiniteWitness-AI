"""Reproduce the phase-clock certificates with Python 3.12.
By default only the standard library is used. --audit adds a second
traversal of the 735 designs. --extended adds synthetic trials with
NumPy, SciPy and SymPy. Lean is separate. No network or writes.
"""
import argparse,contextlib,io,sys,os,json,copy,subprocess
from pathlib import Path
from fractions import Fraction as F

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import coherent,coherent_audit,clock_seven,clock_audit,clock_forty
import forty_review,clock_nine,clock_design,clock_split,split_audit,clock_scaling

def read(name):return json.loads((HERE/(name+'.json')).read_bytes())

def controls(docs,six,forty):
    failures=[]
    def reject(case,name,*tests):
        for test in tests:
            try:
                with contextlib.redirect_stdout(io.StringIO()):test(case)
            except (AssertionError,StopIteration):
                failures.append((name,test.__module__))
                continue
            raise AssertionError((name,test))
    tests=(coherent.verify,coherent_audit.test)
    item=docs[-1]
    x=copy.deepcopy(item)
    x['yes'][-1]=x['no'][0]
    reject(x,'labels',*tests)
    x=copy.deepcopy(item)
    x['effect'][0]=-10**14
    reject(x,'negative diagonal',*tests)
    x=copy.deepcopy(item)
    x['inverse'][0][0]+=10**14
    reject(x,'inverse',*tests)
    x=copy.deepcopy(item)
    x['reserve']=49*10**12
    reject(x,'reserve',*tests)
    x=copy.deepcopy(six)
    x['vectors'][0][0]=10**11
    reject(x,'triangle vector',clock_seven.verify,clock_audit.test)
    x=copy.deepcopy(forty)
    x['2'][1][0][1]=10**12
    reject(x,'linear weight',clock_forty.process,forty_review.verify)
    x=copy.deepcopy(forty)
    x['16']=x['16'][:-1]
    reject(x,'truncated branch',clock_forty.process,forty_review.verify)
    x=read('clock_forbid')[0]
    x[2][0]=-10**12
    reject(x,'forbidden pattern',clock_design.dual,split_audit.check_card)
    x=read('clock_split')[1]
    x['Z'][0]=-10**12
    reject(x,'positive majorant',clock_split.upper,split_audit.upper)
    x=read('clock_split')[0]
    x['g'][1]+=10**13
    reject(x,'interpolant',clock_split.repair,split_audit.putative)
    assert len(failures)==20
    print('Corrupt certificates rejected by both checks',len(failures)//2)

def run(audit,extended):
    if not __debug__:raise RuntimeError('Run with assertions enabled')
    os.chdir(HERE)
    u=read('coherent')
    assert [d['q'] for d in u]==[5,7,9,11,13,15,17,19,23,29,31,37,41]
    assert u[1]['yes']==[0,2] and u[1]['no']==[6,4]
    for d in u:
        v=coherent.verify(d)
        coherent_audit.test(d)
    print('40 sites',v)
    assert v['reserve']>.0076 and v['shift']<6.19e-12
    assert v['inverse_residual']<9.11e-12 and v['response_residual']<6.26e-13
    coherent_audit.controls(u[-1])
    s=read('clock_seven')
    lo,hi=clock_seven.verify(s)
    assert len(s['vectors'])==110 and len([t for t in s['tree'] if t])==145
    assert lo==clock_audit.test(s) and lo>F(98312,10**7)
    f=read('clock_forty')
    assert clock_forty.process(f)==(356,26,157)
    forty_review.verify(f)
    assert clock_nine.check()<F(30,10**6)
    clock_scaling.exact()
    clock_design.prove(audit)
    clock_split.check()
    split_audit.audit()
    controls(u,s,f)
    print('Integer and rational certificate checks passed.',flush=True)
    if extended:
        env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
        for args in (['hidden_lines.py','--exact'],['clock_trials.py'],
                     ['clock_scaling.py','--phase'],['clock_constant.py']):
            subprocess.run([sys.executable,'-B',*args],env=env,check=True,cwd=HERE)
        print('Additional symbolic and numerical tests passed.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--audit',action='store_true')
    p.add_argument('--extended',action='store_true')
    a=p.parse_args()
    run(a.audit,a.extended)
