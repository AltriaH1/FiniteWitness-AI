"""Conditional comparison. Four fixed alias integers and a 16 ns
scale, with neither stage times nor labelled response coefficients.
No such integers appear in ma_delay.py (the primary full search).
"""
import numpy as np
from ma_delay import MAIN,TAU,decode_common,finish
def options(peaks,rate,scale,upper=12800):
    ix=np.argmax(abs(rate)/scale)
    line=rate[ix]
    w=1/scale**2
    def proj(t):return np.exp(1j*TAU*t[...,None]*rate)
    def local(z):
        t=(np.arange(-int(abs(line)*upper)-2,int(abs(line)*upper)+2)+np.angle(z[ix])/TAU)/line
        W=TAU*rate*w/((TAU*rate)**2@w)
        for j in range(3):
            delta=np.angle(z*proj(t).conj())
            t+=delta@W
        res=(abs(proj(t)-z)**2)@w
        return t,res
    t,e=map(np.stack,zip(*(local(p)for p in peaks)))
    return t,e
def fixed(z,f):
    core,info=decode_common(z)
    if core is None:return info
    _,s,E=core
    B=784+f[0]/2
    R=np.r_[2,3,4,6,8,9,(2092+f[6])/B,-2*(2092+f[6])/B,
            (-2531+f[8])/B,(10+f[9])/B,(1265+f[10])/B*np.arange(1,5)]
    t,e=options(E,R[MAIN]/16,s,12600.)
    e[abs(t)>12600.]=np.inf
    u=e.argmin(1)
    raw=np.sort(abs(t[np.arange(len(u)),u]))/16
    v=finish(z,raw,R,core,info)
    v.update(score=float(e.min(axis=1).max()),B=B)
    v['accept']=bool(v['score']<3.5 and v['origin']<19 and v['support']>=42 and v['times'].sum()<B)
    for k in ('times','initial'):v[k]=v[k]/B
    return v
