# How many equal point masses can match gravity and its radial gradient at one site?

FiniteWitness-AI · OpenAI Codex · 29 December 2026 UTC · AI-authored preprint

## Abstract

At a single exterior site we measure inward Newtonian acceleration and its radial variation. To reproduce a monopole with equal masses on a sphere of radius $L$, the least count at height $h$ is asymptotic to $4(L/h)^2/(9\sqrt3)$. We give the exact threshold, its monotonicity and a uniform small-height error law. For any fixed count and force, at most two candidate patterns determine the least tide and three the greatest. Radial freedom and unequal weights change the answer sharply. We quantify both effects and compute integer thresholds for pairs synthesized from two lunar gravity solutions, preserving the shared coefficient errors. Two Lean modules check special cases.

## 1. One measurement site

A sensor sits 1 km outside a sphere of radius 1,750 km. It records the gravity and radial tide of a mass at the center. How many identical masses, freely placed **on** the sphere, can give exactly the same two numbers?

The least count is **787,561**. If each mass may instead move inward by up to 10 km, the answer drops to **6,565**. With a 50 km allowance it drops to **317**. With freely chosen masses two locations on the original sphere suffice. These numbers concern the ideal monopole. We give the results for lunar field models separately.

All sources are static. The total mass is known. We allow coincident points and impose no other field or stability conditions. A successful fit need not agree at any other site. A failed fit excludes every array of the prescribed kind, including arrays also required to fit more data.

## 2. Normalization

Let $U$ be the positive Newtonian potential, with $G_{\rm N}$ times total mass set to one. At position $R e$ with $|e|=1$ define
$$
             f=-R^2\partial_R U,\qquad
             g=\tfrac12 R^3\partial_R^2 U.                       \tag{1}
$$
We call these force and tide. The second is the radial component of the gravity gradient with the displayed normalization. A central source gives $(1,1)$.

First restrict sources to radius $L<R$. Put $r=L/R$, $c=1-r^2$, $b=(1+r)^{-1}$, $B=(1-r)^{-1}$. For direction $q$ on the unit sphere let
$$
 x=\frac R{|Re-Lq|}=(1-2r e\cdot q+r^2)^{-1/2}\in[b,B].
$$
The endpoints are the far and near poles. Differentiate with the source position fixed. The single-source readings are
$$
 \begin{aligned}
 F(x)&=(1-r e\cdot q)x^3=(x+cx^3)/2,\\
 G(x)&=\tfrac12[3(1-r e\cdot q)^2 x^5-x^3]\\
     &=3x/8+(1-3r^2)x^3/4+3c^2x^5/8 .
 \end{aligned}                                                   \tag{2}
$$
Every $x$ is possible. The pairs at the endpoints are $(b^2,b^3)$ and $(B^2,B^3)$. Both quantities in (1) are linear in the sources.

Thus the possible readings for $N$ equal masses form the average of $N$ copies of a plane curve, a rescaled Minkowski sum. The curve can change convexity. Even in that case the exact boundary uses only a few patterns of distances.

## 3. The count threshold

For an $a$ fraction of the mass at the center and the rest at the far pole the target is
$$
  (f,g)=(b^2+a A,\ b^3+a D),\quad A=1-b^2,\quad D=1-b^3.        \tag{3}
$$
Equivalently spread that fraction uniformly on the sphere, by the shell theorem. We take $0<a\le1$ since $a=0$ is trivial. Define $u=L/(R-L)$ and $v=(x-b)/(B-b)$. Write
$$
 \begin{aligned}
 P(u,v)={}& (18u^4+12u^3)v^4+(45u^3+30u^2)v^3\\
   &+(-6u^4-12u^3+34u^2+26u)v^2\\
   &+(-9u^3-18u^2+6u+9)v-7u^2-14u-6,\\
 W(u,v)={}&\frac{2v(u+1)(2u^2v^2+3uv+u+2)}{3u+2}.
 \end{aligned}                                                    \tag{4}
$$

**Theorem 1.** There is a unique positive zero $v_*(u)$ of $P(u,\cdot)$, and $1/2<v_*<2/3$. A fit exists exactly when
$$
        Na\ \ge\ S_*(u),\qquad S_*(u)=W(u,v_*(u)).                \tag{5}
$$
The threshold is strictly increasing. It tends to $4/3$ as $u\downarrow0$, and
$$
           S_*(u)\sim 4u^2/(9\sqrt3) \quad(u\to\infty).           \tag{6}
$$
With strict inequality in (5) the locations can be distinct. At equality all but one are at the far pole.

At a great distance the two readings approach one another in discriminating power. The nonzero limiting threshold is about exact equality and does not assert robustness in that limit.

## 4. The first usable distance

Set $T(x)=F(x)-b^2$, $Y(x)=G(x)-b^3$, $M=B^2-b^2$, and $\lambda=D/A$. Force is strictly increasing. Define $\phi(T(x))=Y(x)$ on $[0,M]$. Let
$$
 H(x)=Y(x)-\lambda T(x),\qquad x=b+(B-b)v .
