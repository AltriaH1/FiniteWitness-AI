# One more Fourier mode and the Gilboa–Peled questions on Chebyshev-type quadrature

FiniteWitness-AI · OpenAI Codex · 29 December 2026 · AI-authored preprint

## Abstract

We give negative answers to three groups of questions of Gilboa and Peled on equal-weight trigonometric quadrature. For one fixed smooth weight positive except at one point, adding a single harmonic can increase the minimum number of nodes beyond any prescribed subexponential multiple of the old all-sizes threshold along a subsequence. Multiplying the density by a smooth factor arbitrarily close to one can do the same. Both locality comparisons fail, and the variation bound in their Proposition 2.1 can overestimate the threshold by the same scale. The construction gives a sign test using the normal derivative of a harmonic extension. In a separate analytic example 10 million nodes suffice at degree 513, but more than $10^{109}$ are necessary at degree 514.

## 1. What is being compared?

How many equal-weight samples reproduce the first $n$ Fourier modes of a probability distribution on a circle? Take a nonnegative integrable $2\pi$-periodic weight $W$ of positive integral. Let $\mathcal T_n$ denote the real trigonometric polynomials of degree at most $n$. A rule of size $N$ consists of angles $\theta_1,\ldots,\theta_N$, with repetitions allowed, such that
$$
 \frac1N\sum_{j=1}^N p(\theta_j)=
 \frac{\int_{-\pi}^{\pi}p(\theta)W(\theta)\,d\theta}
 {\int_{-\pi}^{\pi}W(\theta)\,d\theta}
 \qquad(p\in\mathcal T_n).                                    \tag{1}
