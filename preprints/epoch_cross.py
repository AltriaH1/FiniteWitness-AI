"""Exact continuation and global comparison through the three crossing boxes.
Only the standard library. All arithmetic for decisions is rational.
"""
from epoch_bend import (Q,J,L,V,T,YEAR,MINF,MAXF,MAXZ,NS,SPEED,ANGLES,cos_sin,
                        dot,root_up,Calendar,evaluate,D,json,invert,combinations)
from check_epoch import inverse_rows
from math import prod

PREC=10**32
ZMIN=Q(3,4)
DG=Q(8*V*(J+L),T**2)


def rnd(q):
    return Q(round(q*PREC),PREC)


def up(q):
    assert q>=0
    return Q((q*PREC)//1+1,PREC)


class Polynomial(dict):
    # Keys are sorted tuples of variable indices, allowing repetitions.
    @staticmethod
    def poly(v):
        return v if isinstance(v,Polynomial) else Polynomial({():Q(v)})

    def __neg__(self):
        return Polynomial({i:-a for i,a in self.items()})

    def __add__(self,x):
        out=Polynomial(self)
        for i,a in self.poly(x).items():
            out[i]=out.get(i,0)+a
        return out

    __radd__=__add__

    def __sub__(self,x):
        return self+(-x)

    def __rsub__(self,x):
        return (-self)+x

    def __mul__(self,x):
        y=self.poly(x)
        out=Polynomial()
        for i,a in self.items():
            for j,b in y.items():
                m=tuple(sorted(i+j))
                out[m]=out.get(m,0)+a*b
        return out

    __rmul__=__mul__

    def __truediv__(self,x):
        return self*Q(1,x)


def system(c,targets,sgn,ref,x):
    f0,v0,n0=ref
    size=len(targets)
    edge=size<6
    assert size in (4,5,6) and len(x)==size+8+int(edge)
    # Unknowns a, Delta, b, radius, n_xyz, lambda, [mu], weights.
    z=[Polynomial({():a,(i,):Q(1)})for i,a in enumerate(x)]
    a,d,b,h=z[:4]; n=z[4:7]
    lam=z[7];mu=z[8]if edge else 0
    w=z[-size:]
    f=f0+sgn*d/YEAR
    v=v0+sgn*b
    eq=[]
    mom=[sum(w),0,0,-1]
    K=[-lam*j+mu*q for j,q in zip(n,n0)]
    for wi,(t,R,m,pat)in zip(w,targets,strict=True):
        s=t+dot(R,n)
        lin=f+v*8*s/T**2
        quad=4*s*s/T**2
        eq.append(a+sgn*(f*s+v*quad)+h*pat-m)
        mom[1]+=wi*s/YEAR
        mom[2]+=wi*quad
        mom[3]+=wi*pat
        for j in range(3):K[j]+=sgn*wi*lin*R[j]
    eq.extend(mom)
    eq.extend(K)
    eq.append(dot(n,n)-1)
    if edge:eq.append(dot(n,n0)-c)
    assert len(eq)==len(z)
    return eq


def newton(eq):
    n=len(eq)
    # The rounded preconditioner is only a suggestion. It is tested below.
    B=inverse_rows([[rnd(p.get((j,),0))for j in range(n)]for p in eq])
    return [[rnd(a)for a in row]for row in B]


def solve(eqfn,x):
    for _ in range(7):
        eq=eqfn(x)
        B=newton(eq)
        step=[dot(u,[p[()]for p in eq])for u in B]
        if max(map(abs,step))<Q(1,10**26):return x,eq,B
        x=[rnd(z-q)for z,q in zip(x,step)]
    raise ArithmeticError('trial is too far from a stationary point')


def contract(eq,B,delta):
    # F(x+u,c+e) = F(x+u,c) - e * e_last on an active boundary.
    # Bound both the displacement and the weighted sup norm of the
    # derivative of u -> u - B F, on the whole rational box.
    rules=[]
    for j,row in enumerate(B):
        p=Polynomial({(j,):Q(1)})-sum(a*f for a,f in zip(row,eq))
        d=up(abs(p[()])+abs(row[-1])*delta)
        terms=[(m,up(len(m)*abs(b))) for m,b in p.items() if m and b]
        rules.append((d,terms))
    radius=[2*d for d,g in rules]
    for _ in range(16):
        lim=[up(d+sum(a*prod(radius[i]for i in m)for m,a in g))for d,g in rules]
        if all(v<r for v,r in zip(lim,radius)):
            return radius
        radius=[max(u,2*v)for u,v in zip(radius,lim)]
    raise ArithmeticError('no uniform contraction')


def row_norm(M):
    return max(sum(map(abs,row))for row in M)


def time_err():
    return Q(L,YEAR)+Q(4*(2*J*L+L**2),T**2)


def regular(targets,x,rad,sgn,ref,clo,chi):
    # The cap is small enough that every allowed direction is northern.
    f0,v0,n0=ref
    f=f0+sgn*x[1]/YEAR;v=v0+sgn*x[2]
    nf=rad[1]/YEAR
    assert MINF+nf<f<MAXF-nf and abs(v)+rad[2]<V and x[1]>rad[1]
    assert x[3]>rad[3] and n0[2]-root_up(2*(1-clo))>ZMIN
    assert 8*(1-clo)<Q(1,16)
    n=x[4:7];dn=sum(rad[4:7])
    assert dot(n,n)<1+Q(1,100) and x[6]-rad[6]>ZMIN
    assert sum(abs(t)for t in n)<2
    if len(targets)==6:
        assert dot(n,n0)-dn>chi
        return
    assert x[7]>rad[7] and x[8]>rad[8]
    # The signed contact weights at the exact solution.
    assert all(t*p[3]>u for t,u,p in zip(x[-len(targets):],rad[-len(targets):],targets))


def boundary(targets,x,rad):
    # Compare the root with ANY equal-or-better clock on this branch.
    # Unsupported changes have a cost lambda * ||dn||^2 / 2 on the sphere.
    m=len(targets)
    w=[abs(y)-u for y,u in zip(x[-m:],rad[-m:])]
    assert min(w)>0
    A=Q(L,YEAR)+DG*L/V
    B=Q(4*V*L**2,T**2)
    for ijk in combinations(range(m),3):
        rows=[[1,t/YEAR,4*(t/T)**2]for j in ijk for t in [targets[j][0]]]
        norm=row_norm(inverse_rows(rows))
        r=norm*time_err()
        if r>=1:continue
        inv=norm/(1-r)
        mw=min(w[i]for i in ijk)
        den=1-A*inv*(1+1/mw)/4
        if den>0 and 2*(A*inv*SPEED*L+B)<(x[7]-rad[7])*den:
            return
    raise ArithmeticError('quadratic growth not certified')


def interior(targets,x,rad,sgn,ref):
    # Exact difference of Q: evaluate the frequency and drift columns at
    # the OTHER clock's barycentric time. The sky columns use the root
    # frequency and the secant of the positive spherical chart.
    f=ref[0]+sgn*x[1]/YEAR
    M=[[1,t/YEAR,4*(t/T)**2,sgn*f*R[0],sgn*f*R[1],p]for t,R,y,p in targets]
    B=inverse_rows(M)
    assert all(a*y[-1]>0 for a,y in zip(B[-1],targets))
    assert sum(map(abs,B[-1]))==1
    assert ZMIN*ZMIN>Q(1,2) # ||n_xy||_1 < 1
    eps=time_err()+MAXF*MAXZ/ZMIN+2*L*(DG+rad[1]/YEAR)
    rho=eps*row_norm(B)
    assert rho<1 and min(map(abs,B[-1]))>rho/(1-rho)


def branch(cal,k,trial,lo,hi):
    sgn=trial[0]
    f,v,n=cal.clock(trial)
    c0,c1=cos_sin(hi)[0],cos_sin(lo)[0]
    size=len(trial[-1])
    ixs=[cal.pos[abs(i)-1]for i in trial[-1]]
    assert len(set(ixs))==size and size in (4,5,6)
    targets=[]
    for i,j in zip(ixs,trial[-1]):
        t,*R=[Q(u,NS)for u in cal.raw[i]]
        m=cal.labels[k][i]+sgn*Q(cal.Y[i],cal.D)
        targets.append((t,R,m,1 if j>0 else -1))
    x=[0,sgn*(f-cal.f0)*YEAR,sgn*(v-cal.v0),0,*n,0]+[0]*(size+int(size<6))
    # Starting with all multipliers zero can give a singular Jacobian
    # for four contacts. Set the two multiplier coordinates near 10.
    if size<6:x[7]=x[8]=10
    x,eq,B=solve(lambda y:system((c0+c1)/2,targets,sgn,cal.base,y),list(map(rnd,x)))
    rad=contract(eq,B,(c1-c0)/2 if size<6 else 0)
    regular(targets,x,rad,sgn,cal.base,c0,c1)
    if size<6:boundary(targets,x,rad)
    else:interior(targets,x,rad,sgn,cal.base)
    # Every noncontact is slack uniformly, including both endpoints.
    f=cal.f0+sgn*x[1]/YEAR;v=cal.v0+sgn*x[2]
    a,b=evaluate(cal.raw,(f,v,x[4:7]))
    den=cal.D*b
    off=set(ixs)
    e=max(abs((m-x[0])*den+sgn*(z*b-u*cal.D))
          for i,(m,z,u)in enumerate(zip(cal.labels[k],cal.Y,a,strict=True))if i not in off)/den
    M=J+2*L
    diff=rad[0]+rad[3]+rad[1]*M/YEAR+4*rad[2]*Q(M,T)**2
    diff+=(MAXF+Q(8*V*M,T**2))*L*sum(rad[4:7])
    assert e+diff<x[3],(k,sgn,float(diff),float(x[3]-e))
    slopes=(x[8]-rad[8],x[8]+rad[8])if size<6 else (Q(0),Q(0))
    return (x[3]-rad[3],x[3]+rad[3]),slopes,x
