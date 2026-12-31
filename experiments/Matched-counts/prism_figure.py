"""Rebuild the matched-code figure from the derived tables. No event download."""
import csv
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter
from pathlib import Path
import zipfile,io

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

def rows(key,s):
    name='Prism-'+key+'-'+s+'.csv'
    if Path(name).is_file():b=Path(name).read_bytes()
    else:
        with zipfile.ZipFile('Prism-tables.zip') as z:b=z.read(name)
    return list(csv.DictReader(io.StringIO(b.decode('ascii'))))


def plot():
    fig=plt.figure(figsize=(13,6.65))
    fig.text(.048,.94,'SYCAMORE'+'    /    8 MILLION HELD-OUT SHOTS    /    40 MEASUREMENT FILES',
             fontsize=10,weight='bold',color=TEAL)
    fig.text(.045,.86,'Equal moments can hide a difference in prediction',fontsize=23,weight='bold')
    fig.text(.048,.80,'The first five moments agree. Output parity is fair for any input. U gave a larger gain in all 40 files.',
             color=MUT,fontsize=12)
    a=fig.add_axes([.09,.24,.355,.417])
    b=fig.add_axes([.57,.24,.38,.417])
    for axis in (a,b):
        axis.grid(axis='y',color='#d7e1e7',lw=.75)
        axis.set_axisbelow(True)
        axis.tick_params(axis='both',length=0,pad=7)
    a.set_title('Noise added to the same counter',loc='left',pad=17,fontsize=13)
    a.set_xlabel('Added count',labelpad=7)
    a.set_ylabel('Probability',labelpad=7)
    t=np.arange(8)
    for q,v,col,name in [(-.19,[7,13,111,125,125,111,13,7],TEAL,'U'),(.19,[4,28,84,140,140,84,28,4],GREY,'V')]:
        a.bar(t+q,np.array(v)/512,.346,color=col,label=name)
    a.set_xlim(-.6,7.6)
    a.set_xticks(t)
    a.set_ylim(0,.324)
    a.set_yticks([0,.1,.2,.3],['0','10%','20%','30%'])
    a.legend(frameon=False,ncol=2,loc='upper left',fontsize=10,borderaxespad=0,
             handlelength=1,columnspacing=1,handletextpad=.35)
    b.set_title('Prediction gain for four adjacent counts',loc='left',pad=17,fontsize=13)
    b.set_xlabel('Gain with noise V',labelpad=7)
    b.set_ylabel('Gain with noise U',labelpad=7)
    b.set_xlim(-.007,.034)
    b.set_ylim(.074,.123)
    b.axvline(0,color=MUT,lw=.85)
    b.set_xticks([0,.01,.02,.03],['0','0.01','0.02','0.03'])
    b.set_yticks([.08,.09,.10,.11,.12])
    for key,color,mark,cycles in [('D',BLUE,'o',12),('E',RUST,'s',30)]:
        r=[x for x in rows(key,'comparisons') if x['contrast']=='noise_d3']
        y,x=np.array([[float(z[k]) for k in ('left','right')] for z in r]).T
        assert np.all(y>x) and len(x)==20
        b.scatter(x,y,s=33,c=color,marker=mark,alpha=.79,edgecolor='white',linewidth=.55,zorder=3,
                  label=key+'   '+str(cycles)+' cycles')
        b.scatter([x.mean()],[y.mean()],s=155,facecolor='none',edgecolor=color,marker=mark,linewidth=2,zorder=4)
        diff=float(r[0]['model_left'])-float(r[0]['model_right'])
    x=np.array([-.007,.034])
    b.plot(x,x+diff,color=INK,lw=1.35,ls=(0,(4,3)),zorder=2)
    b.legend(loc='upper left',frameon=True,edgecolor='none',facecolor='white',framealpha=1,handletextpad=.3,borderaxespad=.1,fontsize=10)
    fig.text(.046,.077,'Small markers show files. Outlines show pooled gains. The dashed line marks the difference under independent fair bits.',
             color=MUT,fontsize=10.6)
    fig.text(.046,.036,'The pre-specified gain ratio was 9.06 ± 2. Archive D yielded 7.25. Archive E yielded 11.49, outside the specified tolerance.',
             color=INK,fontsize=10.6,weight='bold')
    fig.savefig('Prism-gains.png',dpi=142,metadata={'Software':'FiniteWitness-AI'})
    plt.close(fig)


if __name__=='__main__':plot()
