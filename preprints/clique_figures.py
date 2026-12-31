"""Regenerate numerical figures from the statements and small tables.
Use Matplotlib 3.x, Python 3.10+. No files outside the source directory.
"""
from pathlib import Path
import csv,math
from matplotlib.patches import Rectangle
from matplotlib.colors import ListedColormap
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt

D=Path(__file__).resolve().parent
OUT=D/'cliques_art'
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


def records(key):
    with (D/('Cliques-'+key+'.csv')).open(encoding='ascii') as f:
        return list(csv.DictReader(f))

def mark(ax,x,y,t,sz=11,color=ink,align='left',weight='normal'):
    return ax.text(x,y,t,ha=align,va='center',fontsize=sz,color=color,weight=weight,
                   transform=ax.transAxes)

def signal(ax):
    a=math.isqrt(1<<1999)
    assert a*a<=1<<1999<(a+1)**2
    bits=list(map(int,format(a,'b')))
    mat=[bits[i:i+40] for i in range(0,1000,40)]
    ax.imshow(mat,cmap=ListedColormap(['#e2eeef',teal]),interpolation='none')
    ax.set_xticks([-.5+i for i in range(41)],minor=True)
    ax.set_yticks([-.5+i for i in range(26)],minor=True)
    ax.grid(which='minor',color='white',lw=.8)
    ax.tick_params(which='both',bottom=False,left=False)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines['bottom'].set_visible(False)
    mark(ax,0,1.08,'A 1,000-bit target',14,ink,weight='bold')
    mark(ax,1,1.08,r'$\sqrt{2}$',16,teal,'right')
    mark(ax,0,-.08,'10110101  00000100  11110011  00110011  …',10,soft)

def schedule():
    fig=plt.figure(figsize=(8.35,3))
    ax=fig.add_axes([.01,.09,.45,.82])
    signal(ax)
    b=fig.add_axes([.54,.02,.46,.94]);b.axis('off')
    mark(b,0,.94,'One graph on 1,071 vertices',13.7,weight='bold')
    for i,(num,label) in enumerate([('998','core sites'),('52','coding sites'),('21','final summands')]):
        y=.74-.17*i
        mark(b,.19,y,num,16,teal if i!=1 else gold,'right','bold')
        mark(b,.26,y,label,12.8)
    b.plot([0,.96],[.275,.275],lw=1.1,c=line,transform=b.transAxes)
    mark(b,0,.15,'564,257 edges',13,ink,weight='bold')
    mark(b,0,.005,'Every size of clique counts, including zero.',10.1,soft)
    save(fig,'schedule')

def spectra():
    f=records('uniform')
    fig,ax=plt.subplots(figsize=(8.8,3.75))
    for i,n in enumerate(range(4,8)):
        counts={int(v['total']):v for v in f if int(v['rank'])==2 and int(v['vertices'])==n}
        first=next(c for c in range(n+1,2**n) if c not in counts)
        for c in range(1,2**n+1):
            color=(gold if c==first else (line if c not in counts else
                teal if c<first else blue))
            ax.add_patch(Rectangle(((c-1)/2**n,i-.16),.86/2**n,.34,fc=color,lw=0))
        ax.text(1.032,i,str(len(counts)),va='center',fontsize=12.5,color=ink,weight='bold')
        ax.text((first-.5)/2**n,i+.38,str(first),va='center',ha='center',fontsize=10.5,color=gold,
                weight='bold')
    ax.set_xlim(-.005,1.12)
    ax.set_ylim(3.74,-.65)
    ax.set_yticks(range(4),[f'n = {n}' for n in range(4,8)])
    ax.set_xticks([0,.25,.5,.75,1],['0','1/4','1/2','3/4','1'])
    ax.set_xlabel(r'Clique count divided by $2^n$',labelpad=8)
    for x,tt,co in [(.01,'Initial run',teal),(.245,'First gap',gold),(.46,'Later totals',blue),(.918,'Values',ink)]:
        mark(ax,x,1.02,tt,12.2,co,weight='bold')
    save(fig,'spectrum')

