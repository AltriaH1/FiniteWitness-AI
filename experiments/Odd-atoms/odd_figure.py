"""Rebuild the odd-total figure from the derived tables. No event download."""
import csv
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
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


def read(name):
    f='Odd-'+name+'.csv'
    if Path(f).is_file():b=Path(f).read_bytes()
    else:
        with zipfile.ZipFile('Odd-tables.zip') as z:b=z.read(f)
    return list(csv.DictReader(io.StringIO(b.decode('ascii'))))


def plot():
    a=[d for d in read('primary') if d['subset'].isdigit()]
    b=[d for d in read('rotations') if d['n']=='pool']
    fig=plt.figure(figsize=(13.6,7))
    fig.text(.044,.94,'ATOMIC INTERFERENCE    /    LUH ARCHIVE    /    247 ODD TOTALS',size=10,color=TEAL,weight='bold')
    fig.text(.042,.85,'Odd atom counts challenge a model with one extra fair draw',size=22.1,weight='bold')
    fig.text(.044,.795,'The score multiplies parity by port imbalance and divides by (N + 1)/2. The dashed line bounds its mean under the model.',size=11.8,color=MUT)
    ax=fig.add_axes([.087,.245,.37,.425])
    bx=fig.add_axes([.56,.245,.392,.425])
    for x in [ax,bx]:
        x.grid(axis='y',color='#d2dfe4',linewidth=.8)
        x.set_axisbelow(True)
        x.tick_params(length=0,pad=7)
        x.axhline(0,color='#8a9caa',lw=.9)
        x.set_xticks(range(6))
        x.set_xlim(-.5,5.5)
        x.set_ylim(-.26,1.33)
        x.set_yticks([0,.25,.50,.75,1,1.25])
    z=np.arange(6)
    vals=[float(r['W']) for r in a]
    errs=[float(r['iid_se_W'])for r in a]
    limits=[2/(1+int(r['subset'])) for r in a]
    ax.set_title('A   All six sample means exceed the bound',loc='left',size=13,pad=18)
    ax.fill_between(z,0,limits,color=ICE)
    ax.plot(z,limits,color=BLUE,ls='--',marker='s',ms=5,label='Fair last-atom bound')
    ax.errorbar(z,vals,yerr=errs,fmt='o',capsize=3,color=TEAL,mfc=TEAL,mec=TEAL,ms=7,
                ecolor=TEAL,elinewidth=1.1,label='Measured ± 1 SE')
    ax.set_xticklabels([r['subset']+'\n('+r['count']+')' for r in a],fontsize=10)
    ax.set_xlabel('Total atoms   (records in this group)',labelpad=10)
    ax.legend(frameon=False,loc='upper left',fontsize=9.4)
    bx.set_title('B   The ideal transfer overshoots',loc='left',size=13,pad=18)
    real=[float(x['W'])for x in b]
    pred=[float(x['predicted_W'])for x in b]
    bx.scatter(z-.10,pred,marker='D',s=37,facecolors='white',edgecolors=RUST,linewidths=1.8,
               label='Ideal rotation of measured input',zorder=4)
    bx.scatter(z+.1,real,marker='o',s=51,color=TEAL,label='Measured',zorder=4)
    bx.set_xticklabels(['0','0.142','0.200','0.284','0.348','π / 2'],fontsize=10)
    bx.set_xlabel('Pulse settings in radians   (categorical)',labelpad=20)
    bx.legend(frameon=False,loc='upper left',fontsize=9.4)
    bx.text(4.68,pred[-1],'0.989',ha='right',va='center',color=RUST,weight='bold')
    bx.text(4.68,real[-1],'0.764',ha='right',va='center',color=TEAL,weight='bold')
    bx.annotate('',xy=(4.91,pred[-1]-.04),xytext=(4.91,real[-1]+.03),
                arrowprops={'arrowstyle':'<->','lw':1,'color':MUT})
    fig.text(.045,.075,'The two port counts are recorded populations. A large score alone cannot identify a loss process or certify entanglement.',
             size=10.5,weight='bold')
    fig.text(.045,.032,'Data  M. Quensen et al. (CC0)   ·   doi.org/10.25835/b77m3ufp   ·   Descriptive standard errors assume independent rows   ·   FiniteWitness-AI',
             size=9.6,color=MUT)
    fig.savefig('Odd-atoms.png',dpi=155)
    plt.close(fig)


if __name__=='__main__':plot()
