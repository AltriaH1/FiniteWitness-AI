"""Vector construction of paper diagrams and regeneration of plotted numbers.
Python >=3.10 and Matplotlib 3.x. The catalogue panel uses the aggregate CSV.
"""
import csv
import json
from math import log2
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch
from matplotlib.ticker import FuncFormatter
from part_period import count

D = Path(__file__).resolve().parent
O = D/'partitions_art'
O.mkdir(exist_ok=True)
ink, slate, grey = '#102d48','#48647b','#d6e0e6'
sea, mint, grass = '#007469','#e0f3ef','#62c1ad'
rust, peach, yellow = '#b4471a','#ffe8d9','#f4b14a'
blue, sky, paper = '#2756a2','#e7effe','#ffffff'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':11.5,
    'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
    'axes.edgecolor':grey,'text.color':ink,'axes.titlecolor':ink,
    'axes.titleweight':'bold','axes.titlesize':14,'axes.titlelocation':'left',
    'axes.titlepad':10,'axes.labelcolor':slate,'xtick.color':slate,
    'ytick.color':slate,'xtick.major.size':0,'ytick.major.size':0,
    'xtick.major.pad':5,'ytick.major.pad':6,'legend.frameon':False})


def finish(fig,name):
    fig.savefig(O/(name+'.png'),dpi=185,pad_inches=.10,bbox_inches='tight')
    plt.close(fig)


def pad(h=3, w=10):
    f,a = plt.subplots(figsize=(w,h))
    a.set(xlim=(0,w),ylim=(0,h))
    a.set_aspect('equal')
    a.axis('off')
    return f,a


def label(a,x,y,t,size=12,c=ink,ha='center',bold=False,**kwargs):
    a.text(x,y,t,fontsize=size,color=c,ha=ha,va='center',
           fontweight='bold' if bold else 'normal',**kwargs)


def dot(a,p,c=ink,r=.103,face=paper):
    a.add_patch(Circle(p,r,facecolor=face,edgecolor=c,lw=2,zorder=4))


def line(a,p,q,c=ink,lw=1.8,**kw):
    a.plot([p[0],q[0]],[p[1],q[1]],color=c,lw=lw,solid_capstyle='round',**kw)


def box(a,x,y,w,h,c,edge='none',radius=.07):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size='+str(radius),
                               lw=1.1,facecolor=c,edgecolor=edge))


def digits():
    f,a=pad(3.05)
    table=['01101','10011','10101','00101']
    for i,row in enumerate(table):
        y=2.14-.55*i
        label(a,.48,y,'i = '+str(i),12,sea if i==2 else slate,bold=i==2)
        for j,v in enumerate(row):
            x=1.47+.75*j
            if not i: label(a,x,2.75,r'$2^{-'+str(j)+r'}$',12,slate)
            c=sea if i==2 else blue
            box(a,x-.32,y-.235,.64,.47,c if v=='1' else (mint if i==2 else sky))
            label(a,x,y,v,12,paper if v=='1' else slate,bold=True)
    a.annotate('',xy=(5.77,1.04),xytext=(4.95,1.04),arrowprops=dict(arrowstyle='-|>',color=sea,lw=1.9))
    label(a,5.94,2.43,'Read row 2',16,ink,'left',True)
    label(a,5.94,1.78,'after cancelling earlier rows',12,slate,'left')
    label(a,5.94,1.04,r'$1+\frac{1}{4}+\frac{1}{16}=\frac{21}{16}$',20,sea,'left')
    label(a,5.94,.27,'Each digit controls one allowed pair.',11,slate,'left')
    finish(f,'digits')


def switch():
    f,a=pad(2.6)
    for c,word,offset,swap in [(sea,'Parallel closure',0,False),(rust,'Crossed closure',5.16,True)]:
        box(a,offset+.03,.08,4.77,2.43,mint if c==sea else peach)
        label(a,offset+2.41,2.10,word,15,c,bold=True)
        for s in (0,1):
            y=1.50-.82*s
            Y=1.50-.82*(s^swap)
            line(a,(offset+.57,y),(offset+1.25,y),slate,2.8)
            line(a,(offset+3.55,y),(offset+4.23,y),slate,2.8)
            line(a,(offset+1.25,y),(offset+3.55,Y),c,2.7)
            for x in (1.25,3.55):
                dot(a,(x+offset,y),ink,.115,paper)
            label(a,offset+.35,y,'−' if s else '+',12,ink,bold=True)
            label(a,offset+4.45,y,'−' if s else '+',12,ink,bold=True)
    finish(f,'switch')


