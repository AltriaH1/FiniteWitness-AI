"""Regenerate the eight figures and a summary graphic for the spacing paper.

All inputs are supplied. Python 3.10+, NumPy, Matplotlib. The published
crossover brackets come from the integer checks, not pixel sampling.
"""
import csv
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
O = D/'spacing_art'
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
    fig.savefig(O/(name+'.png'),dpi=190,pad_inches=.10,bbox_inches='tight')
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




colors={1:'#235592',2:'#077264',3:'#6b459b',4:'#b04027',5:'#d89005'}
dstar=-.705994941124
sigmastar=7.35246860833
starts=[-.7469214431626985,-.6965842061977185,-.1786787045148135,.1744002825204985]


def rows(name):
    with (D/('Prism-'+name+'.csv')).open(encoding='utf8',newline='')as f:
        return list(csv.DictReader(f))


def angular(x,h):
    v=0*x+(1 if h%2==0 else x)
    for j in range(h//2):
        c=np.cos((2*j+1)*pi/(2*h))
        v=v+2/h*(-1)**j*np.cos(h*np.arccos(x*c))/(c*np.sqrt(1-(x*c)**2))
    return v


def strip(ax,x0,x1,y,h,text=True):
    x0s=[x0]+starts
    x1s=starts+[x1]
    for i,(m,b,e)in enumerate(zip([2,5,3,4,1],x0s,x1s)):
        if e<=x0 or b>=x1:continue
        b=max(x0,b)
        e=min(x1,e)
        ax.add_patch(Rectangle((b,y),e-b,h,facecolor=colors[m],edgecolor='white',lw=.8,zorder=6))
        if text:ax.text((b+e)/2,y+h/2,str(m),color='white'if m!=5 else ink,
                        va='center',ha='center',weight='bold',zorder=8,fontsize=11.5)


def protocol():
    f,a=pad(3.65)
    parts=[(2.9,sea,'Clean',r'$K$','n fair bits'),(1.7,rust,'Signal',r'$B$','n parity-biased bits'),
           (.5,blue,'Additional',r'$G$','g fair bits')]
    for y,c,t,u,v in parts:
        box(a,.04,y-.46,2.92,.92,'#f4f7f8',grey,.095)
        line(a,(.1,y-.35),(.1,y+.35),c,4)
        label(a,.28,y+.15,t,13,ink,'left',True)
        label(a,.28,y-.19,v,11.7,slate,'left')
        label(a,2.58,y,u,17,c)
        a.annotate('',xy=(5.37,1.5+(y-1.7)*.26),xytext=(3.02,y),
                   arrowprops=dict(arrowstyle='-|>',mutation_scale=14,color=c,lw=1.65))
    box(a,5.44,.99,2.06,1.02,ink)
    label(a,6.47,1.68,'Total',13,paper,bold=True)
    label(a,6.47,1.29,r'$Z=K+B+G$',13,paper)
    line(a,(2.96,3.25),(5.41,3.25),sea,1.8)
    a.annotate('',xy=(5.49,3.25),xytext=(5,3.25),arrowprops=dict(arrowstyle='-|>',color=sea,lw=2))
    box(a,5.44,2.82,2.06,.8,mint,sea)
    label(a,6.47,3.23,r'Label  $T$',14,sea,bold=True)
    for y in (3.25,1.5):
        a.annotate('',xy=(8.24,2.22),xytext=(7.54,y),arrowprops=dict(arrowstyle='-|>',color=slate,lw=1.8))
    box(a,8.29,1.73,1.66,.99,sky)
    label(a,9.12,2.4,'Estimate',12,blue,bold=True)
    label(a,9.12,2.,r'$\beta$',16,blue)
    label(a,7.57,.34,'The label sees only the clean block.',12,slate)
    finish(f,'protocol')


def grid(a,kind='y'):
    a.grid(axis=kind,color=grey,lw=.8)
    a.set_axisbelow(True)


def gaps():
    f,(a,b)=plt.subplots(1,2,figsize=(10.1,4.45),gridspec_kw={'width_ratios':[1.7,1]})
    f.subplots_adjust(wspace=.23)
    for ax,l,r,y0,y1,h in [(a,-.94,.74,.50,.915,.046),(b,-.775,-.673,.57,.677,.012)]:
        x=np.linspace(l,r,1800)
        grid(ax)
        for m in (1,2,3,4,5):
            y=.5+.5*angular(x,m)
            ax.plot(x,y,c=colors[m],lw=2.7 if m==5 else 2.2)
        ax.set_xlim(l,r)
        ax.set_ylim(y0,y1+h*1.14)
        ax.yaxis.set_major_formatter(PercentFormatter(1,0))
        strip(ax,l,r,y1,h)
        for v in starts:
            if l<v<r:ax.axvline(v,color=slate,ls='--',alpha=.65,lw=1)
        ax.set_xlabel(r'Block imbalance  $d$')
    a.set_xticks([-.9,-.6,-.3,0,.3,.6])
    b.set_xticks([-.77,-.74,-.71,-.68])
    b.set_yticks([.58,.60,.62,.64,.66])
    a.set_yticks([.5,.6,.7,.8,.9])
    a.set_title('Retained information')
    b.set_title('Where five wins')
    a.scatter([0],[1-sin(pi/8)],s=52,color=colors[4],edgecolor='white',zorder=5)
    a.annotate('61.73%',xy=(0,.6173),xytext=(-.17,.746),color=colors[4],weight='bold',
               arrowprops=dict(arrowstyle='-',lw=1.2,color=colors[4]))
    f.legend(handles=[Line2D([0],[0],color=c,lw=3,label='Gap '+str(j))for j,c in colors.items()],
             loc='lower center',bbox_to_anchor=(.51,-.19),ncol=5)
    finish(f,'gaps')


def noise():
    from matplotlib.colors import ListedColormap
    f,(a,b)=plt.subplots(1,2,figsize=(10.3,4.72),gridspec_kw={'width_ratios':[1.55,1]})
    f.subplots_adjust(wspace=.20)
    for ax,l,r,t in [(a,-.92,.45,24),(b,-.77,-.67,10)]:
        x=np.linspace(l,r,1450)
        y=np.linspace(0,t,740)
        best=np.full((len(y),len(x)),-1.)
        labels=np.zeros_like(best,dtype=int)
        for m in range(1,6):
            z=angular(x,m)[None,:]*np.exp(-.5*(m*y[:,None]*pi/180)**2)
            top=z>best
            best[top]=z[top]
            labels[top]=m
        ax.imshow(labels,origin='lower',extent=(l,r,0,t),aspect='auto',interpolation='nearest',
                  cmap=ListedColormap(list(colors.values())),vmin=.5,vmax=5.5)
        ax.set_xlabel(r'Block imbalance  $d$')
        ax.spines['bottom'].set_visible(False)
        ax.scatter([dstar],[sigmastar],s=75,color=ink,edgecolor='white',lw=2,zorder=4)
    a.set_title('Best gap at a fixed phase spread')
    a.set_ylabel('Gaussian standard deviation (degrees)')
    a.set_xticks([-.9,-.6,-.3,0,.3])
    a.set_yticks([0,4,8,12,16,20,24])
    b.set_title('Three-way tie')
    b.set_xticks([-.77,-.74,-.71,-.68])
    for x,y,m in [(-.813,13,2),(-.43,12,3),(0,6.7,4),(.285,12,1)]:
        label(a,x,y,str(m),18,'white',bold=True)
    for x,y,m in [(-.752,6.7,2),(-.685,5,3),(-.722,2.68,5)]:
        label(b,x,y,str(m),18,'white' if m!=5 else ink,bold=True)
    b.annotate('7.35247°',xy=(dstar,sigmastar),xytext=(-.756,9.03),color=paper,weight='bold',
               arrowprops=dict(arrowstyle='-',lw=1.4,color=paper))
    finish(f,'noise')


def reentry():
    from fractions import Fraction
    tab=rows('fourteen')
    f,a=plt.subplots(figsize=(9.2,4.4))
    t=np.linspace(0,90,1300)
    grid(a)
    for j,row in enumerate(tab,1):
        y=float(Fraction(row['diagonal']))+float(Fraction(row['cross']))*np.exp(-.5*(t*j*pi/180)**2)
        a.plot(t,y,color=colors[j],lw=3.2 if j in(1,5)else 1.9,label='Gap '+str(j))
    a.set(xlim=(0,90),xticks=[0,15,30,45,60,75,90],ylim=(.36,.781),
          yticks=[.4,.5,.6,.7],xlabel='Gaussian phase standard deviation (degrees)')
    a.set_title('Which gap wins with 5 + 9 excitations?')
    a.yaxis.set_major_formatter(PercentFormatter(1,0))
    ends=[0,13.748313674,57.37316314,90]
    for i,h in enumerate([5,1,5]):
        l,r=ends[i:i+2]
        a.add_patch(Rectangle((l,.732),r-l,.046,facecolor=colors[h],edgecolor='white',lw=1))
        label(a,(l+r)/2,.755,'Gap '+str(h),12,paper if h==1 else ink,bold=True)
    for v in ends[1:-1]:
        a.axvline(v,color=slate,lw=1.1,ls='--',zorder=-1)
        label(a,v,.412,'%.2f°'%v,11.6,ink,bold=True,bbox=dict(boxstyle="round,pad=.3",fc=paper,ec=grey))
    a.legend(loc='lower center',bbox_to_anchor=(.5,-.335),ncol=5)
    finish(f,'return')


def drift():
    a0=rows('drift')
    a1=rows('high')
    q={}
    for row in a0:
        n=int(row['N'])
        v=q.setdefault(n,[0,0])
        for j,k in enumerate(('residual0','residual1')):v[j]=max(v[j],abs(float(row[k])))
    for row in a1:
        n=int(row['N'])
        if n<=262144:continue
        v=q.setdefault(n,[0,0])
        for j,k in enumerate(('naive_error','shifted_error')):v[j]=max(v[j],abs(float(row[k])))
    x=sorted(q)
    f,(a,b)=plt.subplots(1,2,figsize=(10.1,4),gridspec_kw={'width_ratios':[1.4,1]})
    f.subplots_adjust(wspace=.29)
    for j,c,name,m in [(0,rust,'Leading limit','o'),(1,sea,'With correction','s')]:
        a.loglog(x,[q[i][j] for i in x],color=c,marker=m,ms=5,lw=2,label=name)
        b.loglog(x[:-2],[q[i][j] for i in x[:-2]],color=c,marker=m,ms=5,lw=2)
    for ax in (a,b):
        ax.set_xlabel('Excitations  N')
        grid(ax)
        ax.minorticks_off()
    a.set_xticks([1e3,1e6,1e12,1e18,1e24])
    a.set_yticks([1e-2,1e-12,1e-22,1e-32,1e-42])
    b.set_yticks([1e-3,1e-5,1e-7,1e-9,1e-11])
    b.set_xticks([1e3,1e4,1e5,1e6])
    a.set_title('Absolute error in half the variance')
    b.set_title('At smaller sizes')
    a.legend(loc='lower left')
    b.annotate('11,600×',xy=(262144,2.69e-10),xytext=(2450,2.4e-10),color=sea,weight='bold',
               arrowprops=dict(arrowstyle='->',lw=1.45,color=sea))
    finish(f,'drift')



def atoms():
    t=rows('transfer')
    f,a=plt.subplots(figsize=(9.5,3.93))
    grid(a)
    for sign,src,num,den,color,name in [
            (-1,'proportion2','unequal2','size2',sea,'Setting 2   ·   unequal inputs'),
            (1,'proportion7','odd7','size7',blue,'Setting 7   ·   odd port count')]:
        x=np.arange(3)+.153*sign
        y=[float(row[src])for row in t]
        a.bar(x,y,width=.285,color=color,label=name)
        for j,row in enumerate(t):
            label(a,x[j],y[j]+.015,row[num]+' / '+row[den],12,color,bold=True)
    a.set(xticks=range(3),xticklabels=['N = '+r['N'] for r in t],
          ylim=(0,.233),yticks=np.arange(0,.23,.05))
    a.yaxis.set_major_formatter(PercentFormatter(1,0))
    a.legend(loc='lower center',bbox_to_anchor=(.5,-.277),ncol=2,fontsize=12)
    a.set_title('Two different events at the same total atom count')
    finish(f,'atoms')


def tags():
    f,a=pad(3.85)
    t=[r for r in rows('optimal')if r['n']=='9'and r['symbols']=='2']
    assert len(t)==4
    label(a,.34,3.56,r'$g$',13,slate,bold=True)
    label(a,3.63,3.56,'Clean count  K',12,slate,bold=True)
    for j in range(10):
        label(a,1.2+.54*j,3.1,str(j),11,slate)
    for x,s in [(7.26,'Optimum'),(9.05,'One cut')]:
        label(a,x,3.36,s,12,slate,bold=True)
    for i,row in enumerate(t):
        y=2.53-.71*i
        label(a,.34,y,row['g'],13,ink,bold=True)
        for j,char in enumerate(row['label_word']):
            x=1.2+.54*j
            box(a,x-.246,y-.26,.492,.52,mint if char=='A'else sea,radius=.08)
            label(a,x,y,char,12,sea if char=='A'else paper,bold=True)
        label(a,7.26,y,'%.2f%%'%(100*float(row['fraction'])),13,ink,bold=True)
        label(a,9.05,y,'%.2f%%'%(100*float(row['best_contiguous'])),13,slate)
    line(a,(6.31,.08),(6.31,3.7),grey,1)
    finish(f,'tags')


def bins():
    t=[r for r in rows('bins')if r['regime']=='width' and float(r['scale'])>=.50]
    f,a=plt.subplots(figsize=(9.6,4.08))
    x=np.linspace(.255,12.12,500)
    theta=pi*(np.arange(768)+.5)/768
    u=x[:,None]*np.cos(theta)
    v=x[:,None]*np.sin(theta)
    y=np.mean(2*(np.cosh(u)-np.cos(v))*u/(x[:,None]**2*np.sinh(u)),axis=1)
    grid(a)
    a.plot(x,y,c=ink,lw=2.1,label='Angular limit')
    for g,m,c,size in [(16,'s',rust,7.7),(64,'o',blue,7.2),(1024,'D',sea,5)]:
        use=[row for row in t if row['g']==str(g)]
        assert all(int(row['n'])==g*g for row in use)
        a.plot([float(r['scale'])for r in use],[float(r['evaluated'])for r in use],
               marker=m,ls='none',mfc=paper if g<1024 else c,mew=1.6,ms=size,mec=c,
               label='g = '+str(g))
    a.set(xlim=(0,12.35),xticks=[0,1,2,3,4,6,8,10,12],ylim=(0,1.04),
          yticks=np.arange(0,1.01,.2),xlabel=r'Scaled bin width  $4w\sqrt{g/n}$')
    a.yaxis.set_major_formatter(PercentFormatter(1,0))
    a.set_title('Fraction retained per unit of clean-bin probability')
    a.legend(loc='upper right',ncol=2)
    finish(f,'bins')


def cover():
    f,a=pad(6.25,12)
    box(a,0,0,12,6.25,'#f4f8fa',radius=.18)
    label(a,.54,5.78,'FINITEWITNESS–AI    /    QUANTUM INTERFERENCE',11.4,sea,'left',True)
    label(a,11.47,5.78,'77   /   2027',11.4,slate,'right',True)
    label(a,.5,5.07,'Which two counts should share a label?',20.8,ink,'left',True)
    label(a,.55,4.46,'At equal block sizes, four steps apart keeps the most information.',13.2,slate,'left')
    for i,(h,p)in enumerate([(1,.5),(2,1-1/sqrt(2)),(4,1-sin(pi/8))]):
        y=3.65-.78*i
        c=colors[h]
        label(a,.55,y,'Gap '+str(h),13.1,c,'left',True)
        line(a,(2.13,y),(4.70,y),grey,1.9)
        for k in range(5):
            x=2.13+.6425*k
            dot(a,(x,y),c if k in (0,h) else '#b8c7d0',.107 if k in (0,h)else .068,
                c if k in (0,h) else paper)
        box(a,5.26,y-.154,4.59,.308,'#e2e9ed',radius=.05)
        box(a,5.26,y-.154,p*4.59/.65,.308,c,radius=.05)
        label(a,11.46,y,'%.2f%%'%(100*p),14.5,c,'right',True)
    line(a,(.55,1.58),(11.45,1.58),grey,1.2)
    label(a,.55,1.1,'Best gap as the extra block grows',12.15,ink,'left',True)
    label(a,.55,.55,'One unresolved bit   ·   large counts',11.7,slate,'left')
    for i,h in enumerate([2,5,3,4,1]):
        x=5.98+1.245*i
        box(a,x-.385,.41,.77,.84,colors[h],radius=.09)
        label(a,x,.83,str(h),16.7,paper if h!=5 else ink,bold=True)
        if i<4:label(a,x+.625,.83,'→',15.8,slate,bold=True)
    finish(f,'cover')


if __name__=='__main__':
    for draw in [protocol,gaps,noise,reentry,drift,atoms,tags,bins,cover]:
        draw()
        print(draw.__name__)
