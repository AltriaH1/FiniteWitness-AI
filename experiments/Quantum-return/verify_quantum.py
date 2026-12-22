"""Verify the scalar and counting lemmas for the quantum reanalysis in a fresh build. Lean/Mathlib 4.22.0.
From a Mathlib project run lake env python -I -B verify_quantum.py
or pass --lean PATH with mathlib and its dependency directories on LEAN_PATH.
Rejections test sensitivity of the proofs. They do not establish optimality.
"""
from pathlib import Path
import os,shutil,subprocess,hashlib,json,argparse,tempfile,re
HERE=Path(__file__).resolve().parent
MODULES=dict(Midpoint=5,Transfers=6,Revival=5,Affine=6,Rebound=6)
BAD=[
 ('Midpoint','bad_mix','theorem Bound.add','K (x+u) (y+v)','K (x+u) (y+2*v)'),
 ('Transfers','undercounted_minor','def weight','(d+r).choose','(d+0).choose'),
 ('Revival','middle_constant','theorem revival','5/8+3/8','4/8+3/8'),
 ('Affine','offset_factor','theorem bias','3*m ≤ 2*a','3*m ≤ 1*a'),
 ('Affine','bad_threshold','theorem witness','≤ 10 :=','≤ 9 :='),
 ('Rebound','stronger_cap','def cuts','(1-r)*(l j','(2-r)*(l j')]
def main(exe,neg):
    exe=shutil.which(exe)
    if not exe:raise RuntimeError('Pass a valid path to lean')
    exe=str(Path(exe).resolve())
    version=subprocess.check_output([exe,'--version'],encoding='utf8').strip()
    print(version,flush=True)
    if '4.22.0' not in version:raise ValueError('version')
    results=dict(version=version,modules={},rejected=[])
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        env=dict(os.environ)
        paths=[str(Path(c).resolve()) for c in env.get('LEAN_PATH','').split(os.pathsep)
               if c and Path(c).resolve()!=HERE]
        env['LEAN_PATH']=os.pathsep.join([td]+paths)
        def run(mod,b):
            (root/(mod+'.lean')).write_bytes(b)
            r=subprocess.run([exe,'-j','2','-o',mod+'.olean',mod+'.lean'],
                 env=env,cwd=td,capture_output=True)
            return r.returncode,(r.stdout+r.stderr).decode('utf8',errors='replace')
        for mod,num in MODULES.items():
            b=(HERE/(mod+'.lean')).read_bytes()
            if re.search(rb'\b(sorry|admit|axiom|unsafe|native_decide|implemented_by)\b',b):
                raise ValueError(mod)
            code,out=run(mod,b)
            if code or 'warning:' in out or 'sorryAx' in out:raise RuntimeError(out[:1300])
            dep={t:a.split(', ') for t,a in re.findall(r"'([\w.]+)' depends on axioms: \[([^\]]*)\]",out)}
            if len(dep)!=num or any(set(a)-{'propext','Classical.choice','Quot.sound'} for a in dep.values()):
                raise ValueError(out)
            results['modules'][mod]=dict(digest=hashlib.sha256(b).hexdigest(),checked=dep)
            print('checked',mod,num,flush=True)
        if neg:
            for mod,label,anchor,old,new in BAD:
                s=(HERE/(mod+'.lean')).read_text(encoding='utf8')
                i=s.index(old,s.index(anchor))
                code,out=run('Altered_'+label,(s[:i]+new+s[i+len(old):]).encode())
                if not code or ': error:' not in out or 'unknown module' in out.lower():raise ValueError(label)
                print('rejected',label,flush=True)
                results['rejected'].append(label)
    return results
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--lean',default='lean')
    a.add_argument('--positive-only',action='store_true')
    a.add_argument('--save',type=Path)
    z=a.parse_args()
    s=main(z.lean,not z.positive_only)
    if z.save:z.save.write_bytes((json.dumps(s,indent=2)+'\n').encode())
