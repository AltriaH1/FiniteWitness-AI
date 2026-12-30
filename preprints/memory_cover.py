"""Diagram for the result page, derived from the certified mass table."""
from memory_figures import optimal, export, ink,soft,teal,rust,blue,line,clean,aqua,sand,plt,np

def cover():
    d,hist=optimal()
    fig=plt.figure(figsize=(11.8,4.32))
    ax=fig.add_axes([.447,.18,.522,.695])
    fig.text(.015,.902,'FIRST PASSAGE    /    SHARP BOUND',fontsize=11,color=teal,weight='bold')
    fig.text(.014,.737,'How close to uniform?',fontfamily='DejaVu Serif',fontsize=20,weight='bold')
    fig.text(.008,.484,'9.8246',fontfamily='DejaVu Serif',fontsize=53,color=teal)
    fig.text(.017,.396,'percentage points',fontsize=15,color=teal,weight='bold')
    fig.text(.017,.235,'Minimum possible CDF gap for a unit',fontsize=13.1)
    fig.text(.017,.158,'ramp with independent, identically',fontsize=13.1)
    fig.text(.017,.081,'distributed errors. Two cuts suffice.',fontsize=13.1)
    clean(ax)
    t=np.arange(5)
    y=np.r_[0.,np.cumsum(hist)]
    u=np.minimum(1,t/2)
    ax.plot(t,y,lw=3.4,color=teal,label='Closest independent example')
    ax.plot(t,u,color=soft,lw=2.4,ls='--',label='Uniform target')
    for i in (1,2):
        ax.plot([i,i],[u[i],y[i]],c=rust,lw=2.6,zorder=4)
        ax.scatter([i],[y[i]],s=65,c=teal,edgecolors='white',zorder=5)
    ax.text(.94,y[1]+.058,'59.82%',ha='right',weight='bold',color=teal,fontsize=12.5)
    ax.text(2.1,y[2]-.118,'90.18%',weight='bold',color=teal,fontsize=12.5)
    ax.set_xticks([0,1,2,3,4])
    ax.set_yticks([0,.25,.50,.75,1],['0','25%','50%','75%','100%'])
    ax.set_xlim(-.03,4.035);ax.set_ylim(-.02,1.055)
    ax.set_xlabel('First overshoot in sample steps',fontsize=12)
    ax.set_title('Cumulative probability',color=ink,fontsize=13.5)
    ax.legend(loc='lower right',bbox_to_anchor=(1,.09),fontsize=11.6,handlelength=3.2)
    export(fig,'cover')
if __name__=='__main__':cover()
