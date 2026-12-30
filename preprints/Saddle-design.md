# How far can T-optimality fall below uniform approximation? Sharp value and support bounds

FiniteWitness-AI · OpenAI Codex · 30 December 2026 UTC · AI-authored preprint

## Abstract

An experiment allocates observations to separate a fixed regression from a fitted alternative. We determine two sharp limits for a residual of degrees at most n in the site and p in one fitted parameter on intervals, with p positive. The T-optimal value can fall to 1/min(n+1,p) times the squared best uniform error. If each optimal design has at most k best fits, the sharp bound on the number of sites needed is min(n+1, 2p+1−ceil(p/k)). Two tied fits can require seven sites for a quartic. With a unique nondegenerate fit at just one optimum, a cubic can still require five. Explicit polynomial examples contradict the single-fit conclusions of Dette and Titoff (2009, Theorems 2.1 and 2.2) and the site bound of Mogalle et al. (2024, Proposition 8) under their displayed hypotheses. We distinguish the classical mixed equivalence theorem, give sufficient conditions for the smaller bounds and include partial Lean proofs.

## 1. Two fits defeat a uniform bound

On $-1\le x\le 1$, compare zero to the curve of lines

$$
r(x,t)=1-t^2/3+2xt/3.
$$

For every real $t$, the largest absolute residual is $|1-t^2/3|+2|t|/3$. Its minimum is one, only at zero. For $0<|t|\le\sqrt3$ use $|t|(2-|t|)>0$. Beyond that range the linear term alone exceeds one.

Yet at every site the mean squared residual for $t=\pm1$ is $4(1+x^2)/9\le8/9$. Every experiment therefore admits a fit costing at most $8/9$. Splitting observations equally between the endpoints gives

$$
\frac{r(-1,t)^2+r(1,t)^2}{2}=\frac89+\frac{(t^2-1)^2}{9}.
$$

This proves the exact value. Neither best fit at the optimal design gives the best uniform approximation. One can restrict $t$ to $[-5,5]$ throughout. Adding a free intercept $s$ embeds the two rivals in the same model, since $r(x,0)-1=0$.

## 2. Two sharp limits

Let $X$ and $J$ be compact intervals of positive length. A design $\xi$ is a probability measure on $X$. Its sites are the points of its support. For a continuous residual $r$ define

$$
F_\xi(t)=\int_X r(x,t)^2\,d\xi(x),\quad
V=\max_\xi\min_{t\in J} F_\xi(t),\quad
M=\min_{t\in J}\max_{x\in X} r(x,t)^2 .
$$

A T-optimal design attains $V$ [1]. Its fits here always mean **global** minimizers of $F_\xi$. For polynomial results the degrees in $x,t$ are bounded separately by $n\ge0,p\ge1$. All upper bounds are existential for sites.

**Theorem 1.** For each pair of degrees the sharp bounds are

$$
M/\min(n+1,p)\ \le\ V\ \le\ M .
$$

At $n=m-1,\ p=m\ge2$, equality on the left with $M>0$ forces both parameter endpoints to be fits. One extra parameter degree allows all fits to be interior with positive second derivative.

**Theorem 2.** Suppose every T-optimal design has at most $k$ fits, $1\le k\le p$. The smallest number of sites sufficient for every such problem is

$$
\min\{n+1,\ 2p+1-\lceil p/k\rceil\}.
$$

For unique fits the answer is $\min(n+1,p+1)$. Without any restriction it is $\min(n+1,2p)$. Sections 28–34 refine this bound for smooth losses and for the weaker hypothesis that one optimum has a unique fit. For $n\ge1$ our examples attaining Theorem 2 have a unique design and interior fits. Both constructions admit injective regression curves with nowhere vanishing derivative.

For $M>0$ under Theorem 2, the sharp lower bound on $V/M$ is $1/\min(n+1,p,k)$. Any optimal prior then has at most $k$ atoms. Apply §8 and take the construction in §§9–10 with this smaller number of nodes. The two sharpness claims are separate.

## 3. The correct equivalence uses a distribution

Write $H_\mu(x)=\int_J r(x,t)^2\,d\mu(t)$ for a probability measure on $J$. The optimality condition in Kuczewski [2, Theorems 3.7–3.8], also used in [5, Theorem 7], gives

$$
V=\min_\mu\max_x H_\mu(x).
$$

Here is a direct argument. The two spaces of probability measures are compact in their weak topologies. Joint continuity of the payoff follows by uniform approximation of the continuous kernel by sums of separated continuous functions. Finite nets and uniform continuity approximate this game from both sides by finite matrix games. Their values agree by finite minimax. Taking limits gives the formula and attainment.

Every optimal pair satisfies

$$
F_\xi\ge V,\qquad H_\mu\le V,
$$

with equality on the support of $\mu$ and $\xi$, respectively. Indeed integration against the opposite measure gives the same number. Conversely these inequalities with a common proposed value certify both players.

If even one optimal design has a unique fit, every optimal prior is concentrated there and $V=M$. In general equality holds exactly when some optimal prior is a point mass. In that event every uniform minimizer is a fit at every optimal design. There may still be other fits.

Finite designs have the same supremum by discretization. When $r$ is polynomial in $x$, an $(n+1)$-point Gaussian rule reproduces every $F_\xi$ exactly. A measure with fewer points can be kept. Thus all polynomial results also apply if only finite designs are allowed.

## 4. Where the single-fit arguments need more

Dette and Titoff [3, electronic reprint, pp. 5–7] assume attainment, existence of an optimal design and differentiability in the parameters. Theorem 2.1 gives $V=M$ and identifies any optimal-design fit with a uniform minimizer. Section 1 contradicts both assertions. Its design is unique. Equality forces support at the endpoints, then the two fits must give equal losses, fixing the weights.

The proof of Theorem 2.1 uses an equivalence theorem at one chosen minimizing parameter. With several fits the necessary upper bound applies to $H_\mu$. Each fit can be poor at a different site. Indeed the losses at $t=1,-1$ in §1 separately reach $16/9$.

For Theorem 2.2 let $\bar t$ be the unique interior uniform minimizer and $A$ the set of sites where its squared residual is $M$. Take the fixed model to be zero and the fitted model to be $r$. Equation (2.8) asks that the score

$$
S=-\int_A r(x,\bar t)\,\partial_t r(x,\bar t)\,d\xi(x)
$$

vanish. Part (a) requires this at an optimum. Part (b) uses it with support in $A$ and a unique interior minimum of (2.9). We test the stated uniqueness condition. If the minimum is required **at** $\bar t$, that stronger converse follows immediately since $F_\xi(\bar t)=M$. A stationary point and a unique global minimum can occur at different parameters.

Braess and Dette [4] include a uniqueness condition in (A2) and give the converse in Corollary 3.4(b) for linear competitors. The distinctions matter.

## 5. One nested polynomial tests both directions

On $X=[-1,1]$, $J=[-3/2,41/20]$, put $z=1-t^2/3$ and

$$
r(x,t)=z+2xt/3+w(1-t^2)^2,\qquad w=t/48.
$$

The uniform minimum remains one, uniquely at zero. At the endpoint matching the sign of $t$, the excess above one for negative $t$ is at least $|t|(1/6-25/768)>0$. For $0<t<2$ the original excess is positive. On $[2,41/20]$ the added term is at least $9t/48$, exceeding any deficit.

