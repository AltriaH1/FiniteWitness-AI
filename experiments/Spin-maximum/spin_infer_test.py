"""Held-out oscillator and adjacent-gap tests. See Spin-infer-plan.md.

First regenerate Spin-infer.csv and Spin-new-intervals.csv from their
separate calculations. The new intervals are used for the oscillator
work, the spin probabilities only for comparison.
"""
from spin_prices import Transform,coefficients,save_csv
from spin_trial import estimate
import spin_price_test as energy
import spin_poles as finite
import numpy as np
import math
import csv
import sys


def read(name):
    with open(name,encoding='ascii',newline='') as f:
        return {int(row['K']):row for row in csv.DictReader(f)}


def contacts(K,p,n):
    # Same scalar method as for the previous independent inputs. Use
    # a different truncation and only the interval midpoint here.
    rt = math.sqrt(K)
    a = K*(2*p-1)
    lam = a*a/rt
    m = n//4
    t = estimate(K,m,n,p)
    b,c,bk,ck = coefficients(K,n)
    al,d = bk/b,ck/(rt*c)
    H = Transform(np.sqrt(b),np.sqrt(2/math.pi*c))
    w = 1/(a*a-1)
    u = np.zeros(n)
    u[:m+1] = np.r_[1.,-t]/np.sqrt(b[:m+1])
    h = H.tr(u)/(1+w*(1-d))
    z = u-w*H.mul((1-d)*h)
    x = z/np.sqrt(al)
    y = np.sqrt(d/lam)*h
    norm = math.sqrt(2)*np.linalg.norm(x)
    # Half of the mass is in each parity. Omitted mass decays faster
    # on the even side, so set the common scale there.
    x,y = x/norm,y/norm
    pe = rt*al
    re = a*(1-1/pe)*np.sqrt(pe)*x
    ro = a*(1-1/d)*np.sqrt(d)*y
    J = 2*math.pi**(-.25)/(a*a-1)*(np.sqrt(b)@re)
    scale = 2*math.sqrt(2)*math.pi**(-.25)/(a*a-1)
    raw = scale*(np.sqrt(c)@ro)
    sub = scale*(np.sqrt(c[:n//4])@ro[:n//4])
    # Accelerate a sum with a j^(-3/2) tail, without a spin input.
    Jp = 2*raw-sub
    return J,raw,Jp,x,y


def checks(pred,interval):
    K = int(pred['K'])
    p = (float(interval['lower'])+float(interval['upper']))/2
    r = {key:float(val) for key,val in pred.items()}
    a = K*(2*p-1)
    print('K',K,'delta oscillator minus prediction %.4g'%(p-r['p']),flush=True)
    states,prices,adjacent = [],[],[]
    for n in (32768,131072):
        J,raw,Jp,x,y = contacts(K,p,n)
        for i in (16,64,256,1024,4096):
            even,odd = i**1.25*x[i],i**.75*y[i]
            states.append([K,n,i,p,p-r['p'],J,J/r['J'],raw,Jp,Jp/r['Jp'],
                           even,even/r['even_amp'],odd,odd/r['odd_amp']])
        print('contact ratios',n,J/r['J'],Jp/r['Jp'],
              'amplitude ratios',even/r['even_amp'],odd/r['odd_amp'],flush=True)
    _,_,bk,ck = coefficients(K,262144)
    for m in (16384,65536,262144):
        L = K*(2*m-1)
        for rho in (0.,2**-14):
            nu,sig,en,_,iters,res = energy.solve(K,m,bk,ck,rho)
            loss = (a-sig)/(2*K)
            measured = loss*(math.sqrt(L) if rho==0. else K*en)
            expected = r['hard' if rho==0. else 'mean']
            prices.append([K,m,L,rho,K*en,loss,measured,expected,measured/expected,
                           iters,res])
            print('price ratio',K,m,rho,measured/expected,'E',K*en,flush=True)
    for n in (128,512,2048,8192):
        for branch in ('odd+','even-'):
            u,e,_ = finite.solve(K,n,branch)
            v,f,_ = finite.solve(K,n+1,branch)
            odd = branch=='odd+'
            gap = (u-v)*n**1.5 if odd else (v-u)*n*n
            expected = .5*r['A'] if odd else -r['B']
            adjacent.append([K,n,branch,u,v,gap,expected,gap/expected,max(e,f)])
        print('gap ratios',K,n,*[q[-2] for q in adjacent[-2:]],flush=True)
    return states,prices,adjacent


def main(save):
    pred = read('Spin-infer.csv')
    certified = read('Spin-new-intervals.csv')
    states,prices,steps=[],[],[]
    for k in (9,11,31):
        a,b,c=checks(pred[k],certified[k])
        states.extend(a)
        prices.extend(b)
        steps.extend(c)
    if save:
        save_csv('Spin-infer-contacts.csv',
                 'K n i p delta J ratio_J raw_Jp Jp ratio_Jp even_amp ratio_even '
                 'odd_amp ratio_odd',states)
        save_csv('Spin-infer-prices.csv',
                 'K m cutoff rho mean_N loss scaled expected ratio iterations residual',
                 prices)
        save_csv('Spin-infer-gaps.csv',
                 'K n branch first second scaled expected ratio residual',steps)


if __name__=='__main__':
    main('--save' in sys.argv)
