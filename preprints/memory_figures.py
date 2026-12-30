"""Regenerate the explanatory figures. Python, Matplotlib, NumPy.
All plots are original summaries and diagrams. No original measurement plots are copied.
"""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import csv
from matplotlib.ticker import PercentFormatter

D=Path(__file__).resolve().parent
OUT=D/'memory_art'
OUT.mkdir(exist_ok=True)
ink='#142b43'
soft='#486175'
line='#d1dce3'
fog='#eff4f7'
blue='#255593'
teal='#00756e'
aqua='#cae9e1'
rust='#bf4c24'
sand='#faded0'
gold='#de9a21'
plum='#684c90'
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','text.color':ink,
 'axes.edgecolor':line,'axes.labelcolor':ink,'axes.titlecolor':ink,'axes.labelpad':7,
 'xtick.color':soft,'ytick.color':soft,'axes.spines.top':False,'axes.spines.right':False,
 'figure.facecolor':'white','axes.facecolor':'white','legend.frameon':False,
 'axes.titlesize':13,'axes.titleweight':'bold','axes.titlelocation':'left',
 'axes.titlepad':12,'legend.fontsize':10.5,'xtick.major.size':0,'ytick.major.size':0})


def export(fig,name):
    fig.savefig(OUT/(name+'.png'),dpi=205,bbox_inches='tight',pad_inches=.105)
    plt.close(fig)
    print(name,flush=True)


def clean(ax,side='y'):
    ax.set_axisbelow(True)
    ax.grid(True,axis=side,lw=.85,color='#dfe7eb')
    ax.tick_params(pad=6)
    if side=='y':ax.spines['left'].set_visible(False)


def data(name):
    with (D/('Memory-'+name+'.csv')).open(encoding='ascii')as f:return list(csv.DictReader(f))


def optimal():
    d={q['name']:float(q['lower'])for q in data('roots')}
    f=np.array([d['probability_'+str(i)] for i in range(4)])
    x=np.cumsum(f[::-1])
    p=x*np.r_[1.,np.cumprod(1-x[:-1])]
    hist=np.array([np.dot(p[i:],x[:len(p)-i])for i in range(4)])
    assert abs(sum(hist)-1)<1e-12 and abs(hist[0]-d['A'])<1e-12
    return d,hist

def cdf():
    d,hist=optimal()
    fig,axes=plt.subplots(2,1,figsize=(8.5,6.6),sharex=True,
            gridspec_kw={'height_ratios':[2.2,1],'hspace':.14})
    a,b=axes
    for z in axes:clean(z)
    x=np.arange(5)
    y=np.r_[0,np.cumsum(hist)]
    t=np.minimum(1,x/2)
    a.plot(x,t,lw=2.7,ls='--',color=soft,label='Uniform from 0 to 2')
    a.plot(x,y,color=teal,lw=3.4,label='Best independent example')
    a.set_ylim(-.025,1.08);a.set_xlim(-.035,4.08)
    a.set_yticks([0,.25,.5,.75,1],['0','25%','50%','75%','100%'])
    a.set_ylabel('Share below the cut')
    a.legend(loc='lower right',bbox_to_anchor=(1,.08),fontsize=12,handlelength=2.7)
    for j in (1,2):
        a.plot([j,j],[t[j],y[j]],color=rust,lw=2.3)
        a.scatter([j,j],[t[j],y[j]],s=[39,55],color=[soft,teal],zorder=5,
                  edgecolor='white',lw=.7)
    a.annotate('59.82%',(1,y[1]),xytext=(-11,12),textcoords='offset points',
               fontsize=12,color=teal,weight='bold',ha='right')
    a.annotate('90.18%',(2,y[2]),xytext=(13,-21),textcoords='offset points',
               fontsize=12,color=teal,weight='bold')
    b.axhline(0,lw=1.1,c=soft)
    b.fill_between(x,0,100*(y-t),where=y>=t,color=aqua,interpolate=True)
    b.fill_between(x,0,100*(y-t),where=y<=t,color=sand,interpolate=True)
    b.plot(x,100*(y-t),lw=2.5,color=ink)
    b.set_ylim(-15.7,16);b.set_xticks(x);b.set_yticks([-10,0,10],['−10','0','+10'])
    b.set_ylabel('Difference\n(p.p.)')
    b.set_xlabel('Overshoot in units of one sample step')
    for j,label,sh,col in [(1,'+9.8246',(.1,.95),teal),(2,'−9.8246',(.08,-3.65),rust)]:
        b.scatter([j],[100*(y[j]-t[j])],s=50,c=col,zorder=4)
        b.text(j+sh[0],100*(y[j]-t[j])+sh[1],label,color=col,weight='bold',fontsize=12)
    export(fig,'cdf')