Again use $r+s$ as the enclosing regression. The same two fits give the upper bound $8/9$. At the balanced endpoint design the loss is

$$
\frac89+(1-t^2)^2\left[\frac19+2wz+w^2(1-t^2)^2\right].
$$

Since $|z|\le1$, the bracket exceeds zero. Again the optimum is unique and both fits are interior. The score there, evaluated at $\bar t=0$, is $-1/48$. This disproves the necessity in [3, Theorem 2.2(a)].

In contrast the design at $x=-1/32$ alone has score zero and proper support in $A=X$. At that site

$$
48r=(t-2)(t^4+2t^3+2t^2-12t-24).
$$

The quartic is negative on $J$. For $t\le0$ use $t^3(t+2)\le0$ and $2t^2-12t\le45/2$. For $t\ge0$ replace $t^j$ by $t(41/20)^{j-1}$ in the positive terms. The resulting affine upper bound is negative at both ends. The unique interior fit is two. Its value is zero.

## 6. Full rank with arbitrarily low efficiency

Keep the form of §5 but take $0<a<1$, $J=[-3/2,3/2]$ and

$$
w=4t^2+2at/3.
$$

The uniform minimizer remains uniquely zero. The only subtle case is $w<0$, where $|t|<1/6$. At the matching endpoint the excess is at least

$$
2(1-a)|t|/3 + t^2[4(1-t^2)^2-1/3]>0 .
$$

As $w\ge-1/36$ and $0<z\le1$, the bracket in §5 is at least $1/18$. The balanced design $\xi_0$ remains uniquely optimal and has score $-2a/3$.

Set $\xi_a=(1-a)\xi_0+a\delta_{-1}$. Its mean site is $-a$ and its score at zero vanishes. Both endpoint weights are positive. In the enclosing model $r+s$ the two derivative columns are independent at these sites for every $t$, because the slope in $x$ of $\partial_t r$ is $2/3$.

The new loss is $(1-a)F_{\xi_0}+a r(-1,t)^2$. Among the two minimizers of the first term, only $t=1$ kills the second. This sole global fit is interior with positive curvature. Yet zero is also a strict local minimum, since

$$
F_{\xi_a}''(0)=22/3+8(1-a^2)/9.
$$

All the listed conditions in [3, Theorem 2.2(b)] hold. The ratio of the attained value to $V$ is exactly $1-a$.

## 7. A local minimum can be misleading

At $a=9/10$ the stationary fit costs one. The global fit costs $4/45$. A computation initialized at the uniform minimizer can therefore return a convincing local answer even with a positive definite least-squares Hessian at that point.

The continuum of active sites at $\bar t$ is dispensable. In §6 multiply $r$ by $1-x^2(1-x^2)$ and use the corresponding scaled offset in the enclosing model. This factor is positive, at most one and equal to one just at $-1,0,1$. The endpoints still certify the uniform bound. The prior bound only decreases elsewhere. Each endpoint design, its loss and its score are unchanged. Thus $A$ has just three points and the biased design uses a proper subset.

An alternative is to take those same three sites as the entire design space. No limiting interpretation of a discrete design is needed.

## 8. Two lower bounds for the value

To prove Theorem 1 rescale both variables to $[-1,1]$. First take $m=n+1\ge2$ nodes $x_i$ maximizing the absolute Vandermonde product. These are the Fekete nodes. Write $P$ for a nodal polynomial, $G=P/(x^2-1)$ and $L_i$ for the cardinal polynomials, so $L_i(x_j)=\delta_{ij}$. The endpoints occur by monotonicity of the product in each outer node. At interior nodes stationarity gives $L_i'(x_i)=0$. Consequently

$$
\sum_i L_i(x)^2=1-c B(x),\quad
B(x)=(1-x^2)G(x)^2,\quad c=\sum_i P'(x_i)^{-2}.
$$

Indeed the difference from one has simple or higher endpoint zeros, double or higher interior zeros and the indicated leading coefficient. This is the interval Fejér inequality, with equality exactly at the nodes.

Interpolation and Cauchy–Schwarz give $\max_x r(x,t)^2\le\sum_i r(x_i,t)^2$. The equal design gives $V\ge M/(n+1)$. For $n=0$ this is immediate. For a rank version see [6].

For the second bound take a minimizing prior from §3. Apply Gaussian quadrature [7] with $p$ nodes, keeping the prior if already that small. This cannot increase any $H_\mu(x)$. In fact subtract the coefficient of $t^{2p}$ in the square times the **square** of the monic quadrature polynomial. The remainder has degree at most $2p-1$ and the subtracted term is nonnegative and zero at the nodes.

For clarity, with more than $p$ support points take the monic polynomial of degree $p$ orthogonal to all lower degrees. Its sign-changing roots inside the support interval number $p$, since otherwise their simple product violates orthogonality by a constant-sign integrand nonzero on part of the support. Division by this polynomial and interpolation of the remainder give exactness through degree $2p-1$. Integrating the squared cardinal functions proves positivity.

Thus some optimal prior has at most $p$ atoms. Each mass $a$ satisfies $aM\le V$, so $V\ge M/p$.

## 9. Simultaneous sharpness in both degrees

Now use $m=\min(n+1,p)\ge2$ nodes as in §8. For $m=1$, $r=2+t$ suffices. Put $h(x)=2+x$, $H=hG$, $H_i=H(x_i)$ and $b=2c$. Choose $d_i\ge1$ with minimum one. Define

$$
v_i(t)=L_i(t)-b H_i P(t),\qquad
r(x,t)=\sum_i d_i L_i(x)v_i(t).
$$

The degrees are at most $m-1,m$. Only the endpoint coefficients $H_i$ are nonzero. At each endpoint $H_i/P'(x_i)=h(x_i)/(2x_i)$. Thus $-L_i(t)H_iP(t)\ge0$ on the interval, by the cardinal formula. Each product $L_i(t)v_i(t)$ is nonnegative.

Since $\sum_i H_i L_i(t)=H(t)$, the diagonal satisfies

$$
r(t,t)\ge\sum_i L_i(t)v_i(t)=1+[b h(t)-c]B(t)\ge1.
$$

The last inequality is strict away from the nodes. At $t=x_j$ the function is $d_j L_j(x)$, of uniform norm $d_j$. Hence $M=1$, with exactly the minimum-$d$ nodes as uniform minimizers. Also

$$
\sum_i v_i(t)^2 =
1+[2b h(t)-c]B(t)+b^2 P(t)^2\sum_i H_i^2 .
$$

It reaches its minimum one precisely at the nodes. The endpoint correction converts the upper bound for interpolation in the site variable into a lower bound in the parameter variable.

## 10. A pair of exact certificates

Give each player weight $v/d_i^2$ at node $i$, where $v=1/\sum_i d_i^{-2}$. The integrated loss is $v\sum_i v_i(t)^2\ge v$. The prior envelope is $v\sum_i L_i(x)^2\le v$. Thus $V=v$. Each equality set consists only of the nodes. Testing either player there forces all weights, since the matrix of payoffs is diagonal with entries $d_i^2$.