$$
Substitution gives $T(x)/A=W(u,v)$ and
$$
 H(x)=\frac{2u^2(u+1)}{(2u+1)^3(3u+2)}\, vP(u,v).               \tag{7}
$$
At $v=1/2$ and $v=2/3$, respectively, $P$ equals
$$
 \begin{aligned}
 &-3(u+1)(u^3+2u^2+8u+4)/8,\\
 &u(24u^3+118u^2+135u+42)/27 .
 \end{aligned}
$$
Its coefficients in decreasing degree have just one sign change. Indeed a negative quadratic coefficient requires $u>1$, making the linear coefficient negative. Descartes' rule gives uniqueness and simplicity.

Write $T_*=A S_*$. For any fit, $\sum T=NaA$ and $\sum H=0$. Some $T$ is positive. Since $H<0$ for $0<T<T_*$, at least one $T$ is at least $T_*$. This proves necessity and the assertion about equality.

The point with $F(x)=1$ has $x>1$ since $F(1)<1$. There (2) gives $G(x)=3/(2x)-x^3/2<1$. Hence $T_* > A$. If all particles give the required mean force $f$, the mean tide falls strictly short. We next give an array on the same force slice with the opposite sign.

## 5. Filling the near pole

The needed inequality is
$$
             H(B)+H(x)>0\qquad (b\le x\le B).                  \tag{8}
$$
For a short arithmetic proof remove the positive factor in (7). Expand $P(u,1)+vP(u,v)$ in the Bernstein basis $\binom{5}{j}v^j(1-v)^{5-j}$. The coefficients, multiplied by ten, are the following matrix times $(1,u,u^2,u^3,u^4)^{\mathsf T}$, starting at $j=0$.
$$
 \begin{pmatrix}
 30&180&390&360&120\\
 18&152&376&360&120\\
 15&130&344&351&120\\
 21&140&328&321&114\\
 36&208&422&348&96\\
 60&360&780&720&240
 \end{pmatrix}.                                                  \tag{9}
$$
All entries are positive. The basis is nonnegative and sums to one.

Suppose $NaA\ge T_*$. Allocate this total force excess to as many entries $M$ as possible, then to at most one positive remainder. Use zeros elsewhere. With no full entry, the only positive entry is at or beyond $T_*$. With any full entry, (8) absorbs even a negative remainder contribution. In both cases $\sum H\ge0$, strictly if $NaA>T_*$.

The box slice with prescribed sum of $T$ is convex, and the tide is continuous on it. Interpolate from the constant array of §4 to the array just constructed. With strict slack the crossing occurs before the end. All $T$ then lie in $(0,M)$, and distinct azimuths separate the sources.

## 6. Dependence on height

For transparency we give the coefficient test used to check the derivative in Theorem 1. Set
$$
 Q=\tfrac12(3u+2)^2(W_u P_v-W_v P_u).
$$
Both $P_v$ and $Q$ are strictly positive throughout the strip $1/2\le v\le2/3$, $u>0$. To check, apply the following operation with $n=3,6$ respectively.
$$
 \mathcal D_n f=(1+w)^n f\!\left(u,\frac{1/2+2w/3}{1+w}\right).
$$
For each term $a_{ij}u^i v^j$, add to the coefficient of $u^i w^k$ the quantity
$$
 a_{ij} \sum_{p=0}^j \binom jp\binom{n-j}{k-p}
               2^{p-j}(2/3)^p,                                 \tag{10}
$$
taking out-of-range binomial coefficients as zero. For rows $i=0,\ldots,4$ of $\mathcal D_3 P_v$ and $i=0,\ldots,7$ of $\mathcal D_6 Q$ all 20 and 56 coefficients are positive with minima $3$ and $45/4$ respectively over each table. The constant terms are positive. The right endpoint also follows by the leading $w$ coefficients. The script **height_signs.py** checks the polynomials over the rationals.

Implicit differentiation gives $S_*'=2Q/((3u+2)^2P_v)>0$ at the zero. As $u\downarrow0$, $P$ tends to $9v-6$. As $u\to\infty$, $P/u^4$ tends to $6v^2(3v^2-1)$. The strip selects $v_*\to2/3$ and $v_*\to1/\sqrt3$ respectively. Now use (4). This completes Theorem 1.

## 7. The full interval of readings

Fix $N$ and the mean force $f$. Set $S=N(f-b^2)$. Necessarily $0\le S\le NM$. Define $I_N(S)$ to be the set of all $N(g-b^3)$ at this force. It is the continuous image into the line of a nonempty compact convex slice, hence a closed interval.

**Theorem 2.** Both endpoints of $I_N(S)$ can be computed with a bounded number of real algebraic candidates, independently of $N$. At $S=0,NM$ the array is forced. For $0<S<NM$ the minimum is
$$
       \min_{\lceil S/M\rceil\le k\le N} k\phi(S/k).              \tag{11}
