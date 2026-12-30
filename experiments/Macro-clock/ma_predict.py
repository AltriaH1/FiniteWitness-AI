"""Locked data reduction for the 13 intensity transfer test, Zenodo 19678966.
Use the first 100,000 rows with ma_dispersion.py --save. All outputs are
ordered by archive index. The 13-level results are written only as a whole.
"""
import csv,io,hashlib,sys
from pathlib import Path
from ma_harmonics import obs,collapse,rootfreq,four
from ma_archive import Archive
from ma_levels import read,check_zip
import numpy as np

TEST=(5,10,20,30,40,50,60,70,80,90,100,110,120)
DEV=(3,26,124)
K=(2,3,4,6,8)
def relerr(pred,y):return np.linalg.norm(y-pred)/np.linalg.norm(pred)
def delta(x):return x[1:]-x[:-1]
def cross(x,y):return (delta(x)@delta(y))/(2*(len(x)-1))
def harmonic(w,f):
    y,s=collapse(w)
    return np.array([four(y,k*(1+f)/2) for k in K]),s,y
def outrow(i,power):
    w=obs(i)
    a,b=w[:,:,:4],w[:,:,4:]
    x,_=collapse(a)
    f=rootfreq(x[:,0])
    u,p,y=harmonic(a,f)
    v,q,z=harmonic(b,f)
    t=u[:,0]
    pred=-q*t
    def parts(x):return (x.real,x.imag)
    sub=[]
    for j,k in enumerate(K):
        sub.append([i,k,k*(1+f)/2,*parts(t[j]),*parts(v[j,0]),*parts(pred[j]),*parts(v[j,1]),*parts(v[j,2])])
    clock=relerr(t,v[:,0]);err=relerr(pred,v[:,1])
    clk=relerr(pred,v[:,2])
    off=relerr(pred,np.array([four(z[:,1],k*(1+f)/2+13/100000) for k in K]))
    leak=np.linalg.norm(np.array([four(z[:,1],k*(1+f)/2+13/100000) for k in K]))/np.linalg.norm(pred)
    ht=cross(y[:,0],z[:,0])
    hz=cross(y[:,1],z[:,1])
    dh=cross(y[:,2],z[:,2])
    sl=hz/(5.9*p*q)
    phi=four(y[:,0],3*f)
    bphi=four(z[:,0],3*f)
    tone=min(abs(t[-1]),abs(t[-2]),abs(v[-1,0]),abs(v[-2,0]))
    ok=(tone>=.22 and clock<=.4 and 4.7<ht<7.1)
    hi=(err<=.25 and .75<sl<1.25 and clk>.65 and leak<.30)
    # Reverse direction as a diagnostic. Same selected frequencies.
    rev=relerr(-p*v[:,0],u[:,1])
    return [i,power,f,125e6/(1569+f),p,q,tone,clock,err,clk,leak,off,ht,hz,dh,sl,rev,int(ok),int(hi)],sub
def output(path,header,rows,save):
    f=io.StringIO()
    a=csv.writer(f,lineterminator='\n')
    a.writerow(header.split())
    for row in rows:
        a.writerow([('%.12g'%u if isinstance(u,(float,np.floating))else u)for u in row])
    t=f.getvalue().encode('ascii')
    name=Path(path)
    if name.exists():assert name.read_bytes()==t
    elif save:
        with name.open('xb')as fp:fp.write(t)
    print(path,hashlib.sha256(t).hexdigest())
def run(dev=False,save=False):
    lev=DEV if dev else TEST
    a=Archive()
    powers=a.file('mpn.npy')
    nrm='Macro-dev-' if dev else 'Macro-new-'
    full=[]
    for i in lev:
        t,h=read(a,i)
        check_zip(t)
        full.append([i,powers[i],t.stat().st_size,h])
    rows=[];spectra=[]
    for i in lev:
        r,sp=outrow(i,powers[i])
        rows.append(r);spectra.extend(sp)
        print(i,'f',round(r[2],9),'min amps, T err, Z err, H err, leakage',np.round(r[6:11],4),'dT, ratio',round(r[12],4),round(r[15],4),r[17:],flush=True)
    clock=sum(r[-2] for r in rows)
    sig=sum(r[-1] for r in rows if r[0]>=60)
    print('transfer successes',clock,'of',len(lev),sig,'of',sum(i>=60 for i in lev))
    if not dev:print('registered decisions',clock>=11,sig>=6,clock>=11 and sig>=6)
    output(nrm+'stats.csv','level mpn f conditional_Hz betaA betaB minAmp errT errZ errH leakage offsetErr crossTT crossZZ crossHH crossRatio errReverse clock count',rows,save)
    output(nrm+'tones.csv','level k cycles aTreal aTimag bTreal bTimag predReal predImag bZreal bZimag bHreal bHimag',spectra,save)
    output(nrm+'inputs.csv','level mpn npz_size sha256',full,save)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    if len(sys.argv)<2 or sys.argv[1]not in ('dev','new'):raise ValueError('choose dev or new')
    run(sys.argv[1]=='dev','--save'in sys.argv)
