"""Inspect other periodic timing displacements by detector group.
Within-channel power of time contrasts, initial 100,000 shots.
"""
from ma_field import *
from scipy import fft
from scipy.signal import find_peaks
from scipy.ndimage import median_filter
def power(M):
    n=len(M)
    v=M.sum(1)-(M!=0).sum(1)*0.
    S=np.zeros((n//2+1,8,2))
    for g in range(8):
        a=M[:,:,g]
        hits=(a!=0).sum(0)
        b=(a-(a!=0)*(a.sum(0)/hits)).astype(np.float32).T.copy()
        sigma=b.std(axis=1)
        x=b.mean(0)
        S[:,g,0]=abs(fft.rfft(x,workers=1))**2*128/n/np.mean(sigma**2)
        b-=x
        for j in range(0,128,16):
            v=fft.rfft(b[j:j+16]/sigma[j:j+16,None],axis=1,workers=1)
            S[:,g,1]+=(v.real**2+v.imag**2).sum(axis=0)/n
    return S
def peaks(S,i):
    n=2*(len(S)-1)
    F=inputs(i)[1]
    f0=F[0]/2
    for g,G in enumerate((slice(4),slice(4,8))):
        for d in [1,0]:
            P=S[:,G,d].sum(1)
            H=find_peaks(P,distance=6)[0]
            top=H[np.argsort(-P[H])]
            print('bank',g,'space'if d else 'row')
            k=np.arange(-96,97)
            def assign(x):
                a,b=divmod(k*f0-x+.5,1)
                j=np.argmin(abs(b-.5))
                return k[j],(b[j]-.5)*n
            sig=top[:38] if d else top[:24]
            for h in sig:
                a,e=assign(h/n)
                print('%d %.6f %7.1f'%(h,h/n,P[h]),a if abs(e)<2.5 else '-',np.round(S[h,G,d],1))
if __name__=='__main__':
    for t in sys.argv[1:]:
        i=int(t)
        path=base/f'full-spectrum{i:03}.npy'
        if not path.exists():
            S=power(raw(i,0,100000))
            with path.open('xb')as f:np.save(f,S,allow_pickle=False)
        peaks(np.load(path),i)