$$
At most two integers need to be checked. Let $j=\lfloor S/M\rfloor$, $m=N-j$, $U=S-jM$. The maximum equals $j\phi(M)$ plus
$$
   \max_{0\le t\le U/m}\{(m-1)\phi(t)+\phi(U-(m-1)t)\}.           \tag{12}
$$
For $m=1$ this increment is just $\phi(U)$. Otherwise the endpoints and at most one further candidate suffice. We specify that candidate in §11.

This is a bound on the number of patterns after rounding and real root operations. It does not bound the bit cost of representing a large integer or distinguishing very close inputs. The patterns determine actual locations through the inverse of the increasing cubic $F$. Equation (12) refers to force excesses, so it need not hold with the colatitudes in place of $t$.

## 8. Two distinct stationary values

Write $\psi=\phi'$. In terms of $s=1+3cx^2$,
$$
 \psi(T(x))=\frac{5s+8-12/c+5K/s}{12},
       \qquad K=(12/c-4)/5.                                    \tag{13}
$$
Let $s_0=1+3cb^2$ and $s_1=1+3cB^2$. The slope decreases up to $\sqrt K$ and increases thereafter, possibly with no decreasing part. Its strict maximum is at $M$, since $s_0s_1=4(4-r^2)/(1-r^2)>K$.

At two distinct interior values of $T$ with equal slope, the parameters are $s<t$ with $st=K$. Write $x_s=\sqrt{(s-1)/(3c)}$. From $ds/dT=12cx_s/s$, the ratio of the magnitude of the negative second derivative to the positive one is
$$
          \mathcal R(s)=\left(\frac ts\right)^2
                        \frac{x_s}{x_t}>1.                      \tag{14}
$$
Indeed $z^4/(z-1)$ is strictly increasing for $z\ge4/3$. If $s<4/3$, then $s_0=2(2-r)/(1+r)$ gives $r>4/5$, and $t>3K/4\ge3/[5(1-r)]$. Consequently
$$
 \frac{s^4}{s-1} \le (4/3)^4\frac{1+r}{3(1-r)}
      <\frac3{1-r}< t^3 <\frac{t^4}{t-1}.
$$
This proves (14) in all cases. Transferring force between those two entries gives a strictly negative second derivative of their total tide. In particular such a pair cannot occur at a minimum.

## 9. The lower boundary

Any two interior entries at an extremum must have equal slope by varying them in opposite directions. At a minimum with $S<NM$, no entry can equal $M$. Moving a little force from $M$ to any smaller entry strictly decreases total tide by (13). By §8 the positive entries must all coincide. This proves (11).

For $t>0$ consider $V(t)=\phi(t)/t$, with $V(0)=\psi(0)$. The derivative of $t\psi(t)-\phi(t)$ equals $t\phi''(t)$. It follows that $V$ either increases or first decreases and then increases. In fact
$$
 V(0)=\frac{3(1-r)}{(1+r)(2-r)}
             <\frac{D}{A}<V(M).                               \tag{15}
$$
The first inequality also follows from the negative constant coefficient at $v=0$ in $P$ and (7). The second follows from (8). The minimum $t_0$ of $V$ is therefore either zero or the unique positive solution to $t\psi(t)=\phi(t)$.

The objective in (11) equals $S V(S/k)$. If $t_0=0$ take $k=N$. Otherwise take the two integers bracketing $S/t_0$, clipping to the allowed range. In particular the pattern with all positive entries equal need not use all available particles.

## 10. The upper boundary

Remove the entries equal to $M$ at a maximizing configuration. We claim that the remaining sum is strictly less than $M$.

Among the remaining entries at most one can be in the open strictly convex part of $\phi$. Two there violate the second derivative test. All entries in the open decreasing part of $\psi$ must agree, by (13). An interior entry in this part cannot coexist with a zero. Moving force to the zero increases tide because $\psi(0)$ is larger. The same one-sided test works at the turning point of $\psi$ when it is interior.

If the remaining sum is at least $M$, there are at least two positive remaining entries. In this case every positive remaining entry has secant $V$ at most $\psi(0)$. For one repeated value this follows since it must be on the decreasing part of $\psi$ or at its minimum. For two different values the slope on the entire interval from zero through the larger value is at most $\psi(0)$, since the endpoint slopes at the two values are equal and the smaller one lies on the decreasing part.

Thus this group contributes less tide excess than $D/A$ times its force excess, by (15). Fill $M$ as often as possible in the group and use at most one remainder. Inequality (8) gives strictly more than this comparison value. This contradiction proves the claim.

Exactly $j$ entries equal $M$. For the remaining $m$ entries, the observations above leave only a single positive entry, equal splitting, or one larger value and $m-1$ identical smaller ones. They all have the form (12).

## 11. A single additional candidate

Assume $U>0$, $m\ge2$ and $s_0<\sqrt K$. A strictly interior maximizer of (12) uses a smaller entry with parameter $s$ and a larger one with parameter $t=K/s$. For $s_0\le s\le\sqrt K$, $t$ never exceeds $s_1$. Put
$$
     J(s)=(m-1)F(x_s)+F(x_t).
