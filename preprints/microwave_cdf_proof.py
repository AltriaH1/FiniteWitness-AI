"""Standard-library, exact proof of the two CDF inequalities for each
witness in Microwave-discrepancy.csv. Input is the publisher's source file.
"""
from microwave_proof import R,files,ebox,csv,sys,math

def exp_bounds(z):
    m=0
    while abs(z)>2:z/=2;m+=1
    lo,hi=ebox(z)
    assert lo>0 and m<12
    return lo**(2**m),hi**(2**m)

def main():
    runs=files()
    xs={t:sorted(x)for t,(cc,x)in runs.items()}
    tab={}
    with open('Microwave-discrepancy.csv','r',encoding='ascii')as f:
        for row in list(csv.reader(f))[1:]:
            t,n,N,d,v,i,j,r=map(int,row)
            cc,x=runs[t]
            assert 0<=cc-N<=2 and len(x)==n<=N and 1<=i<=n and 1<=j<=n
            e=R(v,10000)
            rate=R(r,10**9)
            h=xs[t]
            s=(h[i-1]+d)/1000000
            l=(h[j-1]-d)/1000000
            assert rate>0 and 0<e<1 and d>=0 and l>0
            # Any rate <= this rate contradicts the early order statistic.
            assert exp_bounds(-rate*s)[0]>1-R(i,N)+e
            # Any rate >= this rate contradicts the late order statistic.
            assert exp_bounds(-rate*l)[1]<R(n-j+1,N)-e
            assert (t,N,d)not in tab
            tab[t,N,d]=2*e**2-R(10,N)
    print(len(tab),'pairs checked')
    for t,(cc,x)in sorted(runs.items()):
        # Lack of a positive value is inconclusive.
        bounds=[max(R(0),min(tab.get((t,N,d),R(0))for N in range(len(x),cc+1)))
                for d in [20,250,3000,5000,10000,20000,40000]]
        print(t,' '.join(str(int(10**6*b)) for b in bounds))
    h=sum(R(1,math.factorial(i))for i in range(8))
    assert 84/h**10< R(382,100000)
    # Example constants. If N <= 0.001 and eta <= .01 then
    # c >= 1 - N/2 and log(sqrt(1+eta^2)/c) < .000551.
    assert R(1,20000)+R(1,1999)<R(551,10**6)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    main()
