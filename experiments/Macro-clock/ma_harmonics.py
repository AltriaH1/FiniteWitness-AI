"""Timing harmonics and their response in the reported count. Development."""
from ma_dispersion import *
from scipy.optimize import minimize_scalar
def obs(i):
    f=root/f'stat{i:03}-100000.npy'
    w=np.load(f,allow_pickle=False)
    assert w.shape==(100000,5,8)
    return w
def rootfreq(v):
    y=v-v.mean(); n=len(y)
    assert n==100000
    a=range(23900,24501)
    k=a.start+abs(np.fft.rfft(y)[a.start:a.stop]).argmax()
    r=np.arange(n)*(2j*np.pi/n)
    q=minimize_scalar(lambda f:-abs(y@np.exp((k+f)*r)),bounds=(-1,1),method='bounded',options={'xatol':1e-6})
    return (k+q.x)/n/3
def four(v,f,g=0):
    n=len(v); y=v-v.mean(0)
    return 2*np.exp(-2j*np.pi*(np.arange(n)+g)*f)@y/n
def collapse(w):
    H,T,Z,U,D=w.sum(2).T
    return np.c_[T/H.mean(),Z,H],D.mean()
def report(i):
    w=obs(i);y,s=collapse(w)
    a,p=collapse(w[:,:,:4]);b,q=collapse(w[:,:,4:])
    f=rootfreq(y[:,0])
    print('i f ref',i,round(f,11),round(125e6/(1569+f),8),'physical hypothesis')
    print('sensitivity',s)
    for k in (2,3,4,6,8):
        g=k*(1+f)/2
        t,z,c=four(y,g)
        A=four(a,g);B=four(b,g)
        print(k,*np.round([abs(t),np.angle(t),abs(z),np.angle(z),abs(c),(z/t).real,(z/t).imag,abs(A[0]),abs(B[0]),np.angle(A[0]/B[0])],3))
    t=y[:,0];n=len(t)
    sp=abs(np.fft.rfft(t-t.mean(),n=4*n))*2/n
    from scipy.signal import find_peaks
    peaks=find_peaks(sp,distance=20,height=.067)[0]
    print('frequencies')
    for k in sorted(peaks,key=lambda v:-sp[v])[:40]:
        q=k/(4*n)
        # a line from a multiple of 125 MHz / 2^a / 3^b, where the harmonic is modest
        fit=[]
        for den in range(1,65):
            for num in range(1,den*5+1):
                g=(1569+f)*num/den
                dist=abs(abs(g-round(g))-q)*n
                if dist<1:fit.append((den,num,round(dist,3)))
        print(round(q,7),round(sp[k],4),fit[:1])
if __name__=='__main__':
    for i in sys.argv[1:]:report(int(i))
