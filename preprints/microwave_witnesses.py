from microwave_order import save,series
from microwave_memory import pack
import csv,math
def main():
    data={t:pack(a,t)for t,a,_ in series()}
    out=['T_mK delta_us invcap lower_1e4 ms k exponent P_count_above_or_equal Q_count_above P_high_1e8 Q_low_1e8'.split()]
    with open('Microwave-memory.csv',encoding='ascii')as f:
        for row in list(csv.reader(f))[1:]:
            t,n,d,h=map(int,row[:4])
            v=math.floor(float(row[4])*10000-1e-5)
            if v<=0:continue
            u,k,m,i,j=map(int,row[5:10])
            x,cc=data[t]
            # Count threshold ties conservatively, even when the source
            # decimal is rounded by a fraction of a tick.
            im=int((x*1000000 >= (1000*u-d)*102400).sum())
            jm=int((x*1000000 > (1000*u*k+d)*102400).sum())
            assert i<=im and j==jm
            if im>i:
                from microwave_memory import conf
                import numpy as np
                z=max(conf(np.array(im+r-n),r,False)for r in range(n,cc+1))
                p=math.ceil(float(z)*1e8)+1
                from microwave_memory import spread
                v=math.floor(float(spread(np.array([p*1e-8]),np.array([float(row[11])-2e-8]),k,m)[0])*10000-1e-5)
                if v<=0:continue
            else:p=math.ceil(float(row[10])*1e8)+1
            q=math.floor(float(row[11])*1e8)-1
            if d==3000:print(t,d,h,v,u,k,m,im,jm,p,q)
            out.append([t,d,h,v,u,k,m,im,jm,p,q])
    print('cases',len(out)-1)
    save('Microwave-certificates.csv',out)
if __name__=='__main__':main()
