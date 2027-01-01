"""Independent checks for Phase-resilience.md. Run in this directory with Python
3.10+ and NumPy. No files from the experimental analysis are needed.
"""
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial, sqrt
import sys, csv
import numpy as np
from spin_phase_family import disk, raise_variance


def exact(m):
    assert type(m) == int and m >= 2
    b2, c = F(17,25), F(3,5)
    d = b2 + F(9,50*m)
    beta = b2 + F(9,25*m) + F(1,20*m*m)
    r = (m*beta-1)/(m-1)
    t = F(13,100*m*m)
    def threshold(x):
        return (1+((2*x-1)/c)**2)/2
    assert 0 < r < 1 and b2*beta - d*d == F(1,625*m*m)
    assert threshold(d)-beta == t
    assert ((1-beta)/(m-1)**2 - t)*100*m*m*(m-1)**2 == 19*m*m-10*m-18 > 0
    assert r + (1-r)/(m-1) > threshold(d)
    db = d-t
    rb = r-t
    bb = rb + (1-rb)/m
    assert db > b2 and 0 < rb < 1 and bb == beta - t*F(m-1,m)
    assert bb - threshold(db) == 3*t/m - 2*(t/c)**2 > 0
    assert (2*d-1)/c <= 1 and (2*db-1)/c > 0
    root = F(1,20*m)
    e = root**2
    coeff = 2*d+F(16,25)-beta+F(1,m)
    assert coeff == F(33,25)+F(1,m)-F(1,20*m*m) < 2
    scaled = (F(1,20*m*m)+coeff*e)*m*m
    assert scaled < F(55,1000) < F(235,1000)**2
    lo = F(9,50)-(m+F(9,50))*e
    assert lo > F(178,1000)
    M = F(5,4)*root
    assert F(9,50)+F(16,25)*e+F(8,5)*M <= F(48,100)**2
    D = F(235,1000*m)
    hi = m*(F(4,5)*M + F(48,100)*D + F(4,5)*(F(2,5)*e + F(7,4)*root*D))
    assert hi < F(172,1000) < lo
    return d,beta,r,t,e,t/(1+t),lo,hi


def matrix(m,d,r):
    H = np.eye(m+4,dtype=complex)
    H[2,:2] = np.array([1,1j])/sqrt(2)
    H[3,:3] = [.4,.4,.4*(1-1j)/sqrt(2)]
    H[4:,3] = d
    H = H+H.conj().T-np.eye(m+4)
    H[4:,4:] = r+(1-r)*np.eye(m)
    return H


def nodes(m,drop,d,beta):
    # -1 denotes the full system at the modified parameters d', beta'.
    for h,k in product([-1,1], repeat=2):
        p = .25
        if drop == -1 or drop >= 3:
            z = [1,h,(1+h*1j)/sqrt(2)]
            if drop == 3:
                u = k*sqrt(beta)
            else:
                z += [.8+.6j*k if h == 1 else k]
                u = 1j*k*(2*d-1)/.6 if h == 1 else k
        else:
            if drop == 2:
                z = [1,h*1j]
                G = sum(z)
            else:
                z = [1,(1-1j+h*sqrt(3)*(1+1j))/sqrt(8)]
                G = 1+1j-1j*sqrt(2)*z[-1]
                p *= 1+h/sqrt(3)
            w = 1j*k*G/sqrt(2)
            z += [.4*G + sqrt(.68)*w]
            u = d/sqrt(.68)*w
            if drop == 0:
                z = np.conj(z)
                z[1] *= 1j
                u = u.conjugate()
        yield p,np.array(z),u


def direct(m,drop,d,beta,r):
    tail = m-int(drop>=4)
    law = list(nodes(m,drop,d,beta))
    law = list(raise_variance(law, r+(1-r)/tail))
    assert abs(sum(p for p,_,_ in law)-1) < 1e-13
    R = 0.
    for p,z,u in law:
        assert p >= 0 and max(abs(abs(z)-1)) < 1e-13
        vector = np.array(disk(u,tail))
        assert abs(vector.mean()-u) < 1e-13 and max(abs(abs(vector)-1)) < 1e-13
        if tail <= 5:
            for perm in permutations(vector):
                a = np.concatenate([z,perm])
                R += (p/factorial(tail))*np.outer(a,a.conj())
        else:
            a = np.r_[z,np.full(tail,vector.mean())]
            v = np.outer(a,a.conj())
            avg = (abs(vector.sum())**2 - np.vdot(vector,vector).real)/(tail*(tail-1))
            v[-tail:,-tail:] = avg+(1-avg)*np.eye(tail)
            R += p*v
    return R


def check(m):
    row = exact(m)
    d,beta,r,t = map(float,row[:4])
    R = matrix(m,d,r)
    assert np.linalg.eigvalsh(R)[0] > -1e-13
    assert np.linalg.matrix_rank(R,tol=1e-10) == m+3
    errors = []
    for drop in range(m+4):
        J = np.arange(m+4) != drop
        W = direct(m,drop,d,beta,r)
        errors.append(np.max(abs(R[J][:,J] - W)))
    Y = direct(m,-1,d-t,beta-t*(1-1/m),r-t)
    Z = np.eye(m+4)
    Z[3:,3:] = 1
    errors.append(np.max(abs((Y+t*Z)/(1+t)-(R+t*np.eye(m+4))/(1+t))))
    assert max(errors) < 1e-11
    print(m+4,'labels, deletions and white mixture, residual',format(max(errors),'.3g'))
    return [m+4,m+4,*[str(x)for x in row]]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    rows = [check(m) for m in [*range(2,17),32,64,96]]
    for m in [*range(17,4097),10**6,10**50]:
        exact(m)
    if '--save' in sys.argv:
        with open('Phase-resilience.csv','w',encoding='ascii',newline='')as f:
            w = csv.writer(f,lineterminator='\n')
            w.writerow('n deletions d beta r t lower_epsilon upper_epsilon residual_lower residual_upper'.split())
            w.writerows(rows)