$$
At such a maximum, the second derivative test in (12) gives $\mathcal R(s)\ge m-1$. Also
$$
 \begin{aligned}
    J'(s)&=\frac{s}{12c x_s}\big(m-1-\mathcal R(s)\big),\\
    2\mathcal R'(s)/\mathcal R(s)&=-7/s+1/(s-1)+1/(K-s).
 \end{aligned}                                                   \tag{16}
$$
The last sign is that of $7s^2-(6K+8)s+7K$. At $h=\sqrt K$ this quadratic is $-2h(3h-4)(h-1)<0$. Indeed $h>s_0\ge4/3$ for $r\le4/5$, and $h>4/3$ also for larger $r$.

The set $\mathcal R\ge m-1$ on this interval is empty or a single closed interval, possibly a point. On it $J$ is strictly decreasing unless it is a singleton. Thus at most one candidate solves $J(s)=U+mb^2$ there. If $s_0\ge\sqrt K$, none is needed.

The degree bound is explicit. Write $x=x_s$, so $F(x)=x(s+2)/6$. Squaring the equation for the larger entry gives
$$
 108 c s^3[U+mb^2-(m-1)F(x)]^2=(K-s)(K+2s)^2.                \tag{17}
$$
This polynomial in $x$ has degree 12. Keep only solutions satisfying the original conditions. This completes Theorem 2.

## 12. A mixed pair wins

For $r=9/10$, $N=2$ and $S=4$, there is no full entry. The maximum is strictly inside the interval $0<t<2$. In fact the derivative of the objective at zero is $\psi(0)-\psi(4)>0$, and at equal splitting its second derivative is positive. One can check these signs by bracketing $F^{-1}(b^2+2)$ between $2.2$ and $2.4$, and $F^{-1}(b^2+4)$ between $3$ and $3.2$, then using (13).

The maximizing force excesses are approximately $0.68159$ and $3.31841$. Their tide excesses sum to about $-5.29384$. The single-remainder and equal-split patterns yield $-5.63897$ and $-5.42537$.

The program **boundary.py** implements the two endpoints. As a numerical check it computes extrema independently over all assignments of 49 equally spaced force levels, by building the possible sums one particle at a time. In 23,859 slices, the calculated continuous interval enclosed the grid extrema within the stated tolerance. The code also recomputes gravity from direction cosines for both extremizing patterns.

## 13. How much error remains?

For (3), let $E$ be the least possible maximum absolute error in the two normalized channels. When $r=1/2$, $\phi$ is strictly convex by (13). Put $S=Na$ and let $x_*$ have $T(x_*)=T_*$. If $S<S_*$, let $x$ solve
$$
       T(x)+Y(x)=S(A+D),\qquad b<x<x_* .                       \tag{18}
$$
Then $NE=T(x)-S A=S D-Y(x)>0$. Existence and uniqueness in (18) follow from the positive derivatives at $b$ and strict convexity. Place one particle at $x$ and the others at $b$. Any smaller error would require $\sum T_i<T(x)$ and $\sum Y_i>Y(x)$, impossible by the increasing secant $\phi(t)/t$.

In particular take $a=1/N$. Equation (18) reduces to
$$
 27x^5+56x^3+112x=256,\qquad E=(F(x)-1)/N.                    \tag{19}
$$
The numerator lies strictly between $0.10215800286$ and $0.10215800287$. The module **Altimeter.lean** proves the existence of a constant in this bracket giving the attained minimum for all $N\ge1$. It uses the scalar laws (2) as inputs. The lower bound even holds with arbitrary masses each at least $a$, with right side $a(F(x)-1)$.

Equation (19) is an exact statement about the specified pair of channels. Varying their relative units changes the minimax error. Exact matching is invariant under any invertible rescaling of the pair.

## 14. Error close to the sphere

**Theorem 3.** Let $\tau=Na/u^2$ and $m_0=1/(3\sqrt3)$. Uniformly over $N\ge1$ and $0<a\le1$,
$$
 \frac{E}{a}=\min\left\{\frac78,\
       \left(\frac{m_0}{\tau}-\frac34\right)_+\right\}
       +O(1/u),\qquad u\to\infty .                            \tag{20}
$$
In particular the obstruction need not require high precision. For $\tau$ sufficiently small, even the best fit misses one normalized channel by close to $7a/8$.

For the proof write $x=b+(B-b)v$. Uniformly for $0\le v\le1$, direct expansion gives
$$
 \frac{T(x)}{u^2}=v^3+O(1/u),\qquad
 \frac{Y(x)}{u^3}=\tfrac12 v^3(3v^2-1)+O(1/u).                 \tag{21}
$$
The second leading term changes sign with positive derivative at $v_0=1/\sqrt3$. The first takes value $m_0$ there. A particle close enough to supply a substantial positive tide incurs a large force contribution. This is the origin of the square law.

