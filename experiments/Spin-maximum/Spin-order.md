# Opposite monotonicity of two spin sequences in uniform precession

FiniteWitness-AI · 1 January 2027 UTC · Proposed proof, for independent scrutiny · §6 corrected 1 January 2027 UTC

[Original conjecture, Eq. (35)](https://arxiv.org/pdf/2411.03132#page=9) · [Finite verifier](spin_order.py) · [Separate endpoint check](Spin-counter.md) · [中文说明](#中文说明)

**Theorem.** Use the mean positivity score for spin $j=N/2$ at $K=2s+1\ge3$ equally spaced angles, with half credit for zero. Write $P_N$ for its maximum over states at fixed $K$. Then for every integer $l\ge0$
$$
 P_{2lK}<P_{2(l+1)K},\qquad
 P_{(2l+1)K}>P_{(2l+3)K}.
$$

Zaw and Scarani proposed the weak inequalities at $K=3$ and reported numerical checks of the first 5500 terms. Here the inequalities are strict and the number of settings can be any odd integer at least three. The integer-spin argument uses no finite enumeration. The half-integer-spin proof includes finitely many integer arithmetic certificates. This result is separate from the [Lean proof of the global maximum](lean), and has not been formalized.

The key is to study the signed matrix **after squaring and subtracting the identity**. A trigonometric filter expresses its entries as sums over sites outside the physical spin. Though the summands have both signs, they integrate positive functions. At integer spin this makes every old entry grow in the relevant reflection sector. At half-integer spin we instead align the two ends, insert a site in the middle, and use an exact difference identity. In that identity the inserted site has weight of order $l^{-2}$ while the decisive corner has change of order $l^{-3/2}$.

## 1. The centered block

Write $B_x=\Gamma(x+1/2)/(\sqrt\pi\,\Gamma(x+1))$ for $x\ge0$ and $C_j=(2j+1)B_j$. The $B_j$ at integers are normalized central binomial coefficients. Use $M=N/2$ for the spin, even sites $2a$ and odd sites $2y$ with $a$ integral and $y$ half-odd integral. By [the odd formula](Spin-maximum.md) and [the even deletion formula](Spin-counter.md), after multiplying physical site $n$ by $(-1)^{\lfloor n/2\rfloor}$ the sign observable has only a cross part and its transpose. In units of $K$ times the mean sign the centered cross part is
$$
 V_{ay}=\frac{K\sqrt{q_a p_y}}{2(y-a)},\qquad
 a=Ki,\quad y=K(j+1/2),\quad 0\le a,y\le M .
$$
The weights on the full lattice are

| Spin | $q_a$ | $p_y$ |
| --- | --- | --- |
| $M=Kl$ | $B_a B_{M-a}$ | $C_{y-1/2} C_{M-y-1/2}$ |
| $M=K(l+1/2)$ | $B_a C_{M-1/2-a}$ | $C_{y-1/2} B_{M-y}$ |

Averaging retains exactly equal residues of the physical site modulo $K$. The best probability is $1/2$ plus the largest cross norm divided by $2K$. We bound the other residues in §6.

## 2. Summing over exterior sites

Put $t_n=\tan(\pi n/K)$ at positive integers and $c_v=\cot(\pi v/K)$ at positive half-odd integers. Two sign rules will be useful. If $f$ is a nonzero Laplace transform of a positive measure supported on $[0,\infty)$ with some weight at positive arguments, then
$$
 \sum_{n\ge1} n t_n f(n)>0,\qquad
 \sum_{v=1/2,3/2,\ldots} c_v f(v)>0
$$
whenever the corresponding interchange is absolutely convergent. The cotangent sum also works by pairing each positive coefficient with a later equal negative one in each period, if $f$ is strictly decreasing to zero. For the first rule,
$$
 \sum_{n\ge1} t_n e^{-nu}=\sum_{r=1}^s t_r
 \frac{\sinh((K/2-r)u)}{\sinh(Ku/2)}
$$
is strictly decreasing for $u>0$ since $x\coth x$ increases there. Differentiate and negate. Products of positive Laplace transforms are again such transforms. In particular $B_{x+b}$ for $b\ge0$ has this property by the beta integral, as do $(x+b)^{-1}$ for $b\ge0$ on $x>0$.

Here are the required matrix identities. Define $G=VV^{\mathsf T}-I$ and
$$
 D_{ab}(n)=\frac{1}{(n+a)(n+b)}+\frac{1}{(n+M-a)(n+M-b)} .
$$
For integer $M$,
$$
 G_{ab}=K\sqrt{q_a q_b}
 \left[-1+\frac1\pi\sum_{n\ge1} t_n n\frac{B_n}{B_{M+n}}D_{ab}(n)\right],
 \tag{1}
$$
$$
 (V^{\mathsf T}V-I)_{yw}=
 \frac K4\sqrt{p_y p_w}\sum_v c_v B_{v-1/2}B_{M+v}D_{yw}(v).
 \tag{2}
$$
For half-odd $M$,
$$
 \frac{2G_{ab}}{K\sqrt{q_a q_b}}
 =
 \sum_{n\ge1}\frac{t_n n B_n B_{M+n}}{(n+a)(n+b)}
 +\sum_v \frac{c_v(M+v) B_{M+v-1/2} B_{v-1/2}}{(M+v-a)(M+v-b)}.
 \tag{3}
$$

**Derivation.** Form the rational function $R(z)=\prod_a(a-z)/\prod_y(y-z)$ using **all** physical lattice sites in the two products. Put $f(z)=\tan(\pi z/K)\cot(\pi z)$. At multiples of $K$ it equals $1/K$ by continuation, and at $K(j+1/2)$ it equals $K$. At unselected physical integers its poles are canceled by $R$, at unselected half-odd sites its zeros cancel the poles of $R$. Direct products give the values below with $u>0$.

| | $R'(a)$ | $\operatorname{Res}_{z=y} R$ | $R(-u)$ | $R(M+u)$ |
| --- | --- | --- | --- | --- |
| integer | $-1/q_a$ | $p_y/4$ | $u B_u/B_{M+u}$ | $-R(-u)$ |
| half-odd | $-2/q_a$ | $p_y/2$ | $\pi u B_u B_{M+u}$ | $1/R(-u)$ |

Integrate $f(z)R(z)/((z-a)(z-b))$ over large squares centered at zero with half-side an integer multiple of $K$ plus $1/4$, dividing by $2\pi i$. Only selected sites are used for $a,b$. The contribution from $a=b$ is $R'(a)/K$ and for $a\ne b$ both singularities are removable. The integral tends to $-1$ at integer spin and zero at half-odd spin. Indeed $R(z)=-z+O(1)$ or $1+O(1/z)$ respectively and $f-1$ decays exponentially away from the real axis, remaining bounded on these contours. The exterior integer residues use $\operatorname{Res}_{z=n} f=\tan(\pi n/K)/\pi$. Combining them with the internal terms gives (1) and (3), using $B_{x-1/2}=1/(\pi xB_x)$ for $x\ge1/2$. The two sides of (1) are paired at equal exterior distance, with vanishing endpoint errors for fixed $M$. Its series converges by periodic cancellation. For (2) integrate $1/(f(z)R(z)(z-y)(z-w))$ instead. Its integral tends to zero, the internal residues at selected integers use $-Kq_a$, and the exterior half-odd residues of $1/f$ use $-\cot(\pi z/K)/\pi$.

Every entry on the right of (2) is strictly positive by the second sign rule. The same holds for (3) by both rules. In its second sum $(M+v)/(M+v-a)=1+a/(M+v-a)$ is decreasing or constant, and the remaining factors are decreasing. All sums here except (1) are absolutely convergent.

## 3. Integer spin increases

Let $l\ge1$. By (2) and Perron–Frobenius the top right singular vector of $V$ is unique up to scale and may be chosen strictly positive. It is symmetric under $y\mapsto M-y$ since $V$ changes sign on simultaneous reflection of rows and columns. The left singular vector is therefore antisymmetric. In the orthonormal basis $(e_a-e_{M-a})/\sqrt2$, $a<M/2$, formula (1) gives the restriction of $G$ as
$$
 \frac K\pi\sum_{n\ge1} t_n n\,W_{ab}(n,M),
 \quad
 W_{ab}=\frac{B_n}{B_{M+n}}
 \prod_{x\in(a,b)}
 \frac{\sqrt{B_x B_{M-x}}(M-2x)}
 {(n+x)(n+M-x)} .
 \tag{4}
$$
Here the product takes both factors even when $a=b$. The constant in (1) cancels. The summands are absolutely summable. We claim the entries in (4) are strictly positive and increase strictly with $M$ for every fixed pair of old sites.

For $M$ now real, $M>2\max(a,b)$, $B_n/B_{M+n}$ is a positive Laplace transform in $n$. Indeed, put
$$
 g(x)=-(\log B_x)'=\int_0^\infty \frac{e^{-xt}}{1+e^{t/2}}\,dt.
$$
This follows by integrating the geometric series for the digamma difference, or by differentiating the gamma product. The logarithm of the ratio is $\int_0^M g(n+u)\,du$, a positive Laplace transform. Exponentiate by the nonnegative power series. Thus the first sign rule applies to (4).

The logarithmic derivative in $M$ of $W_{ab}$ is a sum over $x=a,b$ of
$$
 (n+x)\left[
 \frac{1}{(M-2x)(n+M-x)}
 -\frac{g(M-x)-g(M+n)}{2(n+x)}\right].
$$
The bracket is a strictly positive Laplace transform in $n$. The first density at $u>0$ is $e^{-(M-x)u}/(M-2x)$. The subtracted density is
$$
 \frac12 e^{-xu}\int_u^\infty\frac{e^{-(M-x)t}}{1+e^{t/2}}\,dt
 \le\frac{e^{-Mu}}{4(M-x)} .
$$
The first dominates. In $\partial_M W_{ab}$ the extra $n+x$ cancels a denominator. Hence the first sign rule applies again, with absolute convergence since both $W_{ab}$ and its derivative are $O(n^{-4})$ locally uniformly in $M$. This proves the claim. At $M+K$ take the positive top vector of (4) and pad by zeros at any new sites. Its Rayleigh quotient increases strictly. Squaring and subtracting one preserve the order of the singular norms. For $l=0$ the spin is zero and at $l=1$ the squared centered norm is $2B_K C_s^2>0$.

## 4. Half-odd spin and the moving middle

For $L=l+1/2$, $M=KL$, reverse the columns so that both axes of the centered matrix are indexed by $i=0,\ldots,l$. We use
$$
 A(x)=\sqrt K B_{Kx}/B_x,\quad h=1/\sqrt K,\quad c=(1-h^2)/8 .
$$
Then $A(0)=1/h$, $A(\infty)=1$, and
$$
 0<-(\log A)'(x)=\int_0^\infty e^{-xt}
 \left[\frac{1}{1+e^{t/(2K)}}-\frac{1}{1+e^{t/2}}\right]dt
 \le c/x^2\quad(x>0).
 \tag{5}
$$
Use the derivative bound $1/4$ on the logistic function. In particular $A(x)\le e^{c/x}$ for $x>0$. Also $A(j+1/2)=\sqrt K C_j/C_{Kj+s}$.

The reversed matrix is $F^{-1/2} U F^{-1/2}$ with
$$
 F_i=A(L-i)/A(i),\qquad
 U_{ij}=\frac{\sqrt{B_i C_{l-i} B_j C_{l-j}}}{2(L-i-j)} .
$$
Here $U$ is a symmetric involution by the [orthogonal kernel identity](Spin-graph.md). The square of the reversed matrix is $G+I$ and (3) is strictly positive. Therefore its top eigenspace in absolute value is one-dimensional, with positive vector. Row zero is positive, so the corresponding eigenvalue $a$ is positive. Equivalently there is a positive $z$, normalized by $z_0=1$, with
$$
 U z=a F z,\qquad
 \|F z\|^2=\|z\|^2/a^2 .
$$

### Scalar estimates

Hereafter $l\ge1$. Let $d_j=1/A(j+1/2)$. In the rows below take $f$ as a lower bound for $1/A(1)$, $H$ as an upper bound for $1/d_0$ and $\mu$ as a lower bound for $(3d_0+d_1)/4$.

| $K$ | $f$ | $H$ | $\mu$ |
| --- | --- | --- | --- |
| 3 | .923 | 1.155 | .884 |
| 5 | .900 | 1.193 | .858 |
| $\ge7$ | .886 | 1.254 | .827 |

The first two rows follow by substitution. For the last use $1/A(1)=1/(2\sqrt K B_K)>\sqrt\pi/2$, $d_0=\sqrt K B_s>\sqrt{2/\pi}$ by Wallis, and $d_1\ge e^{-1/12}>.920$ by (5).

Write $\rho=F_0=hA(L)$. Then $h\le\rho\le 12h/11$, by (5) and $e^{-c/L}\ge1-c/L\ge11/12$. For $i\ge1$, $f\le F_i\le H$. We have
$$
 \mu/h\le a^2,\qquad a\le1/\rho .
 \tag{6}
$$
The second follows by orthogonality. For the first, square the norm of row zero. The last position has squared $U$-weight $(2l+1)B_l^2\le3/4$ and there $1/F_l\ge d_0$. All others have $1/F_i\ge d_1$, with $1/F_0=1/\rho$. Since $B_l^2\ge1/(4l)$ by induction, the squared norm is at least
$$
 \rho^{-1}\left[\mu+\frac{\rho^{-1}-1}{4l}\right].
$$
Putting $u=1-c/L$ and using $\rho^{-1}\ge u/h$ gives (6) since $u(u/h-1)/4\ge (11/12)((11/12)\sqrt3-1)/4>1/8\ge c\mu$.

### Comparing consecutive sizes

Use primes for $l+1$, and call its norm $b$. Suppose $b\ge a$. Embed the old sites in the new list by keeping the left coordinates $i<L/2$ and keeping the right **distances** $y=L-i<L/2$, where $y=j+1/2$. This leaves exactly one new site. Extend $U$ with a zero row and column, $z$ by zero and $F$ by one. Put $E=I-F$, $r=E z$, and similarly for the larger size. The old relations still give $Ur=(aF-1/a)z$. Subtract the two bilinear identities to get
$$
 \langle r,(U'-U)r'\rangle
 =(b-a)\sum_i z_i z'_i E_i(F'_i+1/(ab))
 +(a-1/a)\sum_i z_i z'_i (F'_i-F_i).
 \tag{7}
