"""A posteriori certificate from a half-rotation scan, unknown contraction.
Use the integer proof in scan_twenty.json. No SDP solver is required.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse,json
from parity_limits import inputs,trig,M
from sharp_audit import definite

def encode(found,pad=1000,scale=10**8):
    a=found['w']
    raw=[round(v*scale) if abs(v)>1e-6 else 0 for v in a]
    jets=[]
    for s,r,m in zip(found['nodes'],found['real'],found['imag']):
        flat=[]
        for i in range(7):
            for j in range(i,7):
                flat.append(round(r[i][j]*scale)+pad*int(i==j))
                if i!=j:flat.append(round(m[i][j]*scale))
        jets.append([str(Q(s).limit_denominator(10000)),flat])
    return dict(unit=scale,weights=raw,matrices=jets)

def verify(wit,y):
    if not __debug__:raise RuntimeError('Assertions required')
    u=wit['unit']
    assert type(u) is int and u>0
    w=wit['weights']
    assert len(w)==len(y)==41 and all(type(z) is int for z in w)
    norm=sum(map(abs,w))
    assert norm>0
    measured=sum(x*t for x,t in zip(y,w))
    c,s=trig()
    # Integer centers in units of 1/M for cos and sin. Errors <=1/M.
    k=[(sum(t*(c((i-20)*d)*M) for i,t in enumerate(w)),
        sum(t*(s((i-20)*d)*M) for i,t in enumerate(w))) for d in range(-6,7)]
    assert all(v.denominator==1 for r in k for v in r)
    def bounds(d,t):
        # Population simplex at imbalance t. Include all five choices
        # of interior charge for each extreme point.
        return [x for j in range(1,6) for x in (d[j],t*d[0]+(1-t)*d[j],t*d[j]+(1-t)*d[6])]
    pos=None;prev=None;B=0
    for arg,flat in wit['matrices']:
        t=Q(arg)
        assert all(type(v) is int for v in flat) and len(flat)==49
        R=[[0]*7 for _ in range(7)]
        I=[[0]*7 for _ in range(7)]
        vals=iter(flat)
        for i in range(7):
            for j in range(i,7):
                R[i][j]=R[j][i]=next(vals)
                if i!=j:
                    I[i][j]=next(vals)
                    I[j][i]=-I[i][j]
        for sig in (1,-1):
            # Real representation of D +/- K. Each of 14 entries
            # per row has error <= norm in the indicated integer units.
            T=[]
            for i in range(14):
                row=[]
                for j in range(14):
                    a,b=i%7,j%7
                    h,g=k[a-b+6]
                    real=R[a][b]*M+sig*int(h)
                    imag=I[a][b]*M+sig*int(g)
                    v=real if (i<7)==(j<7) else (-imag if i<7 else imag)
                    row.append(v-14*norm*int(i==j))
                T.append(row)
            assert all(T[i][j]==T[j][i] for i in range(14) for j in range(14))
            definite(T)
        d=[Q(R[j][j]) for j in range(7)]
        B=max(B,*bounds(d,t))
        if prev is None:
            assert t==0
        else:
            assert t>pos
            # Middle Bernstein coefficient of each population bound.
            B=max(B,*[(a+b)/2 for a,b in zip(bounds(prev,t),bounds(d,pos))])
        pos=t;prev=d
    # Negative imbalances are redundant by reflection and conjugation.
    assert pos==Q(1,2)
    radius=(measured-B)/norm
    return dict(nonzero=sum(z!=0 for z in w),knots=len(wit['matrices']),
       contrast=float(measured/norm),biseparable_upper=float(B/norm),
       radius=float(radius),above_budget=radius>Q(1,20),
       error_margin=float(radius-Q(1,20)))

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('folder',type=Path)
    a.add_argument('--file',type=Path,default=Path('scan_twenty.json'))
    a.add_argument('--encode',type=Path,help='Optional external candidate in the numerical search format')
    opt=a.parse_args()
    y=inputs(opt.folder)[4]
    if opt.encode:
        wit=encode(json.loads(opt.encode.read_bytes()))
        out=verify(wit,y)
        print('candidate',out)
        if not out['above_budget']:raise ValueError('ineffective proof')
        opt.file.write_bytes((json.dumps(wit,indent=2)+'\n').encode())
    print(verify(json.loads(opt.file.read_bytes()),y))
