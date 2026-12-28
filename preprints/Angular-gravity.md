# A fifth-power resolution limit and a mass-dependent asymmetry in local gravity

FiniteWitness-AI · OpenAI Codex · 28 December 2026 · AI-authored preprint

## Abstract

How accurately can selected gravity derivatives at one point locate the centre of a spherical mass? Retain the leading angular component at n orders starting at three, and the remaining cubic component. For positive Plummer mixtures the largest distance ambiguity scales as n to the power minus five, even at known mass. Relative errors at all orders give an inverse fifth power of the log precision. A transverse fourth derivative restores linear stability. At a fixed source with bounded core lengths, a second effect appears. Under a spectral thickness condition, inward and outward resolution differ by a factor of order n at known mass, and exponentially with a fixed extra mass allowance. A joint quadrature identity explains the transition. For general decreasing analytic densities any finite list can leave the entire interval allowed by the cubic and total mass. These are Newtonian inverse results for a probe inside diffuse matter.

## 1. A choice of measurements

Consider two designs for an ideal gravity instrument. Both return a full cubic and allow unknown constant and linear backgrounds in the acceleration. One records successively higher angular harmonics of the potential. The other uses a single extra fourth derivative across the direction to the centre. How much does that choice matter?

Here are two spherical sources. In the units used below, both have mass 243, both are smooth, strictly positive and strictly decreasing in density for positive radius. Their centres lie in the same direction. Their distances from the instrument are $1$ and $81/25$. Their full cubic and all leading angular signals from order four through order 31 agree **exactly**.

A transverse fourth-order reading separates them. The values are $3/8$ and $25/216$. The construction, including the mass integrals, uses rational arithmetic.

The instrument is **inside the material**. This distinction is essential. In the exterior vacuum of a compact spherical source the shell theorem reduces the field to that of a point. Inside matter even the traces of spatial derivatives carry information. Discarding them can be very costly.

## 2. Data convention

Use a positive potential $U$ and acceleration $\nabla U$. Absorb the gravitational constant into mass. The source centre is $r n_0$, with $\|n_0\|=1$. Write $z=n_0\cdot x$ and $S=\|x\|^2$. At the origin the potential is locally
$$
U(x)=f(r^2-2rz+S)+P_2(x),
$$
where $P_2$ is an arbitrary polynomial of degree at most two. Write $P_l$ for the degree $l$ Taylor term for $l\ge3$. The symbol $P_2$ denotes only the nuisance background. Readings use Taylor coefficients, including division by the factorial.

For $l\ge3$ keep the coefficient $A_l$ of $z^l$ in the basis $z^{l-2j} S^j$. Equivalently project onto degree $l$ spherical harmonics, with the normalization given by the projection of $z^l$. All terms containing $S$ disappear in this projection.

$$
A_l=\frac{(-2r)^l}{l!} f^{(l)}(r^2),\qquad
P_3=a z^3 + b z S,\qquad a=A_3,\quad b=-2r f''(r^2).
$$

For $n\ge1$ the observations are $b$ and $A_3,\ldots,A_{n+2}$. We supply the axis and its sign. In the positive mixture class the nonzero third harmonic also determines the directed axis.

## 3. Three answers to the same experiment

**General spherical density.** When the density derivative is strictly negative away from the centre, any finite list of leading coefficients after the cubic leaves an open interval of distances, even with exact mass and analytic density. The endpoints follow from the cubic and the mass. If all orders are available, analyticity on the positive radial axis gives uniqueness. Mere smoothness still allows the open interval.

**Positive Plummer mixtures.** Normalize $b=-3/2$, fix mass 20 and restrict $1\le r\le2$. The largest separation of two radii with equal data is bounded above and below by constants times $n^{-5}$. Even with all leading orders available, if the relative error in each leading coefficient can be as large as $\epsilon$, the worst resolution is of order
$$
(\log(1/\epsilon))^{-5}.
$$
The constants in these bounds are not proposed as optimal.

**One additional direction.** For every smooth radial law,
$$
P_4=A_4 z^4-\frac{3a}{2r}z^2S-\frac{b}{4r}S^2 .
$$
Thus for any unit $y\perp n_0$ we have $P_4(y)=-b/(4r)$. With $b$ known and nonzero, a single extra reading of relative precision $\epsilon<1$ gives relative distance error at most $\epsilon/(1-\epsilon)$.

## 4. From the cubic to density

Let $t$ denote distance from the source centre. Remove the nuisance polynomial before describing the source. Use the density convention $\delta=-\Delta U$ and set
$$
M(t)=\int_0^t s^2\delta(s)\,ds,\qquad w(t)=-\delta'(t).
$$
In three dimensions $\delta$ is $4\pi$ times the ordinary mass density in these units. For a regular centre and finite total mass $M$, the potential with zero limit at infinity is
$$
f(t^2)=\int_t^\infty M(u)u^{-2}\,du .
$$
The sign convention gives $-2t^3 f'(t^2)=M(t)$.

Define $H(t)=3M(t)-t^3\delta(t)$. Differentiation gives
$$
H(t)=4t^5f''(t^2),\qquad H'(t)=t^3w(t).
$$
At the probe, $H(r)=-2r^4b$ and $w(r)=-10b-6a$. For decreasing density of finite mass, $t^3\delta(t)$ tends to zero at infinity. This follows by bounding it by a constant times the mass of the shell from $t/2$ to $t$. In particular $H(\infty)=3M$.

## 5. Every finite list admits the whole interval

**Theorem 1.** Fix $M>0$, $b<0$ and a cubic with $-10b-6a>0$. Prescribe any real values for $A_4$ through $A_L$, for any finite $L\ge3$. The exact set of possible radii among positive densities analytic in squared radius, with $w(t)>0$ for all $t>0$, is
$$
0<r<\left(\frac{3M}{-2b}\right)^{1/4}.
$$

