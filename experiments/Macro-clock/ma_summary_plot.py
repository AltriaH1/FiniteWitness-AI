"""Draw the figure used in Time-report.md. Matplotlib, NumPy, no network."""
from pathlib import Path
import csv, sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def read(n):
    with Path(n+'.csv').open(encoding='ascii') as f:
        return list(csv.DictReader(f))
def rows(n,level):
    return [r for r in read(n) if r['level']==str(level) and r.get('random','0')=='0']
ink='#102D42'
soft='#435F72'
my='#006960'
turq='#098378'
gold='#cb5128'
faint='#d6e1e7'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
'axes.titlesize':13,'axes.titleweight':'bold','axes.titlepad':12,
'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
'axes.edgecolor':faint,'text.color':ink,'axes.titlecolor':ink,
'axes.labelcolor':soft,'xtick.color':soft,'ytick.color':soft,
'xtick.major.size':0,'ytick.major.size':0,'xtick.major.pad':7,
'ytick.major.pad':6,'legend.frameon':False})
fig=plt.figure(figsize=(12,7.2))
fig.text(.058,.936,'The clock inside the noise',fontsize=22,weight='bold')
fig.text(.058,.885,'Seven optical delays from shuffled photon arrivals  /  128 pulses  /  No labelled reference in the solver',color=soft,fontsize=12)
fig.text(.94,.94,'FINITEWITNESS-AI',ha='right',fontsize=10,weight='bold',color=my)
ax=fig.add_axes([.083,.555,.86,.217])
a=read('Axis-residual')
idx=np.arange(128)
bits=(idx[:,None]>>np.arange(7))&1
y=bits@np.array([float(r['conditional_ns']) for r in read('Path-times')])+np.array([float(r['offset_fit_ns']) for r in a])
z=(bits@np.array([float(r['final_fraction']) for r in rows('Time-free-timing',105)]))*40e9/3186579
line=np.polyval(np.polyfit(idx,y,1),idx)
r=z+np.mean(y-z)-line
d=y-line
assert .042<np.std(z-y)<.043
ax.set_axisbelow(True)
ax.grid(axis='y',color=faint,lw=.8)
ax.plot(idx,r,color=my,lw=2,label='Recovered, level 105')
ax.scatter(idx,d,s=14,facecolor='white',edgecolor=gold,zorder=3,lw=1.1,label='Original figure')
ax.set_xticks([0,16,32,48,64,80,96,112,127])
ax.set_xlim(-1,128)
ax.set_yticks([-2,0,2])
ax.set_title('A   Departure from equal spacing in ns',loc='left')
ax.legend(ncol=2,loc='lower right',bbox_to_anchor=(1.02,1.02),fontsize=10,borderaxespad=0,handlelength=2)
ax.set_xlabel('Pulse index',labelpad=6)
ax=fig.add_axes([.084,.168,.37,.215])
ax.set_title('B   Reconstruction on nine new files',loc='left')
lv=np.arange(35,116,10)
v=read('Time-free-cases')
t=[r for r in v if r['random']=='0']
p=np.array([float(r['median'])for r in t])
yes=np.array([int(r['accepted'])for r in t],bool)
ax.axhline(.4,color=soft,lw=1,ls='--')
ax.text(34,.431,'Power threshold',color=soft,fontsize=9.5)
ax.bar(lv,p,width=7,color=[my if u else '#b9cbd6' for u in yes])
ax.set_xticks(lv)
ax.set_yticks([0,.4,.8])
ax.set_ylim(0,1.0)
ax.set_xlim(30,120)
ax.set_xlabel('Intensity file index',labelpad=6)
ax.text(105,.882,'128 / 128 each',ha='center',color=my,fontsize=10,weight='bold')
ax.text(50,.837,'Median leading',color=soft,ha='center',fontsize=10)
ax.text(50,.705,'power fraction',color=soft,ha='center',fontsize=10)
ax=fig.add_axes([.573,.168,.365,.215])
ax.set_title('C   Signed width response',loc='left')
modes=['3','6','p','-2p','r']
for key,txt,(u,v) in zip(modes,['3','6','p','−2p','r'],[(0,9),(5,-9),(-7,-14),(-12,6),(4,-9)]):
    a=[r for r in read('Width-test') if r['offset']=='0' and r['mode']==key]
    b,c=[sum(float(r[k]) for r in a) for k in ['den','num']]
    omega=1e3*float(a[0]['omega'])
    ax.scatter(omega,omega*c/b,s=44,color=gold,zorder=3)
    ax.annotate(txt,xy=(omega,omega*c/b),xytext=(u,v),textcoords='offset points',fontsize=10,color=ink,weight='bold')
ax.set_xlim(-2.65,2.75)
ax.set_ylim(-2.65,2.75)
ax.plot([-2.5,2.5],[-2.5,2.5],color=my,lw=1.4)
ax.set_xlabel('Predicted slope (rad/ns)',labelpad=6)
ax.set_ylabel('Observed (rad/ns)',labelpad=8)
ax.set_xticks([-2,-1,0,1,2])
ax.set_yticks([-2,0,2])
ax.grid(axis='y',color=faint,lw=.8)
ax.text(-2.5,1.17,'Pooled ratio  0.982',color=my,fontsize=10.2,weight='bold')
fig.text(.057,.025,'Data and figure 1(b) by Schapeler et al.  •  doi:10.5281/zenodo.19678966  •  CC BY 4.0     |     Same apparatus, internal shuffle test',color=soft,fontsize=9)
target=Path('Time-result.png')
if target.exists():
    target=Path('Time-redrawn.png')
if target.exists():raise FileExistsError(target)
fig.savefig(target,dpi=149)
plt.close(fig)