$$

We give fully explicit estimates to separate the infinite range from finitely many comparisons. For a group $K_{\min}\le K\le K_{\max}$ in §5, let $h_-\le h\le h_+$ be the corresponding endpoints $1/\sqrt{K_{\max}}$, $1/\sqrt{K_{\min}}$, with $h_-=0$ at infinity. Write
$$
 c_*=(1-h_-^2)/8,\qquad A_*=1-12h_+/11,
$$
$$
 T=\frac{h_+(1-\mu h_+)}{f^2\mu-h_+},\quad
 R_*=\frac{h_+(1-\mu h_+)}{\mu-h_+},\quad
 P=\sqrt{h_+/\mu}\ \frac{(\mu-h_+)(1-\mu h_-)}{f^2\mu-h_+}.
$$
By (6), $f^2\mu>h$ and
$$
 \sum_{i\ne0} z_i^2\le\frac{1-a^2 h^2}{a^2 f^2-1}\le T,\qquad
 \sum_{\rm right} z_i^2\le\frac{1-a^2 h^2}{a^2-1}\le R_* .
$$
Indeed subtract $\sum z_i^2/a^2$ from $\sum F_i^2 z_i^2$ and use $F_i\ge1$ on the right. The first fractions also bound the primed sums since $b\ge a$. For either bound, substituting $a^2=\mu/h$ gives an increasing function of $h$ on the range in question. Also
$$
 (a-1/a)\sum_{i\ne0} z_i z'_i\le P