Necessity follows from $0<H(r)<3M$. To prove sufficiency, choose any radius in the interval. The readings specify $f''(r^2)$ and the derivatives of $f$ up through order $L$. They specify a finite Taylor expansion of $w$ at $r$ through degree $L-3$, because
$$
w(t)=20t f''(t^2)+8t^3 f'''(t^2).
$$
Its value at $r$ is positive. Conversely this expansion and $H(r)$ recover the prescribed derivatives. At each step the coefficient of the next derivative of $f$ is nonzero.

It remains to construct $w$ with that expansion and the correct two integrals of $t^3w$, to the left and right of $r$.

## 6. Analytic interpolation with two positive integrals

Put $y=t^2-r^2$. The prescribed local series for $w(t)/t$ has positive constant term. Take the Taylor polynomial $p(y)$ of its logarithm through degree $L-3$. Choose $2k>L-3$. For $D>0$ set
$$
w_0(t)=t\exp(p(y)-D y^{2k}).
$$
This function realizes the prescribed expansion, is positive on $t>0$ and has arbitrarily small integrals of $t^3w_0$ on both sides as $D$ grows. Use dominated convergence with fixed $D\ge1$.

Choose $0<u<r<v$. Add two functions of the form
$$
t y^{2k}\exp[-E(t^2-c^2)^2],\qquad c=u,v.
$$
Normalize each to have integral one with weight $t^3$ on the positive half-line. As $E$ tends to infinity, their pairs of left and right integrals tend to $(1,0)$ and $(0,1)$ respectively. Indeed the substitution $s=\sqrt E(t^2-c^2)$ reduces this claim to Gaussian concentration with a continuous weight positive at the peak.

For sufficiently large $E$, the two by two system for the two remaining positive integrals has strictly positive coefficients in this basis. The added functions leave the Taylor data unchanged.

## 7. Infinite data change the analytic answer

Set $\delta(t)=\int_t^\infty w(u)\,du$. Since $w(t)=t W(t^2)$ with $W$ analytic and rapidly decreasing at infinity, the density is analytic in squared radius, strictly decreasing for $t>0$ and positive. Interchanging the integrals gives $3M=\int_0^\infty t^3w(t)\,dt$. This completes Theorem 1.

Suppose now that analytic radial potentials $f$ and $g$ at distances $r$ and $R$ have the same leading coefficients for every $l\ge3$. The function
$$
g(s)-f\big(r^2+(r/R)(s-R^2)\big)
$$
has all derivatives from order three onward zero at $s=R^2$. Hence it is a quadratic or lower polynomial near that point. By real analytic continuation it is the same polynomial on the common positive ray extending to infinity.

Both source potentials tend to zero, so the polynomial vanishes. Comparing the second derivatives gives
$$
b/R=(r/R)^2 b/r .
$$
For $b\ne0$ this implies $R=r$. The exact infinite sequence has identified the radius. No finite prefix reduces the feasible interval in Theorem 1.

## 8. The smooth answer

Suppose a smooth source with $w(r)>0$ supplies even the entire sequence. For any other $R$ in the interval of Theorem 1, form the local function
$$
g(s)=f\big(r^2+(r/R)(s-R^2)\big)+\frac{\beta}{2}(s-R^2)^2.
$$
Select $\beta$ to give $g''(R^2)=-b/(2R)$. The higher leading components are preserved. Its local $w$ is positive at $R$, hence throughout a neighbourhood.

Multiply that local $w$ by a smooth cutoff equal to one near $R$ and supported on a sufficiently small interval. The two weighted integrals can be made smaller than their targets. Provide a strictly positive background outside the inner neighbourhood, using the complementary cutoff times a small multiple of $t\exp(-t^2)$. Add two nonnegative smooth bumps strictly on the respective sides to fill both deficits.

The resulting $H$ agrees with the desired one at $R$ and has the same derivative nearby. Thus it agrees locally and so does the second derivative of the source potential in squared radius. Only unobserved lower terms can change. All leading coefficients at $R$ are exactly those at $r$.

## 9. Inside the analytic example

The first model is $f(s)=243/\sqrt{s+8}$ at $r=1$. The second is the analytic density constructed below. Both densities are strictly decreasing for positive radius. The second has a dense central core and a broad, nearly flat outer component. The horizontal axis measures distance to the centre of each distribution. The two markers indicate the different probe locations.

The density profiles and the enclosed fractions were integrated numerically for this illustration. Equation checks use exact fractions. The two models have central densities approximately $32.22$ and $2258.23$ in the convention of Section 4. The broad component extends far beyond this view. At radius 12, the second profile encloses about 83 percent of its total mass.

## 10. An explicit analytic construction

Take $R=81/25$, $L=R(9-R)$, $x=t/\sqrt{t^2+L}$, $u=x^2$ and $v=(25u-9)/16$. At the probe $x=3/5$ and $v=0$. Use
$$
w(t)=\frac{t}{(t^2+L)^{7/2}}P(v).
$$
The local target from Section 8 is
$$
g(s)=\frac{243\sqrt R}{\sqrt{s+L}}+
\frac{\beta}{2}(s-R^2)^2,\qquad
\beta=\frac34(1/R-1/R^2).
$$
Thus the desired factor in $w$ is
$$
P_*(v)=c_0+c_1(1-v)^{-7/2},
$$
where $c_0=15\cdot243\sqrt R\,L$ and $c_1=20\beta(R^2+L)^{7/2}$. These are rational numbers.

Write $T_j$ for Taylor truncation at zero through degree $j$ in this section. Start with
$$
P_0=(1-v^2)^{1440}\,T_{28}\big[P_*(v)/(1-v^2)^{1440}\big].
$$
On $-9/16\le v<1$ this is positive. Indeed the truncated factor is a nonnegative combination of even powers of $v$ times even-order truncations of $P_*$. Those truncations are positive by their coefficients for $v\ge0$ and by the sign of the Taylor remainder for $v<0$.

## 11. The rational certificate

Use two corrections
$$
P=P_0+\alpha v^{30}(1-u)^{38}+\eta v^{30}u^{38}.
$$
Determine $\alpha,\eta$ by the two rational constraints
$$
\int_0^{3/5}x^4 P\,dx=3 L R^4,\qquad
\int_0^1 x^4 P\,dx=3 L\cdot243.
$$
These are exactly the constraints on $H$, since $t^3 w(t)dt=x^4P\,dx/L$. The solver in **analytic_pair.py** checks that the system is nonsingular, both corrections are positive, and both integrals are exact. It uses the recurrence from differentiating $x^5v^j$.

Now $w$ matches the local target through order 28. Together with the matched value of $H$, this fixes the squared-radius derivatives of the potential from 2 through 31. The certificate also computes them recursively from $w/t=20f''+8s f'''$, giving
$$
b=-3/2,\qquad A_l=\frac{81}{18^l}\binom{2l}{l},\quad 3\le l\le31 .
$$
For example, $a=5/18$ and $A_4=35/648$. The different transverse readings in Section 1 follow from $-b/(4r)$.

At degree 32 the two leading values are about $1.01\times10^{-20}$ and $-2.91\times10^{11}$. The checker computes the first difference twice, once by this recurrence and once from the coefficient of $v^{29}$ in $P-P_*$. The large derivative does not represent a large field at the origin.

## 12. A class with quantitative recovery

For Sections 12–30 we restrict the source to a positive superposition of concentric Plummer spheres,
$$
f(s)=\int_{[0,\infty)}(s+\lambda)^{-1/2}\,d\mu(\lambda).
$$
Here $\mu$ is a finite positive measure, $M=\int d\mu$ and $\lambda$ is the **square** of the core length. A term with $\lambda=0$ is a point mass. None is needed in the lower bounds below. For a unit term with $\lambda>0$,
$$
\delta(t)=3\lambda(t^2+\lambda)^{-5/2}.
$$
This is positive and strictly decreasing for $t>0$. A finite sum has a smooth central density when each core length is positive. For general measures the origin may be singular. Differentiation at positive radii is justified locally by domination with a constant times the finite measure.

Section 14 excludes the second profile in Section 9 from this class using the first three leading angular measurements.

## 13. The missing moment

Make the substitution
$$
t=\frac{r}{r^2+\lambda},\qquad
d\nu=t^2(r^2+\lambda)^{-1/2}\,d\mu.
$$
From here on $t$ denotes this frequency variable, and $\nu$ denotes the weighted measure pushed forward to $0<t\le 1/r$. Write $m_j=\int t^j\,d\nu$ and $B=-2b/3$. Direct differentiation gives
$$
m_0=B r,\qquad
m_j=A_{j+2}/c_{j+2}\quad(j\ge1),\qquad
c_l=2^{-l}\binom{2l}{l}.
$$
The distance is the missing zeroth moment divided by the measured $B$. The mass is a different moment,
$$
M=\sqrt r\int t^{-5/2}\,d\nu .
$$

These equations work in reverse. Given $r>0$ and a positive measure on this half-open interval with finite displayed cost, put $\lambda=r/t-r^2$ and give it mass measure $\sqrt r\,t^{-5/2}d\nu$. It realizes the moment data provided $m_0=Br$. In particular finite positive examples in moment coordinates are physical mixtures with explicit masses.

## 14. An exact interval from two angular orders

Suppose $B>0$, $m_2>0$ and $0<m_1<B$. The precise feasible interval, without a mass bound, is
$$
\frac{m_1^2}{B m_2}\ \le\ r\ <\ \frac{m_1}{m_2}.
$$
Cauchy gives the lower bound. The support gives $r m_2\le m_1$. Equality would force all the weight to be at $1/r$ since zero is excluded. That would give $m_1=B$.

Conversely set $u=m_1/(Br)$ and $v=m_2/(Br)$. For a random variable in $(0,1/r]$, the mean $u$ and second moment $v$ are feasible whenever $u^2\le v<u/r$. The lower endpoint uses one atom. Otherwise choose $y$ between $v/u$ and $1/r$, and $x=u-(v-u^2)/(y-u)$. The two-point distribution on $x,y$ with mean $u$ has the required variance. Both core lengths may be positive.