def settings():
    p=[1,9,12,8,0]
    q=[1,9,16,4,1]
    def prob(v,z):
        Z=sum(a*z**i for i,a in enumerate(v))
        return [a*z**i/Z for i,a in enumerate(v)]
    def get(v,z):
        y=prob(v,z)
        m=sum(i*u for i,u in enumerate(y))
        return m,sum((i-m)**2*u for i,u in enumerate(y))
    assert abs(get(q,2)[1]-get(p,2)[1]-32/131)<1e-13
    fig=plt.figure(figsize=(9.9,3.15))
    A=fig.add_axes([.07,.2,.4,.7])
    L=fig.add_axes([.59,.2,.39,.7])
    axes=[A,L]
    for i,ax in enumerate(axes):
        ax.set_axisbelow(True)
        ax.grid(axis='y',color=line,lw=.8)
    for j,(v,col,lab) in enumerate([(p,teal,'System A'),(q,gold,'System B')]):
        A.bar([i-.17+.34*j for i in range(5)],prob(v,2),width=.32,color=col,
              label=lab,zorder=2)
        X=[k/100 for k in range(25,401)]
        Y=[get(v,z)[1] for z in X]
        L.plot(X,Y,c=col,lw=2.6)
        y=get(v,2)[1]
        L.scatter([2],[y],s=55,color=col,zorder=3,ec='white',lw=1)
        L.text(2.1,y+.055,f'{y:.3f}',fontsize=12,color=col,weight='bold')
    A.set_title('Probability at activity 2')
    A.set_ylim(0,.63)
    A.set_yticks([0,.2,.4,.6],['0','20%','40%','60%'])
    A.set_xticks(range(5))
    A.set_xlabel('Particles present')
    A.legend(loc='upper left',fontsize=10.6,borderaxespad=.08,handlelength=1.2,handletextpad=.45)
    L.set_title('Variance of particle number')
    L.set_xticks([.25,1,2,3,4],['0.25','1','2','3','4'])
    L.axvline(2,c=soft,ls=':',lw=1.2)
    L.set_ylim(.24,.975)
    L.set_yticks([.3,.5,.7,.9])
    L.set_xlabel('Activity')
    save(fig,'fluctuations')

