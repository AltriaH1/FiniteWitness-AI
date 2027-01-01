"""Linear recovery of a finite projection from equatorial spin probabilities.

Python 3.10+ and NumPy. See Equator-theory, Equator-plan and Equator-grid.
Run equator_extract.py on the cited PDF to create Equator-bins.csv first.
"""
import csv
from dataclasses import dataclass
from fractions import Fraction as F
from math import comb,pi,sqrt
from functools import lru_cache
from pathlib import Path
import sys
import numpy as np

TOL=5e-5
SPINS={'S7':7,'S8':7,'S9':5,'S10':3,'S11':1}


@dataclass
class Panel:
    name:str
    N:int
    lo:np.ndarray
    hi:np.ndarray
    mid:np.ndarray
    ylo:np.ndarray
    yhi:np.ndarray
    positive:np.ndarray
    halfwidth:np.ndarray

    def selected(self):
        r=(7-self.N)//2
        return slice(r,8-r)

    def data(self):
        a=self.mid[:,self.selected()]
        w=a.sum(1)
        return a/w[:,None],1-w


def panels(path='Equator-bins.csv'):
    table={}
    with open(path,encoding='utf8',newline='')as f:
        for row in list(csv.reader(f))[1:]:
            name=row[0]
            items=table.setdefault(name,[])
            assert len(items)==int(row[1]) and len(row)==12
            items.append([float(x)for x in row[2:]])
    for name,items in table.items():
        v=np.array(items)
        lo=v[:,:8]/256
        hi=lo+1/256
        assert np.all((lo>=0)&(hi<=1))
        y=v[:,8]
        l=np.maximum(lo[:,:4].sum(1),1-hi[:,4:].sum(1))
        r=np.minimum(hi[:,:4].sum(1),1-lo[:,4:].sum(1))
        ylo=np.maximum(l,y-TOL)
        yhi=np.minimum(r,y+TOL)
        assert np.all(ylo<=yhi)
        # Euclidean projection of all bin centers onto the two-sum box.
        # With equal bin widths the shift is constant within each half.
        total=np.clip((1+lo[:,:4].sum(1)-lo[:,4:].sum(1))/2,ylo,yhi)
        mid=lo.copy()
        mid[:,:4]+=((total-lo[:,:4].sum(1))/4)[:,None]
        mid[:,4:]+=((1-total-lo[:,4:].sum(1))/4)[:,None]
        assert (mid>=lo-1e-14).all() and (mid<=hi+1e-14).all()
        assert max(abs(mid.sum(1)-1))<2e-15
        yield Panel(name,SPINS[name.split('-')[0]],lo,hi,mid,ylo,yhi,y,v[:,9])


def B(n,k):return comb(n,k)if 0<=k<=n else 0


@lru_cache(None)
def K(N):
    return np.array([[sum((-1)**i*B(r,i)*B(N-r,k-i)for i in range(k+1))
                      for r in range(N+1)]for k in range(N+1)],dtype=np.int64)


def diag(N,h,i):
    v=B(N,i)
    return F(v,2)*sum(F(1,v+B(N,i+u))for u in (-h,h))


