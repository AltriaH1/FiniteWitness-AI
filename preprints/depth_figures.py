"""Regenerate the explanatory figures. Python, Matplotlib, NumPy.
The data checks and formal proof do not depend on rendering.
"""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import csv,math,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from depth_graphs import depth
from matplotlib.ticker import PercentFormatter

D=Path(__file__).resolve().parent
OUT=D/'depth_art'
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
    fig.savefig(OUT/(name+'.png'),dpi=175,bbox_inches='tight',pad_inches=.105)
    plt.close(fig)
    print(name,flush=True)


def clean(ax,side='y'):
    ax.set_axisbelow(True)
    ax.grid(True,axis=side,lw=.85,color='#dfe7eb')
    ax.tick_params(pad=6)
    if side=='y':ax.spines['left'].set_visible(False)


def data(name):
    with (D/('Depth-'+name+'.csv')).open(encoding='ascii')as f:return list(csv.DictReader(f))


c=.18299296241540440717
delta=.77558431251250704936
def phase(ax,hero=False):
    a=data('finite')
    n=np.array([int(q['n']) for q in a])
    phase=np.ceil(n*c)-n*c
    below=np.array([int(q['budget'])>int(q['ceil_cn']) for q in a])
    clean(ax)
    ax.fill_between([0,201],0,delta,color='#eff9f6')
    ax.fill_between([0,201],delta,1,color='#fff5ee')
    ax.axhline(delta,lw=1.5,color=ink,ls=(0,(5,3)))
    for m,col,mark,w in [(below,teal,'o','Smaller depth'),(~below,rust,'^','Larger depth')]:
        ax.scatter(n[m],phase[m],s=26 if hero else 28,marker=mark,c=col,edgecolors='white',
                   linewidth=.6,zorder=4,label=w)
    ax.set_xlim(0,201)
    ax.set_ylim(-.015,1.012)
    ax.set_xticks([2,50,100,150,199])
    ax.set_yticks([0,.25,.5,delta,1],['0','.25','.50','.7756','1'])
    ax.get_yticklabels()[-2].set_color(ink)
    ax.get_yticklabels()[-2].set_weight('bold')
    ax.set_xlabel(r'Size $n$')
    ax.set_ylabel(r'Fractional part of $\alpha n$')
    ax.legend(loc='lower left',bbox_to_anchor=(-.016,1.02),ncol=2,fontsize=11.5 if hero else 12)
    ax.scatter([116],[phase[114]],s=137,facecolors='none',edgecolors=ink,lw=1.25,zorder=5)
    if not hero:
        ax.annotate(r'$n=116$',xy=(116,phase[114]-.022),xytext=(124,.60),
                    bbox={'facecolor':'white','edgecolor':line,'pad':3},
                    arrowprops={'arrowstyle':'-','color':ink,'lw':1.15},zorder=6,fontsize=12)

def first():
    fig,ax=plt.subplots(figsize=(8.55,3.62))
    phase(ax)
    export(fig,'phase')
    fig=plt.figure(figsize=(11.9,4.68))
    ax=fig.add_axes([.472,.17,.51,.68])
    fig.text(.014,.90,'HILBERT DEPTH    /    THREE CONJECTURES',fontsize=11,color=teal,weight='bold')
    fig.text(.014,.744,'Which integer wins?',fontfamily='DejaVu Serif',fontsize=21,weight='bold')
    fig.text(.006,.526,'1.817007…',fontfamily='DejaVu Serif',fontsize=46,color=teal)
    fig.text(.016,.411,'The unique slope α',fontsize=15,color=teal,weight='bold')
    fig.text(.014,.268,r'The depth is $\lfloor\alpha n\rfloor - 2$ or $\lfloor\alpha n\rfloor - 1$.',fontsize=13)
    fig.text(.014,.18,'The smaller value occurs with',fontsize=13)
    fig.text(.014,.092,'limiting frequency 77.56%.',fontsize=13)
    phase(ax,True)
    export(fig,'cover')

