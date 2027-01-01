"""Figures for the uniform spin precession conjecture and dimension gap.

Run with Python 3.10+, NumPy and Matplotlib in the source directory.
No network calls. Spectra use a direct spin construction for illustration.
"""
import os
for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name]='1'
from spin_direct import physical,measure
from math import comb,cos
import numpy as np
from math import pi,sin,sqrt,log
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch
from matplotlib.ticker import FuncFormatter
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter, FixedLocator

D = Path(__file__).resolve().parent
O = D/'precession_art'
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
    fig.savefig(O/(name+'.png'),dpi=184,pad_inches=.10,bbox_inches='tight')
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



def central(r):
    return comb(2*r,r)/4**r


def peaks(k):
    s=k//2
    q=sqrt((k+2)/(2*k+2))
    e=(6*s+3)*central(3*s+1)/(1.5*k*central(s))
    d=2*central(k)
    p=(e-d+sqrt((e-d)**2+16*e*d))/4
    return p,q


def wheel(a,x,y,r,K):
    a.add_patch(Circle((x,y),r,ec=grey,fc=paper,lw=1.7))
    for i in range(K):
        th=pi/2-i*2*pi/K
        c=rust if i==0 else sea
        pos=(x+r*cos(th),y+r*sin(th))
        line(a,(x,y),pos,c,2.0 if i==0 else 1.5)
        dot(a,pos,c,.080,face=c)
    dot(a,(x,y),ink,.060,face=ink)
    label(a,x,y-r-.34,'%d axes'%K,12.5,ink,bold=True)


def protocol():
    f,a=pad(3.53)
    wheel(a,1.48,1.95,1.10,7)
    line(a,(3.11,.34),(3.11,3.20),grey,1)
    label(a,3.53,3.02,'One optimal quantum state',14,ink,'left',True)
    label(a,3.53,2.59,'Only the endpoints carry population.',11.6,slate,'left')
    for n in range(8):
        x=3.90+n*.764
        top=n==0 or n==7
        if top:
            box(a,x-.22,1.06,.44,.99,sea if n==0 else rust,radius=.04)
            label(a,x,1.52,'+' if n==0 else '−',17,paper,bold=True)
            label(a,x,2.25,'½',12,ink,bold=True)
        else:
            box(a,x-.21,1.06,.42,.07,grey,radius=.023)
        label(a,x,.83,str(n),10.8,slate)
    label(a,6.57,.36,'Basis index  n   ·   dimension 8',11.8,ink,bold=True)
    finish(f,'protocol')


