"""Regenerate numerical figures from the statements and small tables.
Use Matplotlib 3.x, Python 3.10+. No files outside the source directory.
"""
from pathlib import Path
import csv
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt

D=Path(__file__).resolve().parent
OUT=D/'slices_art'
OUT.mkdir(exist_ok=True)
ink='#132e45'
soft='#526778'
line='#d3dfe6'
blue='#20558b'
teal='#007569'
pale='#d7efea'
gold='#bd4c26'
tan='#fce5db'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':11.5,
    'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
    'axes.edgecolor':line,'text.color':ink,'axes.titlecolor':ink,
    'axes.titleweight':'bold','axes.titlesize':14,'axes.titlelocation':'left',
    'axes.titlepad':14,'axes.labelcolor':soft,'xtick.color':soft,
    'ytick.color':soft,'xtick.major.size':0,'ytick.major.size':0,
    'xtick.major.pad':6,'ytick.major.pad':7,'legend.frameon':False})

def save(fig,n):
    fig.savefig(OUT/(n+'.png'),dpi=174,bbox_inches='tight',pad_inches=.11)
    plt.close(fig)

def staircase(ax):
    # Each threshold is included at the left end of its step.
    ax.set_xlim(-.10,4.92)
    ax.set_ylim(-.5,4.8)
    ax.set_xlabel(r'Minimum size as a fraction of $2^k$',labelpad=9)
    ax.set_xticks(range(5),['1','1/2','1/4','1/8','1/16'])
    ax.set_yticks(range(5),['0','1','3','7','15'])
    ax.set_ylabel('Polynomial degree',labelpad=7)
    ax.set_axisbelow(True)
    ax.grid(axis='y',lw=.8,color=line)
    ax.axvspan(2,3,color=pale,alpha=.7,zorder=0)
    for j in range(5):
        c=gold if j==2 else teal
        ax.plot([j,j+1],[j,j],color=c,lw=3.4,zorder=2,solid_capstyle='butt')
        ax.scatter([j],[j],s=52,color=c,zorder=4)
        if j<4:
            ax.scatter([j+1],[j],s=44,fc='white',ec=c,lw=1.7,zorder=4)
        if j:
            ax.plot([j,j],[j-1,j],color=soft,alpha=.75,ls=':',lw=1.1,zorder=1)
        ax.text(j+.40,j+.20,['constant','linear','cubic','degree 7','degree 15'][j],
                va='bottom',ha='center',fontsize=11.2,color=c,weight='bold')
    ax.text(.08,4.24,'A change at each halving',color=ink,weight='bold',fontsize=14)
    ax.text(.08,3.78,r'Degree $2^t-1$ at a threshold of $2^{-t}$',fontsize=11.7,color=soft)

def steps():
    fig,ax=plt.subplots(figsize=(8,3.7));staircase(ax)
    save(fig,'steps')

def marks(ax):
    with (D/'Slices-small.csv').open(encoding='ascii') as f:
        rows=list(csv.DictReader(f))
    ax.set_axisbelow(True)
    ax.axvspan(.50,1.0,color=pale,zorder=-3)
    for i,k in enumerate([3,4,5,6]):
        a=[int(row['size'])for row in rows if int(row['k'])==k]
        if k==6:
            ax.text(.055,3-i,'Above half only',color=soft,va='center',fontsize=10)
        nums=list(range(1 if k<6 else 33,(1<<k)+1))
        ax.scatter([x/2**k for x in nums],[3-i]*len(nums),s=16,c=line)
        ax.scatter([x/2**k for x in a],[3-i]*len(a),s=38,c=teal,edgecolors='white',lw=.4)
    ax.scatter([35/64],[0],color=gold,s=40,zorder=4)
    ax.annotate('35 of 64',xy=(35/64,0),xytext=(.666,-.49),
                color=gold,weight='bold',arrowprops={'arrowstyle':'-','color':gold})
    ax.set_xlim(-.02,1.02);ax.set_ylim(-.78,3.55)
    ax.set_xticks([0,.25,.50,.75,1],['0','1/4','1/2','3/4','1'])
    ax.set_xlabel('Fraction of the maximum size',labelpad=7)
    ax.set_yticks(range(4),['k = 6','k = 5','k = 4','k = 3'])
    ax.set_title('Every coloured dot is attainable')