def residual():
    a=data('ripple')[3:]
    x=np.array([int(q['n']) for q in a])
    e=np.array([[float(q[k])for k in ['log_ratio','bare','corrected','scaled']]for q in a])
    fig=plt.figure(figsize=(9.6,3.8))
    ax=fig.add_axes([.08,.15,.415,.71])
    bx=fig.add_axes([.62,.15,.36,.71])
    clean(ax)
    for i,cl,l in [(1,soft,'One term'),(2,teal,'Two terms')]:
        y=np.abs(e[:,i]-e[:,0]).reshape(-1,512)
        q=np.percentile(y,[10,50,90],axis=1)
        u=x.reshape(-1,512).mean(axis=1)
        ax.fill_between(u,q[0],q[2],color=cl,alpha=.17,lw=0)
        ax.plot(u,q[1],color=cl,lw=2.2,label=l)
    ax.set_yscale('log')
    ax.set_ylim(5e-12, .0006)
    ax.set_yticks([1e-11,1e-9,1e-7,1e-5,1e-3])
    ax.set_xticks([10000,15000,20000,25000],['10k','15k','20k','25k'])
    ax.set_xlabel(r'Size $n$')
    ax.legend(loc='center right',ncol=2,fontsize=9.8,handlelength=1.6,columnspacing=1.15)
    ax.set_title('Absolute error in log ratio')
    clean(bx)
    u=np.linspace(0,1,501)
    bx.plot(u,u**.5,color=ink,lw=2.25,label=r'Limit $\sqrt{x}$')
    y=np.sort(e[:,-1])
    j=np.linspace(0,len(y)-1,20,dtype=int)
    bx.scatter(y[j],(j+1)/len(y),marker='o',s=31,facecolors='white',edgecolors=rust,
               linewidth=1.5,zorder=4,label='Computed')
    bx.legend(loc='lower right')
    bx.set_xticks([0,.25,.5,.75,1],['0','.25','.50','.75','1'])
    bx.set_yticks([0,.25,.5,.75,1],['0','.25','.50','.75','1'])
    bx.set_xlabel('Scaled residual')
    bx.set_title('Cumulative frequency')
    export(fig,'ripple')

def slope(a):
    if a==0:return 1.
    if a==1:return .5
    d=1-a;l=d;r=1.
    for _ in range(58):
        t=(l+r)/2
        if t==l or t==r:break
        y=(t+d)*(1-t)/(2*t)
        h=(a-y)*math.log1p(t)+d*math.log(t)+y*math.log1p(-t)
        if h>0:r=t
        else:l=t
    return 1-y
def shape():
    fig,ax=plt.subplots(figsize=(8.25,3.65))
    u=(1-np.cos(np.linspace(0,np.pi,501)))/2
    v=np.array([slope(a)for a in u])
    clean(ax)
    ax.set_xlim(-.012,1.016);ax.set_ylim(.475,1.027)
    ax.plot(u,v,color=teal,lw=3)
    ax.scatter([0,.5,1],[1,1-c/2,.5],s=71,edgecolors='white',c=[ink,rust,ink],zorder=5)
    ax.annotate(r'Diagonal limit  $\alpha/2 \approx 0.9085$',xy=(.5,1-c/2),xytext=(.17,.726),
                arrowprops={'arrowstyle':'-','color':rust,'lw':1.2},fontsize=11.7,color=rust)
    ax.set_xlabel(r'Share of ordinary variables $a$')
    ax.set_ylabel('Depth / total variables')
    ax.set_xticks([0,.25,.5,.75,1],['0','.25','.50','.75','1'])
    ax.text(.03,.929,'Flat tangent',color=ink,weight='bold')
    ax.text(.70,.565,'Vertical tangent',color=ink,weight='bold')
    export(fig,'shape')