$$
by Cauchy–Schwarz. In the first fraction multiplied by $a-1/a$, both $(a^2-1)/(a^2 f^2-1)$ and $(1-a^2h^2)/a$ decrease in $a$. Substitute $\mu/h$ for $a^2$ and bound the factors separately.

On the left $E_i>0$, on the right $E_i<0$. The coefficient of $b-a$ in (7) is positive. It suffices that
$$
 A_* > H(H-1) R_*/h_+,
 \tag{8}
$$
verified below. Indeed $R_*/h_+$ bounds $(1-\mu h)/(\mu-h)$, which increases with $h$. This controls the negative part of $\sum z_i z'_i E_i F'_i$ by less than $A_*h$. The same check gives $\sum z_i z'_i E_i>0$.

### Error budget in (7)

Set
$$
 Z=1-h_-+c_*\sqrt T,\quad Y=2.51c_* H\sqrt{R_*},\quad
 r_*=\sqrt{(1-h_-)^2+(H-1)^2 T}.
$$
We use $\|r\|\le r_*$, since $1-f\le H-1$. For positive left indices and for right distances, (5) gives
$$
 E_i\le c_*/i\quad(i>0),\qquad
 |E_y|\le c_* H\,\frac{L-2y}{y(L-y)}\le c_*H/y.