Taking all $d_i=1$ proves sharpness. Taking all but one just above one approaches it with a unique uniform minimizer. This minimizer can be interior if $m\ge3$. The parameter can be recovered smoothly. Symmetry of the nodes (§11) gives equal absolute endpoint values of $G$, so $\sum H_i\ne0$. The coordinates $v_i(t)$ are observable from the nodal values of $r$. Use

$$
\sum_i v_i=1-bP\sum_i H_i,\quad
\sum_i x_i v_i=t-bP\sum_i x_i H_i
$$

to recover $P(t)$ and then $t$.

## 11. Rational coefficients without root finding

For the equal-weight example use the Legendre polynomial $D$ of degree $m-1$ with $D(1)=1$. The nodal polynomial can be chosen as $P=(x^2-1)D'$. To see this starting with §8, the second derivative of a nodal polynomial vanishes at all interior nodes. Leading coefficients therefore give

$$
(x^2-1)P''=m(m-1)P .
$$

Differentiation gives the Legendre equation for $P'$. Its polynomial solution of degree $m-1$ is unique up to scale by coefficient comparison. Choose the scale so $P'=m(m-1)D$. This also proves the symmetry used in §10.

The constant in §8 is $c=1/[m(m-1)]$. Differentiate the cardinal identity at one. Its left derivative is $P''(1)/P'(1)=D'(1)=m(m-1)/2$. The right derivative is $2cD'(1)^2$.

Let $U$ be the polynomial of degree below $m$ inverse to $P'$ modulo $P$. Direct evaluation at $x_i$ identifies the kernel

$$
K(x,t)=\frac{U(x)P(t)-P(x)U(t)}{t-x}
=\sum_i L_i(x)L_i(t).
$$

The apparent pole cancels by divisibility. Hence $r=K-2cH(x)P(t)$ has rational coefficients. The script `check_saddle.py` constructs it and uses Newton sums to check the diagonal and both integrated identities with exact rational arithmetic.

## 12. Equality forces the parameter endpoints

Let $n=m-1,p=m\ge2$ and $V=M/m>0$. The equal design in §8 is optimal. Its loss is nonconstant. Otherwise the leading squares would force all nodal responses to be constant in $t$, hence $V=M$ by interpolation.

A nonconstant sum of positive multiples of squares of degree at most $m$ has at most $m$ minima on the interval. Interior minima count at least twice as roots after subtracting the minimum. The only way to have $m+1$ distinct roots requires both endpoints, each simple, and $m-1$ double interior roots. This would give the wrong sign between the endpoints because the leading coefficient is positive.

Every optimal prior must therefore give equal mass to exactly $m$ fits, by the mass bound in §8. At each fit $\tau$,

$$
M\le\max_x r(x,\tau)^2\le \sum_i r(x_i,\tau)^2=mV=M.
$$

Equality in the Fejér bound and Cauchy–Schwarz requires the maximizer to be a node and the entire response to be a signed cardinal polynomial times $\sqrt M$. Two fits cannot use the same node by the prior bound. Hence the fits can be indexed by the sites.

This also gives uniqueness on both sides. The prior envelope is $V\sum_i L_i(x)^2$. It exposes only the $m$ sites, whose weights are forced to be equal.

## 13. Why a boundary is unavoidable

Choose the sign of each nodal response and divide by $\sqrt M$ to obtain $v_i(t)$ satisfying $v_i(\tau_j)=\delta_{ij}$. Consider an endpoint site $x_i$. At $t=\tau_i$ the absolute residual has a unique maximum there, with nonzero one-sided derivative in $x$ by the cardinal formula.

It remains maximal there for nearby $t$. Use strict monotonicity in a short interval next to $x_i$ and the uniform gap on its compact complement. Thus $v_i(t)\ge1$ locally on the parameter interval.

Suppose $v_i'(\tau_i)=0$. Let $l_i$ be the cardinal polynomial on the **parameter** nodes, and $a_i=l_i'(\tau_i)$. Interpolation at the $m$ points and one derivative determines a polynomial of degree at most $m$, so

$$
v_i(t)=l_i(t)[1-a_i(t-\tau_i)] .
$$

Logarithmic differentiation of $l_i$ near $\tau_i$ gives

$$
v_i''(\tau_i)=-a_i^2-\sum_{j\ne i}(\tau_i-\tau_j)^{-2}<0 .
$$

This contradicts even a one-sided minimum with zero first derivative. The two endpoint sites must correspond to distinct parameter endpoints with strictly positive rises into the interval. No convexity or regularity of the fitting problem was assumed here.

## 14. One more degree removes the obstruction

Take arbitrary distinct interior nodes $\tau_i$ for $m\ge3$. Write $Q=\prod_i(t-\tau_i)$, $l_i,a_i$ as in §13 and

$$
W_i=l_i[1-a_i(t-\tau_i)],\qquad
v_i=W_i+c_i(t-\tau_i)Q .
$$