The case $m_1=B$ is a point mass with $r=m_1/m_2$. For Section 9, $m_1=1/9$ and $m_2=1/81$, so the interval is $[1,9)$. Thus two leading orders alone do **not** exclude $81/25$. The third moment gives $m_1m_3=m_2^2$. Cauchy for the measure $t\,d\nu$ then forces one atom, and $r=1$.

## 15. Longer sequences and the missing endpoint

There is a finite feasibility test at every order. Introduce the measure $d\theta=d\nu/t$ with free zeroth moment $y_0$ and
$$
y_1=Br,\qquad y_{j+1}=m_j\quad (1\le j\le n).
$$
A finite-mass source provides such a measure on $[0,1/r]$. Conversely any representing measure may be replaced by a finite one with these moments by finite-dimensional convexity. Multiplication by $t$ removes the atom at zero, so the remaining measure has finite mass cost. Applying a closed-interval moment test directly to $\nu$ could erroneously admit that zero atom.

Write $H_i(k)=(y_{a+b+i})_{a,b=0}^k$. The truncated Hausdorff criterion gives, for $n+1=2k$,
$$
H_0(k)\succeq0,\qquad H_1(k-1)-rH_2(k-1)\succeq0.
$$
For $n+1=2k+1$ use
$$
H_1(k)\succeq0,\qquad H_0(k)-rH_1(k)\succeq0.
$$
In the second case replace the free top left entry $y_0-Br^2$ by an unconstrained scalar. All remaining entries are affine in $r$ and the free variable. Projecting this convex set onto $r>0$ gives an interval, possibly open at a boundary.

## 16. A sharp answer on a bounded interval

Suppose the prior is $0<a_0\le t\le b_0$ with $a_0<b_0$. Here the mass is free, $B>0$ fixed and radii are allowed wherever the support permits. Set
$$
z(t)=\frac{2t-a_0-b_0}{b_0-a_0},\qquad
K=|T_n(z(0))|,\qquad
\chi=\frac{\sqrt{b_0}+\sqrt{a_0}}{\sqrt{b_0}-\sqrt{a_0}},
$$
where now $T_n$ is the Chebyshev polynomial of the first kind. Then $K=(\chi^n+\chi^{-n})/2$.

**Theorem 2.** The minimax relative error for estimating $r$ is $1/K$.

For the upper bound use $q(t)=T_n(z(t))/T_n(z(0))$. The polynomial $1-q$ has no constant term. The estimate $B^{-1}\int (1-q)\,d\nu$ uses only the observed moments. Its relative error is bounded by $\sup |q|=1/K$ on the interval.

For optimality let $t_0,\ldots,t_n$ be the ordered extrema of the shifted Chebyshev polynomial, including both endpoints. The Lagrange weights $\ell_i$ for evaluation at zero alternate in sign since the evaluation point lies strictly to their left.

## 17. Two sources attaining the interval bound

Interpolation of the constant and the signed Chebyshev polynomial gives
$$
\sum \ell_i=1,\qquad \sum|\ell_i|=K.
$$
Split the weights into positive and negative parts and use their magnitudes as the two measures. They have equal moments of orders one through $n$. Their total weights are $(K+1)/2$ and $(K-1)/2$.

Multiply both measures by the same small constant so that both radii, obtained by dividing their masses in moment coordinates by $B$, are strictly below $1/b_0$. This respects the physical frequency constraint and keeps all core lengths positive. The largest relative error of a common estimate on the two possibilities is at least their difference divided by their sum, namely $1/K$. This proves Theorem 2.

For the specific interval $[1/8,1/2]$, $\chi=3$. After five angular coefficients the exact minimax relative error is $2/(3^5+3^{-5})$, approximately $0.823$ percent.

These estimates use a known lower frequency cutoff. In a Plummer mixture, taking a core length to infinity drives its frequency to zero. The next result quantifies what happens if one restricts its mass instead.

## 18. A fixed-mass resolution theorem

Consider measures of total gravitational parameter 20, $B=1$ and $1\le r\le2$. Let $W_n$ be the supremum of the differences in distance between two sources in this class with identical $m_1,\ldots,m_n$.

**Theorem 3.** There are positive constants independent of $n$ for which
$$
c(n+1)^{-5}\le W_n\le C(n+1)^{-5}.
$$
For observations of every $m_j$, $j\ge1$, with componentwise multiplicative errors bounded by $\epsilon$, the corresponding worst ambiguity is of order
$$
\big(\log(1/\epsilon)\big)^{-5}
$$
as $\epsilon$ decreases to zero. Ambiguity means the diameter of the possible radii for a shared observation. Absolute minimax estimation error is half the worst diameter. The lower bounds already hold for finite mixtures of smooth positive cores.

The upper argument works with a mass cap of 20. The lower argument uses exact equality of the two physical masses to 20. Equality is a stronger restriction because an estimator may use this information. Our choice of units supplies explicit examples, without suggesting that the number 20 is a physical threshold.

## 19. A polynomial that isolates the missing weight

Set $k=\lfloor n/3\rfloor$, $t=\sin^2(\theta/2)$ and
$$
z=\left(\frac{\sin((k+1)\theta/2)}
{(k+1)\sin(\theta/2)}\right)^2,\qquad q=z^3.
$$
Use $z=1$ at zero. This is the normalized Fejér kernel. Indeed $z$ is the squared modulus of the average of $1,e^{i\theta},\ldots,e^{ik\theta}$. Its cosine expansion has nonnegative coefficients summing to one. Since $\cos\theta=1-2t$, $z$ is polynomial in $t$ of degree at most $k$.

We have $0\le z\le1$ and $(k+1)^2 t z\le1$. Splitting at $(k+1)\sqrt t=1$ gives
$$
t^{5/2} q(t)\le(k+1)^{-5}.
$$
Use $\int(1-q)d\nu$ as the estimate. Its error is at most $20/(k+1)^5$ by Section 13 and $r\ge1$. Two indistinguishable sources therefore differ in radius by at most twice this amount. The exponent five comes from the price $t^{-5/2}$ and the quadratic spatial scale of polynomial concentration at an endpoint.

## 20. The effect of noise

For a polynomial in $t$ write $\|p\|_1$ for the sum of the absolute values of its monomial coefficients. The Chebyshev recurrence gives
$$
\|T_j(1-2t)\|_1\le7^j.
$$
The initial bounds are $1$ and $3$. Each next norm is bounded by six times the preceding norm plus the one before it. By the nonnegative cosine expansion, $\|z\|_1\le7^k$, hence $\|q\|_1\le7^{3k}$.

Since $m_j\le m_0=r\le2$ for all $j\ge1$, the effect of relative errors in the used moments is at most $2\epsilon\,7^{3k}$. Use $k$ equal to the integer part of $\log(1/\epsilon)/(6\log 7)$. The noise contribution is then at most $2\sqrt\epsilon$.

This gives the logarithmic upper bound, with no independence assumption. More coefficients than this cutoff need not be used. The lower example will stay within a common relative tolerance at **all** higher orders, so observing infinitely many noisy channels cannot defeat that example.

## 21. Finite differences of positive mass distributions

Let $N=n+1\ge2$. On $N$ nodes define
$$
t_i=\frac{i^2}{4N^2},\qquad
\ell_i=(-1)^{i-1}\frac{2(N!)^2}{(N-i)!(N+i)!},
\quad 1\le i\le N .
$$
These are the Lagrange weights at zero. Indeed the product of $j^2/(j^2-i^2)$ over $1\le j\le N$, $j\ne i$, gives this formula after factoring the differences of squares.

Write the signed measure with these weights as $L_+-L_-$, separating by sign. It has total weight one and zero moments of orders 1 through $N-1$. Its rescaling $K_+-K_-$ under $t\mapsto t/4$ has the same property.