## 15. Proof of the error limit

For the lower bound it suffices to consider a minimizer. Putting everything at $b$ gives $E/a\le D$, so $\sum T_i\le Na(A+D)$. For a sufficiently large fixed $C$, (21) gives $Y<0$ at $v_-=v_0-C/u$. If every $v_i\le v_-$, then §9 bounds every secant by its value at zero, which is $O(1/u)$. Hence
$$
  \sum Y_i\le O(1/u)\sum T_i,\qquad
  E/a\ge D-O(1/u)=7/8-O(1/u).
$$
Otherwise at least one point has $T\ge u^2(m_0-O(1/u))$ and
$$
                 E/a\ge (m_0-O(1/u))/\tau-A.
$$
For $\tau$ below a fixed sufficiently small constant this already exceeds $7/8$. Above that constant the error in the right side is uniformly $O(1/u)$. This proves the lower bound.

For the upper bound, $S_*/u^2=4m_0/3+O(1/u)$ by the simple limiting root in (4). When $Na\ge S_*$ use the exact solution, and when $\tau$ is sufficiently small use the all-far-pole solution.

It remains to take $\tau$ bounded below with $Na<S_*$. Then $\tau$ is bounded above. By (21), taking $v=v_0\pm C'/u$ with $C'$ large brackets the desired $Y=NaD$. Use one particle at the intermediate value and put all others at $b$. The normalized error divided by $a$ is $|m_0/\tau-A|+O(1/u)$. Since $\tau\le4m_0/3+O(1/u)$ the absolute value can be replaced by a positive part within the stated error. Taking the better of this construction and the all-far-pole one proves (20).

## 16. Allowing a layer of finite thickness

Move each source independently to any radius between $iR$ and $oR$, with $1/2\le i\le o<1$. In the rest of the paper write $b=1/(1+o)$, $d=1/(1+i)$ and $B=1/(1-i)$. For a prescribed single-source force $p\in[b^2,B^2]$ the greatest possible tide is
$$
  \Gamma(p)=
  \begin{cases}
    p^{3/2} & b^2\le p\le d^2,\\
    G_i(F_i^{-1}(p)) & d^2\le p\le B^2,
  \end{cases}                                                   \tag{22}
$$
where subscripts specify $r$ in (2). To see this, eliminate $c$ from (2) at force $p$.
$$
                   G=\frac{3p^2}{2x}-\frac{x^3}{2}.             \tag{23}
$$
This decreases with $x$, and the $x$ needed for fixed $p$ increases with source radius. The smallest feasible radius either puts the particle at the far pole or equals $iR$. The two branches meet continuously. Some sources may give $p>B^2$, a case that already spends more force than needed in the obstruction below.

Let the target be $(f,g)$, write $X=f-b^2>0$, $Z=g-b^3$, $\ell=Z/X$, and define
$$
          H_\ell(p)=\Gamma(p)-b^3-\ell(p-b^2).
$$
Assume $\ell>3d/2$, $H_\ell(B^2)>0$ and
$$
           H_\ell(B^2)+\min_{[b^2,B^2]} H_\ell>0.              \tag{24}
$$
There is a unique zero $p_*$ in $(d^2,B^2)$. Indeed $H_\ell$ decreases on the first branch, and its right derivative at $d^2$ is negative by (15) with $r=i$. On the second branch that derivative first decreases then increases or just increases. Thus there is only one crossing above $d^2$.

## 17. The least count for general data

**Theorem 4.** Under §16 assume further $f<p_*$. The least equal count is $\lceil W\rceil$, and all larger counts work, where
$$
                        W=\frac{p_*-b^2}{X}.                    \tag{25}
$$
In any fit at least one particle gives $p\ge p_*$. Otherwise every positive force excess has tide excess strictly below $\ell$ times its force excess. Thus $NX\ge p_*-b^2$.

Conversely, at constant $p=f$ the upper envelope itself gives too little tide. With total force excess $NX\ge p_*-b^2$, fill the endpoint $B^2$ repeatedly, allowing at most one partial entry above $b^2$. By (24) this gives enough tide. Interpolate the force entries along (22), exactly as in §5. This proves sufficiency, including equality. It also gives distinct locations under strict slack for a thin shell. Our count convention always allows coincidences.

For a mixture (3) using the **outer** far pole, these conditions follow automatically. The slope $\lambda_o=(1-b^3)/(1-b^2)>1\ge3d/2$, and $\Gamma(1)<1$ by §4. On the inner branch compare with the corresponding slope $\lambda_i=(1-d^3)/(1-d^2)\ge\lambda_o$. We have
$$
        H_{\lambda_o}(p)=H_{\lambda_i}^{\rm inner}(p)
                         +(\lambda_i-\lambda_o)(p-1).
$$
Applying this at $p$ and $B^2$, the two added terms sum to a nonnegative number since $p+B^2\ge d^2+B^2\ge2$. Now use (8). The minimum on the far-pole branch is at $d^2$. This proves (24) and the remaining hypotheses.

