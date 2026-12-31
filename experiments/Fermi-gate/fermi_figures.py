"""Rebuild the experiment figures from the derived tables. No event download."""
import csv
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter
from fermi_gate import gate,predictor
from fermi_parity import kernel

INK='#142e47'
BLUE='#126c94'
RUST='#b04328'
MUT='#446077'
TEAL='#006e60'
ICE='#f0f7fa'
PALE='#f7f3ea'
GREY='#95a4ae'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':INK,
                     'xtick.color':MUT,'ytick.color':MUT,'axes.labelcolor':INK,
                     'axes.titlecolor':INK,'axes.titleweight':'bold','axes.linewidth':0,
                     'figure.facecolor':'white','axes.unicode_minus':True})
def read(s):
    with open('Fermi-'+s+'.csv',encoding='ascii') as f:
        return list(csv.DictReader(f))


def frame(eyebrow,title,sub):
    f=plt.figure(figsize=(13,6.25))
    f.text(.048,.938,eyebrow,fontsize=10,weight='bold',color=TEAL)
    f.text(.045,.86,title,fontsize=22,weight='bold')
    f.text(.048,.801,sub,fontsize=12,color=MUT)
    return f


def setup(ax,yl,yt):
    ax.set_ylim(*yl)
    ax.set_yticks(yt)
    ax.axhspan(0,yl[1],fc=ICE,zorder=-5)
    ax.axhspan(yl[0],0,fc=PALE,zorder=-5)
    ax.grid(axis='y',color='#ccd5d9',lw=.65,zorder=-1)
    ax.axhline(0,color=INK,lw=1.2,zorder=1)
    ax.tick_params(axis='both',length=0,pad=7)
    ax.set_axisbelow(True)


def dot(ax,x,v,j,marker,color):
    ax.vlines(x,min(j),max(j),colors=color,lw=2.1,zorder=3)
    ax.plot([x,x],[min(j),max(j)],linestyle='None',marker='_',markersize=8,
            markeredgewidth=1.6,color=color,zorder=3)
    ax.plot(x,v,marker=marker,ms=7.8,markerfacecolor=color,mec='white',mew=1.2,zorder=4)


def first():
    r=read('contrast')
    tab={(v['test'],v['hour'],int(v['h'])):float(v['contrast']) for v in r if float(v['offset'])==.8}
    ks=sorted({h for test,hour,h in tab})
    def sample(t,h):
        j=[tab[t,'omit%02d'%hh,h] for hh in range(0,24,3)]
        return tab[t,'all',h],j
    f=frame('FERMI GBM    /    TWO DATES    /    839,356 PACKETS',
            'The better gate changes with the number of visible events',
            'Above zero, the two shifted gates win on average. Below zero, the midpoint wins.')
    a=f.add_axes([.093,.235,.48,.425])
    b=f.add_axes([.692,.235,.265,.425])
    setup(a,(-.39,.13),[-.3,-.2,-.1,0,.1])
    setup(b,(-.027,.023),[-.02,-.01,0,.01,.02])
    a.set_title('All eight settings',loc='left',pad=12,fontsize=13)
    b.set_title('The two closest tests',loc='left',pad=12,fontsize=13)
    xs=np.arange(32,61)
    def theory(h):
        return predictor(h,gate(.8))[2]-predictor(h,.5)[2]
    a.plot(xs,[theory(h) for h in xs],color=INK,lw=1.5,ls=(0,(4,2)))
    a.set_xlim(30.3,61.7)
    a.set_xticks([32,40,48,52,56,60])
    a.set_ylabel('Change in score',labelpad=8)
    a.set_xlabel('Visible events out of 64',labelpad=7)
    b.set_xticks([0,1],['48 visible','50 visible'])
    b.set_xlim(-.49,1.49)
    for i,h in enumerate([48,50]):
        b.hlines(theory(h),i-.36,i+.36,color=INK,lw=1.5,ls=(0,(4,2)))
    for i,(label,color,mark) in enumerate([('A',BLUE,'o'),('B',RUST,'s')]):
        for h in ks:dot(a,h+(i-.5)*.63,*sample(label,h),mark,color)
        for j,h in enumerate([48,50]):
            dot(b,j+(i-.5)*.32,*sample(label,h),mark,color)
    handles=[Line2D([],[],linestyle='None',marker=m,ms=7,color=c,label=t)
             for m,c,t in [('o',BLUE,'2022 · n5'),('s',RUST,'2025 · nb')]]
    handles.append(Line2D([],[],color=INK,lw=1.5,ls='--',label='Binomial prediction'))
    f.legend(handles=handles,loc='lower left',bbox_to_anchor=(.042,.022),frameon=False,
             ncol=3,handlelength=1.7,columnspacing=1.35,handletextpad=.48,fontsize=10.5)
    f.text(.50,.053,'Bars show the range after omitting one of eight files at a time.',color=MUT,fontsize=10.5)
    f.savefig('Fermi-switch.png',dpi=142,metadata={'Software':'FiniteWitness-AI'})
    plt.close(f)


def third():
    r=read('parity-scores')
    omit=read('parity-leave')
    f=frame('FERMI GBM    /    1 APRIL 2023    /    n2',
            'When does a hint about parity change the answer?',
            'An extra bit reports whether the full count is even. Its reliability is set in the analysis.')
    colors=[TEAL,BLUE,RUST]
    for col,h in enumerate([4,32,60]):
        a=f.add_axes([.092+.305*col,.247,.245,.418])
        if col<2:
            setup(a,(-.483,.127),[-.4,-.3,-.2,-.1,0,.1])
        else:
            setup(a,(-1.24,.10),[-1.2,-.9,-.6,-.3,0])
        if col==0:a.set_ylabel('Change in score',labelpad=7)
        a.set_title(str(h)+' of 64 visible',loc='left',pad=12,fontsize=13)
        a.set_xlim(.472,1.028)
        a.set_xticks([.5,2/3,.8,1.],['½','⅔','⅘','1'])
        if col==1:a.set_xlabel('Probability the hint is correct',labelpad=7)
        xx=np.linspace(.5,1,81)
        a.plot(xx,[kernel(h,gate(.8),2*x-1)[1]-kernel(h,.5,2*x-1)[1] for x in xx],
               color=INK,lw=1.5,ls=(0,(4,2)))
        for v in r:
            if v['hour']!='all' or int(v['h'])!=h:continue
            d=float(v['delta'])
            x=(1+d)/2
            jack=[float(z['contrast']) for z in omit if int(z['h'])==h and z['delta']==v['delta']]
            assert len(jack)==8
            dot(a,x,float(v['contrast']),jack,'o',colors[col])
    f.text(.048,.054,'Points show data with omission ranges. Dashed lines show the model. The last panel uses a wider vertical scale.',
           color=MUT,fontsize=10.5)
    f.savefig('Fermi-bit.png',dpi=142,metadata={'Software':'FiniteWitness-AI'})
    plt.close(f)


if __name__=='__main__':
    first()
    if '--first' not in sys.argv:third()
