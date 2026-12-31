"""Sensitivity, negative controls and all predeclared scores for the three lengths."""
from kz_pairs import *
from scipy.stats import t as student

MODES=['main','low','high','wide','strict','limits','centered','nominal','short','long']


def audit_table(tag,a,m,d,g):
    def across(label,key):
        return [r[key]for r in label]
    x=dict(group=tag,L=a[0]['L'],mode=a[0]['mode'],runs=len(a))
    for key in ('frames','usable','full','single','multi','center_dark','pairs','locations','interior'):
        x[key]=sum(across(a,key))
    if not (m and d and g):return x
    for key in ('r2','r4','r6','pre2','pre4'):
        b,u,s,p=clusters(m,key)
        x[key]=u
        x[key+'_se']=s
        x[key+'_p']=swap(across(m,key)) if key[0]=='r' else p
    for key in ('margin','pre_margin'):
        for field,val in zip(('win','loss','tie','acc','p'),win(across(d,key))):
            x[key+'_'+field]=val
    x['G'],x['W'],x['W_se'],x['W_p']=clusters(g,'W')
    x['W_se_run']=clusters(g,'W','run')[2]
    for k in ('near','far','res_near','res_far'):
        x[k]=float(np.mean(across(g,k)))
    for k in range(1,13):
        key='d'+str(k)
        z=[r for r in m if r[key]!='']
        x[key],x[key+'_se']=clusters(z,key)[1:3]
    return x


def groups(a,m,d,g):
    def keep(f):
        return [[r for r in rr if f(r)]for rr in (a,m,d,g)]
    for run in [r['run']for r in a]:
        yield audit_table(run,*keep(lambda r:r['run']==run))
        yield audit_table('omit '+run,*keep(lambda r:r['run']!=run))
    for kind in ('Straight','Zigzag'):
        yield audit_table(kind,*keep(lambda r:'/'+kind+'/' in r['run']))
    for angle in sorted(set(r['angle']for r in a)):
        yield audit_table('angle '+str(angle),*keep(lambda r:r['angle']==angle))


def all_results(folder,out):
    sensitivity=[];batch=[];consistency=set()
    for L in (15,23,31):
        for mode in MODES:
            a,m,d,g,h=pooled(folder,L,mode)
            if mode=='main':
                assert len(set(h))==len(h) and not consistency.intersection(h)
                consistency.update(h)
                batch.extend(groups(a,m,d,g))
            r=audit_table('all',a,m,d,g)
            sensitivity.append(r)
            print(L,mode,len(m),len(d),'R2 R4 R6 acc pre W',
                  *(round(r[i],5) for i in ('r2','r4','r6','margin_acc','pre_margin_acc','W')),flush=True)
    output(sensitivity,out+'-sensitivity.csv')
    output(batch,out+'-by-run.csv')
    print('Distinct raw frames',len(consistency))


if __name__=='__main__':
    all_results(*sys.argv[1:])