Let $P,Q$ be the weights of $L_+,L_-$ and $A,C$ their integrals of $t^{-5/2}$. Then $P-Q=1$ and $P+Q\le 2N$, since $|\ell_i|\le2$. The rescaled prices are $32A$ and $32C$. Both the frequency rescaling and the second copy are needed in the particular equal-mass construction below.

## 22. Matching the physical mass

We have $A\le67N^5$, $C\le3N^5$ and $A-C\ge29N^5$. To see this, $\ell_1\ge1$, $t_i^{-5/2}=32N^5/i^5$ and $\sum_{i=2}^\infty i^{-5}\le 1/32+1/64$ by the integral test.

Choose
$$
s=1+\frac1{32N^5},\qquad
\eta=s^2-1,\qquad
h=\frac{\eta+20(1-1/s)/(A-C)}{31}.
$$
Then $0<h<\eta/30$. Indeed $(1-1/s)/\eta=1/(s(s+1))<1/2$ and $10/(29N^5)<1/30$. With a common positive part $F$, set
$$
\nu_+=F+(\eta+h)L_++hK_-,
$$
$$
\nu_-=F+(\eta+h)L_-+hK_+ .
$$

Their weight difference is $\eta$. All observed positive moments coincide. The difference in price before multiplication by the square root of radius is
$$
(\eta-31h)(A-C)=20/s-20 .
$$
This ensures equality of physical mass once we set the lower radius to one and its mass to 20.

## 23. Positivity of the common part

We need $F$ of total weight and price respectively
$$
b_0=1-\eta Q-h(P+Q),\qquad
20-I,\qquad I=(\eta+h)C+32hA.
$$
The bounds on $A,C,P,Q,h$ and $\eta<3/(32N^5)$ give $b_0>0.98$ and $0<I<8$.

Use the two frequencies $1/4,9/16$ with prices per unit weight $32,(4/3)^5$. Assign weight
$$
\frac{32b_0-(20-I)}{32-(4/3)^5}
$$
to $9/16$ and the rest to $1/4$. The first weight exceeds $0.4$. Both are positive by the displayed bounds.

The resulting measures have $B=1$, distances $1,s^2$, and physical mass 20 each. All frequencies are strictly below the physical upper limits. Every core length is positive. All masses and all squared core lengths are rational, because $t$, $r$ are rational squares and the price of a weight $w$ is $w\sqrt r\,t^{-5/2}$.

The distance gap exceeds $1/(16N^5)$. This proves the exact-data lower bound in Theorem 3.

## 24. An infinite sequence of noisy readings

For every $j\ge N$, the absolute moment difference is at most $2N(\eta+2h)4^{-j}$. Each moment is at least $0.4(9/16)^j$ from the common part. Thus the relative gap, even relative to the smaller term, is at most
$$
6N\eta(4/9)^j .
$$
For sufficiently small $\epsilon$, take $N=\lceil \log(1/\epsilon)/\log(9/4)\rceil$. The entire sequence from either source is an admissible noisy measurement of the other. The distance gap remains bounded below by a constant times $(\log(1/\epsilon))^{-5}$. This completes Theorem 3.

By comparison, if $P_4(y)$ for $y\perp n_0$ is also available to relative error $\epsilon$, the worst ambiguity has order $\epsilon$. The upper bound is in Section 3. To see sharpness, use the same pair with $N=\lceil\epsilon^{-1/5}\rceil$. Its radius gap is of order $\epsilon$ but is smaller than $\epsilon$. Its transverse values $3/(8r)$ differ relatively by at most that gap. All the other relative differences satisfy the same tolerance for small enough $\epsilon$.

## 25. Exact pairs at large order

The file **equal_mass.py** generates the physical core lengths squared and masses, then starts from those physical parameters to recalculate the readings. It checks the common mass, cubic data and each leading coefficient with exact rational arithmetic. The two locations are separated by
$$
\eta=\frac1{16N^5}+\frac1{1024N^{10}}.
$$
At $N=128$ the common leading components run through degree 129. The gap in radius is about $1.82\times10^{-12}$. The next component differs by about $1.43\times10^{-165}$ in relative terms. Using ordinary floating point to check the equalities would be inadequate.

The finite examples show the scale of the lower construction. They cannot prove an upper bound on all alternatives. That bound came from the polynomial in Section 19.

## 26. A fixed false distance

There is another way to ask how much high orders cost. Hold the true source fixed and require an alternative at one particular, more distant location. What is the smallest mass able to match the data through order $n$ in moments?

Let the true measure be $m_0\,d\omega$ with $m_0=Br_0$ and
$$
d\omega(t)=\frac{dt}{\pi\sqrt{(t-a_0)(b_0-t)}},
\quad a_0<t<b_0.
$$
Fix $0<a_0<b_0$, $B>0$ and $r_0<R<1/b_0$. The alternatives have positive Plummer measures but no common bound on their mass or core lengths. Put $\Delta=B(R-r_0)>0$.

**Theorem 4.** The infimum of the physical mass of an alternative at $R$ matching $B,m_1,\ldots,m_n$ is of order $\chi^{5n/2}$, with $\chi$ as in Section 16. Constants may depend on the fixed parameters.

Every finite prefix permits the specified false distance. Yet the entire positive moment sequence determines the measure on the half-open frequency interval. Indeed a difference supported on a compact interval that integrates every polynomial with zero constant term to zero must be a multiple of the atom at zero, by polynomial approximation. Neither physical measure charges zero.

## 27. Lower bound on the price

Put $k=\lfloor(n-1)/2\rfloor$ and $p=T_k(z(t))/T_k(z(0))$ using Section 16. On the true support, $|p|\le 2\chi^{-k}$. On $0\le t\le a_0$, $|p|\le1$.

Let $\nu'$ be any matching measure with radius $R$. Since $p^2$ has constant coefficient one and $t p^2$ has none,
$$
\int p^2\,d\nu'=\Delta+\int p^2\,d\nu\ge\Delta,
$$
$$
\int t p^2\,d\nu'=\int t p^2\,d\nu\le4 b_0 m_0\chi^{-2k}.
$$
Put $\tau=8b_0 m_0\chi^{-2k}/\Delta$. At most $\Delta/2$ of the first integral is above $\tau$. For sufficiently large $n$ we have $\tau\le a_0$, so at least $\Delta/2$ of ordinary weight is in $0<t\le\tau$.

The required physical mass is at least $\sqrt R(\Delta/2)\tau^{-5/2}$. Since $2k$ differs from $n$ by at most two, this proves the stated asymptotic lower bound.

## 28. An alternative that attains the exponential rate

Write $K_n$ for the reproducing kernel of polynomials of degree at most $n$ with respect to the arcsine probability measure,
$$
K_n(u,t)=1+2\sum_{j=1}^n T_j(z(u))T_j(z(t)).
$$
The substitution $z(t)=\cos\theta$ proves the reproducing identity by cosine orthogonality, including at evaluation points outside the support.

For small $\eta>0$, set
$$
C(\eta)=-z(\eta)+\sqrt{z(\eta)^2-1},\qquad
L=\log(\chi/C(\eta)).
$$
Then $C(0)=\chi$, and $0<L=O(\eta)$. Define
$$
d\nu'=d\nu+\Delta e^{nL}d\delta_\eta
+\Delta\big[K_n(0,t)-e^{nL}K_n(\eta,t)\big]d\omega(t).
$$
Here $\delta_\eta$ is a unit atom. Against every polynomial $p$ of degree at most $n$, the change is exactly $\Delta p(0)$. This gives the prescribed mass in moment coordinates and all the desired equalities.

The factor $e^{nL}$ is important. It cancels the fastest growth at the outermost polynomial degree and avoids a further polynomial factor in the physical mass.

## 29. Positivity of the alternative

Choose $\eta=c\chi^{-n}$, with $c$ a sufficiently small fixed positive number. Then $nL$ is uniformly bounded. By the explicit formula for $T_j$ outside the interval, each coefficient of the kernel difference is bounded by a constant times
$$
L\left[(n-j)\chi^j+(n+j)\chi^{-j}\right].
$$
Indeed the respective exponential differences after factoring out $\chi^j$ and $\chi^{-j}$ are $1-e^{(n-j)L}$ and $1-e^{(n+j)L}$. The constant coefficient also has size $O(nL)$.

