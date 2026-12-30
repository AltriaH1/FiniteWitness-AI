"""Search clock aliases and all seven delays in fractions of a shot.
No training data, absolute time scale or path-shape template. Work on the
oriented phases extracted from an unlabelled cube. Optional Numba for speed.
"""
import numpy as np
import math
from numba import njit

@njit
def bestline(x, y, frac, count, cap, N):
    # Any candidate n for which the squared residual exceeds cap
    # can be discarded. Equality is retained until a fit is selected.
    best=cap
    arg=2*N+1
    # Direct loop lets each partial sum stop at its first failing term.
    for n in range(-N,N+1):
        f=n+frac
        v=0.
        for j in range(count):
            a=f*x[j]-y[j]
            a-=round(a)
            v+=a*a
            if v>=best:break
        if v<best:
            best=v;arg=n
    return best,arg

@njit
def scanblock(b0,b1,frac,c,g,p,r,h,nu,tol,cap,N,low,high,end,top):
    # Each row contains a base alias, the four individual aliases,
    # an edge permutation (signed, plus 1), seven refined delays
    # in shot periods, and four components of the fit error.
    result=np.zeros((b1-b0,top,24))
    counts=np.zeros((b1-b0,10),dtype=np.int64)
    for ib in range(b0,b1):
        B=ib+frac
        A=result[ib-b0]
        A[:,0]=cap
        used=np.zeros(8,dtype=np.int64)
        sums=np.zeros(8)
        error=np.zeros(8)
        orient=np.zeros(7,dtype=np.int64)
        z=np.zeros(7)
        yp=np.zeros(7)
        yr=np.zeros(7)
        yh=np.zeros(7)
        mx=1+math.ceil(3*B*(high-low))
        # Explicit depth-first stack. A frame explores +/- all unused
        # stages and all feasible integer turns of the third harmonic.
        branch=np.zeros(7,dtype=np.int64)
        for n in range(-N,N+1):
            slope=n+nu[0]
            r0=slope/B
            j=0
            branch[0]=0
            while j>=0:
                k=branch[j]
                if k>=14*mx:
                    j-=1
                    continue
                b=k//(2*mx)
                if (used[j]>>b)&1:
                    branch[j]=(b+1)*2*mx
                    continue
                s=1 if (k//mx)%2==0 else -1
                q=s*c[b]
                ka=math.ceil(3*B*(low+sums[j])-q)
                branch[j]+=1
                l=(ka+k%mx+q)/(3*B)
                if l-sums[j]>high:
                    branch[j]=(k//mx+1)*mx
                    continue
                a=l*slope-s*g[b]
                diff=a-round(a)
                if abs(diff)>tol:continue
                u=l+sums[j]
                rem=1<<(6-j)
                if rem*u+(rem-1)*low>=1. or rem*u+(rem-1)*high<=1.-end:continue
                counts[ib-b0,j]+=1
                sums[j+1]=u
                used[j+1]=used[j]|(1<<b)
                error[j+1]=error[j]+diff**2/(1+r0**2)
                z[j]=l-diff*r0/(1+r0*r0)/B
                orient[j]=s*(b+1)
                yp[j]=s*p[b]
                yr[j]=s*r[b]
                yh[j]=s*h[b]
                if j<6:
                    j+=1
                    branch[j]=0
                    continue
                budget=A[-1,0]-error[7]
                if budget<=0:continue
                Ep,np0=bestline(z,yp,nu[1],7,budget,N)
                if Ep>=budget:continue
                counts[ib-b0,7]+=1
                budget-=Ep
                Eh,nh=bestline(z,yh,nu[3],7,budget,N)
                if Eh>=budget:continue
                counts[ib-b0,8]+=1
                budget-=Eh
                Er,nr=bestline(z,yr,nu[2],7,budget,N)
                if Er>=budget:continue
                counts[ib-b0,9]+=1
                v=error[7]+Ep+Eh+Er
                idx=top-1
                while idx>0 and v<A[idx-1,0]:
                    A[idx,:]=A[idx-1,:]
                    idx-=1
                A[idx,0]=v
                A[idx,1]=ib
                A[idx,2]=n
                A[idx,3]=np0
                A[idx,4]=nr
                A[idx,5]=nh
                A[idx,6:13]=orient
                A[idx,13:20]=z
                A[idx,20]=error[7]
                A[idx,21]=Ep
                A[idx,22]=Er
                A[idx,23]=Eh
    return result,counts

def sweep(y,f,z0,z1,tol=.005,bound=.050,N=6400,low=.0064,high=.0096,end=.02048,top=3):
    c,g,p,r,h=y
    frac=f[0]/2
    nu=f[[10,6,8,9]]
    v=scanblock(z0,z1,frac,c,g,p,r,h,nu,tol,bound**2,N,low,high,end,top)
    a,b=v
    d=a.reshape(-1,a.shape[-1])
    good=d[d[:,0]<bound**2]
    return good[np.argsort(good[:,0])],b