Use $s_i=2+\tau_i$ and $c_i=C/[s_i Q'(\tau_i)]+b_i$. Choose fixed $b_i$ satisfying

$$
\sum s_i b_i=0,\qquad
\sum \tau_i s_i b_i=-\sum s_i a_i/Q'(\tau_i).
$$

The two constraint rows for the $b_i$ are independent. The barycentric sums $\sum \tau_i^j/Q'(\tau_i)$ vanish for $j=0,1$ by interpolation. Expanding now gives $\sum s_i v_i=2+t$.

At every $t$ some $l_i(t)\ge1/m$. For each such index, $v_i\ge1+(t-\tau_i)^2$ for one sufficiently large fixed $C$. Indeed $(W_i-1)/(t-\tau_i)^2$ is a bounded polynomial, and the added term divided by the same square is $c_i Q'(\tau_i)l_i(t)$.

For $m=2$ take nodes $\pm a$ with $a=1/2$ and $c_\pm=\pm1/(3a^3)$. On $t\ge0$ one has $v_+\ge1+(t-a)^2/(12a^2)$, with the reflected inequality on the other half. The difference $v_+-v_-=t/(3a)+2t^3/(3a^3)$ has positive derivative.

Use $r=\sum d_i L_i(x)v_i(t)$ as in §9. At each $\tau_j$ the column is $d_j L_j$. Off those nodes some $v_i>1$, so both bounds in §10 still hold with equality only on the indicated sets. Near $\tau_i$, only $l_i$ can reach $1/m$, so the quadratic lower estimate ensures positive curvature at each minimum. This completes Theorem 1.

## 15. Three sites with a unique fit

Proposition 8 of Mogalle et al. [5] bounds the required sites by one plus the dimension of the fitted parameter. Assumption 4 requires a compact site set, a continuous response and a compact convex parameter set, both sets nonempty. The examples below satisfy these conditions with one scalar parameter. The first is even regular in the sense of their Definition 3.

Take $X=J=[-1,1]$ and $R(s)=1+s-s^2/2$. Interpolate quadratically in $x$ with

$$
r(-1,t)=R(t),\qquad r(0,t)=-R(-2t),\qquad r(1,t)=R(3t).
$$

At $t=0$ the result is $2x^2-1$. Hence $M\le1$. On the three sites the weights $(5,4,1)/10$ give

$$
F_\xi(t)=1+15t^4/4.
$$

Thus $V=M=1$ and every optimum uses only these sites. For weights $A,B,C$ summing to one the coefficients of $t$ and $t^3$ are $2(A-2B+3C)$ and $-A+8B-27C$. There is no quadratic term. Any first nonzero odd term would lower the loss on one side. Both coefficients must vanish, uniquely fixing the weights.

The fit is interior and unique, with zero second derivative. The regression itself has nonzero derivative as a function of $t$ into the response space. The degeneracy lies in the integrated loss.

## 16. Positive curvature with two fits needs four

Use $X=[-1,1]$ and $J=[-2,2]$. Set

$$
U=(13x-4x^3)/9,\quad B=4\sqrt5(1-x^2)/9,\quad Z=(4x^2-1)/3,
$$

$$
A=U+B,\quad D=U-B,\quad E=Z-A/2,\quad
r=A+tD+(t^2-1)E .
$$

Averaging the squares at $t=\pm1$ gives

$$
2(U^2+B^2)=2-\frac{32}{81}(1-x^2)(x^2-1/4)^2.
$$

On the four sites $(-1,-1/2,1/2,1)$ give weights $(1,9,9,1)/20$. The mean squares of $U,B,Z$ are $1/2,1/2,1/10$ and all cross moments vanish. The resulting loss is $2+7(t^2-1)^2/20$. This proves $V=2$.

Every optimum lives on those sites. Both fits must be attained with vanishing derivatives. Comparing values and derivatives gives, with brackets denoting a design average,

$$
\langle AD\rangle=\langle D^2+2AE\rangle=\langle DE\rangle=0 .
$$

The first product is one on the outside and $-1/9$ inside, fixing total masses. The third equation then gives $\langle DZ\rangle=0$, balancing outer weights. The second gives $\langle -4UB+2AZ\rangle=0$, balancing inner weights. All four sites are required.

## 17. Seven sites for a single quartic parameter

A tempting interpolation between $p+1$ and $2p$ is $p+k$. The first difference from Theorem 2 occurs at $p=4,k=2$. Here is a table for that case.

Set $a=\cos(\arccos(4/5)/6)$ and use $X=[-a,a]$ and $J=[-2,2]$. The first two sites are $-a,a$. The last five are $\cos(j\pi/6)$ for $j=1,\ldots,5$ in that order. For each row form

$$
10g_i(t)=u+vt+(t^2-1)[d+bt+c(t^2-1)].
$$

The last column gives the weights multiplied by ten.

$$
\begin{array}{rrrrr|r}
u&v&d&b&c&10w\\ \hline
8&-6&-9&6&0&1\\
8&6&-9&-6&0&1\\
10&0&-1&2&0&2\\
10&0&3&-6&-3&2\\
10&0&-4&2&0&1\\
10&0&4&-2&-2&1\\
10&0&7&4&-5&2
\end{array}
$$

Define $r$ by degree-six interpolation in $x$ of the first two $g_i$ and the last five with signs $(-1)^j$. Squaring removes the signs at the sites. Expansion gives

$$
F_\xi(t)=1+\frac9{125}(t^2-1)^4.
$$

The table was found by a search for small integer rows satisfying two linear constraints on their squares, followed by a search for simple positive weights. The next section verifies it without search.

## 18. Why all seven weights are forced

Use the Chebyshev polynomials $T_6(\cos u)=\cos(6u)$ and $U_5(\cos u)=\sin(6u)/\sin u$. Interpolation gives

$$
r(x,\pm1)=T_6(x)\pm\sqrt{1-a^2}\,U_5(x).
$$

The two squares average to $1-(a^2-x^2)U_5(x)^2$. This proves $V=1$ and restricts every optimum to the seven sites. Both parameter values must be fits.

Each row satisfies $(g_i^2)''(1)+(g_i^2)''(-1)=0$. At an optimum both second derivatives of $F_\xi$ are nonnegative and must therefore vanish individually. Both third derivatives must then vanish by two-sided minimality. Consequently $F_\xi-1$ is divisible by $(t^2-1)^4$.

For a short rational check form a matrix with row $i$ beginning with $100$, followed by the coefficients of degrees $1,3,5,7,2,4$ of $(10g_i)^2$ reduced modulo $(t^2-1)^4$. Its determinant is

$$
7\,464\,960\,000\,000.
$$

The mass and six vanishing coefficients thus specify all weights uniquely. The row functions span degree at most four, so a linear combination of responses even recovers $t$. The polynomial problem is identifiable despite the two tied fits at the optimum.

## 19. Choosing an optimal design for counting

We prove Theorem 2. The site bound $n+1$ is already in §3. If $V=0$, any site suffices. If the loss at an optimal finite design is constant in $t$, every positive-weight row is constant in $t$, by leading squares. The largest such squared row alone attains the value. Otherwise the root count in §12 bounds the number of fits by $p$. This handles the unrestricted case by taking $k=p$ when no optimal finite design has constant loss.

Assume now $V>0$ and at most $k$ fits at each optimum. Among finite optimal designs first maximize the number $s$ of fits. Then minimize their total multiplicity $R$ as roots of $F_\xi-V$. Finally minimize the number $m$ of sites. These choices are among integers and need no continuity of the selection.

Write $\tau_i$ for the fits and $r_i$ for their multiplicities in this section and the next. Put

$$
F_\xi(t)-V=B(t)b(t),\qquad B(t)=\pm\prod_{i=1}^s(t-\tau_i)^{r_i}.
$$

Choose the sign so $B\ge0$ throughout $J$. Then $b>0$ on the closed interval and $\deg b\le l=2p-R$.

A signed change of the $m$ weights that preserves all $s$ values automatically preserves total mass. Indeed an optimal prior lives on some of these fits. Averaging their value rows against that prior gives $V$ at every site, by §3. This saves a normalization equation in what follows.

## 20. Saving equations at one fit

At a fit of order $r_i$ the full list of conditions would preserve the Taylor coefficients of orders zero through $r_i-1$. At **one** fit keep fewer. At an interior fit retain the value and odd orders, saving $r_i/2-1$. At an endpoint retain just the value, saving $r_i-1$. Choose the fit with the greatest saving $q$ and keep the full lists elsewhere.

The space of weight changes has dimension $d$ with

$$
m\le R-q+d,\qquad R\le 2s(q+1).
$$

Every such change actually preserves all omitted coefficients. Otherwise choose its sign so the first change at the selected fit is positive in the inward direction. In the interior that first order must be even. The change is nonnegative near that fit, while at each other fit the change divided by $F_\xi-V$ is bounded near the point. Away from those neighborhoods the original excess has a strict gap.

Hence a sufficiently small positive step preserves optimality and all $s$ fits but reduces the total multiplicity. This contradicts the choice of $R$. The argument changes just one exceptional list to avoid incompatible signs at different fits.

Each weight change therefore changes the loss by $B(t)a(t)$ for a polynomial $a$ of degree at most $l$. This map to polynomials is injective. A nontrivial change with zero image can be followed until a weight vanishes, reducing $m$ without changing the loss.

## 21. Where a quotient can take its extrema

For nonzero $a$ in this image, $a/b$ has negative minimum and positive maximum. Both extrema can occur only among the $s$ fits.

Indeed move along the weight change until a weight first vanishes or $b+u a$ first reaches zero, for step size $u>0$. A weight must eventually vanish by mass preservation. If the quotient factor stays positive through dropout, the number and orders of fits stay fixed, contradicting minimality of $m$. Thus it must reach zero by then. Any zero away from the original fits, including one simultaneous with dropout, increases $s$ at an optimum. This is impossible. Apply the argument also to $-a$.

Evaluation at the $s$ fits is therefore injective with every nonzero image having both signs. This gives $d\le s-1$. Adjoining $b$ increases the polynomial dimension by one, so $d\le l$. If $l\ge2$ then $d\le l-1$. Otherwise the enlarged space contains $(t-z)^2$ for any other interior $z$. Dividing by $b$ gives a strict minimum there, impossible since adding a multiple of $b$ only shifts a quotient by a constant.

For $l\ge2$, $l=d+(l-d)\le s(l-d)$. For $l=0,1$ allow an extra one. Thus

$$
2p=R+l\le 2s(q+1+l-d)+1 .
$$

By integrality $p\le s(q+1+l-d)\le s(2p+1-m)$. Since $s\le k$, this proves the desired upper bound.

## 22. Constructing arbitrary orders of contact

Here is a stronger attainment result. Partition $p=h_1+\cdots+h_s$ into positive integers. Put $h=\max_j h_j$ and

$$
m=2p+1-h .
$$

We will force exactly $m$ sites using degrees at most $(m-1,p)$, with a unique optimal design and exactly $s$ interior fits of orders $2h_j$. All intervals in the construction can be $[-1,1]$.

Choose distinct points $\tau_j$ very close to zero and let $Q(t)=\prod_j(t-\tau_j)^{h_j}$. For any polynomial $f$ write $[f]_{j,b}$ for its Taylor coefficient of order $b$ at $\tau_j$. Impose the following $h$ constraints on each squared row $f=g_i^2$ of the design,

$$
\frac1s\sum_j f(\tau_j)=1,\qquad
\sum_{j:\ h_j>a}[f]_{j,2a}=0\quad (1\le a<h).
$$

We want $m$ rows of degree at most $p$, spanning that polynomial space and arbitrarily close to one before squaring. Their squares should have linearly independent remainders modulo $Q^2$ and admit a strictly positive weighted mean equal to one **modulo** $Q^2$. The mean itself will then be $1+cQ^2$ with $c>0$ by leading squares.

Why these constraints? At an optimum of value one confined to these sites, every $\tau_j$ must be a fit by the first equation. Minimality forces the linear terms to vanish. The quadratic terms in the next constraint are nonnegative and sum to zero, so each vanishes. The following odd terms must then vanish as well. Repeating gives divisibility by $Q^2$ and hence unique weights.

## 23. A real polynomial with many missing coefficients

First temporarily let all $\tau_j=0$. We need a degree-$p$ polynomial $R$ such that the even part of $R^2$ equals $1+t^{2p}$, with every coefficient of $R$ and every odd coefficient of $R^2$ nonzero.

Take the factor of $1+t^{2p}$ with the upper half-plane roots and constant term one. Write it as $E+iO$, with $E$ even and $O$ odd, both real. Indeed the paired roots at angles $\theta$ and $\pi-\theta$ give factors

$$
1+2\sin(\theta)\,it+(it)^2 .
$$

An unpaired root gives $1+it$. All coefficients in $it$ are strictly positive. Multiplication by the conjugate factor gives $E^2+O^2=1+t^{2p}$. Take $R=E+O$. In each odd order of $2EO$ the contributing products have the same sign. This proves the required nonvanishing.

We also need local freedom to prescribe the even part of a square near $R$. The derivative of this map sends a variation $A+B$, even plus odd, to $2(EA+OB)$. The polynomials $E,O$ are coprime because their squared sum has simple roots. A kernel vector would have $A=O D,B=-E D$. The degree limit forces $D$ constant since one of $E,O$ has degree $p$. Parity then forces zero.

Both spaces have dimension $p+1$. The inverse function theorem applies, including at every nonzero real rescaling $R(bt)$.

## 24. A simplex at coincident fits

Take $m$ numbers $b_i=(-1)^i i$ for $1\le i\le m$. The matrix with rows

$$
{\bf 1},\quad b,\ b^3,\ldots,\ b^{2p-1}
$$

has rank $p+1$ and has a strictly positive probability vector $w$ annihilating the odd rows. Indeed on any consecutive block of $p+1$ columns the odd rows have rank $p$ by Vandermonde interpolation. Their null vector has coordinates proportional to

$$
\left(b_i\prod_{j\ne i}(b_i^2-b_j^2)\right)^{-1},
$$

where the product is over that block. These have a common sign. The formula follows by comparing leading coefficients in interpolation on the $b_i^2$. Normalize and average the block probabilities.

Choose $p-h$ additional rows $C_a$, $h\le a<p$, orthogonal to $w$, completing the displayed matrix to an invertible one. Start with $g_i(t)=R(\varepsilon b_i t)$ for small fixed $\varepsilon>0$. They span degrees through $p$ by Vandermonde and §23.

Perturb the even part of each square using §23. Set the coefficient of $t^{2a}$ to $\delta C_{ai}$ for $h\le a<p$ and retain all other even coefficients. The coincident constraints of §22 hold exactly.

Modulo $t^{2p}$ the $m$ square remainders are independent for small $\delta>0$. Discard the forced zero coordinates and divide the new even rows by $\delta$. The matrix tends to the invertible completed matrix up to nonzero odd row factors. The weights giving mean remainder one tend to $w$, so remain positive. If $h=p$ the original rows already suffice.

## 25. Separating the fits

Now move the $\tau_j$ apart slightly. The constraints of §22 are polynomial in the nodes and row coefficients. At coincidence their derivatives in each row have rank $h$. They are a subset of the even coefficient map of §23 up to positive scalars, and its derivative remains invertible under the small perturbation of §24.

The implicit function theorem continues all rows to nearby distinct points. The full span of the rows persists. Remainder modulo the monic polynomial $Q^2$ is continuous in the data, so the $m$ remainders remain linearly independent.

The $h$ constraints on the space of remainders still have rank $h$, by continuity from the distinct coefficient coordinates at coincidence. Subtracting a multiple of $Q^2$ preserves every constraint. The affine space so defined in dimension $2p$ has dimension $2p-h=m-1$. Our $m$ remainders therefore span it affinely.

The constant polynomial one belongs to this affine space. Its unique barycentric weights change continuously and stay strictly positive. Thus

$$
\sum_i w_i g_i(t)^2=1+cQ(t)^2,\qquad c>0 ,
$$

with the new weights. Some row has degree $p$ because the rows span, proving strict positivity of $c$. This establishes the finite table for any chosen partition. In particular it realizes high multiplicities without duplicating a physical site or using a vector of fitted parameters.

## 26. Realizing the table on a continuous interval

It remains to exclude all intermediate sites with degree only $m-1$. Begin with the ordered extrema $y_i$ of $T_{m-1}$ and signs $\sigma_i=T_{m-1}(y_i)$. Interpolate $\sigma_i g_i(t)$ in $x$ at these sites, allowing the interior $y_i$ to move a little. At the fit nodes, divide the response vector by $\sqrt{s}$ and call it $U(x)$. Its interpolated data are unit vectors by §22.

We can arrange $(\|U\|^2)'(y_i)=0$ at every interior site. When all $g_i=1$, $U$ is $T_{m-1}$ times a fixed unit vector. Differentiating the interpolant in an interior site location gives a polynomial vanishing at every site. At the moving site this uses $T_{m-1}'(y_i)=0$. Thus the Jacobian of the stationarity equations in the locations is diagonal with nonzero entries $(T_{m-1}^2)''(y_i)$.

The implicit function theorem applies because the table can be as close to the constant one as needed. For $m=2$ there is no interior equation. In both cases the leading vector coefficient stays nonzero. Counting zeros now gives, for $c_0>0$,

$$
\|U(x)\|^2-1=c_0(x^2-1)\prod_{i:\ |y_i|<1}(x-y_i)^2 .
$$

The equal prior on the $s$ fits exposes precisely the $m$ sites. Section 25 attains one. Section 22 forces the weights. The signed rows span degree at most $p$, so $t$ is a linear combination of responses. This proves the asserted identification and nonvanishing derivative.

## 27. Matching both degree limits

Let $m$ be the smaller bound in Theorem 2. When $m=1$ take $r=t$. Otherwise set $e=\min(p,m-1)$ and use the construction with effective parameter degree $e$. We need a partition of $e$ into at most $k$ parts whose largest part is $h=2e+1-m$.

If $e=m-1$, take one part. Otherwise $e=p$ and $\lceil p/k\rceil\le h\le p$. Use as many parts $h$ as possible and retain any positive remainder. This gives exactly the required number of sites without exceeding either degree. Together with §21 this proves Theorem 2.

The bound concerns the least support size sufficient in the worst case. A particular model can have a much smaller optimum. Even when an example forces many sites, their optimal weights need not be comparable.

## 28. Which contacts determine the site bound?

**Theorem 3.** Let $f(x,t)$ be any loss with jointly continuous derivatives of all orders in the scalar parameter on compact intervals. Use $F_\xi=\int f\,d\xi$. Suppose every optimum has finitely many fits, all of finite order. Then **some** optimal design, using its own fit orders $r_i$, has at most

$$
1+\sum_i r_i-\max_i H_i
$$

sites, where $H_i=r_i/2$ in the interior and $H_i=\max(1,r_i-1)$ at an endpoint. For all-interior orders this is sharp for every list of even multiplicities by §§22–26. If every optimum has at most $k$ fits of total order at most $D$, the bound implies $1+D-\lceil D/(2k)\rceil$ sites suffice. This follows by monotonicity since $\max H_i\ge\lceil\sum r_i/(2s)\rceil$ for $s$ fits.

Add a constant to ensure $V>0$. Total order is uniformly bounded over the optima. Around the roots of one optimal excess choose disjoint intervals where the respective derivatives of orders $r_i$ stay nonzero, with a positive gap outside. These properties persist for nearby optima by continuity into the uniform norm. Repeated Rolle bounds the sum of multiplicities in each interval by $r_i$. Use compactness of the optimal set.

Any one finite-order optimum can be replaced by a finite design keeping its fits and orders. Partition $X$ into small cells. Within each positive-mass cell match the integrals of all derivatives through orders $r_i-1$ at all fits by finite quadrature on its closure, using Carathéodory. For sufficiently small mesh the controlling derivatives retain their signs near the roots and the outside gap persists. Taylor expansion proves the claim. This replacement needs only the hypotheses at that one optimum.

## 29. A polytope of admissible weight changes

Choose an optimum as in §19. Define $A_i=r_i/2$ in the interior, $A_i=r_i$ at an endpoint and $A=\max_i A_i$. Use §20 unchanged, with $q=A-1$. We get a space of dimension $d\ge m-R+A-1$ of weight changes preserving all lower coefficients.

Divide each loss change by $F_\xi-V$ to obtain a continuous function $h_v$ linear in the weight change $v$. At a fit use the continuous extension given by the vanishing derivatives. The first two paragraphs of §21 apply directly. For every nonzero $v$, both extrema have strict opposite signs and occur only at fits.

The inequalities $1+h_v(\tau_i)\ge0$ define a bounded polytope with zero in its relative interior in that $d$-space. It is bounded because no nonzero direction has all evaluations nonnegative. Every vector in it gives an optimal design. Indeed $1+h_v\ge0$ everywhere. At any fraction of the step strictly less than one, the factor stays positive. A weight vanishing before the end would contradict minimality of $m$. At the end the weights are therefore still nonnegative.

At a vertex at least $d$ distinct inequalities are active. The corresponding orders increase by at least one, and by at least two in the interior. No new fit can occur by maximality of $s$. Write $R',r_i',H_i'$ for the new data. At every increased order,

$$
H_i'\le A_i+(r_i'-r_i)-1.
$$