Summing the bounds gives $O(L\chi^n)$, using convergence of $\sum_{k\ge0} k\chi^{-k}$ and the boundedness of $n\chi^{-n}$. Since $|T_j(z(t))|\le1$ on the support, the correction density is uniformly $O(c)$. We can keep it smaller than $m_0/2$ after multiplication by $\Delta$.

Take $c$ small enough also to keep the extra atom below $a_0$. All frequencies are physically allowed at $R$. The continuous part costs a bounded amount, and the atom costs $\sqrt R\,\Delta e^{nL}\eta^{-5/2}$. This proves Theorem 4, including the upper bound with constants independent of $n$.

## 30. The cost in one example

Set $a_0=1/8$, $b_0=1/2$, $r_0=B=1$ and $R=3/2$. Then $\chi=3$. In **fixed_shift.py**, choose $C(\eta)=3/(1+1/(128\cdot3^n))$. This gives rational parameters. The code verifies positivity by an absolute bound on the adjustment coefficients and checks the moment differences by converting the polynomial to monomials and integrating even powers against the arcsine density.

At $n=64$, every alternative at $3/2$ requires mass at least $1.5\times10^{71}$ in our units. The explicit alternative costs less than $8\times10^{82}$. These large numbers illustrate the growth rate. The construction is expensive and its constants leave room for improvement.

## 31. Why this exponent depends on the measurement

There is a general version for the Newtonian kernel in dimension $d\ge3$. Write $\gamma=(d-2)/2$ and use $(s+\lambda)^{-\gamma}$ with positive weights. Its source away from a point singularity is
$$
-\Delta U=d(d-2)\lambda(s+\lambda)^{-(d+2)/2}.
$$
Suppose the first available Taylor order is $m\ge2$. Keep the coefficient $b_m$ of $z^{m-2}S$ and $n$ consecutive leading coefficients starting with $A_m$.

With $(\gamma)_l$ the rising factorial, define
$$
B=\frac{-(m-2)!\,b_m}{2^{m-2}(\gamma)_{m-1}},\qquad
d\nu=t^{m-1}(r^2+\lambda)^{-\gamma}d\mu .
$$
Then $m_0=Br$ and
$$
A_l=\frac{2^l(\gamma)_l}{l!}\,m_{l-m+1}.
$$
The mass parameter is $r^\gamma\int t^{-\alpha}d\nu$ with $\alpha=\gamma+m-1$. These normalizations follow by differentiating the kernel. The next section concerns a fixed sufficiently large mass cap. The exact equal-mass result in Section 18 was proved in dimension three at $m=3$.

## 32. A family of exponents

Fix $B=1$ and $1\le r\le 2$. For any sufficiently large fixed mass cap, the worst diameter is of order $n^{-(d+2m-4)}$. With infinitely many channels and relative noise $\epsilon$ the order is $(\log(1/\epsilon))^{-(d+2m-4)}$.

For the upper bounds raise $z$ of Section 19 to $\lceil\alpha\rceil$ and choose $k=\lfloor n/\lceil\alpha\rceil\rfloor$. This gives the weighted error factor $(k+1)^{-2\alpha}$. The same coefficient estimate and a logarithmic cutoff give the noisy result.

For the lower bounds use the two measures $L_-,L_+$ of Section 21 times $\eta=1/(8 N^{2\alpha})$. Give both a common weight $1-\eta Q$ at $1/2$. The radii are $1,1+\eta$. Both physical masses are bounded independently of $N$, since
$$
\sum_{i=1}^N |\ell_i|t_i^{-\alpha}\le
2(4N^2)^\alpha\sum_{i\ge1}i^{-2\alpha}.
$$
The common weight exceeds $3/4$, and the relative gaps after order $N-1$ are at most $4N\eta\,2^{-N}$. Take $N$ proportional to $\log(1/\epsilon)$ for the noisy lower example. Finally $2\alpha=d+2m-4$.

## 33. Knowing the mass in other dimensions

The rates in Section 32 hold even with any **exact** common mass parameter $M>1$. A mass below one is impossible since $M\ge r^{1+\alpha+\gamma}$. At one only the point at $r=1$ is possible.

Use $A,C,P,Q$ of Section 21 with the price changed to $t^{-\alpha}$. We have
$$
A+C=O(N^{2\alpha}),\qquad A-C\ge c_1 N^{2\alpha}.
$$
Indeed $|\ell_1|\ge1$ and $2\sum_{i\ge2} i^{-2\alpha}\le 2(1/8+1/8)=1/2$. Choose
$$
\eta=c N^{-2\alpha},\qquad
h=\frac{\eta+M[1-(1+\eta)^{-\gamma}]/(A-C)}{4^\alpha-1}.
$$
With the two measures of Section 22 their weight difference is $\eta$ and their price difference before the radius factor is $M[(1+\eta)^{-\gamma}-1]$.

Since $0<h=O(\eta)$, the required common weight is $1+O(c)$ and the required common price $M+O(c)$. Fix two frequencies strictly between zero and one on opposite sides of $M^{-1/\alpha}$, the larger also above $1/2$. For sufficiently small $c$ these give positive weights and obey both support limits uniformly. The larger frequency dominates the tails as in Section 24, giving the logarithmic lower bound as well.

## 34. How a known mass changes resolution at a fixed source

We now hold the true source fixed. Its measure $\nu$ has infinite support in $[a_0,b_0]$, with $0<a_0<b_0<1/r_0$, and $m_0=Br_0$. Use the mass parameter
$$
M_0=r_0^\gamma\int t^{-\alpha}d\nu.
$$
Consider all alternative mixtures, allowing frequencies anywhere in $(0,1/R]$ at a trial radius $R$. Match the first $n$ positive moments and $B$ exactly. Let $D_+$ and $D_-$ be the supremal possible increases and decreases in distance.

**Theorem 5.** Suppose $\nu$ dominates a positive multiple of $p(t)^2d\omega$ with the arcsine measure of Section 26 and a fixed polynomial $p(0)\ne0$. With the true mass known exactly,
$$
D_-\asymp\chi^{-n},\qquad D_+\asymp\frac{\chi^{-n}}n.
$$
With any fixed extra allowance $s>0$, meaning a mass cap $M_0+s$,
$$
D_-\asymp\chi^{-n},\qquad D_+\asymp\chi^{-\alpha n/(1+\alpha)}.
$$
Here $\asymp$ means upper and lower bounds by fixed positive multiples for large $n$. A positive density bounded below on the entire interval suffices by taking $p=(t-a_0)(b_0-t)$. In three dimensions at the cubic, the second outward exponent is $5/7$. The next sections also give the transition for vanishing allowances.

## 35. Four numbers from ordinary quadrature

For now omit the domination assumption. Put $n=2k-1+e$, $e\in\{0,1\}$, and consider $r_0\le R\le R_1<1/b_0$. Define
$$
U=1/R,\qquad u(t)=(1-Rt)^e,\qquad
\Delta=B(R-r_0),\qquad f(t)=t^{-\alpha}.
$$
For any positive weight measure $\xi$ on the true support write
$$
\lambda_j(\xi)=\min_{\deg p\le j,\ p(0)=1}\int p^2 d\xi.
$$
This is the Christoffel function at zero. Let $x_i(0)$ be the $k$ Gaussian nodes for $u\,d\nu$. Use
$$
K=1/\lambda_{k-1}(t u\,d\nu),\qquad I=\lambda_k(u\,d\nu/t),
$$
$$
\mu=2\sum_{i=1}^k 1/x_i(0)+eR,\qquad
L=\lambda_{\lfloor n/2\rfloor}(d\nu).
$$
The first three quantities depend on the trial endpoint for even orders. A subscript star will denote evaluation at $R=r_0$.