def kernel(N,h,what):
    # Solve in rationals after removing the known binomial radicals.
    freq=h if what=='z' else 0
    L=N-freq
    col=[]
    for i in range(1+L//2):
        goal=F(1,B(N-i,h)+B(i+h,h)) if freq else diag(N,h,i)
        def q(b):return F(B(i,b)*B(L-i,b),B(freq+b,b))
        col.append((goal-sum(q(b)*v for b,v in enumerate(col)))/q(i))
    return [sum(c*int(K(N)[freq+2*b,r])for b,c in enumerate(col))for r in range(N+1)]


def weights(N,h,what):
    return np.array([float(t)for t in kernel(N,h,what)])


def grid(m,kind):
    return 2*pi*np.arange(m)/(m-1 if kind in ('A','Amean') else m)


def fitpanel(p,theta,learn=None):
    # The first k+1 discrete Gram polynomials span the functions of degree <=k.
    # Each has definite parity and mixes only orders with the same parity.
    m,d=p.shape
    if learn is None:learn=np.ones(m,dtype=bool)
    q=np.linalg.qr(K(d-1).T.astype(float))[0]
    u=p@q
    est=np.zeros_like(u)
    for k in range(d):
        j=np.arange(-k,k+1,2)
        X=np.exp(1j*np.outer(theta,j))
        a,_,rank,_=np.linalg.lstsq(X[learn],u[learn,k],rcond=None)
        assert rank==len(j)
        z=X@a
        assert max(abs(z.imag))<1e-11
        est[:,k]=z.real
    return est@q.T


def residuals(p,theta):
    q=fitpanel(p,theta)
    z=p-q
    index=np.arange(len(p))
    held=[]
    for keep in [0,1]:
        train=index%2==keep
        zz=p-fitpanel(p,theta,train)
        held.append(float(np.sum(zz[~train]**2)))
    parity=(-1.)**np.arange(p.shape[1])
    r1=z[:,:p.shape[1]//2].sum(1)
    return [float((z*z).sum()),*held,float(np.linalg.norm(r1)),float(np.linalg.norm(z@parity)),
            float(abs(z).max()),float(q.min())]


def coeff(m,kind,k,h):
    theta=grid(m,kind)
    nums=np.arange(-k,k+1,2)
    assert h in nums
    X=np.exp(1j*np.outer(theta,nums))
    if kind=='Amean':
        X=X[:-1]
        c=np.linalg.pinv(X)[list(nums).index(h)]
        return np.r_[c[0]/2,c[1:],c[0]/2]
    return np.linalg.pinv(X)[list(nums).index(h)]


def filters(N,h,what,m,kind,mode='K'):
    # For the unweighted full grid B or the endpoint-averaged A,
    # multiplying the data by the fixed kernel then Fourier averaging works.
    # For the literal A, fit the allowed modes at each spin order first.
    freq=h if what=='z' else 0
    w=weights(N,h,what)
    u=K(N).T.astype(float) if mode=='K' else np.linalg.qr(K(N).T.astype(float))[0]
    fac=np.linalg.solve(u,w)
    series=np.zeros((m,N+1),dtype=complex)
    for k in range(freq,N+1,2):
        v=u[:,k]
        series+=np.outer(coeff(m,kind,k,freq),v*fac[k])
    if kind!='A':
        # K is the planned direct polynomial fit. In the orthonormal
        # Gram fit, w also has components of degree < freq. In an exact
        # model they contribute zero to harmonic freq, by construction.
        projected=w-u[:,:freq]@fac[:freq]
        if mode=='K':assert max(abs(projected-w))<1e-12
        assert np.max(abs(series-np.outer(coeff(m,kind,freq,freq),projected)))<1e-12
    return series


def linear_bounds(attributes,coefs):
    # Sharp extrema of a real linear functional of each eight-bin row.
    # Allocate in increasing order inside each half. The slope can change
    # only at an endpoint or at a multiple of the bin width in either half.
    lo,hi=attributes.lo,attributes.hi
    y0,y1=attributes.ylo,attributes.yhi
    n=len(lo)
    assert coefs.shape==lo.shape
    L=lo[:,:4].sum(1)
    R=lo[:,4:].sum(1)
    shifts=np.arange(5)/256
    trial=np.column_stack([y0,y1,L[:,None]+shifts,1-R[:,None]-shifts])
    ys=np.clip(trial,y0[:,None],y1[:,None])
    def extreme(c):
        vals=(c*lo).sum(1)[:,None]+np.zeros_like(ys)
        for span,total in [(slice(0,4),ys-L[:,None]),(slice(4,8),1-ys-R[:,None])]:
            ranked=np.sort(c[:,span],axis=1)
            for i in range(4):
                vals+=np.clip(total-i/256,0,1/256)*ranked[:,i,None]
        return vals.min(1).sum()
    return extreme(coefs),-extreme(-coefs)


def bounds(panel,c):
    # Conditional central-subspace probabilities for d<8.
    a,_=panel.data()
    z=float((a*c).sum())
    s=panel.selected()
    if panel.N==7:return linear_bounds(panel,c)
    total=panel.mid[:,s].sum(1)
    lower=panel.lo[:,s].sum(1)
    assert min(lower)>.5
    # Rowwise ratio error around the mid estimate using denominator >= lower.
    dev=(c-(c*a).sum(1)[:,None])/lower[:,None]
    outside=np.zeros_like(panel.mid)
    outside[:,s]=dev
    # Each row interval for its centered numerator contains zero.
    l,u=linear_bounds(panel,outside)
    assert l<1e-11 and u>-1e-11
    return z+l,z+u


def response(panel,h,kind):
    p,_=panel.data()
    m,N=len(p),panel.N
    d=filters(N,h,'D',m,kind).real
    c=filters(N,h,'z',m,kind)
    D=(d*p).sum()
    Z=(c*p).sum()
    L,U=bounds(panel,d)
    x0,x1=bounds(panel,c.real)
    y0,y1=bounds(panel,c.imag)
    assert L-1e-11<=D<=U+1e-11 and x0-1e-11<=Z.real<=x1+1e-11 and y0-1e-11<=Z.imag<=y1+1e-11
    r0=np.hypot(max(x0,-x1,0),max(y0,-y1,0))
    r1=np.hypot(max(abs(x0),abs(x1)),max(abs(y0),abs(y1)))
    alt=(filters(N,h,'D',m,kind,'gram')*p).sum().real
    altz=(filters(N,h,'z',m,kind,'gram')*p).sum()
    return dict(h=h,D=D,Dlo=L,Dhi=U,real=Z.real,imag=Z.imag,
                length=abs(Z),lo=r0,hi=r1,best=D+abs(Z),
                best_lo=L+r0,best_hi=U+r1,gramD=alt,gramZ=abs(altz))


def margin(table,mode):
    j=table[-1]['h']
    if j==1:return (0,1,0)
    a,b,c,d={'point':('D','length','D','length'),
             'lower':('Dlo','lo','Dhi','hi'),
             'upper':('Dhi','hi','Dlo','lo')}[mode]
    choices=[]
    for y in table[:-1]:
        h=y['h']
        u=table[-1][a]-y[c]
        v=table[-1][b]
        w=y[d]
        arg=min(1,(h*h*w/(j*j*v))**(1/(j*j-h*h)))if v>0 else 1.
        choices.append((u+v*arg**(j*j)-w*arg**(h*h),h,arg))
    return min(choices)


def spreads(table):
    return [max(r[a]for r in table)-min(r[b]for r in table)
            for a,b in [('best','best'),('best_lo','best_hi'),('best_hi','best_lo')]]


def analysis(data,save=False):
    errors=[]
    values=[]
    margins=[]
    for p in data:
        obs,lost=p.data()
        m=len(obs)
        fits=[]
        for kind in ('A','B','Amean'):
            if kind!='Amean':
                r=residuals(obs,grid(m,kind))
                fits.append(r)
                errors.append([p.name,kind,p.N,m,lost.mean(),lost.max(),*r])
            table=[response(p,h,kind)for h in range(1,p.N+1)]
            values.extend([[p.name,kind,*r.values()]for r in table])
            best=[margin(table,mode)for mode in ('point','lower','upper')]
            spread=spreads(table)
            margins.append([p.name,kind,*best[0],best[1][0],best[2][0],*spread])
            if p.name in ('S7-7','S8-coherent'):
                z=table[-1]
                print(p.name,kind,'contrast & limits',*['%.7f'%z[a]for a in ('length','lo','hi')],
                      'margin',' '.join('%.5f'%t[0]for t in best),
                      'spread',' '.join('%.5f'%t for t in spread))
        print(p.name,'outside %.5f'%lost.mean(),'sse %.5f %.5f'%(fits[0][0],fits[1][0]),
              'A/B full even odd',np.round(np.array(fits[0][:3])/fits[1][:3],4))
    if save:
        def write(s,head,rows):
            with open('Equator-'+s+'.csv','w',encoding='utf8',newline='')as f:
                w=csv.writer(f,lineterminator='\n')
                w.writerow(head.split())
                w.writerows(rows)
        write('response','panel grid '+' '.join(table[0].keys()),values)
        write('check','panel grid N samples outside max_outside sse holdodd holdeven positive_l2 parity_l2 max_residual min_fit',errors)
        write('margin','panel grid gap_to_second competitor visibility gap_lo gap_hi spread spread_lo spread_hi',margins)
    return errors,values,margins


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    analysis(list(panels()),'--save'in sys.argv)
