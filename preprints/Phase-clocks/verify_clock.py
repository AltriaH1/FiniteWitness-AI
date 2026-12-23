"""Verify arithmetic, convolution, Fourier inversion and odd-clock bounds in a fresh build. Lean/Mathlib 4.22.0.
From a Mathlib project run lake env python -I -B verify_clock.py
or pass --lean PATH with mathlib and its dependency directories on LEAN_PATH.
Rejections test sensitivity of the proofs. They do not establish optimality.
"""
from pathlib import Path
import os,shutil,subprocess,hashlib,json,argparse,tempfile,re
HERE=Path(__file__).resolve().parent
MODULES=dict(ClockDigits=8,ClockOrbit=8,ClockCut=14,ClockMoments=7,ClockSeries=8)
BAD=[
 ('ClockDigits','weak_disjointness','theorem mirror_step','x*v=0','x*v≤1'),
 ('ClockDigits','trivial_factor','theorem no_split','2 ≤ weight n f','1 ≤ weight n f'),
 ('ClockOrbit','double_mass','theorem forced_population','p i*(q : ℝ)=1','p i*(q : ℝ)=2'),
 ('ClockOrbit','excess_tolerance','theorem robust','e0≤0.000409','e0≤0.000420'),
 ('ClockCut','reverse_shift','theorem reverse_law','conv f g (a+b-i) :=','conv f g (a+b-i+1) :='),
 ('ClockCut','composite','theorem forty_one_prime','a*b ≠ 41','a*b ≠ 42'),
 ('ClockMoments','one_fewer_power','theorem moment','(t q x j)^(2*r+2)','(t q x j)^(2*r)'),
 ('ClockMoments','raised_floor','theorem even_floor','(1/(q : ℝ))','(2/(q : ℝ))'),
 ('ClockSeries','excess_deficit','theorem deficit','(1-u)*(u/q)','(2-u)*(u/q)'),
 ('ClockSeries','better_limit','theorem optimal','/(q:ℝ)^2))/2','/(q:ℝ)^2))/3')]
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
                if not code or ': error:' not in out or 'unknown module' in out.lower():raise ValueError(label+' '+out[:700])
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
