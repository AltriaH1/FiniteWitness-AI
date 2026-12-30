"""Enclose the effects of spherical waves on the fast-minus-slow gap.
A single distance applies to both clocks in the matched experiment.
The delay bounds include the higher terms of the exact static path length.
"""
from observer_error import *
import io,csv

def movements(p,k,r,sgn,par):
    # A displacement bound for the fitted direction. Work at the
    # geocentric approximation and combine the three station axes
    # before bounding their size. Only three coordinate errors enter E.
    st=r['states'][sgn]
    B=r['B']
    grad=[gradient(p,i,st['trial']) for i in k]
    rem=st['error']+Q(8*V,T*T)*(TAU+RAD)**2
    t=[U*root(sq([dot(row,g) for g in zip(*grad)]))+norm(row)*rem for row in B]
    base=min(st['rad'],max(t)/(1-r['rho']))
    d=[base]*6
    m,n,l=errors(r['z'])
    for _ in range(3):
        loss=m*d[1]+n*d[2]+l*max(d[3],d[4])
        d=[min(o,v+norm(row)*loss)for row,v,o in zip(B,t,d)]
    d=[min(base,x)+par for x in d]
    f,v,n=st['trial']
    df=d[1]/YEAR
    xy=[(x/G+abs(y)*df)/MINF for x,y in zip(d[3:5],n)]
    dn=root(sq(xy))/ZI
    return df,d[2],dn

def coefficients(p,k,trial,move,match,unit):
    # Over all stations, enclose the phase change / (lambda*unit),
    # lambda = D0 / light travel time, 0 < lambda <= 1.
    delay,_,_=bounds()
    scale=1/(2*D0*unit)
    curvature=(SPEED*delay*L/D0+Q(4*V,T*T)*delay**2)/unit
    values=[];worst=0
    for i in k:
        t,R,_=p['t'][i]
        def at(clock,change):
            f,v,n=clock
            df,dv,dn=change
            c=dot(R,n)
            rate=f+8*v*(t+c)/T**2
            er=df+Q(8,T**2)*(dv*(J+L)+V*(TAU+RAD+L*dn))
            err=er*L**2+SPEED*(2*(abs(c)+RAD)+L*dn)*L*dn
            return rate,c,n,err
        a,b,n,h=at(p['base'],(0,0,0))
        if match:c,d,r,z=at(trial,move)
        else:c,d,r,z=Q(0),Q(0),[0,0,0],Q(0)
        # At the geocenter and first order in inverse distance.
        v=(a*(b*b-sq(R))-c*(d*d-sq(R)))*scale
        # Change in R is shared by both clocks.
        g=[(c-a)*x+a*b*y-c*d*u for x,y,u in zip(R,n,r)]
        cost=2*RAD*root(sq(g))+RAD**2*(abs(c-a)+abs(a)+abs(c))
        err=scale*(cost+h+z)+(1+int(match))*curvature
        values.append(v);worst=max(worst,err)
    return values,worst

def parallax(p,C):
    unit=p['base'][0]/10**6
    records=[]
    for k,r in p['fits'].items():
        z=C[k]
        row=[' '.join(map(str,k)),*z['s']]
        for match in [False,True]:
            lo=hi=Q(0)
            peak=0
            for s in (-1,1):
                mv=movements(p,k,r,s,z['rad']) if match else (0,0,0)
                peak=max(peak,mv[-1])
                v,d=coefficients(p,k,r['states'][s]['trial'],mv,match,unit)
                x,y=z['project'](v)
                lo+=x-y-d
                hi+=x+y+d
            row.extend([lo,hi])
        row.append(peak)
        records.append(row)
    for j in range(1,len(records[0])):
        a=[r[j]for r in records]
        print('column',j,float(min(a)),float(max(a)),'min at',records[a.index(min(a))][0],flush=True)
    return records

def printall():
    p=calendars(False)
    loadmaps(p)
    check(p)
    C=seasonal_bounds(p)
    return parallax(p,C)

if __name__=='__main__':printall()
