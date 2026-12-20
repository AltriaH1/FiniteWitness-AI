"""Run Lean on a clean source set and on a collection of false variants.
Standard library Python 3.10+. No network, no packages beyond Lean 4.22.
"""
from pathlib import Path
import argparse,hashlib,json,os,re,subprocess,tempfile
ROOT=Path(__file__).resolve().parent
MODULES=['TwoBranches']
BAD=[
    ('TwoBranches','identification','theorem detects ', '0 < D P g','0 ≤ D P g'),
    ('TwoBranches','simultaneity','theorem detects ','P.b ∨ P.move g','P.b ∧ P.move g'),
    ('TwoBranches','observable','def D ','P.b) - P.color','P.b) + P.color'),
    ('TwoBranches','threshold','theorem cutoff ','2*(K+j+1)','2*(K+j+2)'),
    ('TwoBranches','unit','theorem primitive_units ','r = 1 ∨ r = -1','r = 1 ∨ r = -2'),
    ('TwoBranches','swap','def Pinch ','P.move t P.b = P.a','P.move t P.b = P.b'),
]
def audit(lean,negative=True):
    sources={name:(ROOT/(name+'.lean')).read_bytes() for name in MODULES}
    for content in sources.values():
        if re.search(rb'\b(sorry|admit|axiom|native_decide|unsafe|implemented_by)\b',content):
            raise ValueError("Check proof dependencies")
    result=dict(version=subprocess.check_output([lean,'--version'],encoding='utf-8').strip(),
                sha256={k:hashlib.sha256(v).hexdigest() for k,v in sources.items()},
                theorems={},negative={})
    with tempfile.TemporaryDirectory() as tmp:
        env=dict(os.environ,LEAN_PATH=tmp)
        def run(name,src,output=False):
            p=Path(tmp)/(name+'.lean')
            p.write_bytes(src)
            command=[lean,'-j','2']+(['-o',name+'.olean'] if output else [])+[p.name]
            proc=subprocess.run(command,cwd=tmp,env=env,capture_output=True)
            return proc.returncode,(proc.stdout+proc.stderr).decode('utf8',errors='replace')
        for name,content in sources.items():
            code,out=run(name,content,True)
            if code or 'sorryAx' in out or 'warning:' in out:raise RuntimeError(out[:1800])
            parsed={t:a.split(', ') for t,a in re.findall(r"'([\w.]+)' depends on axioms: \[([^\]]*)\]",out)}
            for t in re.findall(r"'([\w.]+)' does not depend on any axioms",out):parsed[t]=[]
            if len(parsed)!=content.count(b'#print axioms '):raise ValueError("Check complete report")
            if any(set(a)-{'propext','Classical.choice','Quot.sound'} for a in parsed.values()):
                raise ValueError("Additional axiom")
            if set(parsed)&set(result['theorems']):raise ValueError("Duplicated report")
            result['theorems'].update(parsed)
            print('ok',name,len(parsed),flush=True)
        if negative:
            for name,label,start,old,new in BAD:
                content=sources[name]
                ix=content.index(old.encode(),content.index(start.encode()))
                change=content[:ix]+new.encode()+content[ix+len(old.encode()):]
                code,out=run('Invalid_'+label,change)
                err=re.search(r'\.lean:(\d+):\d+: error: ([^\n]*)',out)
                if not code or not err:raise RuntimeError("Mutation escaped "+label)
                result['negative'][label]=dict(accepted=False,at=int(err[1]),reason=err[2].strip())
                print('rejected',label,result['negative'][label],flush=True)
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean',default='lean')
    parser.add_argument('--save',type=Path)
    parser.add_argument('--positive-only',action='store_true')
    args=parser.parse_args()
    info=audit(args.lean,not args.positive_only)
    if args.save:args.save.write_bytes((json.dumps(info,indent=2,ensure_ascii=False)+'\n').encode())