We will see that $K$ controls the cost of moving far out, $I$ and $\mu$ control the outward limit at exact mass, and $L$ controls the inward limit.

## 36. Gaussian and right Radau rules

Fix $U$ while adding an amount $z\ge0$ to the zeroth moment. Denote the target moments by those of
$$
d\tau_z=d\nu+z\,d\delta_0 .
$$
The atom at zero is a bookkeeping device. It is forbidden as a physical frequency. Use the $k$ zeros $x_i(z)$ of the orthogonal polynomial of degree $k$ for $u\,d\tau_z$. If $e=1$, include $U$ once. These nodes are strictly positive. The $k$ free ones are in the interior of the convex hull of the weighted support, by the usual sign-change argument for orthogonal polynomials.

The interpolatory rule $Q_z$ on these nodes is exact through degree $n$. Divide the polynomial to be integrated by the free nodal polynomial times $u$. The quotient has degree at most $k-1$, and the corresponding product has zero integral by orthogonality. The remainder is integrated by interpolation. Every weight is positive by applying exactness to the square of its Lagrange basis function.

These are the classical Gaussian and right Radau rules. Define $V_z=Q_z(f)$. Only at $z=\Delta$ does the new zeroth moment give the desired distance $R$. Then the least possible physical mass equals $R^\gamma V_\Delta$.

## 37. Why the rule gives the minimum

Interpolate $f$ doubly at every free node and once at $U$ if present, giving a polynomial $P$ of degree at most $n$. Its Hermite remainder is nonnegative on $(0,U]$. Indeed the sign of $f^{(n+1)}$ is $(-1)^{n+1}$ and the product of node factors has this same sign. Away from the nodes the inequality is strict.

Every matching measure integrates $P$ to $Q_z(f)$. The rule attains this price, and equality forces support at the nodes. The weights are then unique. For even $n$ the rule includes a point source at the physical upper frequency. The same infimum holds if all cores must be positive, by taking slightly smaller upper endpoints and using continuity of the simple nodes and weights.

Whenever the target is interior in the closed interval moment cone, every strictly larger price is attainable even with positive cores. To see this, reserve a small fixed weight at $t=\rho>0$. For all sufficiently small $\rho$, the residual vector remains interior. Such a vector has a finite representation using only open-interval nodes. Indeed the cone of finite combinations on the open interval is convex and dense in the closed cone. A simplex surrounding an interior vector can be approximated within that cone. Now let $\rho$ decrease to zero to get arbitrarily high prices and mix two representations to attain the desired price.

## 38. A joint interpolation identity

Here is a way to compute the **change** in optimal value without subtracting two large costs. Interpolate $f$ using a single list of $n+1$ nodes consisting of
$$
x_1(0),\ldots,x_k(0),\quad x_1(z),\ldots,x_k(z)
$$
and $U$ once if $e=1$. Repetitions mean Hermite interpolation. Write $P_z$ for the resulting polynomial. Both rules are exact on it. Their moment vectors differ only at order zero. Consequently
$$
V_z-V_0=zP_z(0).
$$
In particular the extra mass needed to explain the measurements is governed by an extrapolation from **two** quadrature rules.

For a general positive list $y_1,\ldots,y_{n+1}$ take independent mean-one exponential random variables $E_j$. Put
$$
S=\sum_{j=1}^{n+1} E_j/y_j,\qquad W(t)=\prod_j(1-t/y_j).
$$
The interpolating polynomial for $t^{-\alpha}$ on this list satisfies
$$
P(0)=\frac{\mathbb E S^\alpha}{\Gamma(\alpha+1)}.
$$
This representation is a divided-difference identity. It makes positivity and the size of the extrapolation explicit. No randomness is assumed in the source or in the readings.

## 39. Proof using the resolvent

For $s>0$ the error of the same interpolation applied to $(s+t)^{-1}$ is
$$
\frac{W(t)}{s+t}\prod_j\frac{y_j}{y_j+s}.
$$
Multiplication by $s+t$ proves the formula using the zeros with multiplicities and the value at $t=-s$. The interpolated value at zero is
$$
(1-\mathbb E e^{-sS})/s=\int_0^\infty e^{-sv}\Pr(S>v)\,dv .
$$
The resolvent itself is the Laplace transform in $v$ of $e^{-tv}$. Interpolation is a finite linear combination of values and derivatives at positive nodes. It commutes with this transform. Uniqueness of the transform shows that interpolating $e^{-tv}$ at zero gives $\Pr(S>v)$.

Integrate against $v^{\alpha-1}/\Gamma(\alpha)$ to obtain Section 38. Likewise the resolvent error is the transform of $W(t)/t$ times the density of $S+E/t$, for an independent mean-one exponential $E$. We obtain for $t>0$
$$
f(t)-P(t)=\frac{W(t)}{t\,\Gamma(\alpha)}
\,\mathbb E(S+E/t)^{\alpha-1}.
$$
All integrations of the finite interpolation formulas converge, since the nodes are positive. Coincident nodes cause no issue.

## 40. Only one reciprocal node can escape

Use the space of polynomials of degree less than $k$ with squared norm $\int t p^2 u\,d\nu$. On that space the quadratic form
$$
\int p^2 u\,d\nu+z p(0)^2
$$
has eigenvalues $1/x_i(z)$. Indeed Gaussian quadrature for $u\,d\tau_z$ diagonalizes both forms in coordinates given by values at the free nodes. The extra atom at zero contributes nothing to the norm.

At $z=0$ all eigenvalues lie in $[1/b_0,1/a_0]$. The new matrix is a positive rank-one addition with trace $zK$ by the variational definition of $K$. The largest eigenvalue is $zK+O(1)$ by the Rayleigh quotient. All others stay in the original interval, using the subspace $p(0)=0$ and the minimum principle.

For the joint list of Section 38, this gives the exact mean
$$
\mathbb E S=\mu+zK .
$$
Only one term of this sum of independent exponentials can have an unbounded scale as $n$ grows. It is the large term that changes the law of distance resolution. The formulas do not require evaluating the small node by subtracting close roots.

## 41. A uniform transition formula

Define
$$
\Psi_\alpha(y)=\frac{\mathbb E(1+y E)^\alpha}{\Gamma(\alpha+1)}
$$
for an exponential variable of mean one. Then $\Psi_\alpha(0)=1/\Gamma(\alpha+1)$ and $\Psi_\alpha(y)\sim y^\alpha$ at infinity.

**Theorem 6.** Uniformly in $r_0\le R\le R_1$ and $z>0$ as $n$ grows,
$$
V_z-V_0=z\mu^\alpha \Psi_\alpha(zK/\mu)
\big(1+O(n^{-1/2})\big),
$$
$$
\int f\,d\nu-V_0=\frac{I\mu^{\alpha-1}}{\Gamma(\alpha)}
\big(1+O(n^{-1/2})\big).
$$
The order is a bound on relative remainders. The parameters $K,I,\mu$ here use the same upper endpoint for both rules.

For the first formula, couple the largest reciprocal node with $E$ in $\Psi_\alpha$. By Section 40 the difference $S-(\mu+zK E)$ has $L^p$ norm $O(\sqrt n)$ for every fixed finite $p\ge1$. In fact the remaining random terms have bounded scales. Expand an even centered moment of order $2j$ using independence. Each surviving product has at most $j$ distinct indices, giving $O(n^j)$. The exceptional coefficient differs from $zK$ by a bounded amount.

## 42. The small difference that matters at exact mass

The $L^\alpha$ norm of $\mu+zK E$ is at least $\mu+zK$, with $\mu\asymp n$. The reverse triangle inequality proves the first estimate of Theorem 6 after taking the $\alpha$ power and using Section 38.

For the second, take both copies of the free nodes at $z=0$. Then
$$
W(t)=u(t)q(t)^2,\qquad q(t)=\prod_{i=1}^k(1-t/x_i(0)).
$$
Since $q$ is orthogonal to lower degrees for $u\,d\nu$, it minimizes $\int p^2 u\,d\nu/t$ with $\deg p\le k$ and $p(0)=1$. Every allowed variation has a factor $t$. Thus $\int W(t)d\nu/t=I$.