def landscape():
    f,axes=plt.subplots(2,1,figsize=(10.5,5.10),sharex=True)
    N=np.arange(1,91)
    raw=[physical(int(i)) for i in N]
    for ax,k in zip(axes,(3,7)):
        y=np.array([measure(s,k)/central(k//2) for s in raw])
        ax.axhline(0,c=grey,lw=1)
        ax.grid(axis='y',color='#e5ecef',lw=.8)
        ax.set_axisbelow(True)
        ax.vlines(N+1,0,y,lw=1,color='#acbfcc')
        ax.scatter(N+1,y,c=slate,s=11,zorder=3)
        ax.set(xlim=(1,92),ylim=(-.04,1.23),yticks=[0,.5,1])
        ax.text(90,1.075,'%d settings'%k,ha='right',color=slate,fontweight='bold')
        for d,c,t in [(k+1,sea,'First'),(3*k+1,rust,'Second')]:
            yy=y[d-2]
            ax.plot(d,yy,'o',color=c,ms=8,mec=paper,mew=1)
            ax.annotate('%s  ·  %d'%(t,d),(d,yy),xytext=(d+(.2 if c==sea else 5),1.12 if c==sea else 1.03),
                        ha='left',color=c,fontweight='bold',fontsize=11.5,
                        arrowprops=dict(arrowstyle='-',color=c,lw=.8))
    axes[1].set_xticks([2,10,20,30,40,50,60,70,80,90])
    axes[1].set_xlabel('Dimension   $d=2j+1$')
    f.text(.04,.55,'Fraction of optimal excess',ha='center',va='center',rotation=90,color=slate)
    f.subplots_adjust(hspace=.22)
    finish(f,'landscape')


def residues():
    f,a=pad(3.68)
    def grid(x,y,n,side,filtered=False):
        w=side/n
        for i in range(n):
            for j in range(n):
                found=(i-j)%3==0 and (i-j)%2!=0
                c=[sea,blue,rust][i%3] if found else ('#e3ebf0' if (i-j)%2 and not filtered else '#f4f7f9')
                a.add_patch(Rectangle((x+j*w,y+(n-i-1)*w),w*.89,w*.89,color=c,linewidth=0))
    grid(.43,.50,16,2.63)
    grid(3.73,.50,16,2.63,True)
    label(a,3.36,1.82,'→',20,slate)
    label(a,6.66,1.82,'→',20,slate)
    label(a,1.745,.20,'Single sign',11.7,ink,bold=True)
    label(a,5.045,.20,'Average of three',11.7,ink,bold=True)
    for k,c in enumerate((sea,blue,rust)):
        y=2.80-.98*k
        residue=list(range(k,16,3))
        a.text(7.05,y,'r = '+str(k),va='center',color=c,fontweight='bold',fontsize=11.4)
        for j in range(len(residue)):
            for i in range(len(residue)):
                w=.139
                a.add_patch(Rectangle((8.06+j*w,y+(.5*len(residue)-i-1)*w),.9*w,.9*w,
                                      color=c if (i-j)%2 else '#edf2f5',lw=0))
        label(a,9.38,y,str(len(residue))+' sites',10.8,c)
    label(a,8.42,.2,'Grouped by residue',11.7,ink,bold=True)
    finish(f,'residues')

def change():
    f,(a,b)=plt.subplots(1,2,figsize=(10.75,3.10),gridspec_kw={'width_ratios':[1.52,1]})
    ks=np.arange(3,168,2)
    p,q=np.array([peaks(int(k)) for k in ks]).T
    for ax in (a,b):
        ax.grid(axis='y',color='#e1ebee',lw=.85)
        ax.set_axisbelow(True)
        ax.set_xlabel('Number of settings   $K$')
        ax.axvline(88,color=slate,lw=1.1,ls='--')
        ax.plot(ks,p,c=sea,lw=2.35)
        ax.plot(ks,q,c=rust,lw=2.15)
        ax.spines.bottom.set_color('#acbdc7')
    a.set(xticks=[3,41,89,127,167],yticks=[.70,.75,.80,.85,.90,.95],ylim=(.67,.97),xlim=(2,168))
    a.set_title('Relative excess in each dimension',fontsize=12.9)
    a.text(18,.85,'$3K+1$',color=sea,fontsize=13,fontweight='bold')
    a.text(16,.69,'$K+3$',color=rust,fontsize=13,fontweight='bold')
    b.set(xticks=[83,85,87,89,91,93],yticks=[.706,.709,.712,.715],ylim=(.705,.716),xlim=(82,94))
    b.set_title('The two nearest odd choices',fontsize=12.9)
    for z,k,c,lab in [(p,87,sea,262),(q,89,rust,92)]:
        w=z[(k-3)//2]
        b.scatter([k],[w],s=70,ec='white',c=c,zorder=4)
        b.annotate('d = '+str(lab),(k,w),xytext=((-47 if lab==262 else 6),25),
                   textcoords='offset points',color=c,fontweight='bold',
                   arrowprops=dict(arrowstyle='-',lw=.96,color=c))
    f.subplots_adjust(wspace=.27)
    finish(f,'change')


def witness():
    f,a=plt.subplots(figsize=(9.8,3.88))
    u=np.linspace(0,1,200)
    for k,c,xy in [(3,sea,(.724,.20)),(7,rust,(.620,.61))]:
        v=.5*(1+central(k//2))
        r=.5*(1+central(k//2)*max(peaks(k)))
        x=np.linspace(r,v,len(u))
        a.fill_between(x,u,1,color=mint if k==3 else peach,alpha=.72)
        a.plot(x,u,color=c,lw=2.7)
        a.scatter([r,v],[0,1],c=c,s=42,clip_on=False)
        a.text(xy[0],xy[1],'$K$ = '+str(k),color=c,fontweight='bold',ha='center',fontsize=14)
        a.text(r,-.098,'%.4f'%r,ha='center',color=c,fontsize=10.7)
        a.text(v,1.045,('%.5f'%v if k==7 else '%.4f'%v),ha='center',color=c,fontsize=10.7)
    a.set(xlim=(.612,.758),ylim=(-.14,1.14),xticks=[.62,.66,.70,.74],
          yticks=[0,.25,.5,.75,1],xlabel='Guaranteed lower bound on score',
          ylabel='Minimum weight on winning ray')
    a.grid(axis='y',color='#e0e9ee',lw=.8)
    a.set_axisbelow(True)
    a.spines.bottom.set_visible(False)
    finish(f,'witness')


def paths():
    f,a=pad(3.85)
    for x,x1,h,c,items in [
       (.1,3.03,'Measurement',blue,['Spin links and eigenvectors','Sign rule and phases','Exact direction average']),
       (3.52,6.48,'Matrix comparison',sea,['Orthogonal sign matrix','One block per residue','Uniform gap at other spins']),
       (6.97,9.9,'Main theorem',rust,['All spins and odd counts','Unique maximizing state','Bound on finite mixtures'])]:
        fill={blue:sky,sea:mint,rust:peach}[c]
        box(a,x,.41,x1-x,2.91,fill,radius=.095)
        label(a,x+.17,2.92,h,12.9,c,'left',True)
        for i,w in enumerate(items):
            label(a,x+.17,2.29-.63*i,w,10.55,ink,'left')
        line(a,(x+.17,2.61),(x1-.17,2.61),c,.84)
    for x in (3.27,6.72):
        label(a,x,1.83,'→',16.1,slate,bold=True)
    finish(f,'paths')


def cover():
    f,a=pad(5.48,11.60)
    label(a,.24,5.11,'QUANTUM MEASUREMENT    /    FINITEWITNESS-AI',10.6,sea,'left',True)
    label(a,11.33,5.11,'LEAN 4    ·    VERIFIED MAXIMUM',10.6,slate,'right',True)
    label(a,.21,4.38,'Which spin wins the precession test?',23.4,ink,'left',True)
    line(a,(.23,3.96),(11.33,3.96),grey,1.3)
    wheel(a,1.67,2.14,1.06,7)
    label(a,3.47,3.18,'Seven equatorial axes',14,ink,'left',True)
    label(a,3.45,2.33,'65.625%',28.4,sea,'left',True)
    label(a,3.48,1.69,'Highest possible score',12.4,slate,'left')
    label(a,3.48,1.20,'Only at dimension 8',12.4,slate,'left')
    line(a,(7.39,1.03),(7.39,3.43),grey,1.0)
    label(a,7.83,3.16,'Second place changes',13.3,ink,'left',True)
    for row,k,d,c in [(2.38,87,262,sea),(1.52,89,92,rust)]:
        label(a,7.87,row,'%d axes'%k,13,slate,'left')
        label(a,9.23,row,'→',15,slate)
        box(a,9.55,row-.30,1.69,.60,c)
        label(a,10.395,row,'d = '+str(d),13.5,paper,bold=True)
    label(a,.23,.33,'Odd numbers of directions from three upwards   /   Standard finite spins   /   AI-authored preprint',11.3,slate,'left')
    finish(f,'cover')


if __name__=='__main__':
    for fn in [protocol,landscape,residues,change,witness,paths,cover]:
        fn()
        print(fn.__name__)
