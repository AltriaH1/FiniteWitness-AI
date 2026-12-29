"""Recheck the finite quadrature estimates and all archive digests offline.
Only the Python standard library. Does not execute code from the archive.
"""
from pathlib import Path
from fractions import Fraction as Q
import math,json,hashlib,zipfile
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def check():
    M=32
    avg=lambda i:Q(0)if i%2 else Q(1,1-i*i)
    F=1-avg(M)
    F2=Q(3,2)-2*avg(M)+avg(2*M)/2
    assert F2-Q(3,2)*F==Q(512,1396395)>0
    assert Q(3,2)*49**2*500==1800750
    # In (2-z-z^-1)J the order-eight denominator reduces to order six.
    # The minus sign comes from -(z-1)^2/z. The lowest power is -125.
    def coeff(k):
        d=k+125
        return -sum((-1)**j*math.comb(8,j)*math.comb(d-32*j+5,5)
                    for j in range(9) if 32*j<=d)
    I=sum(coeff(k)*avg(k)for k in range(-125,126))/M**8
    assert I==Q(216835603013409233432249953175250628122546602,
                117352327852550368913489078357355847006282275450375)
    assert Q(85,10**6)**2 < I/250 < Q(86,10**6)**2
    assert 1341**2<1800750 and 4*Q(86,10**6)/(1341-2)<Q(257,10**9)
    print('Degree 128 | more than 1,800,750 grains | over a quarter in the cap')
    print('Center chord < 86/10^6 inside cap | minimum pair chord < 257/10^9')
def archive():
    path=D/'preprints'/'Latitude-cubature.zip'
    assert sha(path.read_bytes())=='1b2877bdcef3d15f88166738b31d744df853961521eac4b695fed21abc9530fa'
    with zipfile.ZipFile(path)as z:
        stem='Latitude-cubature/'
        def read(n):return z.read(stem+n)
        lines=read('SHA256SUMS').decode('ascii').splitlines()
        pairs=[l.split('  ')for l in lines]
        assert len(set(z.namelist()))==len(z.namelist())==len(lines)+1
        assert len(set(n for _,n in pairs))==len(lines)
        for h,n in pairs:assert sha(read(n))==h
        for n in ['Latitude.lean','Latitude-cubature.md','Latitude-cubature.pdf','Latitude-lab.html']:
            b=(path.parent/n).read_bytes()
            if n.endswith(('.md','.lean','.html')):b=b.replace(b'\r\n',b'\n')
            assert b==read(n)
        for n in ['kernel_latitude.json']:
            v=json.loads(read(n))
            assert sha(read(v['module']))==v['sha256']
            assert len(v['axiom_free'])==5 and v['axiom_free']==v['rejected']
        print('Archive checksums and duplicate files agree. Lean log matches the module digest.')
if __name__=='__main__':
    if not __debug__:raise SystemExit('assertions must be on')
    check()
    archive()
    print('Arithmetic and files only. Read sections 4-17 for the general theorems.')