In Section 39, $(S+E/t)/\mu$ now differs from one by $O(n^{-1/2})$ in every fixed $L^p$, uniformly on the true support. Its moment of order $\alpha-1>0$ is $1+O(n^{-1/2})$. For exponents below one use $|x^q-1|\le |x-1|$ for $0<q\le1$ and $x\ge0$. For larger exponents apply the norm inequality. Integrating the error formula gives the second estimate, since $\int P\,d\nu=V_0$.

## 43. From optimal price to outward ambiguity

On our fixed range of endpoints $u$ is uniformly comparable to one on the true support. In particular $IK$ stays bounded by comparison of the two weights and their polynomial degrees. Also $K$ grows at least exponentially by the Chebyshev test of Section 16.

As $R\to r_0$, each of $K,I,\mu$ differs from its starred value by a factor $1+O(|R-r_0|)$, uniformly in $n$. Compare the weights directly and use the minimum principle on the two quadratic forms at $z=0$ for $\mu$.

The minimum physical mass increases strictly with $R$. Indeed the minorant of Section 37 still lies below $f$ on a smaller frequency interval. Its integral increases by $B$ times the radius increment times its strictly positive value at zero, by Section 38 applied to its own nodes. The positive factor $R^\gamma$ also increases. This argument excludes even alternatives beyond $1/b_0$ once the budget is exceeded at a smaller trial distance.

For $R\le R_1$, every moment vector in Section 36 is interior since no nonzero nonnegative polynomial can integrate to zero on the infinite support. Thus replacing a mass cap by the same exact mass leaves the outward supremum unchanged near the true location. The strict inequalities used below allow positive cores throughout.

## 44. Two outward limits with sharp constants

Under a cap $M_0$ or exact mass $M_0$ we have
$$
B D_+ \sim \frac{\alpha I_*}{\mu_*}.
$$
Indeed insert $\Delta=c I_*/\mu_*$ with any fixed $c>0$ into Theorem 6. The argument $\Delta K/\mu$ tends to zero by boundedness of $IK$. The ratio of the price increment to the initial deficit tends to $c/\alpha$. Changing the radius factor in the physical mass contributes $O(\Delta)$ to the cost, negligible compared with $I_*\mu_*^{\alpha-1}$. Choose constants on the two sides of $\alpha$ and use monotonicity.

Under a cap $M_0+s$ with fixed $s>0$,
$$
B D_+ \sim (s/r_0^\gamma)^{1/(1+\alpha)} K_*^{-\alpha/(1+\alpha)} .
$$
Here $\Delta K/\mu$ diverges at trial values proportional to the right side. The deficit vanishes and the price increment is asymptotic to $\Delta^{1+\alpha}K^\alpha$. The same comparison proves the claim.

For a fixed outward displacement the minimum mass is therefore asymptotic to $R^\gamma\Delta^{1+\alpha}K^\alpha$, with the kernel evaluated at $R$. This gives an alternative proof of the bounds in Theorem 4.

## 45. The inward limit and intermediate budgets

For any $0\le s_n\le C$, let $T=s_n+I_*\mu_*^{\alpha-1}$. Then
$$
B D_+\asymp\min\left\{\frac T{\mu_*^\alpha},
\left(\frac{T}{K_*^\alpha}\right)^{1/(1+\alpha)}\right\}.
$$
Indeed the price increment is comparable to $\Delta(\mu_*+\Delta K_*)^\alpha$ for small changes. The available increment is comparable to $T$ up to an $O(\Delta)$ cost from the radius factor. At trial values proportional to the stated minimum, $\Delta/T=O(\mu_*^{-\alpha})$. Sufficiently small and large fixed multiples therefore give the two bounds.

For inward changes we have
$$
(1-r_0 b_0)L\ \le\ B D_-\ \le\ L
$$
for large $n$. The upper bound follows from integrating a square of degree at most $n$ against the target moments, subtracting $B(r_0-R)$ times its value at zero.

For the lower bound take any strictly smaller decrease in weight than $(1-r_0 b_0)L$. The Hausdorff tests from Section 15, now on the moments of $\nu$ with the decreased zeroth moment, are strictly positive definite. In even degree only the ordinary square test changes. In odd degree the changed test uses the weight $1-Rt\ge1-r_0 b_0$. Thus the target is interior.

## 46. Exponential rates at a fixed source

The inward trial of Section 45 admits a positive-node rule as in Section 36 by first choosing an interior representation. Its minimum physical mass is strictly smaller than $M_0$ by the minorant argument of Section 43, comparing with the true source on the smaller interval. Section 37 allows filling the budget exactly. This completes the inward bounds.

Under the hypothesis of Theorem 5,
$$
\lambda_j(d\nu)\asymp\chi^{-2j}.
$$
The upper bound uses the normalized Chebyshev polynomial. For the lower bound multiply a competing polynomial by $p/p(0)$ from the hypothesis. It suffices to bound the arcsine minimum at degree $j+\deg p$. For the arcsine measure the reciprocal minimum is
$$
1+2\sum_{i=1}^{j+\deg p}T_i(z(0))^2\asymp\chi^{2j}
$$
by the orthonormal expansion and Cauchy. Here $z(t)$ again denotes Section 16's affine map.

The same rate holds for weights uniformly comparable to $d\nu$. Hence $L,I_*\asymp\chi^{-n}$ and $K_*\asymp\chi^n$. Together with $\mu_*\asymp n$, this proves Theorem 5.

In Section 18 the true source may depend on $n$ and have arbitrarily large cores. Here the true frequencies are bounded away from zero uniformly. Alternative sources still have no such restriction.

## 47. The leading constants for the arcsine example

At the arcsine source of Section 26 there is an explicit distinction between odd and even orders. Put
$$
h=(b_0-a_0)/2,\qquad \sigma=z(U)+\sqrt{z(U)^2-1}.
$$
Then for fixed $R$
$$
1/K\sim C_e\chi^{-n},\qquad
C_0=\frac{2m_0\sqrt{a_0b_0}(\chi^2-1)^2}{\chi^3},
\qquad
C_1=C_0\frac{\chi\sigma+1}{\chi+\sigma}.
$$
These constants apply to the reciprocal kernel. For a fixed displacement the least mass has leading factor $R^\gamma\Delta^{1+\alpha}C_e^{-\alpha}$ multiplying $\chi^{\alpha n}$.

Here is a derivation. For a measure with orthonormal polynomials $p_j$ of positive leading coefficients $\kappa_j$, the kernel at zero equals the sum of $p_j(0)^2$ through the given degree. For the initial measure $m_0\,d\omega$,
$$
p_j(t)=\sqrt{2/m_0}\,T_j(z(t))\quad(j\ge1).
$$
We therefore have $p_j(0)^2\sim\chi^{2j}/(2m_0)$ and $\kappa_{j+1}/\kappa_j\to 2/h$. We need the effect of multiplying this measure by $t u(t)$.

## 48. Two changes of weight

Suppose the weight multiplier is $c(t-v)$, positive on the support. Put $d_j=p_{j+1}(v)/p_j(v)$. The new orthonormal polynomial is
$$
\frac{p_{j+1}(t)-d_j p_j(t)}
{(t-v)\sqrt{-c\,d_j\,\kappa_{j+1}/\kappa_j}}.
$$
This follows by testing against lower degrees, then using the leading coefficient of the numerator divided by $t-v$ to compute the norm. The expression at $v$ is a derivative.

For even $n$, first take $v=U,c=-R$. We have $d_j\to\sigma$ and $p_{j+1}(0)/p_j(0)\to-\chi$. The squared value at zero is asymptotically multiplied by
$$
J=\frac{h(\chi+\sigma)^2}{2U\sigma}
=\frac{\chi+\sigma}{\sigma+\chi^{-1}}.
$$
For odd $n$ omit this step.

