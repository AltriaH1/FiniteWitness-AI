"""Quick check from the published prediction files. Python 3, offline.
Checks scores and summary arithmetic only. ma_dual.py verifies optimal
matching against the original shots. ma_axis.py reads the original figure.
"""
from pathlib import Path
from hashlib import sha256
from math import sqrt, fsum
import csv,io
root=Path(__file__).resolve().parent
def rows(name):
    b=(root/(name+'.csv')).read_bytes().replace(b'\r\n',b'\n')
    if name in ('Path-keys','Path-guess128','Path-guess1024','Path-folds'):
        lock=(root/'Path-lock.md').read_text(encoding='utf8')
        assert any(name+'.csv' in r and sha256(b).hexdigest() in r for r in lock.splitlines())
    return list(csv.DictReader(io.StringIO(b.decode('ascii'))))

def check():
    if not __debug__:raise RuntimeError('enable assertions')
    folds=rows('Path-folds')
    keys=rows('Path-keys')
    levels=[5,10,20,30,40,50,60,70,80,90,100,110,120]
    assert len(folds)==27 and len(keys)==len(levels)*(128+1024)
    tab={int(r['level']):r for r in rows('Path-recovery')}
    Y={n:rows('Path-guess'+str(n))for n in [128,1024]}
    print('level  128  random   six  1024')
    bright=[]
    for i in levels:
        pairs=[]
        for n in (128,1024):
            k=[int(r['true'])for r in keys if int(r['level'])==i and int(r['size'])==n]
            q=[r for r in Y[n]if int(r['level'])==i]
            assert sorted(k)==list(range(n))==[int(r['observed'])for r in q]
            for f,b in [('nearest','near'+str(n)),('assigned','match'+str(n)),
                        *([('phase_random','phase_control'),('first_six','harmonics_only')]if n==128 else [])]:
                a=[int(r[f])for r in q]
                if f!='nearest':assert sorted(a)==list(range(n))
                c=sum(x==y for x,y in zip(k,a))
                assert c==int(tab[i][b])
                if f!='nearest':pairs.append(c)
        print('%4d  %4d  %6d  %4d  %4d'%(i,*pairs))
        assert pairs[1]<=8
        if i>=80:bright.append(pairs[0])
        if i>=110:assert pairs[-1]>=360
    print('Primary:',sum(bright),'out of',len(bright)*128)
    assert sum(bright)>=608 and sum(c>=122 for c in bright)>=4
    d=rows('Path-powers')
    assert [int(x['level'])for x in d]==levels
    def tot(k,s=0,e=13):return fsum(float(r[k])for r in d[s:e])
    assert tot('pos',2,7)<min(tot(k,2,7)for k in ('neg','zero','twice'))
    assert tot('loss',8)<min(tot(k+str(j),8)for k in ('minus','plus')for j in range(7))
    axis=rows('Axis-residual')
    assert [int(r['bin'])for r in axis]==list(range(128))
    def rms(k):return sqrt(fsum(float(r[k])**2 for r in axis)/128)
    a=rms('offset_fit_ns')
    b=rms('best_line_ns')
    print('Plot RMS in ps: model %.3f, best equal steps %.3f, factor %.2f'%(1000*a,1000*b,b/a))
    assert a<1 and 2*a<b
    pts=rows('Axis-stages')
    assert len(pts)==7 and max(abs(float(r['residual_ps'])) for r in pts)<2000
    print('All specified decisions pass.')
if __name__=='__main__':check()