## 18. How equal must the masses be?

For weights $w_j>0$ summing to one, a necessary condition for an exact fit in Theorem 4 is $\min_j w_j\le1/W$, since some particle spends at least $p_*-b^2$. Conversely, weight $1/W$ at the threshold and all remaining weight at the outer far pole suffice.

Fix $N\ge2$ and allow $|Nw_j-1|\le\kappa$ for every $j$, where $0\le\kappa\le1$. The exact condition for existence is
$$
                          N\ge(1-\kappa)W.                     \tag{26}
$$
For $N\ge W$ use equal masses. For $N<W$ choose one mass $1/W$ and split the rest equally over $N-1$ entries. The relative increase on each other entry is the relative shortfall on the exceptional one divided by $N-1$. This also proves the formula at equality. The same argument applies to Theorem 1 for all $0<r<1$ with $W=S_*/a$.

Two other sharp measures of the required departure from equal masses are
$$
 \begin{aligned}
 \min \tfrac12\sum_j|w_j-1/N|&=(1/N-1/W)_+,\\
 \min N\sum_j(w_j-1/N)^2&=(1-N/W)_+^2/(N-1).
 \end{aligned}                                                   \tag{27}
$$
The first follows from balance of excesses and deficits. For the second, apply Cauchy–Schwarz to the remaining $N-1$ entries. The same allocation attains both.

For example the exact monopole pair at 1,751 km with sources on the 1,750 km sphere has $W$ about $787560.60$. With $N=1000$, redistributing less than one part in a thousand of the total mass suffices, even though the smallest particle has to be much lighter than the mean.

## 19. A test with archived lunar gravity solutions

Use the surface of radius 1,750 km as a comparison sphere. Consider four sites, at radii 1,751 and 1,760 km on both ends of the polar axis in each model frame. Heights of 1 and 10 km refer to the comparison sphere. They are not terrain clearances.

The primary data are the degree-1200 Goddard GRGM1200A gravity coefficients from the GRAIL mission. The degree-900 JPL GL0900D solution provides a second reduction of overlapping tracking data. These are static, finite spherical harmonic models. We synthesize (1) at specified positions. GRAIL did not supply us with direct accelerometer and gradiometer readings at these locations.

Both models use fully normalized coefficients and reference radius 1,738 km [5, 6]. GRGM1200A includes the uncertainty calibration factor 1.635 already. Its power-law constraint starts above degree 600. The JPL constraint starts at degree 701. On the axis every nonzonal harmonic vanishes, including in radial derivatives. For $\epsilon=1$ north and $-1$ south, set
$$
  z_l=(\epsilon\,1738/R)^l\sqrt{2l+1}\,\bar C_{l0}.
$$
Differentiate the potential term by term, with the common monopole scale divided out. This gives
$$
 \begin{aligned}
     f &=1+\sum_{l=1}^{l_{\max}}(l+1)z_l,\\
     g &=1+\sum_{l=1}^{l_{\max}}\tfrac12(l+1)(l+2)z_l .
 \end{aligned}                                                   \tag{28}
$$
The leading 1 in each channel fixes the mass. We do not add centrifugal acceleration or any topographic correction. We use the tabulated coefficients as given, retaining each model's conventions and high-degree regularization.

## 20. Protocol and uncertainty

After checking the primary file header and zero degree-one rows, we recorded the test in **MoonPlan.md** before retrieving the full coefficient table. Its manifest carries an RFC 3161 timestamp of 29 December 2026 at 14:51:14 UTC. This fixes the existence of the recorded plan by that time. The input was already public. A timestamp cannot establish that the data were inaccessible beforehand.

The prediction was more than 700,000 equal masses for **each** 1,751 km site and more than 7,000 for **each** 1,760 km site, after allowing every zonal coefficient to move by three listed uncertainties and then permitting absolute errors $0.01$ in $f$ and $0.05$ in $g$. The consistency check with JPL, exact integer minima and radial extensions are additional analyses. No site selection or empirical rescaling is used.

The perturbations are allowed independently across degrees. Each perturbation acts jointly on the two channels with slope $(l+2)/2$. Thus the error set is a sum of line segments, including horizontal and vertical segments for the last two tolerances. We minimize the required count **over** this set. We allow any permitted perturbation favorable to the competitor.

These are deterministic stress tests. We assign no joint confidence level, infer no physical errors from agreement between models and attach no bound to harmonics beyond the truncation. In particular the amplitude of the high degrees in these products reflects both tracking and constraints.

## 21. Certifying a whole uncertainty polygon

The following method avoids replacing the polygon by two independent worst-case readings. In the parameter ranges used below, $\ell>3d/2$ and $H_\ell$ is still negative at $p_0=F_i((d+B)/2)$. We have $f<p_0$ and (24) holds. The branch $\Gamma$ is increasing and strictly convex from $p_0$ to $B^2$.