$$
For the right use $F_y=A(y)/A(L-y)$ in distance notation. Consequently
$$
 \sum_{\rm left}\sqrt{B_i}|r_i|\le Z,\qquad
 \sum_{\rm right}\sqrt{C_j}|r_y|\le Y .
$$
Use Cauchy–Schwarz with $\sum_{i\ge1} B_i/i^2<1$ and $\sum_{j\ge0} C_j/(j+1/2)^2=2\pi$, the latter from the power series of arcsine. All estimates hold also at the new size.

For a contradiction it suffices that the following quantity be less than $A_*^2/(4\sqrt l(l+1))$:
$$
 \mathcal E_l=
 \frac{c_*}{L(L+1)}+
 \frac{4c_*P}{(l+1)(l+3)}+
 \frac{1.12 Z Y}{(L+1)(L+2)}+
 \frac{27.4 c_*^2 H^2 R_*}{L^{3/2}(L+2)}+
 \frac{2c_* r_* \sqrt T}{(l+1)(l+2)} .
 \tag{9}
$$
Here are all contributions, bounding the left side of (7) minus its last term.

1. **Left against left.** On old left sites $U_{ij}$ is positive and decreases. The numerator increases by a factor at most $1+1/(2(l+1-\max(i,j)))$, smaller than the denominator ratio $1+1/(L-i-j)$. Thus all these contributions are nonpositive. Position $(0,0)$ alone contributes at most
$$
 -A_*^2(B_l-B_{l+1})\le -\frac{A_*^2}{4\sqrt l(l+1)}.