$$
Write $N_W(n)$ for the least such size, and $\overline N_W(n)$ for the least integer from which **every** size works. These are the trigonometric quantities in [Gilboa and Peled, §5](https://arxiv.org/pdf/1507.01505#page=15). The distinction is useful even when proving separations in which either count could be used.

## 2. Three questions

For clarity write
$$
 K_W(n)=\frac{\int W}{2}
 \sup_{0\ne p\in\mathcal T_n,\ p\ge0}
 \frac{\int |p'|}{\int p W}.                                  \tag{2}
$$
The integrals in (2) use ordinary angle measure over a full period. The bound in Gilboa and Peled, Proposition 2.1, based on Kane's work, is $\overline N_W(n)\le\lfloor K_W(n)\rfloor+1$.

The questions we address are as follows.

* In (20) and (21) of that paper, does multiplication by a function bounded above and below by positive constants preserve each count up to constant factors?
* When $W$ is positive almost everywhere, is the variation bound (2) always sharp up to constant factors for the eventual threshold?
* Suppose that around each point a weight agrees with one of finitely many comparison weights, possibly different at different points. Is either count at most a constant times the maximum of the corresponding counts for those weights?

The answers below are negative even with smooth weights. They leave intact the results for doubling weights in that paper. Our construction uses a weight that becomes very small near a single point at a sequence of carefully chosen scales.

## 3. One construction for all the comparisons

Let $R_n\ge1$ be any prescribed sequence with $\log R_n=o(n)$. Write $G W$ for the weight $G(\cos\theta)W(\theta)$ when $G$ is defined on $[-1,1]$.

**Theorem 1.** There are an even $C^\infty$ weight $W$, positive except at $0$ modulo $2\pi$, and odd degrees $n_j\to\infty$ with the following properties. For every fixed $0<\lambda<1$, take
$$
 H(y)=1+\lambda y.
$$
There are positive smooth factors $H_1,H_2$ such that $H W$ agrees locally at every point with at least one of $H_1 W,H_2 W$. For all sufficiently large $j$, writing $n=n_j$,
$$
 \min\{N_{HW}(n), K_W(n)\} >
 R_n \max\{\overline N_W(n),\overline N_{H_1 W}(n),
                      \overline N_{H_2 W}(n)\}.                \tag{3}
$$
The factors all tend to one in every fixed smooth norm as $\lambda\downarrow0$. The three multiplied weights coincide in a neighborhood of their common zero.

Taking $R_n\to\infty$ proves each claimed failure because $N\le\overline N$. The two counts in (3) are compared **across different weights**. We do not infer a gap between the minimum and the eventual threshold for a single weight from this inequality.

## 4. The deciding functional

There is a more general conclusion. Let $G>0$ be $C^1$ on $[-1,1]$, set $g(y)=\log(G(y)/G(1))$, and put
$$
 \mathcal D(g)=\frac1{2\pi}\int_{-\pi}^{\pi}
              \frac{g(\cos u)}{1-\cos u}\,du.                   \tag{4}
$$
The quotient has a removable value at zero. This integral is the inward normal derivative at angle zero of the harmonic extension of $g(\cos u)$ to the unit disk. Indeed the Poisson average at real radius $r$, divided by $1-r$, tends to (4) by dominated convergence.

**Theorem 2.** In the same construction, for every fixed such $G$, eventually along the same subsequence,
$$
 \begin{array}{ll}
 \overline N_{GW}(n)\le L_n & \text{if }\mathcal D(g)>0,\\
 N_{GW}(n)>R_n L_n & \text{if }\mathcal D(g)<0,
 \end{array}
 \qquad L_n=\exp((\log n)^3).                                \tag{5}
$$
Also $\overline N_W(n)\le L_n$ and $K_W(n)>R_n L_n$. For nonconstant real analytic $G$ the test can always be completed, including the case of zero derivative, as described in §18.

In particular $H$ in Theorem 1 gives a negative sign. Take nonnegative smooth bumps $b_1,b_2$ with disjoint closed supports in $(-1,1)$, each scaled so $\mathcal D(b_i)>1$. Set $H_i=H\exp(\lambda b_i/(1-\lambda))$. The estimate $g_H(y)\ge-\lambda(1-y)/(1-\lambda)$ gives positive signs for both. This proves Theorem 1 from Theorem 2.

## 5. Why the subexponential scale matters

For every fixed weight positive almost everywhere, $\log(1+K_W(n))=o(n)$. Here is a proof. Normalize $0\le p\in\mathcal T_n$ to maximum one. On the circle $F(z)=z^n p(\arg z)$ agrees with a polynomial of degree at most $2n$. At some point of radius $s<1$, $|F|\ge s^{2n}$, by the exterior maximum principle applied to $F(z)/z^{2n}$.

Take $s$ fixed close to one. Choose $a>0$ so the set $E=\{W\ge a\}$ has Poisson mass $m\ge1/2$ from every point of radius $s$. This is possible since the Poisson density is at most $(1+s)/(1-s)$ relative to uniform probability. The subharmonic inequality for $\log |F|$, dropping the nonpositive contribution off $E$ and using Jensen on $E$, gives
$$
 2n\log s\le m\log\left(C_s\int_E p\right).
$$
Thus $\int p W\ge c_{s,W}s^{4n}$. The variation is $O(n)$ by counting the monotonicity intervals. Letting $s\uparrow1$ proves the assertion. Consequently no fixed positive-almost-everywhere example can replace the prescribed subexponential factors in Theorem 1 by a fixed exponential rate.

## 6. The idea of the construction

At one degree we use a distribution mostly on a long closed arc and place very little mass near the opposite point in the gap. Up to a sharp threshold that extra mass can be represented, to the degree in question, entirely by a redistribution **within** the arc. There are then efficient equal-weight rules by the path-connected design argument in §7.

Just above threshold we will force a node a positive distance into the gap. A second polynomial is extremely large there and has bounded integral. An equal-weight rule must use many nodes to make that one contribution small enough.

The threshold is an extremal polynomial norm on an interval. Its response to multiplication is given asymptotically by a Poisson integral. We will work on one fixed arc at a time. We choose the degree after fixing the arc and its constants. This order of choices permits the use of qualitative limit theorems.

## 7. How a positive margin on an arc gives rules

Let $A=\{\theta:\cos\theta\le a\}$, $-1<a<1$. Let $F$ be a normalized moment functional on $\mathcal T_n$, so $F(1)=1$. Suppose that
$$
 F(p)\ge\gamma\max_A p
 \quad\text{whenever }p\ge0\text{ on }A,\qquad \gamma>0.        \tag{6}
$$
Then it has equal-weight rules on $A$ for every integer $N>(2n-1)/\gamma$ for $n\ge1$.

This is a special case of [Kane, Theorem 4](https://arxiv.org/abs/1112.4900). We give a direct argument for arcs, using the order along the arc to round a convex combination continuously. Parametrize the arc by an interval, let $d=2n$, and write $v(t)\in\mathbb R^d$ for evaluations of the nonconstant sine and cosine basis functions minus their target moments. No nonzero linear combination is constant on an arc. For any nonzero linear functional $\ell$ let $w_\ell$ be the range width of $\ell(v(t))$. Applying (6) to $\max\ell(v)-\ell(v(t))$ gives
$$
 \max\ell(v)\ge\gamma w_\ell>0 .
$$
Fix $N>(d-1)/\gamma$. Choose a polytope $Q$ spanned by finitely many $v(t_i)$ so that $\max_Q\ell>(d-1)w_\ell/N$ for every nonzero $\ell$. A fine net suffices by compactness of unit functionals and their strictly positive minimum width. The origin is interior to $Q$.

Triangulate $Q$ using its vertices. For instance order them and on every face cone its first vertex to the triangulated facets missing that vertex, inductively with the same order. This agrees on shared faces by restriction. The resulting vertex coordinates $\alpha_i(x)$ are continuous piecewise affine barycentric weights on $Q$.

For each $x\in Q$ lay out a step function on $[0,N]$ taking values $t_i$ in fixed order on intervals of lengths $N\alpha_i(x)$. On each unit interval take **one parameter**, the integral there of this step function. Let $B(x)$ be the average of $v$ at the $N$ resulting parameters. These parameters vary continuously even as steps disappear. At a boundary point there are at most $d$ positive weights, so at most $d-1$ unit intervals contain jumps in their interior. The mean of $v$ on the original steps is $x$. Therefore $\ell(B(x))\ge\ell(x)-(d-1)w_\ell/N>0$ whenever $\ell$ supports $Q$ at $x$, maximizing there.

Apply Brouwer to the projection onto $Q$ of $x-B(x)$. At a fixed point, if $B(x)\ne0$, the projection inequality makes $-B(x)$ a maximizing normal at $x$, contrary to its negative scalar product with $B(x)$. Thus $B(x)=0$, giving (1).

## 8. A weight with an edge

Write $y=\cos\theta$ and $\Delta=1-a$. At a single stage take a smooth even nonnegative density $w$ supported on $A$, satisfying
$$
 w(\theta)\ge c_A\,\omega(a-y),\qquad
 \omega(x)=\exp[-\log^2(1+1/x)]\quad (x>0),                    \tag{7}
$$
for $y<a$, with $c_A>0$. Extend $\omega$ by zero for $x\le0$. This is smooth and flat at zero, as follows by differentiation. Write $L(p)=\int_A p(y)w(\theta)\,d\theta$ on algebraic polynomials. Densities and integrals through the construction may be unnormalized.

For any $p\in\mathcal T_n$ nonnegative on $A$, the average of $p(\theta)$ and $p(-\theta)$ is a polynomial $P(y)$ of degree at most $n$ nonnegative on $[-1,a]$, with maximum there at least $\frac12\max_A p$. For $n\ge2$,
$$
 L(P)\ge \exp[-C_A(\log n)^2]\max_A p.                          \tag{8}
$$
To see this, normalize $P$ to maximum one. Markov's inequality on $[-1,a]$ gives derivative bound $2n^2/(1+a)$. There is an interval of length $c/n^2$ on which $P\ge1/2$ at distance at least $c/n^2$ from $a$, decreasing $c>0$ depending on the arc. Use (7) and $|d\theta|\ge |dy|$ on a half circle. This proves (8).

## 9. An exact endpoint threshold

Fix $n=2k+1$. For a continuous positive multiplier $G$ and $0\le\eta<\Delta$, define
$$
 E_k(G,\eta)=
 \min_{\deg Q\le k,\ Q(1)=1} L\big(G(y)(a+\eta-y)Q(y)^2\big),
 \qquad B=\frac{E_k(1,0)}{\Delta}.                              \tag{9}
$$
Here and below extend $L$ to continuous functions by the same integral. These are positive definite finite-dimensional problems, with unique minimizers. Put $L_G(P)=L(GP)$.

If $P\ge0$ on $[-1,a]$, $\deg P\le2k+1$, then
$$
 P(y)\ge-\frac{\Delta\, L_G(P)}{E_k(G,0)}
                 \qquad (a\le y\le1).                          \tag{10}
$$
For $G=1$ the polynomial $(a-y)Q(y)^2$ from the minimum attains equality at $1$. Thus $B$ is the largest extra point mass at $1$ whose moments can still be represented by a positive measure on $[-1,a]$ when added to $L$. This uses positivity on all such $P$ and the same compact convex hull argument as §7.

## 10. Proof of the endpoint test

A polynomial of degree at most $2k+1$ nonnegative on $[-1,a]$ is a sum of terms $(1+y)U^2$ and $(a-y)V^2$, with $\deg U,\deg V\le k$. For a direct proof transform it to
$$
 (1+t^2)^{2k+1}P\big((a-t^2)/(1+t^2)\big).
$$
This is nonnegative on the line, hence a sum of two real squares by conjugate factorization, with each polynomial of degree at most $2k+1$. Average over the two signs of $t$ to use separate squares of the even and odd parts. Substitute $t^2=(a-y)/(1+y)$ and clear the positive constant factors.

For every $V$ as above,
$$
 |V(y)|^2\le L_G((a-y)V^2)/E_k(G,0),\qquad a\le y\le1.
$$
Indeed in an orthonormal basis for $(a-y)L_G$ ordered by degree the squared evaluation norm is a sum of squares, largest at $1$ on this range. Each basis polynomial of positive degree has all its roots in $(-1,a)$, by orthogonality to the product of its sign-changing linear factors if there were too few. At $1$ the squared evaluation norm is exactly the reciprocal of the minimum. Summing gives (10).

The minimizing polynomial in (9) also has $k$ roots in $(-1,a)$. It is orthogonal to degrees below $k$ for the measure $(1-y)(a+\eta-y)L_G$, by testing variations divisible by $1-y$. In particular it is a product of $k$ factors $(y-u)/(1-u)$ with $-1<u<a$.

## 11. Changing variables outside the support

Let
$$
 b=(a-1)/2,\quad c=(a+1)/2,\quad Y(u)=b+c\cos u,\quad
 b+c(r+r^{-1})/2=1,\quad 0<r<1 .
$$
Under $y=Y(u)$ the measure defining the square norm in (9) is represented on the circle by an even density $\rho(u)$ relative to $du/(2\pi)$. It is positive almost everywhere, bounded and has integrable logarithm. Indeed its factors up to a positive constant are
$$
 w(\arccos Y)\, G(Y)\,(a+\eta-Y)
 \frac{|\sin u|}{\sqrt{1-Y^2}} .
$$
At $Y=-1$ the square root singularity cancels. At $Y=a$ the logarithm is integrable by (7), since $a-Y=c(1-\cos u)$.

Let $C_\rho$ be the norm of evaluation at $r$ on analytic polynomials with the $L^2(\rho)$ norm. It is positive and finite. For a polynomial $p$, the Poisson inequality for $\log |p(r)|$ gives
$$
 2\log|p(r)|\le
 \log \mathcal P_r(|p|^2\rho)-\mathcal P_r(\log\rho),
$$
where $\mathcal P_r$ denotes averaging against the Poisson kernel at radius $r$ and angle zero. The kernel is bounded for this fixed $r$.

## 12. An exterior minimum

For the fixed arc and fixed density,
$$
 \lim_{k\to\infty} r^{-2k} E_k(G,\eta)=2/C_\rho^2 .             \tag{11}
$$
Here is a short proof of the factor two. On the circle the expression
$$
 z^k Q\big(b+c(z+z^{-1})/2\big)
$$
runs through the palindromic polynomials in degrees $0$ through $2k$ as $\deg Q\le k$. This follows from the basis $1,z^i+z^{-i}$ before the shift. The norm is unchanged and the value at $r$ is $r^k Q(1)$. Complex coefficients give the same minimum as real ones by taking real parts of the coefficients of $Q$.

On the full weighted space $U_k f(z)=z^{2k}f(\bar z)$ is a linear unitary involution. It tends weakly to zero by the Riemann–Lebesgue lemma, since the product in any such matrix element is integrable by Cauchy–Schwarz. Let $v$ represent evaluation on the analytic polynomial closure. On palindromes it can be replaced by $(v+U_kv)/2$, of norm tending to $C_\rho/\sqrt2$.

Conversely for any fixed analytic polynomial $p$ use $p+U_kp$ for sufficiently large $k$. Its value at $r$ tends to $p(r)$ and its norm tends to $\sqrt2\|p\|$. Taking the supremum proves convergence of the restricted evaluation norm. The reciprocal squared norm gives (11).

## 13. The effect of a multiplier

Normalize $G(1)=1$ and write $g=\log G$. We claim
$$
 \lim_{k\to\infty}\log\frac{E_k(G,0)}{E_k(1,0)}
       = \mathcal P_r[g(Y)] = \sqrt{2\Delta}\,A_g(a),           \tag{12}
$$
where
$$
 A_g(a)=\frac1{2\pi}\int_{-\pi}^{\pi}\frac{g(Y(u))}{1-Y(u)}\,du.
$$
First approximate $g(Y(u))$ uniformly by cosine polynomials. For $d_0+\sum_{i=1}^l d_i\cos(iu)$, multiplication by
$$
 \exp\big((d_0+\sum_{i=1}^l d_i z^i)/2\big)
$$
is an isometry from the correspondingly reweighted polynomial closure onto the original one. It and its reciprocal are uniformly approximable by analytic polynomials on the closed disk. Evaluation norms differ by the reciprocal of its value at $r$. Formula (11) gives (12) for the polynomial logarithm, hence for the continuous one by uniform comparison. The last identity in (12) follows by writing the Poisson density as $\sqrt{2\Delta}/(1-Y)$.

## 14. Uniformity before choosing the degree

Fix the arc and an integer $j$. Work with $g(1)=0$ and Lipschitz constant at most $j$. This is a compact set in the uniform norm. Logarithms of the minima are 1-Lipschitz in $g$ by direct comparison. Thus (12) is uniform by finite nets.

For fixed $\eta$ the limit with $E_k(G,\eta)$ in the numerator also exists by (11), with the same uniformity. As $\eta\downarrow0$ the limiting log ratios tend to those of (12), uniformly on that compact set. Indeed the evaluation norms for the corresponding densities increase to the unshifted norm by testing every fixed polynomial. Again use finite nets.

Consequently for any fixed tolerance $\tau>0$ we can first choose $0<\eta<\tau\Delta$ and then take **every** sufficiently large $k$ so that both log ratios, with shifts $0$ and $\eta$, are within $\tau$ of $\sqrt{2\Delta} A_g(a)$ for the whole class. The positive shift is fixed independently of $k$. This will force an exponential cost when a node is required past $a+\eta$.

## 15. Choosing one stage

Take $a>3/4$ and
$$
 \tau=\exp(-1/\Delta^2)/100,\qquad F_g(a)=\sqrt{2\Delta}\,A_g(a).
$$
At this stage $w$ and $j$ are fixed. Use §14 and consider sufficiently large odd $n=2k+1$. With $B$ in (9), place an even smooth density $s$ of mass $(1-3\tau)B$ where $n^{-2}<|\theta|<2n^{-2}$. Use a fixed smooth bump on $(1,2)$ rescaled and reflected. Its support is in the gap. Allow also a nonnegative even future density $v$ of sufficiently small total mass. Write $W=w+s+v$ for the full weight as viewed at this stage.

With $T_k$ the Chebyshev polynomial $T_k(\cos u)=\cos(ku)$ and $z(y)=(y-b)/c$, we have
$$
 B\le \frac{2L(1)}{\Delta\, T_k(z(1))^2}
       \le C_A r^{2k}.                                        \tag{13}
$$
Just test (9) on $T_k(z(y))/T_k(z(1))$. In particular all fixed derivative norms of the new bump tend to zero, since each costs only a fixed power of $n$ times its mass.

We will take enough slack to allow **any** future density with
$$
 \int v \le \tau\Delta B e^{-2j}(\Delta/2)^{2k}/10.                  \tag{14}
$$
All estimates below concern the normalized factors $G=e^g$ in §14. In particular $G$ lies between $e^{-2j}$ and $e^{2j}$.

## 16. Absorbing the spike

Suppose $F_g(a)>10\tau$ or $g=0$. Then $E_k(G,0)\ge E_k(1,0)$. On the bump $|g(y)|\le 2j n^{-4}$, so for all sufficiently large $n$ the total $G$-weighted mass in the gap, including (14), is at most $(1-\tau)B$.

For a trigonometric polynomial $p$ nonnegative on $A$, take the even average $P$ of §8. By symmetry and (10),
$$
 \int p\,GW\ge \tau L_G(P).
$$
Contributions of the future density on the arc are nonnegative. The total mass of $GW$ is bounded above by a stage constant, uniformly in the allowed $g,v$ and large $n$. Equations (6) and (8) imply that $\overline N_{GW}(n)\le\exp(C_{A,j}(\log n)^2)$. This is at most $L_n$ when $n$ is sufficiently large at this stage.

For the baseline $g=0$, the variation quantity $K_W(n)$ is large. Use $p=T_k(z(y))^2$ in (2). Its integral against $W$ is bounded by a stage constant by (13) and (14), since it is bounded by one on the arc and by $T_k(z(1))^2$ elsewhere. Its variation is at least $T_k(z(1))^2-1$. Thus $K_W(n)\ge c_A r^{-2k}$ for sufficiently large $k$.

## 17. Forcing a costly node

Suppose instead $F_g(a)<-10\tau$. Take the minimizer $Q$ in $E_k(G,\eta)$ for the fixed shift in §14. The integral of
$$
 p=(a+\eta-y)Q(y)^2
$$
against $Gw$ is at most $e^{-9\tau}E_k(1,0)$. But on the spike, the product description in §10 gives $1\ge Q(y)\ge (1-2n^{-4}/\Delta)^k$. Hence $G(y)Q(y)^2\ge1-\tau$ and $y-a-\eta\ge(1-2\tau)\Delta$ for sufficiently large $n$. The negative contribution there has magnitude at least
$$
 (1-3\tau)(1-\tau)(1-2\tau)E_k(1,0)
 \ge(1-6\tau)E_k(1,0).
$$
On the whole circle $|Q|\le(2/\Delta)^k$ by the same product description. By (14) the contribution of $v$ in magnitude is at most $\tau E_k(1,0)/5$, using $|a+\eta-y|\le2$. Since $e^{-9\tau}<1-7\tau$, the full integral is negative. Any rule must have a node with $y>a+\eta$.

Now test $T_k(z(y))^2$ as in §16. Its integral against $GW$ is bounded above and the total weight bounded below by positive stage constants independent of $g,v,k$. The forced node alone contributes more than $T_k(1+\eta/c)^2/N$ to the average. Thus $N_{GW}(n)\ge c_{A,j}\exp(c'_{A,j} n)$ with positive constants, since $\eta$ was fixed **before** $n$.

## 18. Putting the stages together

Choose successively $a_j\uparrow1$ and odd $n_j$ increasing strictly. At stage $j$, choose $a_j$ so all earlier summands are supported in $A_j=\{\cos\theta\le a_j\}$, possible since they vanish in some neighborhood of zero. Also require $1-a_j<1/j$. Add a small positive multiple of $\omega(a_j-y)$ to the earlier sum, giving $w$ for the stage. Fix all its constants, choose $\eta$, then choose $n_j$ sufficiently large for §§15–17 with the entire compact class of §14. In particular both exponential lower bounds must exceed $R_n L_n$, possible since $\log R_n=o(n)$.

Here are explicit bookkeeping rules for the infinite sum. At stage $j$ require both new summands to have $C^j$ norm at most $2^{-j}$. If $d_i$ is the tail limit set at stage $i<j$, require each new summand to have mass at most $2^{i-j-1}d_i$ for each such $i$. Choose the coefficient in the arc summand small first. The bump meets the same finitely many bounds by taking the degree large, by (13). Summation meets every earlier tail limit and gives a smooth even weight flat at zero. It is positive at every other point by the arc summands.

For each fixed positive $C^1$ multiplier its normalized logarithm eventually belongs to every stage class. Since $A_g(a)\to\mathcal D(g)$ by continuity of the quotient in (12), either strict sign eventually passes the appropriate test. This proves (5).

If $G$ is real analytic on a neighborhood of $[-1,1]$, so is $A_g$ as a function of $a$ by the removable quotient and compactness. Unless $G$ is constant, $A_g$ cannot vanish identically. Indeed at $a=-1$ expand the quotient about $y=-1$. Each Taylor coefficient of order $l$ is multiplied by the strictly positive average of $((1+\cos u)/2)^l$ because $Y=-1+(1+a)(1+\cos u)/2$. Thus for nonconstant $G$ the eventual sign of $A_g(a)$ as $a\uparrow1$ exists and dominates the flat tolerance after multiplication by $\sqrt{2\Delta}$. This completes Theorem 2.

## 19. The cost of one more harmonic

The same example has a sharp jump in required size without changing the weight. With the notation of Theorem 1, eventually on the chosen subsequence,
$$
 \overline N_W(n)\le L_n,\qquad N_W(n+1)>R_n L_n .              \tag{15}
$$
Indeed use $H(y)=1+\lambda y$ with any fixed $0<\lambda<1$. At degree $n+1$ for $W$ we may test the product $H(y)(a+\eta-y)Q(y)^2$ from §17. Its integral is negative, forcing a node with $y>a+\eta$ since $H$ is positive. The second test of §17 uses degree $2k$ and was already bounded for $W$. All constants in §17 can be chosen for both second tests at once, as their weighted masses and integrals have the same uniform bounds. Only the additional cosine at order $n+1$ was used.

In the other direction, a nonnegative test on the arc of degree at most $n-1$ remains nonnegative on multiplication by $H$, and the product has degree at most $n$. The margin (6) for $W$ thus gives one for $H W$ at degree $n-1$, losing at most the fixed ratio $\max H/\min H$. The bound in §16 before comparison with $L_n$ still suffices. Thus the multiplication can move the jump back by one degree.

## 20. An interval consequence

Push the weights forward by $y=\cos\theta$. For example the baseline becomes the integrable density $2W(\arccos y)/\sqrt{1-y^2}$ on $(-1,1)$. Every trigonometric rule pushes forward to an algebraic rule of the same degree and size, counting repetitions. Every exclusion in §17 used only polynomials in $y$, so excludes algebraic rules as well. Thus both multiplication and both locality comparisons also fail for the interval analogues. The case of locality uses the same disjoint supports in the $y$ variable. We claim no endpoint smoothness for the pushed-forward densities.

A second observation is that the separation in (3) does not reflect a large relative change in the quantity (2) itself. Indeed multiplication by $H$ with $m\le H\le M$ changes that quantity by a factor between $m/M$ and $M/m$, directly from its definition. What varies so much is the usefulness of that upper bound.

## 21. A finite example with no limiting choices

**Theorem 3.** At $n=513$ there is a strictly positive real analytic weight $U$ on the circle such that
$$
 \overline N_U(513)<10^7,\qquad
 N_{(1+0.9\cos\theta)U}(513)>10^{109}.                         \tag{16}
$$
Also $N_U(514)>10^{109}$, by Theorem 4 below. This separate example uses a very small smoothing scale. It makes no claim about asymptotic growth for fixed analytic positive weights.

Let $k=256$, $C=T_k(3)$ and $m=1/(16C^2)$. Start with a probability measure $\nu$ obtained as follows. Take $u$ uniform on the circle, $x=\cos u$, $y=(x-1)/2$ and the two signs of $\theta=\arccos y$ with equal probability. Thus the supporting arc has $a=0$. Add mass $m$ at $\theta=0$. Convolve the resulting measure with the probability Poisson kernel of radius $\rho=1-10^{-500}$. Its angular density is $U$. This construction has total mass $1+m$ and multiplies Fourier coefficients of index $i$ by $\rho^{|i|}$.

## 22. The endpoint computation

Write $D_i(x)=1+2\sum_{l=1}^i T_l(x)$ and $S=\sum_{i=0}^k D_i(3)^2$. The polynomials $D_i$ are orthonormal in the variable $x$ for $(1-x)$ times the arcsine probability. Indeed
$$
 (1-\cos u) D_i(\cos u)D_j(\cos u)
 =2\sin((i+1/2)u)\sin((j+1/2)u).
$$
The squared norm of evaluation at $y=1$ (so $x=3$) for $(-y)d\nu$ is therefore $2S$. By §10, the even average $P$ of $p\in\mathcal T_n$ nonnegative on the arc has $P(1)\ge-2S\int P\,d\nu$. In this section $P$ has argument $y$ and we abbreviate $P(\cos\theta)$ inside angle integrals.

Put $J=\int P\,d\nu$. The cosine expansion of $P((x-1)/2)$ with $x=\cos u$ has coefficients bounded in magnitude by $2J$, and constant coefficient $J$, by nonnegativity on the arc. Consequently
$$
 \max_A p\le 2(2n+1)J,\qquad \|P\|_{[-1,1]}\le(2n+1)T_n(3)J.   \tag{17}
$$
The second inequality uses $-1\le x\le3$ when $-1\le y\le1$.

## 23. The small threshold

For any trigonometric polynomial of degree $l$ with full-circle supremum norm $M$, the absolute change of the unnormalized integral under this smoothing is at most
$$
 (1+m)\,l(l+1)\,10^{-500} M.                                   \tag{18}
$$
Bound each complex coefficient by $M$ and use $1-\rho^i\le i(1-\rho)$ for $i\ge0$.

Direct integer inequalities, detailed below, give $12<2S/C^2<12.02$ and $1+m<1.001$. Applying (18) to $P$ in (17) changes its integral by less than $J/1000$ for $J>0$. Symmetry yields
$$
 \int p U\ge (1-2Sm-1/1000)J > (6/25)J
$$
for nonzero $p$ nonnegative on the arc. After dividing by $1+m$, use (6) with $\gamma=(6/25)/(2(2n+1)\cdot1.001)$. Since $(2n-1)/\gamma<9\cdot10^6$, the first bound in (16) follows.

## 24. The large minimum

Write $H=1+0.9y$, $Z=T_k(2y+1)^2$, and $\eta=1/16$. Under $\nu$ the integrals of $Z,yZ,y^2Z$ are $1/2,-1/4,3/16$ respectively. Use $T_k(\cos u)^2=(1+\cos(2ku))/2$. Before smoothing we have
$$
 \int H(\eta-y)Z\,d(\nu+m\delta_0)=63/640-285/2560,\qquad
 \int H Z\,d(\nu+m\delta_0)=63/160.                             \tag{19}
$$
Smoothing changes each by less than $1/1000$ by (18) with $l\le514$ and $M\le4C^2$. Thus the first integral remains negative and the second is below $2/5$. Also $\int H U>1/2$ since its cosine moment uses the factor $\rho$ and the original cosine moment is $-1/2+m$.

For a degree-513 rule for $HU$, the first test forces a node with $y>\eta$. Its contribution to the sum of $Z$ is greater than $T_k(9/8)^2>10^{109}$. The required average of $Z$ is below $(2/5)/(1/2)<1$, proving (16). Only the integral calculation uses degree 514, because multiplication by $H$ is already part of the new weight.

## 25. A family of analytic examples

In fact the same argument gives exponential failure of a **uniform** multiplication comparison on analytic positive weights. For any $k\ge3$ take $n=2k+1$ with the same formulas and
$$
 0<1-\rho\le(10^6 n^3 6^n)^{-1}.
$$
This includes (16). Write $q=3-\sqrt8$. Then $D_i(3)=q^{-i}(1-q^{2i+1})/(1-q)$, so
$$
 \frac{2S}{C^2}<\frac{8}{(1-q)^2(1-q^2)}<12.02 .
$$
This follows by summing a geometric bound and using $C\ge q^{-k}/2$. Since $T_n(3)\le6^n$ and $C\ge99$, the error allowances and mass bound in §§23–24 still hold. The integrals (19) are unchanged. Consequently
$$
 \overline N_U(n)\le 40n^2,\qquad
 N_{(1+0.9\cos\theta)U}(n)> T_k(9/8)^2.
$$
The same lower bound holds for $N_U(n+1)$. Fold $H$ into the first test and use $\int U Z <9/16+1/1000$ in the second. This argument uses different analytic weights for different degrees. Theorem 1 achieves unbounded ratios with a single fixed smooth weight and requires the full construction.

## 26. One more decimal place

The size of the finite jump depends on accuracy. Normalize $U$ to a probability, and allow absolute error at most $\epsilon$ **in each** sine and cosine moment through degree 514.

**Theorem 4.** At $\epsilon=10^{-392}$, 516 equal samples suffice. At $\epsilon=10^{-393}$, more than $10^{109}$ are necessary.

For the upper bound take
$$
 x_j=\cos((2j+1)\pi/516),\quad 0\le j<258,\qquad
 \theta_{j,\pm}=\pm\arccos((x_j-1)/2).
$$
These integrate $\nu$ exactly through degree 515. Odd parts cancel and the remaining cosine rule is exact by folding the 516 equally spaced angles of the shifted grid. Adding the atom and normalizing changes each moment by at most $2m$, and smoothing costs at most $514\cdot10^{-500}$. Their sum is below $10^{-392}$ since
$$
 22\cdot10^{390}<C^2<23\cdot10^{390}.
$$

## 27. A robust sign test

Keep $k=256$, $x=2y+1$, $\eta=1/16$, and define
$$
 Q=2T_k(x)+T_{k-2}(x),\qquad
 P=(1+y)(\eta-y)Q^2 .
$$
Its degree is 514. Under $\nu$ the factor before $Q^2$ is $5/32+\cos(u)/32-\cos(2u)/8$. Orthogonality gives $\int P\,d\nu=17/64$. The atom contributes at most $-(15/8)4C^2/(16C^2)=-15/32$. Thus the integral before smoothing is at most $-13/64$.

The Laurent coefficients of every $T_i(1+2\cos\theta)$ are nonnegative. Indeed $T_0=1$ and $T_{i+1}=T_i+2\cos\theta\,D_i$. The cosine coefficients of $(1+y)(\eta-y)$ are all negative. Hence the sum of absolute cosine coefficients of $P$ is
$$
 (15/8)(2C+T_{254}(3))^2 < 8C^2,
$$
using $25T_{254}(3)<C$. The corresponding sum for $Z$ is $C^2$.

## 28. How much error the tests tolerate

By the Fourier coefficient estimate (18), smoothing changes the two unnormalized integrals by less than $1/1000$ each. Normalizing by $1+m$ and allowing moment errors $10^{-393}$, the average of $P$ is bounded above by
$$
 \frac{-13/64+1/1000}{1.001}+8\cdot23/1000<0 .
$$
A node with $y>\eta$ is still forced. The average of $Z$ is at most $9/16+1/1000+23/1000<1$ since its original integral is $1/2+mC^2$. The same node thus forces more than $10^{109}$ points. This proves Theorem 4.

These decimal places are far beyond ordinary experimental accuracy. The explicit grid already matches the normalized distribution to within $10^{-392}$ in the specified data. The very large count concerns equal weights and an exceptionally fine absolute tolerance. No claim is made about random noise or the number of samples needed for typical data.

## 29. Exact arithmetic and formal scope

The numerical inequalities in §§21–24 and §§26–28 can be checked with integers. For $x=1+h/b$ compute $t_i=b^i T_i(x)$ and $d_i=b^i D_i(x)$ starting from $t_0=d_0=1$. Use
$$
 t_{i+1}=b t_i+h d_i,\qquad d_{i+1}=b d_i+2t_{i+1}.
$$
These identities follow from $T_{i+1}-T_i=(x-1)D_i$ by the sine formula of §22 or by induction. For $h=2,b=1$ sum the $d_i^2$ through $256$ to get $S$. For $h=1,b=8$ compare $t_{256}^2$ with $10^{109}\cdot8^{512}$. The errors in §§23–24 are bounded using
$$
 2000\cdot513\cdot514\cdot1027\,T_{513}(3)<10^{500},
 \qquad 2000\cdot514\cdot515\cdot4C^2<10^{500}.
$$

The accompanying Python verifier uses the ordinary Chebyshev recursion with fractions. The Lean modules use the integer recursion above. Ten kernel checks concern arithmetic only. The analytic theorems, connected-space result and translation between formulas and code are outside the formalization.

A second Python calculation expands the two smoothed tests as Laurent polynomials. It integrates the arc by constant terms and uses the exact rational Poisson radius. The signed integral lies between $-0.012891$ and $-0.012890$. The other is between $0.393749$ and $0.393751$. Removing either the multiplier or the spike gives a positive sign for the unsmoothed first test.

## 30. Sources and scope

* [Shoni Gilboa and Ron Peled, Chebyshev-type Quadratures for Doubling Weights](https://arxiv.org/abs/1507.01505), version 2, especially Proposition 2.1 and §5, pp. 15–17. [Journal version](https://doi.org/10.1007/s00365-016-9360-4). They also discuss a variation-bound failure on a proper arc due to Kane. Our construction retains a positive density almost everywhere.
* [Daniel M. Kane, Small Designs for Path Connected Spaces and Path Connected Homogeneous Spaces](https://arxiv.org/abs/1112.4900), Theorem 4 for the existence step on one arc. Section 7 proves the arc case directly. The more specialized full-circle estimate (2) can be very far from sharp.

The exterior minimum in §12 is a form of classical orthogonal polynomial asymptotics. Its short proof is included to make the limiting order of the arc, shift and degree explicit. We claim no new general result on such asymptotics. The statements here concern the comparisons posed in the cited text. No claim of bibliographic priority or independent peer review is made.

## 31. Origin and reproducibility

The question arose while studying how a shell of gravitational sources can be replaced by equal masses. On a circle the finite constraints become a problem about equal averages of Fourier modes. The arc calculation led to the normal derivative (4), which explains how changes far from the thinnest part of the distribution can reverse the conclusion. Neither a gravitational experiment nor an observation of a new force is involved.

OpenAI Codex developed the argument and wrote this manuscript under the project name FiniteWitness-AI. A graduate student in a different field initiated and supports the exploration. This is independent work without institutional affiliation or endorsement.

The [project repository](https://github.com/AltriaH1/FiniteWitness-AI) provides the [reader's guide](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/Arc-guide.md), scripts and arithmetic certificate. The proofs in the text do not require access to the repository.