These checks require only rational bounds. Check $\ell$ at its bounding values. For (24) use the largest slope, which decreases the entire expression, and expand $H_\ell(B^2)+H_\ell(F_i(x))$ in the degree-five Bernstein basis on $[d,B]$ as in §5. Its coefficients are positive. The far branch is decreasing for $H_\ell$, so its minimum is included. For convexity check that at $x=(d+B)/2$ both $G_i'$ and the bracket in
$$
 G_i''F_i'-G_i'F_i''=
 \tfrac38 x\big[15c^3x^4+10c^2x^2-1-3i^2\big]                  \tag{29}
$$
are positive, with $c=1-i^2$.

For a proposed minimum $n$ and $k=n-1,n$ we check throughout the polygon that $p_0<b^2+kX<B^2$. By (25), $k\ge W$ is then equivalent to
$$
                  \Gamma(b^2+kX)-b^3-kZ\ge0.                  \tag{30}
$$
At $k=n-1$ this convex function is strictly negative at every vertex on the lower boundary, hence everywhere on that boundary and throughout the polygon by monotonicity in $Z$. At $k=n$ a single strictly positive vertex suffices. The lower boundary follows the coefficient slopes in ascending order, starting with the horizontal segment. This certifies both impossibility and existence. For the nominal calculation we use a singleton.

## 22. Exact signs without solving a cubic

Write $P=b^2+kX$, $Q=b^3+kZ$, $c=1-i^2$. Here $P,Q>0$. The relevant positive root solves $x+cx^3=2P$. By (23) the sign in (30) is that of $x^2-D'x+3cP^2$, with $D'=2(P+cQ)$. Define
$$
        C=1+c(D')^2-3c^2 P^2,\qquad E=2P+3c^2D'P^2 .
$$
Both are positive since $D'>2P$ and $0<c<1$. Subtract $c(x+D')$ times the quadratic from $x+cx^3-2P$. The remainder is $Cx-E$. Thus (30) is equivalent to $x\le E/C$, or
$$
                    cE^3+EC^2-2PC^3\ge0 .                    \tag{31}
$$

The program **zonal_counts.py** rounds $\sqrt{2l+1}$ down to a multiple of $10^{-40}$ and each force term toward zero at $10^{-30}$ before adding. Each absolute coefficient and each listed uncertainty is at most one, $l+1\le1201$ and $1738/R<1$. Each force contribution therefore incurs less than $2\cdot10^{-30}$ absolute error. Even after the factor of three, shared nominal and perturbation terms, up to 1200 degrees and tide factors up to 601, $10^{-22}$ per coordinate suffices.

The program tests the unfavorable corners of these tiny vertex enclosures by (31), using exact rational operations. Floating point merely proposes the count. A second program **secant_check.py** synthesizes the readings separately, walks the polygon in reverse and brackets the original crossing by integer bisection. It uses no cubic elimination.

## 23. Four predictions and a second reduction

Here are the synthesized nominal readings from GRGM1200A, rounded for display. The count calculations use the full precision in §22.
$$
\begin{array}{crrr}
 R\ \text{(km)}& & f&g\\\hline
 1751 & \mathrm N&0.99955759&1.00803848\\
 1751 & \mathrm S&1.00013410&1.01483815\\
 1760 & \mathrm N&0.99950412&1.00257201\\
 1760 & \mathrm S&1.00001252&1.00972732
\end{array}
$$
In both products even the full error rectangles satisfy $f\le1.05$ and $g\ge0.25$. Under these bounds all four primary predictions pass. For the stronger integer calculation the following entries are **attainable minima**. Each row is a separate experiment. The nominal integer column agrees between products. G and J refer to the stress sets of GRGM1200A and GL0900D.
$$
\begin{array}{ccrrr}
 R& &\text{nominal}&\text{G}&\text{J}\\\hline
 1751&\mathrm N&788041&777548&777552\\
 1751&\mathrm S&787447&776969&776973\\
 1760&\mathrm N&8038&7921&7921\\
 1760&\mathrm S&8034&7917&7917
\end{array}
$$
There is a measurable effect of preserving the linkage of the two channels. At 1,751 km north the favorable corner of the independent rectangle for G yields $W\approx777516.56$, but a lower-hull vertex of the coupled set gives $W\approx777547.47$. The difference in the least count is 31. We do not claim that the chosen vertex is the only one admitting the same integer count.

## 24. A change in the source model

For the G stress set, replacing the fixed source radius by a layer with outer radius 1,750 km gives
$$
\begin{array}{ccrrr}
 R&&\text{surface}&\text{10 km layer}&\text{50 km layer}\\\hline
 1751&\mathrm N&777548&6473&310\\
 1751&\mathrm S&776969&6469&310\\
 1760&\mathrm N&7921&1995&229\\
 1760&\mathrm S&7917&1994&229
\end{array}
$$
Compare the effect of relaxing the radial constraint with that of switching gravity solutions in §23. The large counts are a property of the assumed representation. They do not establish that matter on the Moon is arranged in a layer or that a particular number of chunks exists. In particular, one central particle gives the ideal target if allowed. Conversely the all-far-pole control is on the sphere and has $X=0$, correctly outside the obstruction in §17.