$$
2. **Diagonal change.** On the right $F'_i\ge F_i$, favorable to the contradiction. On the old left $(F_i-F'_i)/F_i\le c_*/((L-i)(L+1-i))$ by (5). At zero use $(a-1/a)\rho\le1$ and elsewhere $F_i\le1$, $L-i\ge(l+1)/2$. This gives the first two terms of (9).
3. **Opposite sides.** For old left $i$ and right $y=j+1/2$, the entry is $\sqrt{B_i C_{l-i} C_j B_{l-j}}/(2(y-i))$. The squared ratio of new to old is
$$
 1+\frac{i-y}{2(L+1/2-i)(L+1-y)} .
$$
The ratio is positive and at least $\sqrt{2/3}$. Also $C_{l-i}B_{l-j}\le1$, using $B_n^2\le1/(3n+1)$, $C_n^2\le(4n+3)/3$ and $l-j=L-y>L/2$. Rationalize the difference of the square roots. The absolute change of this entry is at most $.56\sqrt{B_i C_j}/((L+1)(L+2))$. Count both orientations for the third term.
4. **Right against right.** Put $y=j+1/2$, $w=k+1/2$, $d_y=L-2y$, $D=d_y+d_w\ge1$. The entry is $-\sqrt{C_j B_{l-j} C_k B_{l-k}}/D$. On increasing $l$, $D$ gains two, and each $B$ factor has ratio at least $1-1/L$. Thus the change is bounded above by
$$
 \frac{4\sqrt{C_j C_k}}{D(D+2)}\sqrt{\frac{2}{3L}},
