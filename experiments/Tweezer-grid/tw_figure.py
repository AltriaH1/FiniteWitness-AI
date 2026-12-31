"""Reproduce the result figure from archived predictions and public data."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,LinearSegmentedColormap
from pathlib import Path
import sys
from tw_hide_score import unpack
from tw_score import *

ink='#102841';teal='#00776e';amber='#bf501f';sub='#405a72'
pale='#e0ebf3'
def draw(archive,pred,binfile,out):
    s=Source(archive)
    mode,f,phase,c,t,y,L=next(z for z in unpack(archive,binfile) if
         z[0]=='quarter' and 'seq_077_' in z[1] and side(z[1])==19)
    a=read_predictions(s,TEST,pred)[s.select(TEST).index(f)]
    x=s.shots(f)
    p=align(decode(a['position'],len(x),19),c,19)
    assert np.array_equal(c,p) and np.array_equal(y,L[:,2]>=0)
    fig=plt.figure(figsize=(13.5,6.95),facecolor='#f8fafb')
    def txt(x,y,t,size=12,color=ink,bold=False):
        fig.text(x,y,t,size=size,color=color,weight='bold' if bold else 'normal')
    txt(.035,.935,'RYDBERG ATOM ARRAYS     /     50 HELD-OUT LAYOUTS',11,teal,True)
    txt(.035,.856,'Recovering a two-dimensional map from binary snapshots',24,ink,True)
    starts=[.035,.363,.691]
    for j,(l,h) in enumerate(zip(starts,['Shuffled sensor rows','Reconstructed sites','A second test with sites hidden'])):
        txt(l,.775,h,13,ink,True)
        ax=fig.add_axes([l,.195,.274,.533])
        ax.set_aspect('equal')
        if j==0:
            ax.imshow(x[:52,:52],interpolation='nearest',cmap=ListedColormap([pale,ink]))
        else:
            ax.set(xlim=(-.8,18.8),ylim=(-.8,18.8))
            a,b=np.indices((19,19))
            ax.scatter(a,b,s=8,c='#d1dce6',edgecolors='none')
            if j==1:
                cm=LinearSegmentedColormap.from_list('rates',['#89c6bd',teal,ink])
                ax.scatter(*p.T,s=47,c=x.mean(1),vmin=0,vmax=1,cmap=cm,edgecolors='none')
            else:
                vis=~np.isin(c[:,0]*19+c[:,1],t[:,0]*19+t[:,1])
                ax.scatter(*c[vis].T,s=40,c='#90a6ba',edgecolors='none')
                ax.scatter(*t[y].T,s=52,c=amber,edgecolors='none')
                ax.scatter(*t[~y].T,s=51,marker='s',facecolors='white',edgecolors=amber,lw=1.5)
        ax.axis('off')
    for l,h,b in zip(starts,['52 rows × 52 shots shown','289 of 289 placed correctly','100 of 100 hidden cells correct'],
        ['Dark readout shown in navy','Darker dots were dark more often','Orange dots are sites, squares are holes']):
        txt(l,.145,h,12,teal if l==starts[1] else (amber if l==starts[2] else ink),True)
        txt(l,.104,b,10.4,sub)
    txt(.035,.035,'19 × 19 array, sequence 077, 3,000 shots    /    Ebadi et al. (2022), Zenodo 6462687, CC BY 4.0    /    Analysis by FiniteWitness-AI',10,sub)
    fig.savefig(out,dpi=152)
    plt.close(fig)


if __name__=='__main__':
    draw(*sys.argv[1:])
