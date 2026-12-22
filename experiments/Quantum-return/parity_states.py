"""Explicit six-qubit alternatives for all 21 times. No inversion routines.
The parity_limits.py checks use rational intervals. Here a second,
floating-point check constructs states and evaluates the Born rule.
Data by Zhu et al. (2025), Zenodo 14058873, CC BY 4.0.
"""
from pathlib import Path
import json, argparse,hashlib
import numpy as np
import h5py

def cat(n,phase,weight=0):
    # Complement pair of charges weight and n-weight.
    x=np.zeros(1<<n,complex)
    i=(1<<weight)-1
    x[i]=1.
    x[-1-i]=np.exp(1j*phase)
    return x/np.sqrt(2)

def polar(coeff):
    a=[complex(coeff[0])]
    a.extend(complex(u,v) for u,v in zip(coeff[1::2],coeff[2::2]))
    return np.abs(a),np.angle(a)

def realize(coeff):
    """
    Return (mixture weight, size of left block, state vector) triples.
    Zero left size is used only for the six-site cat. The Bell factor
    in pure lower harmonics is in the zero-slope (01,10) subspace.
    """
    amp,phase=polar(coeff)
    if amp.sum()>1+2e-14:raise ValueError('outside parity body')
    mass=amp[3]
    pair=min(mass,1-mass)
    terms=[]
    def add(w,left,v):
        assert w>=-2e-14 and len(v)==64
        if w>0:terms.append((w,left,v))
    def prod(w,m,alpha):
        h=(phase[3]-alpha)/2
        g=(phase[3]+alpha)/2
        add(w,m,np.kron(cat(m,h),cat(6-m,g)))
    add(mass-pair,0,cat(6,phase[3]))
    for k in range(3):
        take=min(amp[k],pair)
        prod(2*take,3-k,phase[k])
        pair-=take
        add(amp[k]-take,2,np.kron(cat(2,0,1),cat(4,phase[k],2-k)))
    # Cancel lower terms with opposite constant phases.
    for a in (0.,np.pi):prod(pair,3,a)
    add(1.-sum(q[0] for q in terms),1,np.eye(1,64,dtype=complex)[0])
    assert abs(sum(q[0] for q in terms)-1)<1.e-13
    for _,m,v in terms:
        assert abs(np.linalg.norm(v)-1)<1.e-14
        if m:assert np.linalg.matrix_rank(v.reshape(1<<m,-1),tol=1.e-13)==1
    assert abs(sum(w for w,m,_ in terms if not m)-max(0.,2*mass-1))<1.e-13
    return terms

def born(terms,angles):
    # Full 64 by 64 density, independent of the sampling angles.
    rho=sum(w*np.outer(v,v.conj()) for w,_,v in terms)
    assert abs(rho.trace()-1)<2.e-13
    assert np.linalg.eigvalsh(rho).min()>-2.e-13
    flip=np.array([[0.,1.],[1.,0.]])
    M=flip
    for _ in range(5):M=np.kron(M,flip)
    charges=np.array([j.bit_count() for j in range(64)])
    values=[]
    for a in angles:
        u=np.exp(-1j*a*charges)
        value=np.trace(M@(u[:,None]*rho*u.conj()[None,:]))
        assert abs(value.imag)<1.e-14
        values.append(value.real)
    return np.asarray(values)

def check(coeff,angles):
    terms=realize(coeff)
    c=np.asarray(coeff)
    design=np.column_stack([np.ones_like(angles)]+
        [f(k*angles) for k in (2,4,6) for f in (np.cos,np.sin)])
    curve=born(terms,angles)
    err=np.max(abs(curve-design@c))
    assert err<1.e-13
    return terms,curve,float(err)

def verify(folder,file):
    path=folder/'W1.8_parity.h5'
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='024b74d982cad405fe11cf4b8cbae8467f689ea1b28847154c78f5becd532480'
    with h5py.File(path,'r') as f:
        angles=np.asarray(f['gammas'],dtype=float)
        data=np.asarray(f['parities'],dtype=float).mean(axis=0)
    doc=json.loads(file.read_bytes())
    assert data.shape==(21,41) and len(doc['coefficients'])==21
    print('ns   terms   full-cat fraction   error (stored angles)')
    maxerr=0.
    for j,(row,z) in enumerate(zip(data,doc['coefficients'])):
        terms,y,e=check(np.array(z)/doc['denominator'],angles)
        full=sum(w for w,m,_ in terms if m==0)
        err=np.max(abs(row-y))
        assert err<.05 and ((full>0)==(j<5))
        print(f'{5*j:3d} {len(terms):6d} {full:19.9f} {err:22.9f}')
        maxerr=max(maxerr,e)
    # Check edges of the construction as well as random phases.
    rng=np.random.default_rng(775174)
    for k in range(256):
        a=rng.dirichlet([.5]*5)
        if k<5:a=np.eye(5)[k]
        if 5<=k<8:a=(np.eye(5)[k-5]+np.eye(5)[3])/2
        phase=rng.uniform(-np.pi,np.pi,3)
        z=a[1:4]*np.exp(1j*phase)
        c=np.r_[a[0]*(-1)**k,np.column_stack((z.real,z.imag)).ravel()]
        _,_,e=check(c,rng.uniform(-4.,4.,11))
        maxerr=max(maxerr,e)
    print('Maximum Born/series discrepancy across data and 256 controls',maxerr)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('folder',type=Path)
    a.add_argument('--file',type=Path,default=Path('parity_curves.json'))
    opt=a.parse_args()
    verify(opt.folder,opt.file)