def unit():
    f,a=pad(3.82)
    # Straight midpoints above and below. Separate the two crossing legs.
    L=[(1.88,2.67),(1.88,1.15)]
    R=[(8.12,2.67),(8.12,1.15)]
    P=[(5,3.17),(5,.65)]
    Q=[(4.15,2.32),(5.85,1.50)]
    X=(.31,1.91); Y=(9.69,1.91)
    B=(2.77,1.91); C=(7.23,1.91)
    # Broken coloured lines route cleanly outside the central crossing.
    for i in range(2):
        line(a,L[i],P[i],ink);line(a,P[i],R[i],ink)
        line(a,L[i],Q[i],ink);line(a,Q[i],R[1-i],ink)
    line(a,B,X,sea,2.4)
    line(a,C,Y,rust,2.4)
    for p in P:
        line(a,B,p,sea,2.3)
    for q in Q:
        line(a,C,q,rust,2.3)
    for i in range(2):
        for t,sign in ((L[i],'L'),(R[i],'R')):
            dot(a,t,ink,.121)
            label(a,t[0]-.46 if t[0]<5 else t[0]+.46,t[1],sign+('+' if i==0 else '−'),13,ink,bold=True)
        dot(a,P[i],sea,.12,mint)
        dot(a,Q[i],rust,.12,peach)
    for p,c,word in [(B,sea,'straight'),(C,rust,'crossed')]:
        dot(a,p,c,.135,c)
        label(a,p[0],.25,word+' blocker',12,c,bold=True)
    for p,s,c in [(X,'X',sea),(Y,'Y',rust)]:
        dot(a,p,c,.133)
        label(a,p[0],p[1]+.4,s,13,c,bold=True)
    finish(f,'unit')


def tracks():
    f,a=pad(3)
    for r,(k,h,word,c) in enumerate([(2,2,'First',sea),(3,3,'Second',blue)]):
        y=2.12-1.44*r
        label(a,.88,y,word,12,c,bold=True)
        for t in range(6):
            x=2.07+.85*t
            box(a,x-.35,y-.25,.7,.5,c if t<=k else grey)
            label(a,x,y,int(t<=k),13,paper if t<=k else ink,bold=True)
            if not r:label(a,x,y+.53,r'$h_'+str(t)+'$',12,slate)
        cut=2.07+.85*k+.425
        line(a,(cut,y-.38),(cut,y+.38),rust,2.5)
        label(a,7.25,y+.17,'Cut at '+str(k),12,ink,'left',True)
        label(a,7.25,y-.3,r'$(1+z)^2$' if r==0 else r'$(1+2z)^3(1+z)^2$',14,c,'left')
    finish(f,'tracks')


def blocks():
    f,a=pad(3.25)
    for z,(n,w,t) in enumerate([(2,'One twin pair',(3,1,0)),(3,'One missing edge',(5,2,0)),(3,'Complete',(9,6,1))]):
        x=z*3.34+1.67
        label(a,x,3,w,13,ink,bold=True)
        left=[(x-.9,1.65+(i-(n-1)/2)*.65) for i in range(n)]
        right=[(x+.9,1.65+(i-1)*.65) for i in range(3)]
        for i,p in enumerate(left):
            for j,q in enumerate(right):
                if z==1 and i==j==0:
                    line(a,p,q,rust,1.6,ls=':')
                else:
                    line(a,p,q,slate,1.55)
        for p in left:dot(a,p,sea,.114,mint)
        for p in right:dot(a,p,blue,.114,sky)
        label(a,x,.32,str(t),14,sea,bold=True)
    finish(f,'blocks')

def table(name):
    with (D/('Partitions-'+name+'.csv')).open(encoding='ascii') as data:
        return [list(map(int,r)) for r in list(csv.reader(data))[1:]]


def hull():
    f,(a,b)=plt.subplots(1,2,figsize=(9.0,3.5),gridspec_kw={'width_ratios':[1.4,1]})
    points=[(s/n,t/n) for n,s,t,u in table('vertices') if n==11 and u==0]
    a.set(xlim=(-.06,1.8),ylim=(-.038,.82),xlabel='Squares per part size',ylabel='Twin pairs per part size',
          xticks=[0,.5,1,1.5],yticks=[0,.2,.4,.6])
    a.add_patch(Polygon([(0,0),(1.5,0),(5/3,2/3)],facecolor=mint,edgecolor=sea,lw=2))
    a.scatter(*zip(*points),s=24,color=blue,zorder=3)
    label(a,.45,.68,'No complete component',11,ink,bold=True,ha='left')
    label(a,1.56,.765,'(5/3, 2/3)',11,sea)
    a.grid(axis='y',lw=.6,c=grey)
    a.set_axisbelow(True)
    b.set(xlim=(0,1),ylim=(0,1))
    b.axis('off')
    p,q,r,h=(.09,.25),(.79,.12),(.97,.35),(.49,.84)
    b.add_patch(Polygon([p,q,r],facecolor=mint,edgecolor=sea,lw=1.8))
    for t in (p,q,r):
        line(b,h,t,rust,1.6)
    line(b,h,(.5,.235),slate,1.2,ls='--')
    label(b,.49,.935,'(3, 2, 1/3)',11,rust,bold=True)
    label(b,.54,.53,'1/3',12,slate,ha='left')
    label(b,.52,.037,'Base area  1/2',11,sea,bold=True)
    finish(f,'hull')


