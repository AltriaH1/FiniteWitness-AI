"""Regenerate the explanatory figures. Python, Matplotlib, NumPy.
All plots are original summaries and diagrams. No digitized figures.
"""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import csv
from matplotlib.patches import Arc

D=Path(__file__).resolve().parent
OUT=D/'microwave_art'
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
    with (D/('Microwave-'+name+'.csv')).open(encoding='ascii')as f:return list(csv.DictReader(f))

def pencil():
    fig,(ax,b)=plt.subplots(1,2,figsize=(9.65,3.7),gridspec_kw={'wspace':.33})
    clean(ax)
    x=np.arange(2)
    w=.36
    p=[1006/5000,1248/5000]
    r=1.4191
    q=[1-np.exp(-r*.081154296875),np.exp(-r*1.30408984375)]
    ax.bar(x-w/2,np.array(p)*100,width=w,color=teal)
    ax.bar(x+w/2,np.array(q)*100,width=w,color='#c0cddb')
    ax.set_title('Two tails at 38 mK')
    ax.set_ylabel('Share of gates  (%)')
    ax.set_ylim(0,34)
    ax.set_xticks(x,['Early','Late'])
    ax.set_yticks([0,10,20,30])
    ax.set_xlim(-.61,1.61)
    ax.text(.025,.94,'Observed lower bound',ha='left',va='top',transform=ax.transAxes,color=teal,weight='bold',fontsize=10.6)
    ax.text(.025,.85,'Exponential at 1.4191/s',ha='left',va='top',transform=ax.transAxes,color=soft,weight='bold',fontsize=10.6)
    for i in range(2):
        for s,t,col in [(-1,p[i],teal),(1,q[i],soft)]:
            ax.text(i+s*w/2,t*100+.75,'%.2f'%(100*t),ha='center',weight='bold',color=col,fontsize=10.6)
    clean(b)
    rates=np.linspace(.85,1.95,401)
    low=p[0]-1+np.exp(-rates*.081154296875)
    high=p[1]-np.exp(-rates*1.30408984375)
    b.set_title('Changing the exponential rate')
    b.plot(rates,100*low,lw=2.5,color=blue)
    b.plot(rates,100*high,lw=2.5,color=rust)
    b.axhline(9.24,color=soft,ls='--',lw=1)
    b.scatter([r],[9.24],s=50,edgecolor=ink,color='white',zorder=6,lw=2)
    b.set_xlim(.85,1.95)
    b.set_ylim(-4,20)
    b.set_xlabel('Rate  (per second)')
    b.set_ylabel('Shortfall  (percentage points)')
    b.set_yticks([0,5,10,15,20])
    b.text(1.57,16.6,'Late tail',color=rust,weight='bold')
    b.text(.904,14.65,'Early tail',color=blue,weight='bold')
    b.text(1.83,7.5,'9.24',color=ink,weight='bold')
    export(fig,'tails')

def area(ax,cover=False):
    rows=[r for r in data('summary')if 38<=int(r['T_mK'])<=50]
    x=np.arange(len(rows))
    clean(ax)
    h=2*7340/(np.pi*8.81e9)*1e6
    ax.axhline(h,color=rust,ls='--',lw=1.6,zorder=0)
    ax.set_yscale('log')
    ax.set_ylim(.21,30000)
    ax.set_yticks([1,10,100,1000,10000],['1','10','100','1,000','10,000'])
    ax.set_ylabel('Envelope integral  (µs)')
    ax.set_xlabel('Cavity temperature  (mK)')
    y=np.array([int(r['d3000us'])for r in rows])/1000
    ax.vlines(x,h,y,lw=3.4,color=aqua)
    ax.scatter(x,y,s=58,facecolor=teal,edgecolor='white',zorder=4)
    ax.set_xticks(x,[r['T_mK']for r in rows])
    ax.set_xlim(-.5,len(rows)-.5)
    for i,u in enumerate(y):
        ax.text(i,u*1.58,('%d'%int(u) if u>=100 else '%.1f'%(int(10*u)/10)),fontsize=10.5 if cover else 11.5,color=teal,ha='center',weight='bold')
    ax.text(2.5,.292,'Lorentzian pair   ≤ 0.531 µs',va='center',ha='center',color=rust,weight='bold',fontsize=10.3)
    ax.set_title('Required by the gate model' if cover else 'Lower bounds with 3 ms error')

def bounds():
    fig,(a,b)=plt.subplots(1,2,figsize=(9.8,4),gridspec_kw={'wspace':.35})
    area(a)
    clean(b)
    d=[250,1000,3000,5000,10000,20000,40000]
    b.set_title('Allowing more timing error')
    b.set_xlabel('Absolute error per record  (ms)')
    b.set_ylabel('Lower bound  (ms)')
    for t,color in [(38,teal),(40,blue),(47,plum)]:
        r=next(r for r in data('summary')if int(r['T_mK'])==t)
        y=[int(r['d%dus'%v])/1e6 for v in d]
        b.plot(np.array(d)/1e3,y,lw=2.2,color=color,marker='o',ms=5.5,label='%d mK'%t)
    b.set_xlim(-1.1,41.3)
    b.set_ylim(-.38,8.47)
    b.set_xticks([0,10,20,30,40])
    b.legend(loc='upper right',bbox_to_anchor=(1,1.02))
    export(fig,'area')

