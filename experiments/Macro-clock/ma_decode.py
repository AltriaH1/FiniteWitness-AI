from ma_field import *
from scipy.optimize import least_squares,linear_sum_assignment
B0=np.array([6,12,24,49,98,195,391])+np.array([.11189,.18287,.48264,-.02537,-.36084,.37421,-.39429])
def freqpar(f):
 ref=(1569+f[0]-1)/2.
 r=np.array([*K,(2092+f[6])/ref,-2*(2092+f[6])/ref,(-2531+f[8])/ref,(10+f[9])/ref])
 return ref,r
def centered(z):
 return z-z.mean(axis=1,keepdims=True)
def index(z):
 return np.exp(1j*TAU*z)
def rms(z):
 return np.sqrt(np.mean(abs(z)**2,(1,2)))
def getf(m):
 z=m[2:2+len(L)]
 t=m[1].real
 return z,t
def feature(w,f):
 b,r=freqpar(f)
 return index(r[:,None]*(BITS@w)[None,:])[:,:,None]
def fitfield(m,f,w):
 z,t=getf(m)
 e=feature(w,f)
 v=centered(e)
 a=(v.conj()*centered(z)).sum(1)/(abs(v)**2).sum(1)
 q=v*a[:,None,:]
 C=(z-e*a[:,None,:]).mean(1)
 return a,C,centered(z)-q

def tr(i=124,sel=tuple(range(10))):
 m,f=inputs(i)
 def error(w):
    r=fitfield(m,f,w)[-1][list(sel)]
    return np.r_[r.real.ravel(),r.imag.ravel()]
 ls=least_squares(error,B0,ftol=1e-11,xtol=1e-11)
 w=ls.x
 a,c,r=fitfield(m,f,w)
 z,t=getf(m)
 print('TRAIN',i,'ns',np.array2string(w*16,precision=7,floatmode='fixed'))
 print('var gain',np.round(1-(rms(r)/rms(centered(z)))**2,3))
 print('common',np.round(abs(c.mean(1)),3),'bin',np.round(rms(centered(z)-r),3))
 return w,a,c,z,t

def predict(TR,m,f,which=1):
 w,a,c,zt,tt=TR
 z,t=getf(m)
 e=feature(w,f)
 _,r=freqpar(f)
 base=index(r[:,None]*(t.mean(0)-tt.mean(0))[None,:]*which/16000)*a
 # The phase reference is invariant to a permutation of columns.
 corr=(z.mean((1,2))/zt.mean((1,2)))
 pp=corr/abs(corr)
 Y=centered(z)
 X=centered(e*base[:,None,:]*pp[:,None,None])
 return X,Y

def evaluate(X,Y,weights=None):
 if weights is not None:
    X=X*weights[:,None,None]
    Y=Y*weights[:,None,None]
 x=X.transpose(1,0,2).reshape(128,-1)
 y=Y.transpose(1,0,2).reshape(128,-1)
 C=(abs(x)**2).sum(1)[None,:] -2*(y@x.conj().T).real
 row,idx=linear_sum_assignment(C)
 nearest=np.argmin(C,axis=1)
 return np.count_nonzero(nearest==row),np.count_nonzero(idx==row)
def test(ts,ls):
 for i in ls:
  m,f=inputs(i)
  X,Y=predict(ts,m,f)
  z,t=getf(m)
  g=(X.conj()*Y).sum((1,2))/(abs(X)**2).sum((1,2))
  print('i',i,'simple',evaluate(X,Y),'cut',evaluate(X[:-1],Y[:-1]),'main',evaluate(X[:6],Y[:6]),'gain',round(1-np.sum(abs(X-Y)**2)/np.sum(abs(Y)**2),3))
  print('projected',np.round(abs(g),2),'ph deg',np.round(np.angle(g,deg=True)).astype(int))