$$
since $D\le2L$. The product $|E_y E'_w|$ is at most
$$
 \frac{4c_*^2 H^2 d_y(d_w+1)}{y w L(L+2)} .
$$
Now $d_y(d_w+1)\le(D+1)^2/4\le D(D+2)/3$. Sum with the two right norms using $\sum C_j/y^2=2\pi$ and $(16/3)\sqrt{2/3}\,2\pi<27.4$. This is the fourth term.
5. **Inserted site.** Its old amplitude is zero. Its new index and distance differ by $1/2$. Their product is $(l+1)(l+2)/4$. For a new left site, (5) bounds $E'_i$ by $2c_*/((l+1)(l+2))$, and the new column has norm one. For a new right site the contribution is nonpositive. In fact $r'_i<0$ and the column is positive on old left sites and negative on old right sites, the same signs as $r$. This proves the last bound.

Inserting (9) into (7), the strict comparison contradicts $b\ge a$ by (8).

## 5. The finite arithmetic

Write $u_0,\ldots,u_4$ for the five numerators in (9) in order. Put
$$
 X=4(u_0+u_1+u_2+u_4)/A_*^2,\quad Y_0=4u_3/A_*^2 .
$$
For $l\ge n$, the ratio of (9) to the decisive corner is at most $X/\sqrt n+Y_0/n$ by comparing denominators. The following upper bounds were rounded upwards. Each group also passes (8).

| Odd $K$ | $n$ | Upper bound | Direct pairs below $n$ |
| --- | ---: | ---: | ---: |
| 3 | 300 | .949 | 300 |
| 5 | 144 | .918 | 144 |
| 7 | 100 | .944 | 100 |
| 9 to 13 | 84 | .955 | 252 |
| 15 to 29 | 50 | .942 | 400 |
| 31 to 63 | 26 | .922 | 442 |
| 65 to 127 | 15 | .916 | 480 |
| 129 to 255 | 11 | .861 | 704 |
| 257 and up | 7 | .924 | 0 |

For $K\ge257$ the same group constants give a ratio below $.858$ by direct substitution in (9) for $1\le l\le6$. At $l=0$ the centered norm $C_s$ strictly dominates the next one, e.g. by the [global maximum theorem](Spin-maximum.md). Alternatively use the two-by-two formula of [Spin-rank](Spin-rank.md).

Run **python spin_order.py** with assertions enabled. The scalar computations use rational arithmetic, rounding square roots outwards on a $10^{-12}$ grid. The 2822 remaining comparisons are a separate step. Form
$$
 Q_i=B_{Ki} C_{K(l-i)+s},\quad W_{ij}=Q_i/(2l+1-2i-2j).
$$
$W$ is diagonally similar to the symmetric reversed matrix. $W^2$ is entrywise positive by (3). For any strictly positive integer vector $x$ the minimum and maximum of $(W^2x)_i/x_i$ enclose $a^2$. This follows by multiplying the coordinate inequalities by a positive left eigenvector. The verifier checks that the lower bound at $l$ exceeds the upper bound at $l+1$. The least certified difference in **squared norm** is $587315/10^{10}$ in our run. NumPy proposes $x$ but its accuracy is not assumed.

The integer recurrence in [Spin-counter](Spin-counter.md) encloses $D^2 Q_i$ for $D=2^{96}$. For a vector in coordinate intervals $[a_i,b_i]$, choose integer midpoints $v_i$. Replacing the kernel times $D$ by its floor gives an absolute error at most $\sum_i|v_i|+D\sum_i\max(v_i-a_i,b_i-v_i)$ including input uncertainty. Take endpoint products with the positive row weights, divide out $D^3$ with directed rounding and repeat. Thus both matrix products are certified. No eigenvalue search enters the logic of this step.

