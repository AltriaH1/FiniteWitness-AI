"""Search over corner subarrays after the pairwise improvement step."""
from tw_opt import np,njit,cells,polish,energy

@njit
def box_try(st,side,wi,hj,corner,kind,tmp):
    # A candidate move inside a rectangle touching a corner.
    sx=0 if (corner&1)==0 else side-wi
    sy=0 if (corner&2)==0 else side-hj
    for i in range(wi):
        for j in range(hj):
            if kind==0:
                v,w=(i+1)%wi,j
            elif kind==1:
                v,w=(i+wi-1)%wi,j
            elif kind==2:
                v,w=i,(j+1)%hj
            elif kind==3:
                v,w=i,(j+hj-1)%hj
            elif kind==4:
                v,w=wi-1-i,j
            elif kind==5:
                v,w=i,hj-1-j
            elif kind==6:
                v,w=j,i
            elif kind==7:
                v,w=wi-1-j,hj-1-i
            elif kind==8:
                v,w=(i+2)%wi,j
            else:
                v,w=i,(j+2)%hj
            tmp[(sx+i)*side+sy+j]=st[(sx+v)*side+sy+w]


@njit
def patch_search(state,W,slot,ring,side,limit=4):
    tmp=state.copy()
    best=state.copy()
    total=energy(state,W,slot,ring)
    for _ in range(limit):
        old=total
        for i in range(1,side+1):
            for j in range(1,side+1):
                if min(i,j)>7 and max(i,j)<side:
                    continue
                for c in range(4):
                    if (i==side and c&1) or (j==side and c&2):
                        continue
                    for k in range(8):
                        if i<=1 and k in (0,1,4):
                            continue
                        if j<=1 and k in (2,3,5):
                            continue
                        if k>=6 and i!=j:
                            continue
                        if k>=4 and max(i,j)>7:
                            continue
                        tmp[:]=state
                        box_try(state,side,i,j,c,k,tmp)
                        s=energy(tmp,W,slot,ring)
                        if s>total+1e-5:
                            best[:]=tmp
                            total=s
        if old+1e-5>=total:
            break
        state[:]=best
        state,total=polish(state,W,slot,ring)
        best[:]=state
    return best,total


def patches(p,side,W,params):
    state=np.full(side*side,-1,dtype=np.int32)
    state[p[:,0]*side+p[:,1]]=np.arange(len(p))
    state,en=patch_search(state,W,*params,side)
    result=np.zeros((len(p),2),dtype=int)
    result[state[state>=0]]=cells(side)[state>=0]
    return result,en
