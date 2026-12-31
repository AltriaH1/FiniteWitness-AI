from tw_opt import np,njit,at,energy,polish,cells

@njit
def unroll(state,tmp,a,b,c,d,side,trans,dist):
    for u in range(a,b):
        for v in range(c,d):
            w=(u-a+dist)%(b-a)+a
            p=v*side+u if trans else u*side+v
            q=v*side+w if trans else w*side+v
            tmp[p]=state[q]


@njit
def cover(part,state,W,slot,ring):
    score=0.
    for t in range(len(part)):
        cell=part[t]
        i=state[cell]
        if i<0:
            continue
        score+=at(cell,i,-1,state,W,slot,ring)
    for p in range(len(part)):
        left=part[p]
        i=state[left]
        if i<0:
            continue
        for q in range(p):
            right=part[q]
            j=state[right]
            if j<0:
                continue
            for k in range(20):
                h=slot[left,k]
                if h<0:
                    break
                if h==right:
                    score-=W[ring[left,k],i,j]
                    break
    return score


@njit
def borders(start,W,slot,ring,side,limit=8):
    state=start.copy()
    tmp=state.copy()
    best=state.copy()
    total=energy(state,W,slot,ring)
    for _ in range(limit):
        # A new sweep begins from the polished state, including on the first move.
        tmp[:]=state
        old=total
        for trans in [0,1]:
            for width in [1,2,3,4]:
                for c in range(side-width+1):
                    d=c+width
                    if c>1 and d<side-1 and width>=2:
                        continue
                    for a in range(side-1):
                        for b in range(a+2,min(side+1,a+13)):
                            length=b-a
                            if length>6 and width>=4:
                                continue
                            part=np.empty(length*width,np.int32)
                            for u in range(a,b):
                                for v in range(c,d):
                                    part[(u-a)*width+(v-c)]=v*side+u if trans else u*side+v
                            own=cover(part,state,W,slot,ring)
                            for move in [1,-1,2,-2]:
                                if length==2 and move!=1:
                                    continue
                                if length<4 and abs(move)>1:
                                    continue
                                unroll(state,tmp,a,b,c,d,side,trans,move)
                                s=old+cover(part,tmp,W,slot,ring)-own
                                if s>total+1e-5:
                                    best[:]=tmp
                                    total=s
                            tmp[:]=state
        if old+1e-5>=total:
            break
        assert abs(total-energy(best,W,slot,ring))<.0005
        state[:]=best
        state,total=polish(state,W,slot,ring)
        best[:]=state
    return best,total


def strips(p,side,W,params):
    state=np.full(side*side,-1,dtype=np.int32)
    state[p[:,0]*side+p[:,1]]=np.arange(len(p))
    state,en=borders(state,W,*params,side)
    result=np.zeros((len(p),2),dtype=int)
    result[state[state>=0]]=cells(side)[state>=0]
    return result,en