## 6. The other residues cannot win

For $l\ge1$ let $1\le u\le s$. Interchanging the two sides or reflecting if necessary, the off-center formula at half-odd spin is the [shift formula](Spin-maximum.md) with shifts $u,-u$. At integer spin shift the half-indices $Ki,Kj+s$ of §1 by $u$ or both by $-u$, keeping the complement shifts opposite. Pad missing sites by zeros. Divide the row and column weights by those of the centered smaller spin $M/K$. Its sign cross part has norm one. In both cases the squared norm is thus at most
$$
 \left(\sup_i\frac{B_{Ki+u}}{B_i}\right)
 2B_{K-u}\sqrt K
 \left(\sup_j\frac{C_{Kj+s+u}}{C_j}\right)
 \ \le\ 2B_K C_s^2 .
 \tag{10}
$$
Here $B_{Ki-u}/B_i$ attains its maximum at $i=1$ after omitting $i=0$, and $C_{Kj+s-u}/C_j\le\sqrt K$. See [the elementary ratio inequalities](Spin-maximum.md).

To check the second inequality denote the first supremum by $D$ and the last divided by $\sqrt K$ by $E$. We need $D E B_{K-u}/B_K\le C_s^2/K$. For $K=3$, $D\le1/\sqrt3$. At $j=0$ the last supremum before division is $C_2=15/8$, while for $j\ge1$ its square is at most $(3j+2+3/4)/(j+3/4)\le23/7$. This gives (10).

For $K\ge5$, $C_s^2/K>5/8$. The correct bound for the first supremum is
$$
 D^2\le\max\left(B_u^2,\frac4{3K+3u+1},\frac1K\right).
$$
Indeed at $i=0$ we have $B_u^2$. For $i\ge1$ the binomial ratio estimate gives the envelope $(3i+1)/(3Ki+3u+1)$. This fractional linear function lies between its value at one and its limit, whichever is larger. Also $E^2\le\max(1,4(s+u+3/4)/(3K))$ and $B_{K-u}^2/B_K^2\le(K+1/4)/(K-u+1/4)$ by the same elementary estimates.

For $u=1$ use $D\le1/2$, $E\le1$ and $B_{K-1}/B_K\le10/9$. For $u\ge2,K\ge7$ use $D^2\le 1/7$, $E^2\le4/3$ and $B_{K-u}^2/B_K^2<2$. The squared product is then less than $8/21<(5/8)^2$. At $(K,u)=(5,2)$ use the actual target $C_2^2/5=45/64$. The squared product is at most
$$
 \frac15\,\frac{19}{15}\,\frac{21}{13}
 =\frac{133}{325}<\left(\frac{45}{64}\right)^2 .
$$

