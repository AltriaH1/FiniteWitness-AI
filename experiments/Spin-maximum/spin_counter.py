"""A finite-spin counterexample to one printed numerical inequality.

Python 3.9+ standard library only. No data files, no floating point.
See Spin-counter.md for the reduction and scope. All // are floors,
including for signed numerators or negative divisors.
"""

L = 65000
U, V = 1257, 1000
w = dict(enumerate((500,11,3,1,1,1)))
w.update({L-i:-50*t for i,t in enumerate((670,103,39,20,13,8,6,5))})
D = 1 << 96


def weights():
    # B[r] <= D * binomial(2r,r)/4^r <= B[r]+r by induction.
    B = [D]
    for r in range(1,3*L+2):
        B.append(B[-1]*(2*r-1)//(2*r))
    def pair(i,j):
        f = 2*j+1
        return f*B[i]*B[j], f*(B[i]+i)*(B[j]+j)
    # P_i = B_i C_(L-i) and Q_i = B_(3i) C_(3(L-i)+1),
    # both enclosed after multiplication by D^2.
    return [(pair(i,L-i),pair(3*i,3*(L-i)+1)) for i in range(L+1)]


def bounds():
    W = weights()
    nl = nh = dl = dh = 0
    for i,((p,r),(q,s)) in enumerate(W):
        assert p>0 and q>0
        # Enclose D^2 * sum_j w_j P_j/(2L+1-2i-2j).
        lo = hi = 0
        for j,v in w.items():
            d = 2*L+1-2*i-2*j
            g,h = W[j][0]
            lo += v*(g if v*d>0 else h)//d
            hi -= (-v)*(h if v*d>0 else g)//d
        t = D*D*w.get(i,0)
        # Enclose D^2 * z_i / sqrt(P_i), and the analogous (S z)_i,
        # using S^2=I for the small spin.
        a,b = U*t+V*lo, U*t+V*hi
        c,e = V*t+U*lo, V*t+U*hi
        assert a<=b and c<=e
        # Numerator and denominator are both scaled by D^6.
        mn,mx = min(a*c,a*e,b*c,b*e), max(a*c,a*e,b*c,b*e)
        nl += min(p*mn,r*mn)
        nh += max(p*mx,r*mx)
        dl += p*p*(0 if a<=0<=b else min(a*a,b*b))//s
        dh -= (-r*r*max(a*a,b*b))//q
    assert nh>=nl>0 and dh>=dl>0
    # P = (1 + numerator/(3*denominator))/2.
    scale = 10**18
    low = (3*dh+nl)*scale//(6*dh)
    high = -((-(3*dl+nh))*scale//(6*dl))
    return low, high, scale


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    low, high, scale = bounds()
    print('2j =',3*(2*L+1),'K = 3')
    print('trial score in [%d, %d] / %d'%(low,high,scale))
    if not 709521*scale < 1000000*low <= 1000000*high < 709522*scale:
        raise ArithmeticError('unexpected interval')
    print('PASS: trial score > 0.709521 > 0.709511')