def words():
    fig,ax=plt.subplots(figsize=(9.2,3.6))
    ax.set_xlim(-.5,8.05)
    ax.set_ylim(6.6,-1.7)
    ax.axis('off')
    for j in range(8):
        ax.text(j,-.77,format(j,'03b'),ha='center',va='center',color=ink,fontsize=13,weight='bold')
        c=j.bit_count()
        for i in range(7):
            active=(j>>i&1)==0 if i<3 else (c>>((i-3)//2)&1)==(i-3)%2
            ax.add_patch(Rectangle((j-.444,i-.365),.89,.73,fc=(teal if i<3 else blue) if active else '#edf2f4',lw=0))
    for i,name in enumerate(['Bit   1','Bit   2','Bit   4','Parity   0','Parity   1','High   0','High   1']):
        ax.text(-.68,i,name,ha='right',va='center',color=teal if i<3 else blue,fontsize=12)
    ax.text(-.68,-.77,'Word',ha='right',va='center',weight='bold',fontsize=13)
    for i in [2.5,4.5]:
        ax.plot([-.45,7.45],[i,i],color=soft,lw=.7)
    save(fig,'words')

def masks():
    fig,ax=plt.subplots(figsize=(9.0,2.9))
    ax.set_ylim(-.05,1.24)
    ax.set_xlim(.4,14.8)
    ax.set_xticks(range(1,15));ax.set_yticks([0,.25,.5,1],['0','1/4','1/2','1'])
    ax.set_axisbelow(True);ax.grid(axis='y',color=line,lw=.75)
    ax.set_xlabel(r'Log degree $k$ in the column formula, with $a=2^k$')
    for k in range(1,15):
        a=1<<k
        level=next(u for u in range(20) if a*(1<<(4+2*u))>1<<14)
        ax.bar([k],[2**(-level)],.75,color=(teal if level==0 else blue if level<=2 else soft))
    ax.set_title('Column weight at scale 14 when K equals t',fontsize=14)
    for k,t,y in [(1.5,'1/32',.155),(3.5,'1/16',.2),(5.5,'1/8',.25),(7.5,'1/4',.4),(9.5,'1/2',.64),(12.5,'1',1.13)]:
        ax.text(k,y,t,ha='center',va='center',fontsize=12,weight='bold')
    save(fig,'weights')

def plot_counts(ax,measure):
    values=records('extended')[-1]
    categories=[('at_one','Value at 1'),('at_two','Value at 2'),('at_half','Value at ½'),
        ('quadratic','Value at 2 + √2'),('two_and_slope','Value and slope at 2'),
        ('two_and_half','Values at 2 and ½'),('full','Full polynomial')]
    ax.set_yticks(range(7),[nm for k,nm in categories])
    ax.set_ylim(6.65,-.64)
    ax.set_xticks([])
    ax.spines['bottom'].set_visible(False)
    ax.set_xlim(0,7600)
    ax.tick_params(axis='y',labelsize=measure)
    for i,(key,nm) in enumerate(categories):
        y=int(values[key])
        col=teal if i in [4,5] else ink if i==6 else blue
        ax.barh([i],[y],height=.56,color=col)
        ax.text(y+100,i,f'{y:,}',va='center',weight='bold',color=col,fontsize=measure)
    ax.set_title('Distinct outputs on ten sites',fontsize=measure+2,pad=14)

def readings():
    fig,ax=plt.subplots(figsize=(7.5,3.55))
    plot_counts(ax,11.8)
    save(fig,'readings')

def cover():
    fig=plt.figure(figsize=(14,6.55),facecolor='#f6f9fa')
    fig.text(.035,.895,'Every 1,000-bit integer is a clique count on 1,071 vertices',
             fontsize=23.2,weight='bold')
    fig.text(.035,.823,'One graph for each target. The empty clique counts once.                                                    FINITEWITNESS-AI   /   75',
             fontsize=12.8,color=soft)
    aa=fig.add_axes([.04,.196,.33,.494])
    signal(aa)
    ab=fig.add_axes([.58,.17,.385,.51],facecolor='none')
    plot_counts(ab,12.6)
    fig.lines.append(plt.Line2D([.392,.392],[.145,.735],transform=fig.transFigure,c=line,lw=1.2))
    fig.text(.035,.055,'Binary digits read across each row. Teal is one.',color=soft,fontsize=11.8)
    fig.text(.437,.055,'Each bar counts distinct readings of the gas partition function.',color=soft,fontsize=11.8)
    save(fig,'cover')

def values():
    # Work independently of the ten-site table: generate nine-site polynomials.
    from clique_alias import grow,extend
    from clique_jets import evaluate
    C=[[]]
    for i in range(7):C=grow(C)
    V=extend(C,9)
    fig,ax=plt.subplots(figsize=(8.5,3.0))
    ax.set_xlim(.5,16.6)
    ax.set_ylim(0,655)
    ax.set_yticks([0,178,452,605]);ax.grid(axis='y',color=line,lw=.8)
    ax.set_title('What a single probability reading distinguishes on nine sites')
    for a,b,name,col in [(1,1,'Activity 1',soft),(2,1,'Activity 2',teal),(1,2,'Activity ½',gold)]:
        X=list(range(1,17))
        Y=[len({(evaluate(p,a,b)<<k)//(a+b)**9 for p in V}) for k in X]
        expected={(1,1):178,(2,1):452,(1,2):605}[a,b]
        assert Y[-1]==expected
        ax.plot(X,Y,color=col,marker='o',ms=4,lw=2.4,label=name)
    ax.legend(loc='upper left',fontsize=10.6)
    ax.set_xticks([1,3,5,7,9,11,13,15])
    ax.set_xlabel('Binary places after the point')
    save(fig,'precision')


def rods():
    fig,ax=plt.subplots(figsize=(9,2.56))
    q=[r for r in records('line') if int(r['n'])==9]
    ax.set_xlim(-1.8,21.65);ax.set_ylim(-.33,2.67)
    ax.axis('off')
    for y,row in zip([1.82,.45],q):
        X=list(map(int,row['positions'].split()))
        result=[]
        for x in X:
            if not result or x>result[-1]+6:result.append(x)
        color=teal if y>1 else gold
        ax.plot([0,21],[y,y],color=line,lw=1.5,zorder=0)
        for i in range(len(result)-1):
            left=result[i]
            ax.plot([left,left+6],[y+.26,y+.26],color=color,lw=2.4)
            ax.plot([left+6,left+6],[y+.2,y+.32],color=color,lw=1.6)
        ax.scatter(X,[y]*len(X),s=120,lw=1.9,fc='white',ec=color,zorder=3)
        ax.scatter(result,[y]*len(result),fc=color,s=160,zorder=4)
        ax.text(-1.2,y,row['tag'],fontsize=14,color=color,va='center',weight='bold')
        for x in X:
            ax.text(x,y-.40,str(x),ha='center',va='center',color=ink,fontsize=11.4)
    ax.text(0,2.55,'Sites on a line',fontsize=14.2,weight='bold',va='center')
    ax.text(21,2.55,'Exclusion distance   6',fontsize=12.2,color=soft,va='center',ha='right')
    save(fig,'line')

if __name__=='__main__':
    rods()
    schedule()
    spectra()
    settings()
    words()
    masks()
    readings()
    values()
    cover()