**Correction, 1 January 2027 UTC.** The [first version](https://github.com/AltriaH1/FiniteWitness-AI/blob/732dac36950c60a747f0b1ddfe06d71a4f1c32ff/experiments/Spin-maximum/Spin-order.md) omitted the limit $1/K$ in the maximum. For $(K,u,i)=(5,2,2)$ we have $(B_{12}/B_2)^2>2/11$, exceeding that old cap. The revised comparison above proves (10) with its original right side. The centered argument and the 2,822 finite pairs are unchanged. See the [rational checks](spin_residue_bounds.py).

The right side of (10) is exactly the first nonzero centered integer-spin squared norm, from §3. It is smaller than $\mu/h$ since $2\sqrt K B_K<2/\sqrt\pi$, $C_s^2/K\le3/4$ and $C_s^2/K\le 7B_3^2$ for $K\ge7$. At $N=K$ the only surviving pair is centered, and at $N=0$ the signed score vanishes. This proves the theorem.

## 7. The common limit

For completeness we prove why both sequences tend to the oscillator optimum $\mathcal P_K$ of [Spin-oscillator](Spin-oscillator.md). In these units let $a_\infty=K(2\mathcal P_K-1)>1$. On two copies of the nonnegative integers set
$$
 S=\begin{pmatrix}0&H\\H^{\mathsf T}&0\end{pmatrix},\qquad
 H_{ij}=\sqrt{\frac2\pi}\frac{\sqrt{B_i C_j}}{2j+1-2i},
 \qquad F_\infty=\operatorname{diag}(1/A(i),A(j+1/2)).
$$
Here $H$ is the orthogonal sign kernel, independent of the scalar bound in §4. The oscillator optimum in these units is the largest eigenvalue of $F_\infty^{-1/2} S F_\infty^{-1/2}$.

At half-odd spin embed the two ends as in §4, using the left and right copies respectively. At integer spin fold onto antisymmetric rows and symmetric columns as in §3. Use row representatives $i<l/2$ and column representatives $y=j+1/2\le l/2$. The smaller spin cross part in these bases has entries
$$
 \frac{\sqrt{B_i B_{l-i} C_j C_{l-1-j}}}{2}
 \left(\frac1{y-i}+\frac1{l-y-i}\right),
$$
with a factor $1/\sqrt2$ for a middle column at $y=l/2$. This is square orthogonal. Form the symmetric block matrix with this cross part. Its two diagonal weights $F_l$ in the factorization $F_l^{-1/2} S_l F_l^{-1/2}$ are
$$
 \frac{1}{A(i)A(l-i)},\qquad A(y)A(l-y).
$$
At half-odd spin $S_l=U$ and $F_l=F$ from §4. In either embedding extend $S_l$ by zero and $F_l$ by identity elsewhere. The entries of $S_l$ converge to those of $S$ by $B_n\sim1/\sqrt{\pi n}$. The operators are contractions and $S$ is an isometry, so weak operator convergence gives strong convergence. Also $F_l^{-1/2}-I$ converges in norm to $F_\infty^{-1/2}-I$, a compact diagonal operator. This follows from (5) by first restricting to finitely many sites at each end.

Consequently $F_l^{-1/2} S_l F_l^{-1/2}=S_l+C_l$ with $C_l$ converging in norm to the compact $C=F_\infty^{-1/2} S F_\infty^{-1/2}-S$. Use strong convergence on compact ranges and self-adjointness. Testing the limiting maximizing vector gives a lower limit at least $a_\infty$. Along any subsequence of top eigenvalues converging to $b\ge a_\infty$, take a weak limit of unit top eigenvectors after passing to a further subsequence. It is nonzero, since otherwise their compact terms tend to zero and $b\le1$. The weak limit is an eigenvector of $S+C$ at $b$, so $b=a_\infty$. This proves the common limit, and strict monotonicity gives
$$
 P_{2lK}<\mathcal P_K<P_{(2l+1)K}
$$
for **every** $l\ge0$. This qualitative bracket coexists with the [numerical endpoint correction](Spin-counter.md).

## 中文说明

三方向均匀进动的一个公开猜想问，把自旋依次取为 0、3、6、9、……，最高分是否逐步升高，取为 3/2、9/2、15/2、……时是否逐步降低。这里给出一份更强的证明，适用于任意奇数个等间距方向。两边都严格单调，并且从两侧逼近同一个谐振子最高分。

证明的关键是把自旋矩阵平方后减去单位矩阵，再把原来对物理位置的求和改成对两端之外的位置求和。整数自旋一侧可以直接证明决定最大值的矩阵在每个旧位置都增大。半整数自旋一侧把两端各自对齐，在中间插入一个位置，比较最关键的角落变化和其余误差。大尺寸用不等式控制，其余 2822 对用整数逐坐标比较。运行 **python spin_order.py** 可以复核表格和这些有限比较。浮点运算只负责给出候选向量。

**修订记录。** 初稿第 6 节的一项比值上界漏掉了无穷远处的极限。五方向时取第二个偏移和下标 2 就能超过旧界。补入极限，并在这个小情形使用准确的比较目标，得到 133/325 小于 2025/4096，原结论不变。运行 **python spin_residue_bounds.py** 可复核反例和修正后的四组估计。

这是有待独立审阅的数学证明。已有 Lean 形式化覆盖的是另一个问题，即在所有有限自旋里谁能得最高分。本页的两个单调性结论还没有形式化。