def contrast(a,cover=False):
    clean(a)
    x=np.arange(5)
    r=[v for v in data('replay')if int(v['T_mK'])in [40,43,50,52,58]]
    q=lambda label:np.array([int(v[label+'_long'])/int(v[label+'_n'])*100 for v in r])
    lo,hi=q('low'),q('high')
    a.vlines(x,lo,hi,color=line,lw=4,zorder=2)
    a.scatter(x,hi,s=55,color=teal,zorder=4,label='High score')
    a.scatter(x,lo,s=50,color=rust,zorder=4,marker='D',label='Low score')
    a.set_ylim(37.6,62.4)
    a.set_yticks([40,45,50,55,60])
    a.set_ylabel('Above training median  (%)')
    a.set_title('Phase before the next wait'if not cover else 'Next wait by clock phase')
    a.set_xticks(x,[v['T_mK']for v in r])
    a.set_xlim(-.55,4.6)
    a.set_xlabel('Cavity temperature  (mK)')
    for i,u in enumerate(hi):
        a.text(i,u+1,'%.1f'%u,ha='center',color=teal,weight='bold',fontsize=10.5)
        a.text(i,lo[i]-1,'%.1f'%lo[i],ha='center',va='top',color=rust,weight='bold',fontsize=10.5)
    if cover:
        a.text(.05,.963,'High score',transform=a.transAxes,va='top',color=teal,weight='bold',fontsize=10.5)
        a.text(.55,.963,'Low score',transform=a.transAxes,va='top',color=rust,weight='bold',fontsize=10.5)
    else:a.legend(loc='upper center',bbox_to_anchor=(.5,1.026),ncol=2,handletextpad=.3,columnspacing=1.2)

def forecast():
    fig,(a,b)=plt.subplots(1,2,figsize=(9.85,3.85),gridspec_kw={'wspace':.32})
    contrast(a)
    rows=[r for r in data('replay')if int(r['T_mK'])in [40,43,50,52,58]]
    clean(b)
    v=[float(r['primary'])for r in rows]
    b.axhline(0,color=ink,lw=1)
    b.bar(range(len(v)),v,width=.6,color=[teal if y>0 else rust for y in v])
    for i,y in enumerate(v):
        b.text(i,y+.95*np.sign(y),'%+.2f'%y,ha='center',va='bottom'if y>0 else 'top',
            color=teal if y>0 else rust,weight='bold',fontsize=10.5)
    b.set_xlabel('Cavity temperature  (mK)')
    b.set_ylabel('Log score gain  (nats)')
    b.set_xticks(range(5),[r['T_mK']for r in rows])
    b.set_ylim(-14,22)
    b.set_xlim(-.64,4.63)
    b.set_yticks([-10,0,10,20])
    b.set_title('All 18,992 forecasts')
    export(fig,'forecast')

def diagrams():
    fig,a=plt.subplots(figsize=(9.6,3.6))
    a.axis('off')
    a.set_xlim(-.5,11)
    a.set_ylim(-.5,4)
    x=[0,1.1,2.1,2.8,4.6,5.1,5.9,7.1,9,10.55]
    a.text(0,3.66,'Permutations group events, even when their times interleave',size=13,weight='bold')
    a.text(0,1.02,'Retaining one event per cycle merges neighboring gaps',size=13,weight='bold')
    for y in (2.05,0):
        a.plot([0,10.8],[y,y],color=line,lw=2)
        a.scatter([0],[y],s=37,c=ink,marker='|',zorder=4)
        a.text(0,y-.23,'Open',color=soft,ha='left',va='top',fontsize=10)
    for j,(color,cycle) in enumerate([(teal,[1,3,5]),(rust,[2,4]),(plum,[6]),(blue,[7,9]),(gold,[8])]):
        for i in cycle:
            a.scatter(x[i],2.05,color=color,s=68,zorder=4)
            a.text(x[i],1.78,str(i),color=color,weight='bold',ha='center',va='top')
            keep=i==cycle[0]
            a.scatter(x[i],0,s=64 if keep else 38,edgecolor=color if keep else line,
                      color=color if keep else 'white',lw=2,zorder=4)
            if keep:a.text(x[i],-.25,str(i),color=color,weight='bold',ha='center',va='top')
        for i,k in zip(cycle,cycle[1:]):
            a.add_patch(Arc(((x[i]+x[k])/2,2.05),x[k]-x[i],
                [1.56,2.45,1.8,1.94,1.8][j],theta1=0,theta2=180,lw=2,color=color))
    export(fig,'cycles')

def cover():
    fig=plt.figure(figsize=(12,5.75))
    fig.text(.02,.941,'MICROWAVE PHOTONS      /      61,987 RECORDS      /      FINITEWITNESS-AI',color=teal,weight='bold',size=11)
    fig.text(.018,.847,'What does a photon counter remember?',size=27,weight='bold',color=ink)
    fig.text(.02,.78,'Lower bounds assume ideal first clicks and up to 3 ms timing error. The forecast uses only earlier rows.',color=soft,size=12.5)
    area(fig.add_axes([.078,.128,.389,.54]),True)
    contrast(fig.add_axes([.596,.128,.385,.54]),True)
    export(fig,'cover')
if __name__=='__main__':
    pencil()
    diagrams()
    bounds()
    forecast()
    cover()
