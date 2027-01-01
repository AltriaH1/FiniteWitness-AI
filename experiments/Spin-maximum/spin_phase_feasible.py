"""Build strictly positive witnesses inside the phase and magnitude boxes.
The optimizer is untrusted. Integer tests certify the rounded result.
"""
import sys
from math import pi
import numpy as np
from spin_tomography_checks import makepos
from spin_tomography import NAMES
from spin_phase import intervals
from spin_phase_certificate import UNIT,PLO,S,trig,positive

K=10**12


def rounded(M):
    out=[[(round(float(z.real)*K),round(float(z.imag)*K))for z in row]for row in M]
    out[7][7]=K-sum(out[i][i][0] for i in range(7)),0
    return out


def fits(M,D):
    assert len(M)==8 and all(len(row)==8 for row in M)
    assert sum(M[i][i][0] for i in range(8))==K
    for i in range(8):
        for j in range(8):
            a,b=M[i][j]
            assert type(a)==type(b)==int and M[j][i]==(a,-b)
            h,t=D[i,j]
            assert h>10000
            assert ((h-10000)*K)**2<(a*a+b*b)*UNIT**2<((h+10000)*K)**2
            x,y=trig(t)
            d=2*(abs(a)+abs(b))
            forward=a*x+b*y-d
            lateral=abs(a*y-b*x)+d
            assert forward>0 and 256*lateral<forward*PLO
    # Strictly positive even after removing 10^-9 on the diagonal.
    Q=[row.copy()for row in M]
    for i in range(8):Q[i][i]=Q[i][i][0]-K//10**9,0
    assert positive(Q)
    return True


def build(D):
    R=np.array([[h/UNIT*np.exp(1j*j*pi/256)for h,j in
                 [D[i,k]for k in range(8)]]for i in range(8)])
    return rounded(makepos(R)[-1])


def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    tables=intervals(sys.argv[1])
    assert len(tables)==9
    for name in NAMES:
        data=tables[name]
        assert fits(build(data),data)
        print(name,'strictly feasible in half-bin box')


if __name__=='__main__':main()