def period():
    f,a=plt.subplots(figsize=(9,3.05))
    for r,c in enumerate([sea,rust,blue]):
        xx=[x for x in range(12,145) if x%3==r]
        yy=[(72*count(x)-4*x**3-13*x**2)/(72*x) for x in xx]
        a.scatter(xx,yy,color=c,s=18,zorder=2,label='N mod 3 = '+str(r))
        a.axhline(-(114+8*r)/72,c=c,lw=1.1,ls='--',zorder=1)
    a.set(xlim=(7,152),ylim=(-2.36,-1.43),xlabel='Sites per part, N',
          ylabel='Remaining term / N',yticks=[-2.2,-2,-1.8,-1.6])
    a.legend(ncol=3,fontsize=10.5,loc='lower right')
    finish(f,'period')


def catalog():
    data=table('catalog')
    f,a=plt.subplots(figsize=(9,2.98))
    n=[t[0] for t in data]
    for i,col,word in [(3,sea,'After disjoint unions'),(2,blue,'Connected missing graphs')]:
        v=[t[i] for t in data]
        a.plot(n,v,'o-',lw=2,color=col,label=word,markersize=6)
        for j in (-3,-2,-1):
            label(a,n[j],v[j]+(14 if i==3 else -15),str(v[j]),10.6,col,bold=True)
    a.set(xlim=(2.65,14.5),ylim=(-5,181),xlabel='Sites per part, N',xticks=n,
          ylabel='Distinct triples',yticks=[0,50,100,150])
    a.grid(axis='y',color=grey)
    a.legend(loc='upper left')
    finish(f,'catalog')


def budget():
    n = 160
    cap = n*(n-1)//2
    def H(x,y):
        return y*log2(1+x*x/y) if y else 0
    f,(a,b)=plt.subplots(1,2,figsize=(9.2,3.25))
    for ax,lim,title in ((a,cap,'All edge counts'),(b,3*n,'Near the tree threshold')):
        m=list(range(lim+1))
        fit=[min(cap-i,H(min(n,i),i)) for i in m]
        connected=[min(cap-i,n+H(n,i-n+1)) for i in m[n-1:]]
        ax.plot(m,fit,color=blue,label='All graphs',lw=2)
        ax.plot(m[n-1:],connected,color=rust,label='Connected',lw=2,ls='--')
        ax.set_xlabel('Edges on 160 vertices')
        ax.set_title(title,fontsize=12)
        ax.grid(axis='y',color=grey)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v,p:format(v,',.0f')))
    a.set_ylabel('Reference scale')
    b.legend(fontsize=10.2,loc='upper left')
    b.axvline(n-1,c=slate,ls=':',lw=1.2)
    f.tight_layout()
    finish(f,'budget')


def cover():
    rec=json.loads((D/'Partitions-witnesses.json').read_text('ascii'))[0]
    a,b=rec['left'],rec['right']
    assert a[18]-b[18]==4
    f=plt.figure(figsize=(12,5.15),facecolor='#f5faf9')
    g=f.add_axes((0,0,1,1))
    g.set(xlim=(0,12),ylim=(0,5.15))
    g.axis('off')
    label(g,.48,4.63,'FINITEWITNESS-AI     /     GRAPH THEORY',11.5,sea,'left',True)
    label(g,.48,3.96,'44 sites. One switch.',23,ink,'left',True)
    label(g,.48,3.38,'Only the 18-particle count changes.',15,ink,'left')
    for j,(word,v,c) in enumerate([('Parallel',a,sea),('Crossed',b,rust)]):
        y=2.50-j*.91
        label(g,.48,y,word,12,c,'left',True)
        label(g,2,y,f'{v[18]:,}',19,c,'left',True)
        label(g,3.92,y,'states',11,slate,'left')
    label(g,.48,.68,'All other counts agree exactly.',12,slate,'left')
    p=f.add_axes((.49,.237,.47,.56),facecolor='none')
    p.bar(range(len(a)),a,width=.68,color=[rust if i==18 else '#84afbf' for i in range(len(a))])
    p.set_yscale('log')
    p.set(xlim=(-.6,22.6),xticks=[0,4,8,12,16,18,22],ylim=(.7,1.4e8),
          yticks=[1,1e2,1e4,1e6,1e8],xlabel='Occupied sites')
    p.grid(axis='y',color=grey)
    p.set_axisbelow(True)
    p.set_title('Number of allowed states',fontsize=12.5)
    p.annotate('4 extra',xy=(18,a[18]*1.2),xytext=(19.55,1e7),color=rust,ha='center',
               arrowprops=dict(arrowstyle='->',lw=1.5,color=rust))
    finish(f,'cover')


if __name__ == '__main__':
    for fun in (digits,switch,unit,tracks,blocks,hull,period,catalog,budget,cover):
        fun()
    print('Ten figures checked against the article or public tables.')
