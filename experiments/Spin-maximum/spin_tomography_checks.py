"""Checks on graph-derived states from Figure S5. See Spin-tomography.md.

Python 3.10+, pypdf, NumPy, SciPy. Use original PDF with the digest in
equator_extract.py. Does not save reconstructed matrices or original artwork.
"""
import csv
import sys
import numpy as np
from spin_tomography import (NAMES,PEAKS,source,geometric,palette,decode,targets,
                             normstates,fidelity,curves,rms)
from math import pi


def save_table(save,stem,header,rows):
    if save:
        with open('Spin-tomography-'+stem+'.csv','w',encoding='ascii',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(header.split())
            for row in rows:
                w.writerow([format(t,'.9f') if isinstance(t,(float,np.floating))else t for t in row])


def tests(pdf,save=False):
    x=source(pdf)
    G=list(geometric(x))
    idx,steps=palette(G)
    paths=list(curves(x))
    assert len(paths)==9
    theta=np.linspace(0,.6,1201)
    print('projection max errors',np.array([a[-2:] for a in G]).max(0))
    print('color pairs',len(steps),'inferred final rank',steps[-1,0])
    states=[]
    audits=[]
    results=[]
    for k,t0 in enumerate(targets()):
        name=NAMES[k]
        R,T,U=[decode(g,h,c,idx) for g,h,c,_,_ in G[3*k:3*k+3]]
        H,P,v=normstates(R)
        states.append((R,H,P))
        X=np.outer(t0,t0)
        xp,yp,marker=paths[k]
        trace=R.trace()
        mineig=float(v.min())
        repair=-v[v<0].sum()
        errm=abs(abs(T)-abs(X)).max()
        errc=abs(T-X).max()
        paired=abs(R-R.conj().T).max()
        # An angle interval for the rotated target from its colors alone.
        # Compare with the dashed peak marker, without using it in decoding.
        u=np.triu_indices(8,1)
        i,j=[w[abs(T[u])>1e-4] for w in u]
        delta=np.angle(U[i,j]*np.conj(T[i,j]))
        low=np.max((delta-pi/256)/(j-i))
        high=np.min((delta+pi/256)/(j-i))
        audits.append([name,trace.real,trace.imag,paired,mineig,repair,errm,errc,
                       low,high,marker,PEAKS[k]])
        print(name,'trace/anti/min/tmag/tfull',*[format(s,'.7f') for s in
            (trace.real,paired,mineig,errm,errc)],'angles',*[round(s,5) for s in (low,marker,high)])
        f=np.interp(theta,xp,yp)
        for mode in (['table','S2']if k==3 else ['table']):
            t=t0.copy()
            if mode=='S2':t[6]*=-1
            y=fidelity(H,t,-theta)
            back=fidelity(H,t,theta)
            fixed=fidelity(P,t,-theta)
            p=theta[y.argmax()]
            for typ,fun in [('q',lambda y:y),('root',lambda y:np.sqrt(y.clip(0)))]:
                fit=fun(y)
                pp=abs(fit.max()-PEAKS[k])
                rr=rms(fit-f)
                results.append([name,mode,typ,y.min(),p,fit.max(),pp,rr,
                        abs(fit-f).max(),rms(fun(back)-f),rms(fun(fixed)-f),
                        abs(fun(fixed)-fit).max(),int(pp<.015 and rr<.015)])
                print(' ',mode,typ,'peak/rms/back/PSD',*[format(s,'.6f') for s in
                  (pp,rr,rms(fun(back)-f),rms(fun(fixed)-f))])
    save_table(save,'geometry','panel trace_real trace_imag anti_max min_eig clip_TD target_mag_max target_complex_max rot_low rot_high marker printed',audits)
    save_table(save,'fidelity','panel vector observable min_q angle_peak peak abs_peak_error rmse max_abs reverse_rmse clip_rmse clip_max_change both_pass',results)
    return states


from scipy.optimize import minimize_scalar
from spin_three_scans import rot,bounds
from spin_axis_certificate import read,TARGET
from equator_recover import panels


def precess(L):
    # Real y rotation after a virtual z phase ramp. In this basis
    # Ry(theta) V = V diag(exp(-i*m*theta)).
    A=rot(L,-pi/2)
    m=np.arange(-L,L)+.5
    V=(1j**(m+.5))[:,None]*A
    assert abs(rot(L,.43)@V-V*np.exp(-1j*m*.43)).max()<2e-14
    return A


def u5():
    L=4
    A=precess(L)
    m=np.arange(-L,L)+.5
    phi=pi*np.array([-.850,-.305,0,.305,.850])
    B=A[:L,:]*np.exp(-1j*phi[:,None,None]*m)
    Q=np.einsum('rsi,rsj->ij',B.conj(),B)/5
    assert abs(Q.imag).max()<1e-14
    v,b=np.linalg.eigh(Q.real)
    opt=b[:,-1]*np.sign(b[0,-1])
    print('U5 maximum',v[-1],'gap',v[-1]-v[-2],'vector',opt)
    for mode in ('table','S2'):
        t=targets()[3]
        if mode=='S2':t[6]*=-1
        s=(t@Q@t).real
        print('U5',mode,'score',s,'residual',np.linalg.norm(Q@t-s*t),
              'overlap2',(t@opt)**2)


def coeffs(L,H):
    # For a row amplitude A[ell] Z(t), the probability is a Fourier
    # polynomial in t with frequencies j-i.
    A=precess(L)
    d=2*L
    sl=slice(4-L,4+L)
    f=np.zeros((d,8),complex)
    f[0]=H.diagonal().real
    B=A[:,:,None]*H[sl,sl]*A[:,None,:]
    for n in range(d):
        f[n,sl]=(2 if n else 1)*B.diagonal(n,axis1=1,axis2=2).sum(1)
    return f


def expo(t,d):
    return np.exp(1j*np.asarray(t)[...,None]*np.arange(d))


def extremum(v,sign):
    # Rank every local extremum on the periodic grid, refine in its bracket.
    n=2048
    h=2*pi/n
    val=lambda t:sign*(expo(t,len(v))@v).real
    y=val(h*np.arange(n))
    if np.ptp(y)<1e-13:return 0.,val(0)*sign
    maxima=np.flatnonzero((y>=np.roll(y,1))&(y>=np.roll(y,-1)))
    res=[]
    for i in maxima:
        u=minimize_scalar(lambda x:-val(x),bounds=(h*(i-1),h*(i+1)),
                          method='bounded',options={'xatol':1e-12})
        res.append((-u.fun,-float(u.x%(2*pi))))
    z,t=max(res)
    return -t,sign*z


def score_op(L,w,t):
    A=precess(L)
    m=np.arange(-L,L)+.5
    B=A*np.exp(-1j*t[:,None,None]*m)
    return np.einsum('rli,rl,rlj->ij',B.conj(),w,B)/len(t)


def assess(states,save):
    out=[]
    for (L,support),raw in read().items():
        name={4:'S7-U3',3:'S9-U3',2:'S10-3'}[L]
        R,H,P=states[NAMES.index(name)]
        w=np.array(raw)/10000
        sl=slice(4-L,4+L)
        d=2*L
        t=2*pi*np.arange(len(w))/89
        def best(M):
            f=coeffs(L,M)
            z=np.einsum('rf,fl,rl->f',expo(t,d),f[:,sl],w)/len(w)
            return extremum(z,+1)
        theta,score=best(H)
        Q=score_op(L,w,t+theta)
        assert abs(np.trace(H[sl,sl]@Q)-score)<1e-12
        cap=TARGET[L,support]/10000
        vraw=np.trace(R[sl,sl]@Q)
        herm=np.trace(((R+R.conj().T)/2)[sl,sl]@Q).real
        clipped=best(P)[1]
        # Conditional on per-entry magnitude and phase errors before
        # normalizing. A deviation from trace one is accounted for separately.
        # Off-diagonal bound from the chord; diagonal phases are fixed.
        D=abs(R[sl,sl])
        edge=2*np.sin(pi/512)*D
        np.fill_diagonal(edge,0)
        drift=(np.abs(Q)*(edge+1e-5)).sum()+abs(herm-score)
        drift2=(np.abs(Q)*(2*np.sin(pi/256)*D*(1-np.eye(d))+1e-5)).sum()+abs(herm-score)
        # A tighter alternative: only the real loss against Q matters.
        z=R[sl,sl]*Q.T
        def budget(angle):
            cost=np.maximum(z.real,0)*(1-np.cos(angle))+abs(z.imag)*np.sin(angle)
            np.fill_diagonal(cost,0)
            return abs(herm-score)+np.sum(cost+1e-5*abs(Q))
        half=budget(pi/256)
        whole=budget(pi/128)
        vals=[name,support,cap,H[sl,sl].trace().real,theta,score,score-cap,
              vraw.real,vraw.imag,herm,clipped,clipped-cap,drift,drift2,half,whole]
        print(name,support,'angle/score/gap/clip/b1/b2',*[round(q,7) for q in
              (theta,score,score-cap,clipped,half,whole)])
        out.append(vals)
    save_table(save,'scores','panel support cap trace_active theta score margin raw_real raw_imag herm_unscaled clip_score clip_margin budget_halfbin budget_onebin real_halfbin real_onebin',out)


def align(f,marker,den,sgn):
    d=len(f)
    r=sgn*2*pi*np.arange(len(marker))/den
    # Real Fourier expansion of the squared positive-mass error.
    a=f[:,:4].sum(1)
    b=np.c_[np.zeros((len(r),d-1)),expo(r,d)*a]/2
    b[:,d-1]=a[0].real-marker
    b[:,:d-1]=b[:,:d-1:-1].conj()
    cost=np.mean([np.convolve(v,v)for v in b],axis=0)[2*d-2:]
    cost[1:]*=2
    angle,mse=extremum(cost,-1)
    output=(expo(r+angle,d)@f).real
    err=rms(output[:,:4].sum(1)-marker)
    assert abs(mse-err**2)<1e-10
    return err,angle,output


def cross(states,file,save):
    records=[]
    t=targets()
    for p in panels(file):
        if p.name not in NAMES:continue
        k=NAMES.index(p.name)
        L=(p.N+1)//2
        modes=dict(hermitian=states[k][1],clipped=states[k][2],table=np.outer(t[k],t[k]))
        if k==3:
            u=t[k].copy()
            u[6]*=-1
            modes['S2']=np.outer(u,u)
        m=len(p.positive)
        for mode,H in modes.items():
            f=coeffs(L,H)
            for den in (m-1,m):
                options=[align(f,p.positive,den,s)for s in [1,-1]]
                best=int(options[1][0]<options[0][0]-1e-10)
                for j,(err,angle,out) in enumerate(options):
                    assert abs(out.sum(1)-1).max()<1e-12
                    spec=bounds(p,out)
                    assert abs(err-spec[5])<1e-12
                    records.append([p.name,mode,den,1-2*j,int(best==j),angle,err,
                                out.min(),*spec[:4]])
                    if j==best and den==m-1:
                        print(p.name,mode,'dir',1-2*j,'angle/marker/TV/range',
                             *[round(v,6)for v in (angle,err,spec[1],spec[0],spec[2])])
    save_table(save,'transfer','panel model denominator sign min_marker_rmse_fit origin marker_rmse min_probability tv_low tv_mid tv_high tv_maxrow',records)


from scipy.optimize import minimize
def makepos(R,tol=.999,mu=1e-7):
    i,j=np.triu_indices(8,1)
    D=(abs(R)+abs(R.T))/2
    diag=D.diagonal()+(1-np.trace(D))/8
    v=D[i,j]
    m=R[i,j]/abs(R[i,j])
    eps=tol*pi/256
    def mat(x):
        b=m*(v+x[28:])*np.exp(1j*x[:28]/v)
        A=np.diag(diag+0j)
        A[i,j]=b
        A[j,i]=b.conj()
        return A
    def f(x):
        M=mat(x)
        ev,U=np.linalg.eigh(M)
        d=np.minimum(ev-mu,0.)
        N=(U*d)@U.conj().T
        c=N[i,j]*M[i,j].conj()
        return d@d*5e11,2e12*np.r_[c.imag/v,c.real/(v+x[28:])]
    res=minimize(f,np.zeros(56),jac=True,method='L-BFGS-B',bounds=[(-s*eps,s*eps)for s in v]+[(-7e-6,7e-6)]*28,
                 options={'maxiter':2500,'ftol':1e-14,'gtol':1e-10,'maxcor':45})
    M=mat(res.x)
    return res.nit,abs(res.x[:28]/v).max(),np.linalg.eigvalsh(M)[0],np.max(abs(abs(M)-abs(R))),M


def feasible(states,save):
    checks=[]
    for k,(R,H,P) in enumerate(states):
        n,d,e,h,M=makepos(R)
        assert abs(M.trace()-1)<1e-13
        assert abs(M-M.conj().T).max()<1e-14
        phase=np.max(abs(np.angle(M/R)))
        assert e>1e-8 and phase<pi/256 and h<1e-5
        np.linalg.cholesky(M)
        checks.append([NAMES[k],n,phase,h,e])
        print(NAMES[k],'positive example steps/max phase/max radius/min eigenvalue',n,phase,h,e)
    save_table(save,'feasible','panel steps max_phase_change max_radius_change min_eig',checks)


def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    save='--save' in sys.argv
    states=tests(sys.argv[1],save)
    u5()
    assess(states,save)
    cross(states,sys.argv[2],save)
    feasible(states,save)


if __name__=='__main__':main()
