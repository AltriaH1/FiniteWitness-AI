"""Predict the center of a missing square from a fixed annulus only."""
import numpy as np


def outer(d,r):
    centers=np.indices((d,d)).reshape(2,-1).T
    centers=centers[np.minimum(centers,d-1-centers).min(1)>=r-1]
    shifts=np.indices((2*r+3,2*r+3)).reshape(2,-1).T-r-1
    step=np.abs(shifts).max(1)
    shifts=shifts[step>=r]
    return centers,shifts


def annuli(x,c,d,r):
    """An indexed second moment is a function only of the two used rows.
    For each center supply the local detection mask and exactly that submatrix.
    No full-frame count, marginal of another site, or global inverse enters.
    """
    centers,a=outer(d,r)
    frame=np.full((d+2*r+2,)*2,-1,dtype=int)
    frame[c[:,0]+r+1,c[:,1]+r+1]=np.arange(len(c))
    offsets=centers[:,None,:]+a+r+1
    idx=frame[offsets[:,:,0],offsets[:,:,1]]
    visible=idx>=0
    y=x.astype(float)
    moment=y@y.T/y.shape[1]
    v=moment[idx[:,:,None],idx[:,None,:]]
    v=np.where(visible[:,:,None]&visible[:,None,:],v,0.)
    return centers,a,visible,v


def summaries(centers,a,H,V):
    M=len(centers)
    side=int(np.abs(a).max()-1)
    p=np.diagonal(V,axis1=1,axis2=2)
    cov=V-p[:,:,None]*p[:,None,:]
    sd=np.sqrt(np.maximum(p*(1.-p),1.e-8))
    R=cov/sd[:,:,None]/sd[:,None,:]
    I=np.eye(len(a))
    P=-np.linalg.inv(R+.06*I)
    sd=np.sqrt(-np.diagonal(P,axis1=1,axis2=2))
    P=P/sd[:,:,None]/sd[:,None,:]
    r2=(a*a).sum(1)
    rad=abs(a).max(1)
    inner=rad==side
    G=[];A=[];J=[]
    def stats(block,mask,vals,extra=True):
        for val in vals:
            t=np.where(mask,val,0)
            n=mask.sum(1)
            block.append(t.sum(1))
            if extra:
                block.append(np.where(n,np.where(mask,val,np.inf).min(1),0))
                block.append(np.where(n,np.where(mask,val,-np.inf).max(1),0))
    D=((a[:,None]-a)**2).sum(2)
    u,l=np.triu_indices(len(a),1)
    for ring in (r2==side**2,inner&(r2>side**2)&(r2<=side**2+1),
            inner&(r2>side**2+1),inner,~inner):
        mask=H&ring
        G.append(mask.sum(1))
        stats(A,mask,[p,p**2,p*(1-p)])
        for b in ((D>0)&(D<=2),(D==4)|(D==5)):
            f=b.astype(float)
            occupied=H@f
            mass=p@f
            stats(G,mask,[occupied])
            stats(A,mask,[mass,p+mass])
            stats(J,mask,[(R*f).sum(2),(P*f).sum(2)])
    # Opposite radial pairs approximately probe correlations across the hole.
    q=D[u,l]
    ri=inner[u];rj=inner[l]
    both=ri&rj
    signed=(a[u]*a[l]).sum(1)
    same=signed>=0
    for ii in [both&(q<=2),both&((q==4)|(q==5)),both&(q>=8)&same,
               both&~same,both&(((a[u]+a[l])**2).sum(1)==0),
               both&~same&(r2[u]<=side**2+1)&(r2[l]<=side**2+1),
               (ri!=rj)&(q==1),(ri!=rj)&(q==2),(ri!=rj)&((q==4)|(q==5)),
               ~ri&~rj&(q<=2)]:
        i=u[ii];j=l[ii]
        if len(i)==0:continue
        mask=H[:,i]&H[:,j]
        G.append(mask.sum(1))
        stats(A,mask,[p[:,i]*p[:,j],abs(p[:,i]-p[:,j])])
        stats(J,mask,[m[:,i,j]for m in (V,cov,R,P)])
        stats(J,mask,[abs(R[:,i,j]),abs(P[:,i,j])],False)
    return tuple(np.column_stack(b).astype('f') for b in (G,A,J))