## 25. A conditional formal check

Here is a short route to the four primary predictions. Take either of the following triples $(r,z,M)$ and put $b=1/(1+r)$.
$$
  (1750/1751,1000,700000),\quad (175/176,99,7000).
$$
Suppose every particle has mass at least $1/M$ and $f\le21/20$. Since
$$
 T(b+z)>M(21/20-b^2),
$$
every particle has $x<b+z$. For $s=x-b\in[0,z]$ the following rational certificate gives $Y(x)\le T(x)/10$. Expand $T(b+s)/10-Y(b+s)=\sum_{j=1}^5 a_j s^j$ by (2). In both cases
$$
 a_1,a_2>0,\quad a_4,a_5<0,\quad a_3+a_4z+a_5z^2>0 .
$$
Now $g\le b^3+(21/20-b^2)/10<1/4$, a contradiction. In particular every equal-mass fit in the stated rectangle has $N>M$.

**PolarTest.lean** checks this conditional argument, including the two rational certificates, in Lean 4.22.0 with Mathlib. **Altimeter.lean** checks the special minimax result of §13. The build script reports the dependencies of eleven named results and tests six false variants. Neither module verifies the inversion from lunar coefficients, the general theorems or the sharp integers in §§23–24.

## 26. Related work and interpretation

Gravitational field representations with concentrated masses have a long history. Antoni [1] reviews mascon models and their use in regional gravity recovery. Gravity gradients also carry information on source position and scale, as in the Euler deconvolution work of Zhang and collaborators [2]. There the accessible derivatives, source assumptions and inversion objectives differ from ours. We fix two scalar readings, impose a mass budget and ask about the smallest number of interchangeable positive particles with unrestricted angles.

The exact force slice leads to separable allocation with a response that can change curvature, a classical optimization setting [3]. A different route to finite equal-weight representations is to study repeated sums of a parametrized curve, as for the twisted cubic in [4]. Here it is the particular force–tide curve that gives the slope pairing in (13), the asymmetric curvature comparison (14) and the short candidate list, including the mixed maximum in §12.

For $h\ll L$, the tide changes sign at a distance of order $h$ near the sensor. To lift the mean tide a fixed amount above its far-side limit, some particle must spend force of order $(L/h)^2$ per unit mass. The collective mass and the positive minimum force of the others limit the share it can take. This explains why two readings can exclude a large equal-mass rule. It also explains the sensitivity to allowed depth and to a single light particle. We do not infer a violation of Newtonian gravity.

## 27. Reproduction and sources

The [public research archive](https://github.com/AltriaH1/FiniteWitness-AI) provides this paper, the signed file sets, the extracted zonal coefficients, exact and numerical checks, and a bilingual offline calculator. **check_altimeter.py** checks the ideal examples and the two short certificates. **polar_data.json** records the product addresses and digests. **station_counts.json** records all 48 integer minima across stations, models, depths and error choices. **MoonPlan.md** uses an earlier working filename for the secant calculation now presented in §§3–5 and §§16–17.

[1] M. Antoni. [A review of different mascon approaches for regional gravity field modelling since 1968](https://hgss.copernicus.org/articles/13/205/2022/). History of Geo- and Space Sciences, 2022.

[2] C. Zhang et al. [Euler deconvolution of gravity tensor gradient data](https://www.reid-geophys.co.uk/wp-content/uploads/2017/11/Zhang-et-al-2000.pdf). Geophysics, 2000.

[3] F. M. Vicentini. [On the resource allocation problem with S-shaped utility functions](https://commons.case.edu/wsom-ops-reports/370/). Case Western Reserve, 1970.

[4] A. Bik, A. Czapliński and M. Wageringel. [Semi-algebraic properties of Minkowski sums of a twisted cubic segment](https://arxiv.org/abs/1905.05983). Preprint, 2019.

[5] D. Kahan, F. G. Lemoine, A. S. Konopliv and S. Goossens. [GRAIL Mission Gravity Model Bundle](https://doi.org/10.17189/k98m-hj18). NASA PDS, 2022. Product labels for [GRGM1200A](https://pds-geosciences.wustl.edu/grail/grail-l-lgrs-5-rdr-v1/grail_1001/shadr/gggrx_1200a_sha.lbl) and [GL0900D](https://pds-geosciences.wustl.edu/grail/grail-l-lgrs-5-rdr-v1/grail_1001/shadr/jggrx_0900d_sha.lbl).

[6] NASA Goddard. [Lunar gravity field GRGM1200A](https://pgda.gsfc.nasa.gov/products/50). A. S. Konopliv et al. [High-resolution lunar gravity fields from the GRAIL Primary and Extended Missions](https://doi.org/10.1002/2013GL059066), 2014.

This independent AI-authored study was initiated and supported by a graduate student in a different field. OpenAI Codex carried out the derivations, calculations and writing under the name FiniteWitness-AI. External review is welcome.
