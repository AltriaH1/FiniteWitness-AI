"""Optional active-block check. Correlate four phase sums before bisecting."""
from fractions import Fraction as F
from itertools import product
from math import isqrt,prod
from functools import lru_cache
from spin_phase_certificate import S,trig,PHI,PLO
from spin_phase_local import ratio,times

G=2**15


def certify(data,ids=(2,3,4,5),w=2):
    tris=[]
    for k in range(4):
        i,j,h=ids[:k]+ids[k+1:]
        if k%2:i,j=j,i
        pairs=[(i,j),(j,h),(h,i)]
        assert all((data[x,y][1]+data[y,x][1])%512==0 for x,y in pairs)
        a,b,c=[ratio(data,*e)for e in pairs]
        t=sum(data[e][1]for e in pairs)
        x,y=trig((t+256)%512-256)
        tris.append(((a,b,c),times(times(a,b),c),x,y))

    def round_box(a,b):return (a*S//1,-((-b*S)//1))
    @lru_cache(None)
    def box(k,lo,hi):
        s,r,x,y=tris[k]
        # Angle deviations in units pi/(256 G). Translate a nominal
        # trigonometric pair by a cubic Taylor formula.
        u=(lo+hi)*PLO/(512*G)
        a=(hi-lo)*PHI/(512*G)+F(1,S)
        X=(x*(1-u*u/2)-y*(u-u**3/6))/S
        Y=(y*(1-u*u/2)+x*(u-u**3/6))/S
        err=F(5,S)+u**4/24
        def span(z,d):
            e=err+a*(abs(d)+err)+a*a/2
            return z-e,z+e
        xlo,xhi=span(X,Y)
        g=times(r,span(Y,X))
        L=min(1-sum(a*a for a in z)+2*prod(z)*xlo for z in product(*s))
        mid=[(i+j)/2 for i,j in s]
        U=1-sum(a*a for a in mid)+2*prod(mid)*xhi
        for j in range(3):
            yl,yh=[b*xhi for b in times(s[j-1],s[j-2])]
            lo1,hi1=s[j]
            U+=max(abs(b-v) for b in [yl,yh] for v in [lo1,hi1])*(hi1-lo1)
        return round_box(max(0,L),U),round_box(*g)

    def step(t):
        d=[box(i,*pair)for i,pair in enumerate(t)]
        if min(v[0][1]for v in d)<0:return None
        high=max(abs(sum(v[1][j]for v in d))for j in (0,1))
        def score(v):
            return sum(v)**2-2*sum(a*a for a in v)+8*isqrt(prod(v))-4*high**2
        return min(map(score,product(*(v[0]for v in d))))

    # Oriented deviations around a tetrahedron sum to zero. The sum
    # of any two has only four edges as the common edge cancels.
    def trim(t):
        for _ in range(3):
            for i in range(4):
                a,b=t[i]
                other=t[:i]+t[i+1:]
                lo=max(a,-sum(y for x,y in other),-4*w*G-min(y for x,y in other))
                hi=min(b,-sum(x for x,y in other),4*w*G-max(x for x,y in other))
                if lo>hi:return False
                t[i]=(lo,hi)
        return True
    start=[(-3*w*G,3*w*G)]*4
    work=[start]
    hits=[]
    while work:
        t=work.pop()
        if not trim(t):continue
        b=step(t)
        if b is None:continue
        if b>S**2//(100 if w==1 else 2500):
            hits.append(b)
            continue
        d,i=max((y-x,j)for j,(x,y)in enumerate(t))
        if d<2:
            raise ArithmeticError((t,b/S**2))
        x,y=t[i]
        m=(x+y)//2
        for v in [(x,m),(m,y)]:
            work.append(t[:i]+[v]+t[i+1:])
    return len(hits),min(hits)*10**9//S**2

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    import sys
    from spin_phase import intervals
    D=intervals(sys.argv[1])['S10-3']
    for w in (1,2):
        count,margin=certify(D,w=w)
        print('S10-3 2345',w,'half-bin(s)',count,'boxes',margin,'slack times 10^9')
