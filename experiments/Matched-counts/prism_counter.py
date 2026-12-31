"""Finite matched readouts and scoring functions. Python 3.10+, NumPy.
For each record the predictor sees only a weighted sum. The target requires
the complete count, used to calculate the score on an archived record.
"""
from fractions import Fraction as F
from math import comb
import numpy as np

N=64
HALF=32
CODE={'O':(1,)*29+(3,)*15+(5,)*15+(7,)*5,
      'M':(1,)*28+(2,)*6+(4,)*20+(6,)*6+(7,)*4}
MAX=184
P0=F(comb(N,HALF),2**N)
ORDERS=(0,1,2,3,4)
BLUR=(0,1,2,3,4)


def validate():
    a,b=CODE.values()
    assert len(a)==len(b)==N and sum(a)==sum(b)==MAX
    assert all(i%2 for i in a)
    assert sum(x%2==0 for x in b)==32
    for j in range(6):
        assert sum(x**j for x in a)==sum(x**j for x in b)
    assert sum(x**6 for x in a)-sum(x**6 for x in b)==720
    assert sum(x*x for x in a)==784


def count_table(code):
    # Exact coefficient counts. Each row sums to binomial(64,k) < 2^63.
    w=CODE[code]
    a=np.zeros((N+1,MAX+1),dtype=np.int64)
    a[0,0]=1
    for i,x in enumerate(w):
        a[1:i+2,x:]+=a[0:i+1,:-x].copy()
    assert all(sum(map(int,t))==comb(N,j) for j,t in enumerate(a))
    if code=='O':
        k,y=np.nonzero(a)
        assert (k%2==y%2).all()
    return a


def target(d):
    return [(-1)**(d-(j-HALF))*comb(d,j-HALF) if HALF<=j<=HALF+d else 0 for j in range(N+1)]


def reference(a,d,b):
    # c[y] counts strings with sum y. r[y] sums the signed target on them.
    # Blur adds a sum of b fresh fair zero-or-one variables to the readout.
    t=target(d)
    c=[sum(map(int,x)) for x in a.T]
    r=[sum(k*int(v) for k,v in zip(t,x)) for x in a.T]
    prior=F(sum(r),1<<N)
    for _ in range(b):
        c=[x+y for x,y in zip(c+[0],[0]+c)]
        r=[x+y for x,y in zip(r+[0],[0]+r)]
    assert sum(c)==2**(N+b) and sum(r)==prior*sum(c)
    post=[F(num,den) if den else F(0) for num,den in zip(r,c)]
    value=sum(v*(g-prior)**2 for v,g in zip(c,post))/sum(c)/P0**2
    return prior,post,value


def kernel(a,d,b):
    prior,post,value=reference(a,d,b)
    # For each true count and original code value, integrate both the
    # prediction and its square over every possible added count.
    g=np.array(post,float)
    filt=np.array([comb(b,j)/2**b for j in range(b+1)])
    m=np.convolve(g,filt,mode='valid')
    m2=np.convolve(g*g,filt,mode='valid')
    p=float(prior)
    w=np.array(target(d))[:,None]
    gain=(2*w*(m-p)+p*p-m2)/float(P0**2)
    assert abs(np.sum(gain*a)*2.**-N-float(value))<1e-10
    return gain,float(value)


def model():
    validate()
    output={}
    for name in CODE:
        cnt=count_table(name)
        for d in ORDERS:
            for b in BLUR:output[name,d,b]=kernel(cnt,d,b)
    return output


if __name__=='__main__':
    if not __debug__:raise RuntimeError('keep assertions enabled')
    table=model()
    for d in ORDERS:
        print('d',d)
        for b in BLUR:
            o,m=(table[tag,d,b][1] for tag in CODE)
            print('%d   O=%.10g   M=%.10g   O/M=%.10g'%(b,o,m,o/m))
