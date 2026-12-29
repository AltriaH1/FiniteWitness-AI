"""Recheck the finite quadrature estimates and all archive digests offline.
Only the Python standard library. Does not execute code from the archive.
"""
from pathlib import Path
from fractions import Fraction as Q
import math,json,hashlib,zipfile
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def cheb(n,a,d):
    # ((a+sqrt(d))^n+(a-sqrt(d))^n)/2
    return sum(math.comb(n,j)*a**(n-j)*d**(j//2)for j in range(0,n+1,2))
def check():
    k=256
    n=2*k+1
    c=[cheb(i,3,8)for i in range(k+1)]
    C=c[-1]
    s=sum((1+2*sum(c[1:i+1]))**2 for i in range(k+1))
    assert 12010*C*C<2000*s<12011*C*C
    m=Q(1,16*C*C)
    err=lambda l,x:(1+m)*l*(l+1)*x/10**500
    a=1-m*2*s-err(513,(2*n+1)*cheb(n,3,8))
    assert a>Q(6,25)
    start=1+(2*n-1)*2*(2*n+1)*(1+m)//a
    assert start==8443369<10**7
    # Signs under the factor 1+0.9 y.
    assert Q(63,640)-Q(285,2560)+err(514,4*C*C)<Q(-1,100)
    assert Q(63,160)+err(513,2*C*C)<Q(2,5)
    peak=Q(cheb(256,9,17),8**256)**2
    assert peak>10**109
    # The second degree uses U itself. Bound errors in all 514 moments.
    assert 2*m+Q(514,10**500)<Q(1,10**392)
    r=2*C+c[k-2]
    w=Q(15,8)*r*r
    signed=Q(17,64)-m*w+err(514,w)
    assert signed/(1+m)+Q(w,10**393)<0
    assert (Q(9,16)+err(512,C*C))/(1+m)+Q(C*C,10**393)<1
    print('513 | sufficient from',start)
    print('514 | required above 10^109 at 10^-393, 516 suffice at 10^-392')
def archive():
    path=D/'preprints'/'Arc-quadrature.zip'
    assert sha(path.read_bytes())=='6cca984419508d7efcd165b900be7f76100b421559cd05c028ead1a952f8b2e9'
    with zipfile.ZipFile(path)as z:
        stem='Arc-quadrature/'
        def read(n):return z.read(stem+n)
        lines=read('SHA256SUMS').decode('ascii').splitlines()
        pairs=[l.split('  ')for l in lines]
        assert len(set(z.namelist()))==len(z.namelist())==len(lines)+1
        assert len(set(n for _,n in pairs))==len(lines)
        for h,n in pairs:assert sha(read(n))==h
        for n in ['ArcGap.lean','OneDigit.lean','Arc-quadrature.md','Arc-quadrature.pdf','Arc-lab.html']:
            b=(path.parent/n).read_bytes()
            if n.endswith(('.md','.lean','.html')):b=b.replace(b'\r\n',b'\n')
            assert b==read(n)
        for n in ['kernel513.json','kernel514.json']:
            v=json.loads(read(n))
            assert sha(read(v['module']))==v['sha256']
            assert len(v['axiom_free'])==5 and v['axiom_free']==v['rejected']
        print('Archive checksums and duplicate files agree. Lean logs match both module digests.')
if __name__=='__main__':
    if not __debug__:raise SystemExit('assertions must be on')
    check()
    archive()
    print('Arithmetic and files only. Read sections 7-19 for the smooth construction.')