def support():
    d,_=optimal()
    b=d['b'];k=d['alpha']*100
    fig,ax=plt.subplots(figsize=(8.3,5.9))
    clean(ax,'both')
    x=np.linspace(-4,24,200)
    y=(2-b)*k-(1-b)*x
    ax.set_xlim(-4,24);ax.set_ylim(-2.8,23)
    ax.add_patch(Rectangle((-k,-k),2*k,2*k,fc=sand,ec='none',alpha=.76))
    ax.fill_between(x,y,26,color='#d5ece6')
    ax.plot(x,y,color=teal,lw=2.8)
    ax.axhline(0,color=soft,lw=1.0)
    ax.axvline(0,color=soft,lw=1.0)
    ax.plot([0,k,k],[k,k,0],lw=1.8,c=rust,ls='--')
    ax.scatter([0,k],[0,k],s=[98,102],c=[ink,teal],edgecolor='white',lw=1.3,zorder=4)
    ax.text(.55,.72,'Uniform target',fontsize=12,weight='bold')
    ax.text(.6,5.4,'Gap below 9.8246',fontsize=12,color=rust,weight='bold')
    ax.text(.6,3.95,'Excluded by the bound',fontsize=10.8,color=rust)
    ax.text(11.5,16.8,'Allowed by this inequality',color=teal,weight='bold',fontsize=12)
    ax.text(11.5,15.25,'Further constraints can apply',color=teal,fontsize=10.8)
    ax.annotate('Best contact\n(9.8246, 9.8246)',(k,k),xytext=(14.8,11.3),
                fontsize=11.7,color=ink,weight='bold',va='center',
                arrowprops={'arrowstyle':'->','lw':1.3,'color':ink,'shrinkB':7})
    ax.set_xticks([0,5,10,15,20]);ax.set_yticks([0,5,10,15,20])
    ax.set_xlabel('Share below 1 minus 50%  (percentage points)')
    ax.set_ylabel('Share at or above 2  (%)')
    export(fig,'support')

def archive():
    fig,ax=plt.subplots(figsize=(8.5,4.95))
    clean(ax)
    x=np.arange(48)/2+.25
    y=np.array([int(t['count'])for t in data('hist')])
    assert sum(y)==60878
    ax.bar(x,y,.456,color=blue,alpha=.92)
    ax.set_yticks([0,500,1000,1500,2000],['0','500','1,000','1,500','2,000'])
    ax.set_xlabel('Saved switch voltage minus 200 μV  (μV)')
    ax.set_ylabel('Rows per 0.5 μV interval')
    ax.set_xticks(np.arange(0,25,3))
    ax.set_xlim(-.4,24);ax.set_ylim(0,2780)
    for y0,x0,x1,col,lab in [(2510,9.5,15.1,teal,'Narrow changes'),(2195,9.8,14.5,rust,'Wide changes')]:
        ax.plot([x0,x1],[y0,y0],lw=4,c=col,solid_capstyle='butt')
        ax.scatter([x0],[y0],color=col,s=38)
        ax.scatter([x1],[y0],facecolor='white',edgecolor=col,lw=1.9,s=40,zorder=5)
        ax.text(x0-.5,y0,lab,color=col,ha='right',va='center',fontsize=11,weight='bold')
        ax.text(x1+.58,y0,f'{x0:.1f} to {x1:.1f} μV',color=col,va='center',fontsize=11)
    export(fig,'archive')

def sharing():
    rows=data('sharing')
    fig,ax=plt.subplots(figsize=(8.55,5.3));clean(ax)
    for w,c,lab in [(5000,teal,'Whole file'),(1000,blue,'Groups of up to 1,000'),(250,plum,'Groups of up to 250')]:
        z=[r for r in rows if int(r['max_group_size'])==w and int(r['use_minimum'])==0]
        x=[int(r['range_hundredth_uV'])/100 for r in z]
        y=[float(r['mean_lower']) for r in z]
        ax.plot(x,y,color=c,marker='o',ms=5.6,lw=2.35,label=lab)
    for y,c,lab in [(.3860945174790368,ink,'Model mean ceiling'),(.3860945174790368+.013014,rust,'Finite-sample line')]:
        ax.axhline(y,c=c,lw=1.4,ls='--')
        ax.text(.994,y+.00092,lab,ha='right',color=c,fontsize=10.8,weight='bold')
    ax.set_ylim(.355,.4075);ax.set_xlim(-.018,1.018)
    ax.set_yticks([.36,.37,.38,.39,.40])
    ax.set_xlabel('Allowed threshold range within a group  (μV)')
    ax.set_ylabel('Worst-case score per original trial')
    ax.legend(loc='lower left',bbox_to_anchor=(0,.01),fontsize=10.4)
    export(fig,'sharing')

if __name__=='__main__':
    cdf()
    support()
    archive()
    sharing()
