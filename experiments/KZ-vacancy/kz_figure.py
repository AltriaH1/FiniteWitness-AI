"""Plot measured differences and one masked pair. Use the release tables."""
from pathlib import Path
import csv,sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter


def rows(name):
    with Path('KZ-'+name+'.csv').open(encoding='ascii',newline='')as f:
        return list(csv.DictReader(f))


def plot(dest):
    ink='#102f43'; slate='#486579';gray='#d9e3e7'
    a='#007f78'; b='#bb4c29'; paper='#fbfaf6'; pale='#e6ecec'
    mat={int(r['L']):r for r in rows('sensitivity')if r['mode']=='main'}
    assert len(mat)==3
    rr=next(r for r in rows('L23-location')if min(int(r[k])for k in 'jk')>=3
            and max(int(r[k])for k in 'jk')<=19 and abs(int(r['j'])-int(r['k']))>=10)
    table={(r['run'],r['id']):r for r in rows('signals')}
    yy=[table[rr['run'],rr[k]]['dark_after']for k in 'ab']
    jj=sorted(int(rr[k])for k in 'jk')
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
                         'text.color':ink,'axes.labelcolor':ink,
                         'axes.edgecolor':gray,'xtick.color':slate,'ytick.color':slate})
    fig=plt.figure(figsize=(13.4,8.35),facecolor=paper)
    def label(x,y,s,**kw):
        fig.text(x,y,s,**kw)
    label(.045,.943,'Where was the missing atom?',size=25,weight='bold')
    label(.046,.9,'Two experimental records, two possible gaps. Hide the same six sites in both final images.',size=13,color=slate)
    ax=fig.add_axes([.045,.678,.919,.195],facecolor=paper)
    ax.set(xlim=(-3,25.2),ylim=(-.7,2.6));ax.axis('off')
    for r,i in enumerate(jj):
        ax.add_patch(FancyBboxPatch((i-1.43,-.44),2.86,1.88,
                       boxstyle='round,pad=0.04,rounding_size=0.20',facecolor=pale,
                       edgecolor='#b8c8d0',lw=.9))
        ax.text(i,1.86,('A','B')[r]+f'   site {i+1}',ha='center',weight='bold',fontsize=11)
    for idx,s in enumerate(yy):
        y=1-idx
        ax.text(-2.95,y,f'Record {idx+1}',va='center',fontsize=12,weight='bold')
        for j,x in enumerate(s):
            if min(abs(j-i)for i in jj)<=1:
                ax.text(j,y,'×',ha='center',va='center',color=slate,fontsize=16)
            else:
                ax.scatter(j,y,s=176,c=ink if x=='1' else '#fce7a1',lw=1.2,
                           edgecolors=ink if x=='1'else '#b09548')
    ax.scatter(23.3,1,s=126,c=ink,edgecolors=ink)
    ax.scatter(23.3,0,s=126,c='#fce7a1',edgecolors='#b09548')
    ax.text(23.74,1,'Dark',va='center')
    ax.text(23.74,0,'Bright',va='center')
    label(.046,.645,'Record 1 began with a gap at B and record 2 at A. The rule uses only sites two and three steps from each candidate.',size=11,color=slate)
    label(.046,.564,'How far does the difference extend?',weight='bold',size=14.5)
    label(.046,.524,'Change in dark-readout rate relative to matched intact chains',color=slate,size=10.6)
    ax=fig.add_axes([.081,.174,.451,.302],facecolor=paper)
    ax.spines[['top','right','left']].set_visible(False)
    ax.grid(axis='y',color=gray,linewidth=.75,zorder=-1)
    ax.axhline(0,color='#91a9b5',lw=1.3,zorder=0)
    ax.set_xlim(.55,10.45)
    ax.set_ylim(-33.5,41)
    ax.set_xticks(range(1,11))
    ax.set_yticks([-30,-20,-10,0,10,20,30,40])
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:+.0f}' if x else '0'))
    ax.set_xlabel('Distance from the initial gap in lattice steps',labelpad=8)
    ax.tick_params(axis='both',length=0,pad=6,labelsize=10)
    for d,(L,c,m)in enumerate(((23,a,'o'),(31,b,'s'))):
        z=mat[L]
        x=np.arange(1,11)
        mu=np.array([float(z['d'+str(j)])for j in x])
        err=np.array([float(z['d'+str(j)+'_se'])for j in x])
        ax.errorbar(x+(-.075 if d==0 else .075),100*mu,yerr=196*err,
                    lw=1.5,elinewidth=1.4,fmt=m+'-',color=c,ms=5.2,
                    capsize=2.6,zorder=2,label=f'{L} sites')
    ax.legend(loc='upper right',frameon=False,ncols=2,fontsize=10.5,
              borderaxespad=.25,handlelength=1.9,columnspacing=1.1)
    label(.592,.564,'Can the two records be matched?',weight='bold',size=14.5)
    label(.592,.524,'Correct assignments with ties counted as half',size=10.6,color=slate)
    ax=fig.add_axes([.654,.174,.295,.302],facecolor=paper)
    ax.spines[['top','right','left']].set_visible(False)
    ax.set_ylim(-.72,1.54)
    ax.set_xlim(40,86)
    ax.set_xticks([40,50,60,70,80],labels=[f'{x}%'for x in (40,50,60,70,80)])
    ax.set_yticks([1,0],labels=['23 sites','31 sites'])
    ax.tick_params(axis='both',length=0,pad=6)
    ax.axvline(50,ls=(0,(4,4)),lw=1.2,color='#79949f')
    for y,L,color in [(1,23,a),(0,31,b)]:
        r=mat[L]
        pct=100*float(r['margin_acc'])
        p=100*float(r['pre_margin_acc'])
        ax.plot([p,pct],[y,y],lw=3,color='#b0c6cb',solid_capstyle='round')
        ax.scatter(p,y,s=74,c=paper,edgecolors=slate,lw=1.6,zorder=3)
        ax.scatter(pct,y,s=101,c=color,lw=0,zorder=3)
        ax.text(pct+1.7,y,f'{pct:.1f}%',va='center',weight='bold',color=color,fontsize=13.5)
        ax.text((p+pct)/2,y-.24,r['locations']+' pairs',ha='center',fontsize=10.2,color=slate)
    ax.text(50.9,1.39,'Chance',fontsize=10.4,color=slate,va='center')
    ax.set_xlabel('Open circles use initial brightness',labelpad=8)
    label(.046,.046,'Left axis in percentage points. Bars show ±1.96 block-clustered standard errors.  •  T. Zhang et al., Zenodo 14979884, CC BY 4.0',size=10.1,color=slate)
    fig.savefig(dest,dpi=158,facecolor=paper,metadata={'Software':'FiniteWitness-AI'})
    plt.close(fig)


if __name__=='__main__':plot(sys.argv[1])