def small():
    fig,ax=plt.subplots(figsize=(8,2.9))
    marks(ax);save(fig,'marks')

def star():
    fig=plt.figure(figsize=(8.6,3.22))
    ax=fig.add_axes([.01,.01,.51,.94])
    ax.set_title('An eight-vertex graph',fontsize=13)
    bx=[0,.79,1.48,2.40,3.08,3.76]
    for j,v in [(0,[0,1,2]),(1,[1,2,3,4,5])]:
        x=.57 if j==0 else 2.55
        for i in v:
            ax.plot([x,bx[i]],[1,0],color=soft,lw=1.9,zorder=1)
        ax.scatter(x,1,fc=ink,s=610,zorder=3)
        ax.text(x,1,'AB'[j],c='white',weight='bold',ha='center',va='center',zorder=4)
    for i,x in enumerate(bx):ax.scatter(x,0,fc=gold if i in (1,2) else teal,s=262,zorder=3)
    ax.text(1.1,-.37,'2 shared',ha='center',color=gold,weight='bold',fontsize=10.5)
    ax.text(3.03,-.37,'3 for B',ha='center',color=teal,fontsize=10.5)
    ax.text(-.04,-.37,'1 for A',ha='center',color=teal,fontsize=10.5)
    ax.set(xlim=(-.42,4.1),ylim=(-.61,1.51));ax.axis('off')
    ax=fig.add_axes([.55,.01,.445,.94])
    ax.set_title('Independent sets',fontsize=13);ax.axis('off')
    for i,(lab,e) in enumerate([('Neither centre',6),('A alone',3),('B alone',1),('Both',0)]):
        ax.text(.02,.9-.177*i,lab,color=soft,va='center')
        ax.text(.93,.9-.177*i,'$2^{'+str(e)+'} = '+str(1<<e)+'$',color=ink,va='center',ha='right')
    ax.axhline(.25,color=line,lw=1)
    ax.text(.02,.12,'Total',weight='bold',va='center')
    ax.text(.93,.12,'75',color=teal,ha='right',va='center',weight='bold',fontsize=16)
    save(fig,'star')

def limits():
    # Product of two stars; one or both leaf counts can tend to infinity.
    q=lambda n:(1+2.**(-n))/2
    fig,ax=plt.subplots(figsize=(8.3,2.62))
    xs=sorted({q(i)*q(j)for i in range(2,19)for j in range(i,21)})
    a=[q(i)/2 for i in range(2,19)]
    ax.scatter(xs,[2]*len(xs),c=teal,s=26,zorder=4)
    ax.scatter(a,[1]*len(a),c=blue,s=36,zorder=4)
    for x in a[:5]:ax.plot([x,x],[1,2.45],lw=1.2,ls=':',color=blue,alpha=.65)
    ax.scatter([.25],[0],c=gold,s=60,zorder=4)
    ax.text(.256,0,'1/4',color=gold,va='center',weight='bold')
    ax.set_yticks([0,1,2],['Limit again','First limits','Two stars'])
    ax.set_xticks([.25,.28,.31,.34,.37,.40]);ax.set_xlabel('Density')
    ax.set_ylim(-.53,2.54);ax.set_xlim(.246,.403)
    ax.set_title('Accumulation inside accumulation',fontsize=13)
    save(fig,'limits')

def cover():
    fig=plt.figure(figsize=(11,5.5))
    fig.text(.047,.92,'Almost all cube intersection sizes are missing',weight='bold',size=21)
    fig.text(.047,.849,'A proof of Groenland and Johnston’s Conjecture C     /     Lean 4 and Mathlib',size=12,color=soft)
    ax=fig.add_axes([.075,.21,.38,.45]);marks(ax)
    ax.set_title('Small dimensions',fontsize=13)
    ax=fig.add_axes([.595,.21,.37,.478]);staircase(ax)
    for t in ax.texts:
        if t.get_text().startswith('Degree') or 'halving' in t.get_text():t.remove()
        else:t.set_fontsize(9.7)
    ax.set_title('Growth above a cutoff',fontsize=13,pad=5)
    fig.text(.047,.027,'FINITEWITNESS-AI     /     DISCRETE GEOMETRY',color=teal,size=10,weight='bold')
    fig.text(.965,.027,'31 DEC 2026',ha='right',size=10,color=soft)
    save(fig,'cover')

if __name__=='__main__':
    steps();small();star();limits();cover()
