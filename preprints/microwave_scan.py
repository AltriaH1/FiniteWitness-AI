from microwave_order import *
from scipy.fft import rfft
from scipy.optimize import minimize_scalar
def scan(x,v,low=.01,high=200,label=''):
    # Coarse-grid search, 2048 samples/s, twofold zero padding.
    bins=1024
    tp=4*int(max(x)+1)
    grid=np.bincount(np.rint(bins*x).astype(int),weights=v)
    n=tp*bins
    w=rfft(grid,n=n,workers=1)[:int(high*tp)+1]
    norm=v@v
    p=np.square(abs(w))/norm
    p[:int(np.ceil(low*tp))]=0.
    top=np.argpartition(-p,400)[:400]
    pp=[]
    def f(y):
        return -abs(np.exp(-2j*np.pi*y*x)@v)**2/norm
    for k in top[np.argsort(-p[top])]:
        if any(abs(k/tp-r)<2/max(x)for r,b in pp):continue
        fit=minimize_scalar(f,bounds=((k-1)/tp,(k+1)/tp),method='bounded',options={'xatol':1e-11})
        pp.append((fit.x,-fit.fun))
        if len(pp)==12:break
    print(label,' '.join('%.7f/%.2f'%z for z in pp),flush=True)
    return pp
def prep(t):
    a=next(a for temp,a,f in series()if temp==t)
    X=a[1:,2]
    wall=a[:,5]
    r=rankdata(X)
    y=(X<=.01).astype(float)
    return a,X,wall,r-r.mean(),y-y.mean()
if __name__=='__main__':
    a,X,wall,r,y=prep(47)
    previous=wall[:-1]
    for clock,val,label in [(previous,y,'previous short'),(previous,r,'previous ranks'),(wall[1:],y,'end short'),(wall[1:]-X,y,'pseudo-start short'),(np.cumsum(a[:,2])[:-1],r,'live ranks')]:
        scan(clock,val,label=label)
    for v,label in [(r,'rank'),(y,'short')]:
        lags=np.correlate(v,v,'full')[len(v)-1:]/(v@v)
        print(label,'serial',lags[1:18].round(4),'max_lag',np.argmax(abs(lags[1:100]))+1,flush=True)
    for u,label in [(a[1:,3],'I'),(a[1:,4],'V'),(np.diff(wall)-X,'overhead')]:
        scan(previous,u-u.mean(),label=label)