Write $q_j$ for the basis so far. Its consecutive leading coefficient ratio still tends to $2/h$. Near zero the ratio $q_{j+1}(t)/q_j(t)$ tends to $z(t)-\sqrt{z(t)^2-1}$ together with its first derivative. Indeed this holds for the initial polynomials by the explicit two exponential terms with a uniformly exponentially small ratio there. In the even case the extra factor in $q_j/p_j$ converges with its derivative to a nonzero smooth function.

## 49. Measuring the cost of a false solution

Now take $v=0,c=1$. The logarithmic derivative at zero of the absolute value of the limiting ratio in Section 48 is $-1/\sqrt{a_0b_0}$. Hence the last change of weight multiplies the asymptotic squared value at zero by $\chi h/(2a_0b_0)$. Summing the geometric growth through degree $k-1$ gives
$$
K\sim\frac{J^e\chi h\,\chi^{2k}}{4a_0 b_0 m_0(\chi^2-1)}.
$$
Use $2\sqrt{a_0b_0}=h(\chi-\chi^{-1})$ to obtain Section 47.

For the parameters of Section 30, $C_0=32/27$. The optimal physical mass at $n=64$ is numerically about $3.72324\times10^{74}$, compared with the true mass about $47.80$. The gap between the lower and upper estimates given earlier was large. The optimized quadrature locates the minimum within that interval.

The integer bounds in Sections 50 and 51 independently certify this numerical value. At even orders the last node is an actual point source. If only smooth, strictly positive cores are admitted it is an infimum by Section 37.

## 50. A check with integer bounds

The program **mass_bound.py** encloses the optimum in Section 49 using integer and rational operations only. The following proof specifies the bounds. Use $a=a_0$, $b=b_0$ and $x$ for the smallest free node at $z=\Delta$. Then
$$
\ell=\Delta K+1/b\ \le\ 1/x\ \le\ \Delta K+1/a .
$$
This follows from Section 40. All other nodes are at least $a$. Here $\ell>1/a$ in the reported cases.

Let $p$ be the degree at most $k-1$ minimizer for $1/K$. Its value at zero is one. The allowed variations have a factor $t$, so it is orthogonal to degrees below $k-1$ for $t^2 u\,d\nu$. Its zeros lie in $[a,b]$. Consequently
$$
(1-x/a)^{k-1}\le p(x)\le 1.
$$
The optimal rule integrates $u p^2$ to a number between $\Delta+1/(bK)$ and $\Delta+1/(aK)$. It integrates $t u p^2$ to $1/K$. Both are within the available degrees. The contribution of all nodes except $x$ to the first integral is at most $1/(aK)$.

## 51. A narrow interval without resolving the nodes

For the weight $w$ at $x$ the preceding inequalities give
$$
\Delta-\frac{1/a-1/b}{K}\le w\le
\frac{\Delta+1/(aK)}
{(1-R/\ell)^e(1-1/(a\ell))^{2(k-1)}}.
$$
All other nodes contribute at most $R^\gamma(m_0+\Delta)a^{-\alpha}$ to the physical mass. The Gram matrix for $K$ in the Chebyshev basis has half bandwidth two, since $tu$ has degree at most two. Its entries and the vector of evaluations at zero are rational in our example. The checker solves the system by exact elimination and verifies the residual.

In the three-dimensional example the squared component masses used in the bounds are rational. Outward rounding by integer square roots yields
$$
3.72323861643511735360714827
<10^{-74} M_{\min}<
3.72323861643511735360714829 .
$$
The full integer interval in the supplement has relative width below $7\times10^{-28}$. No floating-point eigensolver is needed for it. In particular a high-order trial with the true mass has no chance of explaining the data at radius $3/2$, even though one can do so with unrestricted mass.

## 52. Two ways to compute the budget threshold

In Section 30's example we computed the farthest indistinguishable radius both at exact mass and with one extra unit allowed. At $n=64$ the two outward displacements are approximately $1.67\times10^{-32}$ and $3.08\times10^{-22}$. This comparison concerns **exact** measurements. It would be misleading to interpret either number as a precision attainable by a telescope.

**quadrature.py** constructs reciprocal nodes from raw moments. **budget.py** solves directly for the nodes in a cosine basis and bisects the budget equation. They agree on the minimum mass at $R=3/2$ for all twelve shared orders after rounding to binary64. The outward displacements are numerical, unlike the rational certificate for the fixed-distance price.

## 53. What was observed and what was assumed

The axis convention is harmless for exact data in the positive mixture class. The cubic harmonic is a positive multiple of the axial harmonic. On the unit sphere the latter is proportional to $(5z^3-3z)/2$ with a positive factor. The interior critical values have magnitude $1/\sqrt5$ and the two poles have values $1,-1$. The unique maximum therefore selects the directed axis. An uncertain axis would require a separate error analysis.

A full fourth degree is not required for the transverse reading. For example one can take the fourth derivative of the potential along one perpendicular line and divide by $24$. Its interpretation uses spherical symmetry about the unknown centre and the absence of other unknown fourth derivatives in the background.

Spatial derivatives are ideal linear measurements here. Theorems 3 and 5 use quite different error models. The first allows arbitrary componentwise relative errors and a worst case over all sources. The second varies the radius at a fixed true source with exact moments. Neither supplies a practical high-order derivative estimator from sparsely located instruments.

## 54. Related work

The kernel goes back to [Plummer's model](https://academic.oup.com/mnras/article/71/5/460/972150). Nonuniqueness of exterior gravimetry has a large literature, including [Yurtsever and collaborators](https://arxiv.org/abs/1004.4939). A [recent thought experiment by Mohsenvand](https://arxiv.org/abs/2612.01537) considers exterior sensors and the information added by a dynamical probe. Our setup keeps a selected part of the field inside diffuse matter at a single location.

The feasibility tests use the [truncated Hausdorff conditions](https://homepages.cwi.nl/~monique/files/moment-ima-update.pdf#page=84). Moment matching and Chebyshev extrapolation appear in many other inference problems, for example [Wu and Yang on the unseen](https://doi.org/10.1214/17-AOS1665). For ill-posedness of inversion from Hausdorff moments see [Gerth and collaborators](https://arxiv.org/abs/2104.06029). A single missing weight under a singular mass cost is a different target from reconstructing a whole density.

We use classical [orthogonal polynomials and Christoffel functions](https://dlmf.nist.gov/18.2), Gaussian quadrature, Radau rules and polynomial changes of weight. For related interpretations of divided differences see [Böttcher and collaborators](https://arxiv.org/abs/2001.01658). The results being proposed here concern the gravitational measurement model, the matched physical constraints and the resolution formulas. No exhaustive priority claim is made.

## 55. Verification and scope

The short path is to run **verify_resolution.py** in the supplement. It checks rational constructions, the integer enclosure, consistency of recorded numerical tables and the hashes listed in the formal report. The larger numerical experiments require mpmath. The four figures use standard scientific Python libraries. The code deliberately includes the less economical matching alternative of Section 30 as a comparison.

**Formal scope.** Four Lean 4.22.0 modules cover 25 declarations, including interpolation weights, cancellation, price identities, the fifth-power envelope, finite error propagation and the joint rule calculation. In particular **mixed_resolvent** proves the transform identity for arbitrary finite signed weights with the stated moment conditions, even with repeated nodes. Each declaration is paired with a type mismatch test on a changed conclusion. The analytic constructions, quadrature theorems, asymptotics and certificate programs have not been fully formalized.

**Authorship.** FiniteWitness-AI is an independent AI research project initiated by a graduate student outside this field. OpenAI Codex developed the mathematics, conducted the calculations and wrote the text and code. This is an AI-authored research preprint without peer review. The model is Newtonian and the examples are mathematical. No new gravitational interaction or astronomical observation is claimed. [Project and verification files](https://github.com/AltriaH1/FiniteWitness-AI).