def stars():
    tab=data('stars')
    x=np.arange(len(tab))
    y=np.array([int(r['shift_two'])/int(r['tested']) for r in tab])*100
    n=np.array([int(r['stop'])-4999.5 for r in tab])
    fig,ax=plt.subplots(figsize=(8.45,3.08))
    clean(ax)
    ax.vlines(x,0,y,color=aqua,lw=9)
    ax.scatter(x,y,color=teal,s=58,zorder=4,label='Observed')
    ax.plot(x,50/np.log(n),color=rust,lw=1.85,ls='--',label=r'Leading term $1/(2\log n)$')
    ax.set_ylim(0,7.1)
    ax.set_yticks([0,2,4,6],['0','2%','4%','6%'])
    ax.set_xticks(x,[str(int(r['stop'])//1000)+'k' for r in tab])
    ax.set_xlabel('Upper end of each block of 10,000 sizes')
    ax.legend(loc='lower left',bbox_to_anchor=(-.012,1.00),ncol=2)
    for i,z in enumerate(y):ax.text(i,z+.38,'%.2f'%z,ha='center',fontsize=10.4,color=teal)
    export(fig,'stars')

def bands():
    a=[r for r in data('bands')if int(r['n'])==64][:6]
    x=np.arange(1,65)
    h=np.array([depth(64,int(m))for m in x])
    fig=plt.figure(figsize=(9.1,4.85))
    ax=fig.add_axes([.10,.55,.85,.37]);bx=fig.add_axes([.10,.10,.85,.31])
    clean(ax)
    ax.step(x,h,where='mid',lw=2.1,color=teal)
    ax.fill_between(x,32,h,step='mid',color=aqua,alpha=.54)
    ax.axvspan(24.5,40.5,color=sand,alpha=.7,zorder=-2)
    ax.text(32.5,34.55,'Depth 32',ha='center',color=rust,weight='bold',fontsize=11.5)
    ax.text(32.5,33.52,'25 to 40',ha='center',color=rust)
    ax.set_title('Exact depth with 64 vertices in the larger part')
    ax.set_ylim(31.8,38.29)
    ax.set_yticks([32,34,36,38])
    ax.set_ylabel('Hilbert depth')
    bx.set_title('Values of m falling short of each target')
    for k,r in enumerate(a,33):
        l=int(r['first_bad']);h=int(r['last_bad'])
        bx.barh(k,min(h,64)-l+1,left=l-.5,color=ink if k==35 else '#a3c5d3',height=.78)
        if k in [33,35]:
            bx.text((l+h)/2,k,f'{l} to {h}',va='center',ha='center',
                    color='white'if k==35 else ink,weight='bold',fontsize=9.3)
    bx.invert_yaxis()
    bx.set_yticks(range(33,39))
    bx.set_ylabel('Target')
    for ax0 in [ax,bx]:
        ax0.set_xlim(.5,64.5)
        ax0.set_xticks([1,8,16,24,32,40,48,56,64])
    bx.set_xlabel(r'Size of the smaller part $m$')
    export(fig,'bands')

def edge(a,plus):
    def value(x):
        t=2*a*x
        w=math.log1p(math.exp(-t)) if plus else -math.log(-math.expm1(-t))
        return x/2+w/(4*x)
    l=0.;h=5.
    for _ in range(95):
        i=l+(h-l)/3;j=h-(h-l)/3
        if value(i)<value(j):h=j
        else:l=i
    return value((l+h)/2)

def edges():
    fig,ax=plt.subplots(figsize=(8.4,3.85))
    clean(ax)
    for p,col,name in [(False,rust,r'Small side, $m\sim a\sqrt{n}$'),
                        (True,teal,r'Near equal, $n-m\sim a\sqrt{n}$')]:
        a=np.linspace(.0 if p else .05,3,301)
        ax.plot(a,[edge(t,p) for t in a],color=col,label=name,lw=2.6)
        n=16384
        r=np.array([8,16,32,48,64,96,128,160,224,288,352,384])
        m=n-r if p else r
        z=[(depth(n,int(k))-n/2)/128 for k in m]
        ax.scatter(r/128,z,s=36,facecolors='white',edgecolors=col,lw=1.5,
                   zorder=5,marker='s'if p else 'o')
    ax.set_xlim(-.02,3.06)
    ax.set_xlabel(r'Distance from an edge, divided by $\sqrt{n}$')
    ax.set_ylabel(r'$(h(n,m)-n/2)/\sqrt{n}$')
    ax.legend(loc='upper right',fontsize=11.2)
    ax.text(2.96,.73,'Markers show exact depths\n'+r'at $n=16{,}384$',ha='right',color=soft)
    export(fig,'edges')


def drift():
    from depth_stars import star,sign,critical
    n=np.arange(10001,10402,2)
    y=np.array([star(int(i))[0] for i in n])
    w=np.ceil(y).astype(int)
    assert all(sign(int(i),int(j)-1) and not sign(int(i),int(j))for i,j in zip(n,w))
    h=np.array([critical(int(i),int(j))-j for i,j in zip(n,w)])
    fig,ax=plt.subplots(figsize=(8.4,3.12))
    clean(ax)
    for j,s,m in [(1,teal,'o'),(2,rust,'^')]:
        z=h==j
        ax.scatter(n[z],(y%1)[z],s=17 if j==1 else 46,c=s,marker=m,
                   label='Extra budget '+str(j),zorder=4)
    ax.set_ylim(-.02,1.04);ax.set_xlim(9990,10410)
    ax.set_yticks([0,.25,.50,.75,1],['0','.25','.50','.75','1'])
    ax.set_xticks([10001,10101,10201,10301,10401])
    ax.set_xlabel('Odd sizes in one short interval')
    ax.set_ylabel('Fractional part of Y')
    ax.legend(loc='lower left',bbox_to_anchor=(-.018,1.012),ncol=2,fontsize=11.3)
    export(fig,'drift')

def growth():
    fig,ax=plt.subplots(figsize=(8.4,3.65))
    clean(ax)
    for reg,name,col,marker in [('star','Star',rust,'o'),('equal','Balanced',teal,'s'),
                              ('quarter','Quarter size',ink,'^')]:
        a=[r for r in data('graphs')if r['regime']==reg]
        u=np.array([int(r['n']) for r in a])
        v=np.array([int(r['excess']) for r in a])
        ax.plot(u,v,marker=marker,color=col,label=name,markersize=7,lw=2,markeredgecolor='white')
        ax.text(u[-1]*1.19,v[-1],str(v[-1]),color=col,ha='left',va='center',weight='bold')
    ax.set_xscale('log');ax.set_yscale('log')
    ax.set_yticks([1,3,10,30,100,300,1000],['1','3','10','30','100','300','1,000'])
    ax.set_xticks(u,[f'{i:,}' for i in u],fontsize=9.8)
    ax.set_xlim(12,635000)
    ax.set_ylim(.7,1200)
    ax.set_xlabel(r'Larger part $n$')
    ax.set_ylabel(r'Excess over $n/2$')
    ax.legend(loc='upper left',fontsize=10.8)
    export(fig,'growth')

def rigidity():
    from depth_valley import partite
    fig,(ax,bx)=plt.subplots(1,2,figsize=(8.65,3.05),gridspec_kw={'width_ratios':[1,.99],'wspace':.32})
    z=range(1,17)
    d=[partite([248]*i+[1]*(16-i)) for i in z]
    assert d[1]==128 and max(d[:1]+d[2:])==127
    ax.set_title('Only one winning mixture',size=12.4)
    clean(ax)
    ax.plot(z,d,lw=1.5,color=line,zorder=2)
    ax.scatter(z,d,c=[rust if i==2 else teal for i in z],s=69,edgecolors='white',linewidths=1,zorder=3)
    ax.set_ylim(125.6,128.45);ax.set_xticks([1,2,4,8,12,16])
    ax.set_yticks([126,127,128])
    ax.set_ylabel('Depth')
    ax.set_xlabel('Large parts out of 16')
    ax.text(2,128.127,'128',color=rust,ha='center',va='bottom',weight='bold')
    bx.set_title('What rules out the neighbors?',size=12.4)
    clean(bx)
    for j,col in ((6,blue),(8,ink),(10,rust)):
        A=math.comb(120+j-1,j)/math.comb(128,j)
        slope=1+128*(A-1)/j
        u=np.linspace(.65,3.5,41)
        bx.plot(u,128/j+slope*u,lw=2,color=col,label=r'$j='+str(j)+'$')
    bx.set_ylim(12.65,20.3);bx.set_xlim(.65,3.5);bx.set_xticks([1,2,3])
    bx.set_yticks([14,16,18,20]);bx.set_xlabel('Large parts');bx.set_ylabel('Allowed part count')
    bx.plot([2],[16],'o',ms=9,mec='white',mew=1.2,mfc=rust,zorder=4)
    bx.text(3.24,18.7,'10',color=rust,ha='center',weight='bold')
    bx.text(.89,18.41,'6',color=blue,ha='center',weight='bold')
    bx.text(3.3,16.25,'8',color=ink,weight='bold')
    export(fig,'rigidity')


def fractions():
    from depth_valley import partite
    from matplotlib.colors import LinearSegmentedColormap
    n=96
    arr=np.zeros((n,n))
    for i in range(1,n+1):
        for j in range(1,i+1):
            arr[i-1,j-1]=arr[j-1,i-1]=partite([n,i,j])
    fig,(ax,bx)=plt.subplots(1,2,figsize=(8.2,3.35),gridspec_kw={'width_ratios':[1,1.02],'wspace':.4})
    cm=LinearSegmentedColormap.from_list('cool',[ink,blue,'#6096c1','#b6ded4','#fff3cf',gold,rust])
    im=ax.imshow(arr,origin='lower',extent=[.5,96.5,.5,96.5],vmin=40,vmax=54,cmap=cm)
    ax.set_xticks([1,24,48,72,96]);ax.set_yticks([1,24,48,72,96])
    ax.set_xlabel('Part two');ax.set_ylabel('Part three')
    clean(bx)
    bx.set_ylim(39,55)
    bx.set_xticks([1,24,48,72,96])
    bx.step(range(1,97),arr.diagonal(),lw=1.8,where='mid',color=teal)
    bx.axhline(48,color=ink,ls=(0,(4,3)),lw=1.25)
    bx.text(50,48.45,'Half of 96',size=10.5,ha='center')
    bx.set_xlabel('Two equal smaller parts')
    bx.set_ylabel('Depth');bx.set_xlim(0,97)
    bx.set_yticks([40,44,48,52])
    fig.colorbar(im,ax=ax,aspect=19,pad=.055,ticks=[40,44,48,52])
    export(fig,'fractions')


def transition():
    def s(a,z):
        # Derivative of x/2-log(1+(2ax-1)/z)/(4x), times 4x^2.
        lo,hi=0.,8.
        for _ in range(55):
            x=(lo+hi)*.5
            y=z-1+2*a*x
            if 2*x*x+math.log(y/z)-2*a*x/y>0: hi=x
            else: lo=x
        return x/2-math.log(y/z)/(4*x)
    a=np.linspace(.35,1.87,1400)
    y=np.array([[4*t*s(t,z) for t in a] for z in range(1,9)])
    opt=np.argmax(y,axis=0)+1
    assert np.all((opt==np.floor(2*a*a))|(opt==np.ceil(2*a*a)))
    fig,ax=plt.subplots(figsize=(8.45,3.18))
    clean(ax)
    for z,r in enumerate(y,1):
        ax.plot(a,r,color='#b1c2ce',lw=1.35)
        pick=opt==z
        if np.any(pick):
            ax.plot(a[pick],r[pick],color=teal if z%2 else blue,lw=3.05)
        t=math.sqrt(z/2)
        if t<=max(a):
            ax.plot([t],[1],marker='o',mec='white',ms=7.4,mfc=rust,zorder=4)
            ax.text(t,1.011,str(z),weight='bold',ha='center',color=rust)
    ax.set_xlim(min(a),max(a));ax.set_ylim(.842,1.029);ax.set_yticks([.85,.90,.95,1])
    ax.set_xticks([.4,.6,.8,1.,1.2,1.4,1.6,1.8])
    ax.set_ylabel('Fraction of upper bound')
    ax.set_xlabel(r'Parts per square root of the largest size, $a$')
    ax.annotate('Switch from one to two',xy=(a[np.where(opt==2)[0][0]],max(y[:,np.where(opt==2)[0][0]])),
                xytext=(.765,.9),arrowprops={'arrowstyle':'->','color':ink,'lw':1.3},color=ink,weight='bold',
                bbox=dict(facecolor='white',edgecolor='none',pad=2.4))
    export(fig,'transition')

if __name__=='__main__':
    first();residual();shape();stars();bands();edges();drift();growth();rigidity();fractions();transition()
