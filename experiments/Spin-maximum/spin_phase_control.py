"""Secondary test on the central six levels of S9. Only two separators pass."""
from pathlib import Path
from spin_phase_certificate import read_witness,score
from spin_phase import intervals
import json
import sys

FILE=Path(__file__).with_name('Spin-phase-controls.json')


def generate(tables):
    import numpy as np
    from spin_phase_search import encode,separating
    from spin_phase_feasible import K,build
    result=[]
    for name,noise in [('S9-5',.0),('S9-3',.0123),('S9-U3',.02455)]:
        A=np.array([[(x+1j*y)/K for x,y in row]for row in build(tables[name])])[1:7,1:7]
        D=A.diagonal().real
        C=A/np.sqrt(np.outer(D,D))
        W,Q,n=separating(C,noise)
        result.append(encode(W,name,'123456'))
    return result


def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    tables=intervals(sys.argv[1])
    if '--generate' in sys.argv:
        out=Path(sys.argv[sys.argv.index('--generate')+1])
        with out.open('x',encoding='ascii',newline='\n')as f:
            f.write(json.dumps(generate(tables),separators=(',',':'))+'\n')
    else:out=FILE
    for item in json.loads(out.read_text(encoding='ascii')):
        name=item['panel']
        assert item['levels']=='123456'
        wit=read_witness(item)
        margins=[(-score(tables[name],wit,w)*10**7)//1 for w in (1,2)]
        print(name,'active margins (10^-7)',*margins)
        if name!='S9-5':assert min(margins)>0


if __name__=='__main__':main()