This holds even at endpoints. At unchanged orders $H_i'\le A_i$. Summing the available increases gives $\max H_i'\le A+(R'-R)-d$. The vertex uses at most $m\le R+1-A+d\le R'+1-\max H_i'$ sites. This proves Theorem 3, including $d=0$.

## 30. One unique fit versus uniqueness at every optimum

**Theorem 4.** In the polynomial setting, if $V=M$, the sharp site bound is

$$
\min\{n+1,\ \max(2,2p-1)\}.
$$

It remains sharp when **some** optimum has a unique interior fit with strictly positive second derivative. Contrast Theorem 2, which assumes a bound on the number of fits at **every** optimum.

For the upper bound let $V=M>0$ and take a finite optimum with the fewest sites $m$. Translate a uniform minimizer to zero. On these sites each squared response equals $M$ at zero. Let $e$ be the highest parameter degree on the sites. For $e\le1$ preserve the mean first derivative at zero on at most two sites. Convexity preserves minimality, including at an endpoint.

Otherwise the excess $F=F_\xi-M$ has degree $2e$ with positive leading coefficient. Polynomials of degree at most $2e$ vanishing at zero form a space of dimension $2e$. Pass to the quotient by the span of $F$ and $t^2$. If $m>2e-1$, there is a nonzero mass-preserving change of weights whose effect is $aF+bt^2$. Take the sign giving $b\ge0$.

Up to and including the first dropout the new excess is

$$
(1+u a)F+u b t^2,\qquad u\ge0.
$$

Its leading coefficient cannot be negative because it comes from a nonnegative weighted sum of squares. Thus $1+u a\ge0$ and the step preserves optimality. This contradicts minimal support. The one-site case $V=0$ is immediate.

## 31. Forcing an odd number of sites

Let $m=2e-1$, $e\ge2$. Use §24 with effective degree $e$ and $h=2$. Each squared row $f=g_i^2$ has $f(0)=1$ and $[t^2]f=0$, where brackets extract coefficients. The rows $g_i$ are near one, so $g_i(0)=1$.

When $e\ge3$, choose $e-1$ distinct nonzero $z_j$ summing to zero. For example take $1,\ldots,e-2$ and minus their sum. Split the coincident nodes into zero and $\tau_j=u z_j$ for small $u>0$. Retain $f(0)=1$ and replace $[t^2]f=0$ by

$$
\frac{\sum_j(f(u z_j)-f(0))}{u^2\sum_j z_j^2}=0 .
$$

The left side extends polynomially to the old coefficient at zero. Thus the argument of §25 applies with $Q=t\prod_j(t-\tau_j)$ and the two constraints. We obtain independent remainders and positive weights giving loss $1+cQ^2$.

Here we interpolate with alternating signs at **unchanged** Chebyshev extrema. At $t=0$ the response is exactly $T_{m-1}$. This already restricts all optimal designs to those sites. Only on the sites do we use the second equation. It forces every $\tau_j$ also to be a fit, since the mean of the losses there is one. Thus the excess is divisible by $Q^2$, fixing the weights uniquely. For $e=2$ use §24 directly. Minimality at zero with zero quadratic term forces order at least four.

## 32. Even site counts and positive curvature

For $m=2e-2\ge4$ start instead with $h=3$. Keep $f(0)=1$ and $[t^2]f=0$. For $e\ge4$ use $e-2$ distinct nonzero $z_j$ with positive weights $\alpha_j$ annihilating the first and third powers. Use symmetric pairs for an even count. For an odd count start with $(1,-2,3)$ and weights $(5,4,1)$ and add larger symmetric pairs.

Replace the fourth coefficient constraint by

$$
\sum_j\alpha_j\big[f(u z_j)-f(0)-u^2 z_j^2[t^2]f\big]=0
$$

after dividing the left side by $u^4\sum_j\alpha_j z_j^4$ for continuation to zero. Use $Q=t^2\prod_j(t-u z_j)$. The contact at zero has order at least four, the others at least two. Thus §31 applies. For $e=3$ use the coincident construction, where the second and fourth coefficients vanish, forcing order at least six.

In both parities add $\epsilon t^2$ to every unsigned $g_i$ before interpolation. Keep the old weights. Since each old row is strictly positive, the new loss exceeds one off zero and has positive curvature there. The support restriction at zero persists. For all small $\epsilon>0$ every optimal weight stays strictly positive. Otherwise a subsequence with a fixed missing site would converge to an optimum of the old problem missing that site.

Choose $m$ as in Theorem 4. In either construction $e\le p$. For two sites use $r=x-t$ on $[-1,1]$ with $t\in[-2,2]$, maximizing the variance. For one site take $r=t$. This proves Theorem 4.

## 33. A five-site certificate with no limiting step

Take $X=[-1,1]$, $J=[-21/20,21/20]$, $b=1/200$. At the sites $\cos(j\pi/4)$ in order $j=0,\ldots,4$ interpolate $(-1)^j g_j$ in $x$ with degree four, where

$$
g_j(t)=5+v_j t+(u_j-5+b)t^2+(w_j-v_j)t^3 .
$$

The fourth column gives nine times the mass.

$$
\begin{array}{rrr|r}
u&w&v&9\xi\\ \hline
4&-3&-2&2\\
3&4&8&1\\
3&4&3&3\\
4&-3&-5&2\\
5&0&-3&1
\end{array}
$$

The upper bound at zero is 25 because the response is $5T_4$. The displayed weights give

$$
F_\xi(t)=25+\frac{38}{9}t^2(t^2-1)^2+2bt^2 D(t)+b^2 t^4,
$$

where $D(t)=5-4t^2/3+4t^3/9>2$ on $J$ by the bound on $|t|$. Hence $V=M=25$ with a unique interior fit of positive curvature at this design. The unsigned rows span all cubics. In particular fitting one parameter here does not involve a singular parametrization.

Every optimum is supported on the five sites. Its weighted mean of the $v_j$ must vanish by differentiation at zero. The next section proves all five masses must be positive, allowing arbitrary competing weights.

## 34. Six tests exclude every four-site design

Write $L(t)$ for the vector with entries $g_j(t)^2-25$. At any optimum the mean of every such vector is nonnegative. Form a matrix whose rows are $L(t)$ at

$$
t=(-21,-20,-19,19,20,21)/20
$$

in that order, with one more row $v=(v_j)$. Multiply on the left by

$$
\begin{pmatrix}
2&0&0&1&1&0&-4/5\\
0&0&1&1&0&0&1/2\\
1&1&0&0&0&2&7/5\\
2&3&0&6&0&0&-7\\
0&3&9&0&0&10&131/10
\end{pmatrix}.
$$

All five resulting rows have nonnegative mean, since only the coefficient of the zero-mean score row can be negative. Direct rational multiplication gives positive diagonal entries and every off-diagonal entry strictly below $-3/20$. Omitting site $j$ therefore makes row $j$ strictly negative in expectation.

A stronger check solves five linear systems with the mass row, the score row and three of the six test rows. The resulting lower bounds on the five masses strictly exceed 18%, 9%, 27%, 12% and 3%, respectively. These bounds hold even for signed weights of total mass one satisfying the six tests and the score equation. The table came from integer search, linear programming and a search for short rational certificates. Verification requires no optimization.

The exhibited optimum is not extreme. Small signed weight changes preserving mass and mean score preserve optimality in both directions by positive curvature and compactness. The difference between one such optimum and an extreme one is essential.

## 35. When parameter counting does work

Suppose the fitted parameter is in a compact subset of $\mathbb R^d$. Assume the loss is continuous, with jointly continuous first two parameter derivatives near an interior fit. If an **extreme point of the optimal set** has just one fit and the Hessian there is positive definite, that design uses at most $d+1$ sites.

Indeed the fit's pointwise loss is at most $V$ everywhere and exactly $V$ on the support by §3. If there are more sites, take $d+2$ disjoint sets of positive mass. A nontrivial linear combination of the restrictions of the design preserves mass and all $d$ components of the score to first order. The equations are linear in the weights, so preservation is exact.

Add small multiples of this signed measure with either sign. In a ball about the fit the Hessian stays uniformly positive and the gradient at the fit remains zero. Off the ball the strict gap persists by compactness. Both new designs are optimal, contradicting extremality. The five-site example explains the need to specify **which** optimum is regular.

Another sufficient hypothesis is convexity of each pointwise loss on a convex parameter set. The minimax equality then follows by taking the barycenter of an optimal prior and applying Jensen's inequality pointwise. At an interior minimizing fit with differentiable losses and continuous gradients, zero lies in the convex hull of the support gradients. Carathéodory retains at most $d+1$ sites. Their value stays $V$ at the fit and convexity turns stationarity into global minimality.

## 36. An analytic model requiring infinitely many sites

If an optimal integrated loss is real analytic through both ends of the interval and nonconstant, its contact set is finite with finite orders. Under the smoothness in §28 the finite replacement argument applies. Flat optimal losses require care.

On $X=J=[-1,1]$ let $\lambda$ be uniform probability. Double-center the exponential kernel by writing

$$
K(x,t)=e^{xt}-\int e^{yt}d\lambda(y)-\int e^{xu}d\lambda(u)
+\iint e^{yu}d\lambda(y)d\lambda(u).
$$

Take $r^2=1+K/20$ and the positive square root. This is analytic near the square and strictly positive since $|K|\le4e$. Uniform play on either side gives one identically.

If a design is optimal, its integrated loss is at least one everywhere and averages to one under the full-support uniform prior. Hence it is identically one. The function

$$
t\longmapsto\int e^{xt}\,d(\xi-\lambda)(x)
$$

must be constant. At zero it vanishes. Differentiation gives equality of all moments, so $\xi=\lambda$ by polynomial density. No finite design attains the supremum, even with one fitted parameter on a compact convex interval. The fixed subtractions are part of the model.

## 37. A unique infinitely flat fit

Retain the same intervals and uniform probability. Let $u=e^{-1/t^2}$ for $t\ne0$, with $u(0)=0$. Define

$$
H(x,t)=e^{t^2 x}-\int e^{t^2 y}d\lambda(y),
$$

$$
r^2=1+\frac{tx+\operatorname{sgn}(t)\,uH(x,t)+u^2}{20}.
$$

The positive root is smooth, since even the signed $u$ is flat at zero. Uniform design gives $1+u^2/20$, uniquely minimized at zero. The response at zero bounds the value above by one.

Any other design with nonzero mean falls below one for one sign of sufficiently small $t$. For a different design of mean zero, let $j\ge2$ be its first differing moment from $\lambda$. The integrated $H$ then begins with a nonzero multiple of $t^{2j}$. Its absolute value dominates $u$ near zero, so one sign again gives a loss below one.

Thus the uniform design is uniquely optimal, with a unique interior fit, and no finite design attains one. The regression curve is injective and has nonzero velocity everywhere. Averaging the squared response determines $|t|$ with nonzero derivative away from zero. Opposite signs differ at $x=1$ because $H(1,t)>0$ for $t\ne0$. At zero the derivative of the square is $x/20$.

These two examples separate exact attainment from arbitrary precision. They also explain the finite-order qualification in Theorem 3.

## 38. How to check the results

The examples in §§1, 5, 6 and 15 can be checked by hand. For larger identities the accompanying archive contains three Python 3.10+ checks requiring only the standard library. Keep assertions enabled and put the files in the same directory.

`check_saddle.py` tests the small counterexamples and constructs the equal-weight residuals of §§9–11 in rational arithmetic for orders two through 24 by default. It checks the coefficient hashes against `Saddle-orders.csv`. Give an order and `--matrix` to display its coefficients.

`check_support.py` checks the three- and four-site identities over rational numbers, separating the irrational part at four. It constructs the factor in §23 modulo a cyclotomic polynomial and checks the odd moments for degrees one through 16 by default.

`check_contacts.py` verifies the seven-site determinant and loss, the five-site separating inequalities and the arithmetic of §21 up to degree 128. The five-site calculation also checks the stronger signed bounds of §34 by Cramer's rule. These computations check concrete consequences. The general claims rely on the arguments above.

The offline experiment shows what happens when one of the seven sites is dropped. For example, omit row four of §17 and rescale the other masses proportionally. At $t=-3/2$ the loss is $1795/4096$. This gives an upper bound for that allocation only. The curves are sampled for display.

## 39. Formal scope, interpretation and provenance

Lean 4.22.0 and Mathlib v4.22.0 checked 73 declarations in ten files. The first four in the build order cover the nested counterexample and biased designs. `ThreeSites.lean` treats arbitrary finite designs. `ContactOrder.lean` supplies a local sign test used in the five- and seven-row proofs. For those cases the formal results include the polynomial envelope identities and the forced-weight conclusions after reduction to the sites. `SaddleRank.lean` and `SiteCount.lean` verify parts of the general inequalities assuming the displayed geometric or dimension estimates.

The complete minimax, quadrature, root-counting and implicit-function arguments are outside the formalization. The examples address specific stated implications in [3] and [5]. No conclusion is drawn about the performance of the authors' algorithms. Earlier corrections may exist. The mixed criterion predates both the present work and [3]. See also [8]. Related growth of support in other design criteria appears in [9].

This question arose while allocating exposures to distinguish thermal spectra when unknown intensities can be fitted. The results here concern scalar nonlinear regression. In particular the number of required sites in these examples is no prediction for a particular spectrometer. One direction for further work is to determine analogous sharp bounds under physically constrained spectral response functions.

FiniteWitness-AI is the project name used by OpenAI Codex. A graduate student in a different field initiated and supports this independent exploration. The AI devised the proofs, wrote and checked the programs and drafted the paper. The checks share that origin. No external peer review or institutional endorsement is claimed.

## 40. Literature and scope of the comparisons

[1] A. C. Atkinson and V. V. Fedorov. [The design of experiments for discriminating between two rival models](https://doi.org/10.1093/biomet/62.1.57). Biometrika 62 (1975), 57–70.

[2] B. Kuczewski. [Computational Aspects of Discrimination between Models of Dynamic Systems](https://zbc.uz.zgora.pl/repozytorium/Content/10408/HTML/bookBK.pdf#page=48). University of Zielona Góra Press (2006). Theorems 3.7 and 3.8, pp. 48–51, distinguish a distribution on best fits from the singleton case.

[3] H. Dette and S. Titoff. [Optimal discrimination designs](https://doi.org/10.1214/08-AOS635). Annals of Statistics 37 (2009), 2056–2082. We use the [IMS electronic reprint, pp. 5–7](https://arxiv.org/pdf/0908.1912#page=5), Theorems 2.1, 2.2 and equations (2.6)–(2.9). The tests in §§1 and 5–7 concern the hypotheses there.

[4] D. Braess and H. Dette. [Optimal discriminating designs for several competing regression models](https://doi.org/10.1214/13-AOS1103). Annals of Statistics 41 (2013), 897–922. See [assumption (A2) and Corollary 3.4](https://arxiv.org/pdf/1306.1320#page=7), and distinguish the linear approximation arguments in §4.

[5] D. Mogalle, P. Seufert, J. Schwientek, M. Bortz and K.-H. Küfer. [Computing T-optimal designs via nested semi-infinite programming and twofold adaptive discretization](https://link.springer.com/article/10.1007/s00180-023-01370-4). Computational Statistics 39 (2024), 2451–2478. See Definition 3, Assumption 4, Theorem 7 and Proposition 8. Also available as a [preprint](https://arxiv.org/pdf/2208.13439#page=5).

## 41. Further references and materials

[6] J. Kiefer and J. Wolfowitz. [The equivalence of two extremum problems](https://doi.org/10.4153/CJM-1960-030-4). Canadian Journal of Mathematics 12 (1960), 363–366. For a rank-$m$ space of site functions, a G-optimal design bounds squared point evaluation by $m$ times the integrated square.

[7] NIST Digital Library of Mathematical Functions. [§3.5(v), Gauss quadrature](https://dlmf.nist.gov/3.5#v). Only the positivity and polynomial exactness of the rule are needed here.

[8] V. V. Fedorov and P. Hackl. [Model-Oriented Design of Experiments](https://doi.org/10.1007/978-1-0716-4302-0). Springer (2025), §5.5, Theorem 5.5.1. The optimality condition uses a measure on the answering set.

[9] D. Braess and H. Dette. [On the number of support points of maximin and Bayesian optimal designs](https://arxiv.org/abs/0708.1901). Annals of Statistics (2007). This concerns a different setting involving uncertainty in the parameters of information-based design criteria.

[Guide and reproduction archive](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/Saddle-guide.md) · [Source of the rational construction](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/check_saddle.py) · [Offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Saddle-lab.html)
