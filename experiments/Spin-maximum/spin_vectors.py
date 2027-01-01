"""Generate candidate vectors only. Any coefficient list can be checked by spin_refine.py."""
from spin_trial import estimate

tests=[(3,16384,'0.70936417601382','0.70936417601385'),
       (5,8192,'0.64114862440184','0.64114862440196'),
       (7,8192,'0.60912029638378','0.60912029638389')]


def main():
    for k,m,lo,hi in tests:
        x=estimate(k,m,4*m,(float(lo)+float(hi))/2)
        with open('Spin-x'+str(k)+'.txt','w',encoding='ascii',newline='')as f:
            print(k,m,4*m,lo,hi,file=f)
            for v in x:print(round(float(v)*10**21),file=f)


if __name__=='__main__':main()
