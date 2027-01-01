"""Convert perspective bars to integer intervals and check the phase witnesses."""
import sys
from math import pi
import numpy as np
from spin_tomography import NAMES,source,geometric,palette,decode
from spin_phase_certificate import check,UNIT


def intervals(file):
    G=list(geometric(source(file)))
    idx=palette(G)[0]
    out={}
    for k,name in enumerate(NAMES):
        R=decode(*G[3*k][:3],idx)
        phase=np.angle(R)*256/pi
        assert np.max(abs(phase-np.rint(phase)))<1e-10
        out[name]={(i,j):(round(float(abs(R[i,j]))*UNIT),round(float(phase[i,j])))
                   for i in range(8)for j in range(8)}
    return out


def main():
    rows=check(intervals(sys.argv[1]))
    print('panel levels Gram_dimension halfbin_margin_E-7 onebin_margin_E-7')
    for row in rows:print(*row)
    if '--save' in sys.argv:
        import csv
        with open('Spin-phase-result.csv','w',encoding='ascii',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('panel levels dimension halfbin_1e7 onebin_1e7'.split())
            w.writerows(rows)


if __name__=='__main__':main()
