"""Fixed predictions versus a separate finite-dimensional optimization.

The three-angle Toeplitz test is also compared against dense SVD for
small sizes. For mean excitation the auxiliary cutoff is varied at fixed
penalty parameter. Use --save to regenerate the two tables.
"""
from spin_prices import coefficients, Transform, wave, save_csv
import math
import numpy as np
import sys
import csv


def solve(K,m,bk,ck,rho,seed=None):
    # The quotient of A=K*M by I+rho*n in the compressed numbering.
    xx = 2*np.arange(m,dtype=float)
    wx = 1/np.sqrt(1+rho*xx)
    wy = 1/np.sqrt(1+rho*(xx+1))
    T = Transform(np.sqrt(2/math.pi*bk[:m])*wx,np.sqrt(ck[:m])*wy)
    x = np.zeros(m)
    x[0] = 1.
    if seed is not None:
        x[:min(m,len(seed))] = seed[:m]
    for n in range(121):
        t = T.mul(T.tr(x))
        t /= np.linalg.norm(t)
        change = np.linalg.norm(t-x)
        x = t
        if change < 3e-12:
            break
    y = T.tr(x)
    nu = np.linalg.norm(y)
    y /= nu
    res = np.linalg.norm(T.mul(y)-nu*x)
    assert res<5e-9,(m,K,rho,change,res)
    if m<=128:
        d = np.arange(m)
        dense = T.left[:,None]*T.right[None,:]/(2*d[None,:]+1-2*d[:,None])
        assert abs(np.linalg.svd(dense,compute_uv=False)[0]-nu)<2e-12
    ex,ey = x*wx,y*wy
    den = ex@ex+ey@ey
    energy = (xx@np.square(ex)+(xx+1)@np.square(ey))/den
    signed = nu*(1+rho*energy)
    return nu,signed,energy,x,n+1,res


def run(pred,cap):
    K = int(pred['K'])
    a = pred['a']
    hard,plain,mean,bj = [pred[key]for key in ('hard','naive','mean','penalty')]
    mmax = 2**cap
    _,_,bk,ck = coefficients(K,mmax)
    top0,top1,_ = wave(K,max(mmax,65536))
    hrows,mrows = [],[]
    for p in sorted(set(range(6,cap+1,2))|{cap}):
        m = 2**p
        L = (2*m-1)*K
        nu,sig,en,_,iters,res = solve(K,m,bk,ck,0.,top0)
        ctr = Transform(np.sqrt(2/math.pi*bk[:m]),np.sqrt(ck[:m]))
        x,y = top0[:m],top1[:m]
        raw = 2*(x@ctr.mul(y))/(x@x+y@y)
        assert raw<nu+1e-11 and nu<a
        copt = (a-nu)/(2*K)*math.sqrt(L)
        cflat = (a-raw)/(2*K)*math.sqrt(L)
        tail = (1-(x@x+y@y)/2)*math.sqrt(L)
        hrows.append([K,m,L,sig,raw,copt,hard,copt/hard,cflat,plain,cflat/plain,
                      copt/cflat,tail,pred['tail'],iters,res])
        print('hard',K,p,'coeff',format(copt,'.10g'),'predicted fraction',
              format(copt/hard,'.8f'),'plain',format(cflat/plain,'.8f'),
              'tail',format(tail/pred['tail'],'.8f'),'iter',iters,flush=True)
    # dyadic penalties in the compressed number units
    for p in [6,8,10,12,14]:
        rho = 2.**(-p)
        for q in sorted({min(cap-2,p+4),cap-2,cap}):
            m = 2**q
            nu,sig,en,_,iters,res = solve(K,m,bk,ck,rho,top0)
            t = rho*nu
            eps = math.sqrt(t/2)
            val = (a-nu)/eps
            cost = (a-sig)*en/2
            # E = K*en, loss in probability (a-sig)/(2K)
            assert 0<nu<sig<a and 0<en<2*m
            mrows.append([K,m,rho,t,eps,K*en,nu,sig,(a-sig)/(2*K),
                          cost,mean,cost/mean,val,bj,val/bj,4*eps*en/bj,iters,res])
            print('mean',K,p,q,'E',format(K*en,'.8g'),'predicted fractions',
                  format(cost/mean,'.8f'),format(val/bj,'.8f'),format(4*eps*en/bj,'.8f'),
                  'iter',iters,flush=True)
    return hrows,mrows


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    cap = 15 if '--short' in sys.argv else 18
    with open('Spin-price-predictions.csv',encoding='ascii') as f:
        pred = [{k:float(v)for k,v in row.items()}for row in csv.DictReader(f)]
    allhard,allmean = [],[]
    for row in pred:
        h,m = run(row,cap)
        allhard.extend(h)
        allmean.extend(m)
    if '--save' in sys.argv and cap==18:
        save_csv('Spin-price-hard.csv',
                 'K m L signed raw scaled predicted fraction raw_scaled raw_predicted '
                 'raw_fraction ratio scaled_tail predicted_tail iterations residual',allhard)
        save_csv('Spin-price-mean.csv',
                 'K m rho t eps E quotient signed loss scaled predicted fraction '
                 'penalized limit penalized_fraction energy_fraction iterations residual',allmean)


if __name__=='__main__':main()
