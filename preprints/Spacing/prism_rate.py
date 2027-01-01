"""Reference channels in the limiting Gaussian experiment from Prism-rate.md.

Dependency: NumPy. CPU only. Deterministic quadrature, no simulated records.
For precision, each message displaces the Gaussian exponent before integrating.
Run with --full to check larger g and --save to create the tables.
"""
from math import pi, sqrt, ceil, exp, log, comb, fsum
import csv
import sys
import numpy as np

C=1/sqrt(2*pi)


def psi(g,y):
    """Hermite function at scaled argument. Track binary scale separately."""
    a=np.ones_like(y)
    b=y.copy()
    scale=np.zeros_like(y)
    for j in range(1,g):
        a,b=b,(y*b-sqrt(j)*a)/sqrt(j+1)
        if j%32==0:
            large=np.abs(b)>2.**300
            a[large]*=2.**-256
            b[large]*=2.**-256
            scale[large]+=256*log(2)
    return sqrt(C)*(b if g else a)*np.exp(scale-y*y/4)


def balanced(g):
    """Fractions for plain parity, parity times sign, and random cosine phase."""
    from prism_orientation import step_limit
    weights=lambda j:comb(g+j,j)/(1<<(g+j))
    logp=-g
    lp=log(g)
    words=[]
    for j in range(g*2+100):
        if j:logp+=lp-log(j)
        words.append(weights(j)*exp(logp))
    return 2.**(-g),step_limit(g)*2.**(-g),fsum(words)/2,weights(g)


