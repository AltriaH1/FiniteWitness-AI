"""Numerical proposals only. spin_enclose.py certifies any supplied vector."""
import numpy as np
def estimate(K,m,M,p):
 j=np.arange(max(m+2,M+1)*K+K,dtype=float)
 B=np.r_[1.,np.cumprod(1-.5/(1+j))]
 C=(2*np.arange(len(B))+1)*B
 s=K//2
 a=B[:(m+2)*K:K]/B[:m+2]
 d=C[s:(M+1)*K+s:K]/C[:M+1]/np.sqrt(K)
 mu=K*K*(2*p-1)**2
 b=mu/np.sqrt(K)
 w=1/(mu-1)
 gamma=a/(b-a)-w
 gamma[0]=0
 v=(1-d)/(1+w*(1-d))
 l=1<<(m+M).bit_length()
 kern=np.zeros(l)
 step=np.arange(-m,M)
 kern[step]=1./(2*step+1)
 fk=np.fft.rfft(kern)
 def f(x,s,j):return np.fft.irfft(np.fft.rfft(x,l)*s,l)[:j]
 x=np.zeros(m+1);x[0]=1
 D=2/np.pi*C[:M]
 for _ in range(10):
    r=f(x,fk,M)
    y=v[:M]*D*r
    z=f(y,fk.conj(),m+1)
    x=-gamma[:m+1]*B[:m+1]*z
    x[0]=1
 r=f(x,fk,M)
 y=D*r*v[:M]
 z=f(y,fk.conj(),m+1)

 return -x[1:]


def main():
    import csv
    cases=[(3,'0.7093641757','0.7093641762'),
           (5,'0.6411486240','0.6411486247'),
           (7,'0.6091202960','0.6091202967')]
    m,M=384,65536
    with open('Spin-trials.csv','w',encoding='utf8',newline='')as g:
        writer=csv.writer(g,lineterminator='\n')
        writer.writerow(['K','m','M','lower','upper',*['X'+str(i)+'_1e-19'for i in range(1,m+1)]])
        for k,p,q in cases:
            x=estimate(k,m,M,(float(p)+float(q))/2)
            writer.writerow([k,m,M,p,q,*[round(float(a)*10**19)for a in x]])


if __name__=='__main__':main()
