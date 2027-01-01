"""From four spin optima to oscillator costs, without oscillator inputs.

Requires spin_poles.py and spin_prices.py for the Toeplitz spin operator
and CSV formatting. No oscillator wave or oscillator eigenvalue is read.
"""
from spin_poles import solve, save_csv
import math
import sys


def predict(K,n):
    c,rc,_ = solve(K,n,'even-')
    d,rd,_ = solve(K,4*n,'even-')
    f,rf,_ = solve(K,n,'odd+')
    g,rg,_ = solve(K,4*n,'odd+')
    p = (4*d-c)/3
    a = K*(2*p-1)
    A0 = math.sqrt(n)*(f-p)
    A1 = math.sqrt(4*n)*(g-p)
    A = 2*A1-A0
    B = 4*n*(c-d)/3
    J = math.sqrt(8*K*A/(a*a-1))
    Jp = 4*B*J/(3*A)
    tail = math.sqrt(K/2)*J**2/math.pi
    hard = math.sqrt(2*K)*A*math.log((a+1)/(a-1))/math.pi
    b = 1/(1/math.sqrt(a-1)+1/math.sqrt(a+1))
    mean = b**2*J**4/16
    even_amp = -Jp/(4*math.sqrt(math.pi))
    odd_amp = J/(2*math.sqrt(math.pi))
    print(K,n,'limit %.13f J %.9g Jp %.9g hard %.9g mean %.9g'%(
           p,J,Jp,hard,mean),flush=True)
    return [K,n,c,d,f,g,p,a,A0,A1,A,B,J,Jp,even_amp,odd_amp,tail,hard,mean,
            max(rc,rd,rf,rg)]


if __name__=='__main__':
    rows = [predict(K,4096) for K in (9,11,31)]
    if '--save' in sys.argv:
        save_csv('Spin-infer.csv',
                 'K n low1 low4 high1 high4 p a A0 A1 A B J Jp even_amp odd_amp '
                 'tail hard mean max_residual',rows)