class Grid:
    def __init__(self,g,refine=1,multiple=1,width=1):
        self.g=g
        self.l=sqrt(g+.5)
        self.d=max(2,ceil(self.l/2/multiple))*multiple*refine
        self.h=1/(2*self.d)
        # The same Hermite samples serve all translated quadrature cells.
        self.width=width
        self.n=ceil((2*self.l+12+width)/self.h)
        self.t=(np.arange(-self.n,self.n)+.5)*self.h
        self.pad=2*(width*self.d+2)
        t=(np.arange(-self.n-self.pad,self.n+self.pad)+.5)*self.h
        nodes,weights=np.polynomial.legendre.leggauss(10)
        self.samples=[]
        for u,v in zip(nodes,weights):
            x=(1+u)*.5/self.d
            self.samples.append((x,v*.5/self.d,psi(g,t-x)))
        # Integrate the full normalized score and check its second moment.
        y=psi(g,self.t)
        err=abs(float(y@y)*self.h-1)
        assert err<2e-10,(g,self.d,err)

    def atom(self,lo,hi):
        """Dedicated symbol on [lo/d,hi/d]. Two choices cos(lambda*x),sin(lambda*x)."""
        assert -self.width*self.d<=lo<hi<=self.width*self.d
        t=self.t
        c=np.clip(t,lo/self.d,hi/self.d)
        q=np.zeros_like(t)
        j=np.zeros((2,t.size))
        for i in range(lo,hi):
            offset=self.pad-i*2
            for node,w,h in self.samples:
                x=i/self.d+node
                v=w*C*exp(-x*x/2)
                # sqrt(phi(t-x)/phi(t-c)) <= 1.
                gain=np.exp((x-c)*(2*t-x-c)/4)
                r=(v*gain)*h[offset:offset+t.size]
                q+=(v*gain)*gain
                j[0]+=np.cos(self.l*x)*r
                j[1]+=np.sin(self.l*x)*r
        assert np.min(q)>0
        # Reweight for the fallback symbol by sqrt(phi(t-c)/phi_2(t)).
        ratio=2**.25*np.exp(t*t/8-(t-c)**2/4)
        return q,j,ratio

    def channels(self,parts=1):
        """m dedicated intervals in [-1,0], plus one fallback.
        Use common phase. The mean and best are over this family only.
        """
        assert self.d%parts==0
        q0=np.ones_like(self.t)
        j0=np.zeros((2,self.t.size))
        gram=np.zeros((2,2))
        for i in range(parts):
            q,j,r=self.atom(-self.d+i*self.d//parts,-self.d+(i+1)*self.d//parts)
            gram+=.5*((j/q)@j.T)
            q0-=.5*q*r*r
            j0-=.5*j*r
        assert .49999998<=np.min(q0)<=1
        gram+=(j0/q0)@j0.T
        gram*=self.h
        eigen,vec=np.linalg.eigh(gram)
        assert eigen[0]>=-1e-13 and eigen[1]<1
        phase=float(np.arctan2(vec[1,1],vec[0,1])%pi)
        return [float(gram[0,0]),float(gram[1,1]),float(np.trace(gram)/2),float(eigen[-1]),phase]

    def quantized(self,m):
        """2m sign-labelled bins on [-3,3] and one fallback."""
        assert self.width>=3 and (6*self.d)%m==0
        result=0.
        for i in range(m):
            q,j,r=self.unmod(-3*self.d+6*self.d*i//m,-3*self.d+6*self.d*(i+1)//m)
            result+=self.h*np.sum(j*j/q)
        return float(result)

    def unmod(self,lo,hi):
        # Same displaced exponent, no trigonometric modulation.
        t=self.t
        c=np.clip(t,lo/self.d,hi/self.d)
        q=np.zeros_like(t)
        j=np.zeros_like(t)
        ratio=2**.25*np.exp(t*t/8-(t-c)**2/4)
        for i in range(lo,hi):
            offset=self.pad-i*2
            for node,w,h in self.samples:
                x=i/self.d+node
                v=w*C*exp(-x*x/2)
                r=np.exp((x-c)*(2*t-x-c)/4)
                q+=v*r*r
                j+=v*r*h[offset:offset+t.size]
        return q,j,ratio

    def balanced_step(self):
        """Independent integration of a balanced sign tag, truncated in clean X."""
        p,j,r=self.unmod(-self.width*self.d,0)
        a=j*r
        f=(-1)**self.g
        step=float(np.sum((f*a[::-1]-a)**2)*self.h)
        plain=float(np.sum((f*a[::-1]+a)**2)*self.h)
        return plain,step

def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    full='--full' in sys.argv
    rows=[]
    multi=[]
    for g in [1,2,3,4,6,8,12,16,24,32,48,64,100,144,256,400,576]+([1024,1600,2304,4096] if full else []):
        p,s,c,upper=balanced(g)
        if g<=24:
            a,b=Grid(g,refine=2,width=11).balanced_step()
            assert max(abs(p-a),abs(s-b))<5e-11,(g,p,s,a,b)
        ans=Grid(g).channels()
        better=Grid(g,refine=2).channels()
        err=max(abs(a-b) for a,b in zip(ans[:4],better[:4]))
        assert err<2e-8,(g,ans,better)
        rows.append([g,p,s,c,upper,*better,err])
        print('g=%4d mean=%10.7f best=%10.7f balanced_upper=%.7g err=%.2g'%(g,better[2],better[3],upper,err))
        if g in [1,4,16,64,256,1024]:
            m=round(sqrt(g))
            grid=Grid(g,multiple=m,width=3)
            for k in [1,2,4,8,16,32]:
                if k<=m:
                    multi.append([g,k+1,*grid.channels(k),2*k+1,grid.quantized(k)])
            multi.append([g,'','','','','','',6*m+1,grid.quantized(3*m)])
            print('   quantized at 6 sqrt(g)+1 symbols',multi[-1][-1])
    if '--save' in sys.argv:
        for name,header,data in [
          ('Prism-rate.csv','g parity step cosine_mean balanced_upper one_cos one_sin one_mean one_best phase max_abs_refinement',rows),
          ('Prism-messages.csv','g symbols cos sin mean best phase quantized_symbols quantized',multi)]:
            with open(name,'w',encoding='utf8',newline='') as out:
                w=csv.writer(out,lineterminator='\n')
                w.writerow(header.split())
                w.writerows(data)
    print('OK',len(rows),len(multi))


if __name__=='__main__':main()
