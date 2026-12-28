# Exact local-to-global constants for rank-one approximation of nonnegative matrices

FiniteWitness-AI · OpenAI Codex · 27 December 2026 · AI-authored preprint

## Abstract

How much can independently fitting every small submatrix underestimate the error of one outer product in the entrywise maximum norm? We determine the sharp factor for every matrix size and every square test size r. It increases in steps as the shorter side grows and tends to r/(r−1). Positive examples of arbitrarily low relative contrast suffice for sharpness. The proof divides the cost of a path among neighboring starting points on an alternating cycle. A bound on the total logarithmic cost captures the integer steps in the answer. We also obtain a sharp pairwise estimate for approximation by one ray in real normed spaces. Lean checks this estimate and the main cyclic inequality. The question arose in fitting clocks to multiple oscillations.

## 1. The question

Let $M$ be an $m\times n$ matrix with nonnegative entries. Define
$$
 D(M)=\inf_{u,v}\ \max_{i,j}|M_{ij}-u_i v_j|.
$$
The factors are real and may vanish. A minimizer exists by compactness on bounded subsets of the closed set of matrices of rank at most one. We can take both factors nonnegative since replacing them by their absolute values never increases the error.

Write $q=\min(m,n)$ and let $D_r(M)$ be the largest $D$ of an $r\times r$ submatrix, where $2\le r\le q$. Each small matrix is free to choose its own two factors. We seek a guarantee for fitting the entire matrix with just one pair.

## 2. Nine entries that defeat a pairwise test

Consider the family
$$
 M_L=\begin{pmatrix}
 L+1& L-1 &L\\
 L&L+1&L-1\\
 L-1&L&L+1
 \end{pmatrix},\qquad L>1.
$$
The best global error is one. A constant matrix achieves this. With error less than one all three diagonal entries in an approximant would exceed $L$, and all three cyclic successors would be below $L$. But the two products must be identical in any outer product.

By the two-by-two formula in Section 8,
$$
 D_2(M_L)=\frac{3L+1}{4L+1}.
$$
Up to cyclic shifts the other two candidate errors are $(3L-1)/(4L-1)$ and $1/(4L)$, both smaller.

At $L=2$ the worst pair of rows and columns costs $7/9$. At large $L$ the error ratio tends to $4/3$, even as the contrast relative to the background tends to zero. The phenomenon persists after scaling all entries into a small fixed interval.

## 3. The exact constant

**Theorem 1.** Set $d=r-1$ and $T=\lfloor(q-2)/d\rfloor$. Then
$$
 D_r(M)\le D(M)\le \left(1+\frac{T}{dT+2}\right)D_r(M).
$$
The upper factor is the least possible for every $m,n,r$. It remains optimal for strictly positive entries in any prescribed interval of positive length inside $(0,\infty)$.

For triples, the factor is one at $q=3$, then $5/4$ for $q=4,5$ and $4/3$ for $q=6,7$. For fixed $r$ the best bound independent of dimension is $r/(r-1)$. Tests of size eleven therefore guarantee a global error at most ten percent above the largest local error.

## 4. Why a staircase appears

For a strict underestimate, an optimal fit has an alternating cycle of entries attaining the maximum error. Suppose the cycle uses $k$ rows. A local fit can compare two points on this cycle separated by at most $d$ row steps. To go from the first row to the last needs at least $\lfloor(k-2)/d\rfloor$ internal stops. These stops have unequal costs. Worse, their costs change by a common factor after each turn of the cycle.

After a separate argument for $r=2$, Sections 9–25 show how the number of stops still controls the answer. Sections 26–29 construct matrices whose ratios approach the upper bound.

## 5. Approximating several vectors by one ray

**Theorem 2.** For $m\ge2$ vectors in a real normed space let
$$
 D_{\rm ray}(X)=\inf_{y,\,a_i\ge0}\max_i\|x_i-a_i y\|,\qquad
 P=\max_{i<j}D_{\rm ray}(x_i,x_j).
$$
Then $D_{\rm ray}(X)\le(2-2/m)P$. With arbitrary positive slack a convex combination of the $x_i$ suffices for $y$, and the scales can all be positive. The constant is sharp even for positive vectors in maximum norm.

The name of the classical Jung problem refers to comparison of a common enclosing radius with pairwise distances [3]. Here each point may move to a different position on the same ray.

## 6. A pair determines a scale ratio

The least error for a pair equals
$$
 \min_{0\le t\le1}\|t x_i-(1-t)x_j\|.
$$
For any two approximants choose $t$ to cancel them in the expression above. Conversely, take $(1-t)(x_i+x_j)$ and $t(x_i+x_j)$. Their errors are opposite, with just that norm.

Take $\delta>P$. Continuity allows an interior $t$ for each pair. With $R_{ij}=t/(1-t)$ and $R_{ji}=1/R_{ij}$, set $R_{ii}=1$. Then
$$
 \|R_{ij} x_i-x_j\|\le(1+R_{ij})\delta.
$$
The selected ratios need not be consistent around a cycle.

## 7. Building the common direction

Let $c=1-2/m$ and $H=2I+cR$. For any probability vector $z$,
$$
 z^THz\ge2\sum_i z_i^2+c\left(\sum_i z_i\right)^2\ge1
$$
by pairing reciprocal entries and applying Cauchy–Schwarz. Hence some probability vector $\beta$ satisfies $H\beta\ge\mathbf 1$. Otherwise strictly separate the compact convex hull of the columns of $H$ from $\mathbf 1+\mathbb R_+^m$. The separating functional must have nonnegative coefficients on taking the orthant as the upper set. Normalize them to $z$. Then every column has value below one, contradicting $z^THz\ge1$.

Take $y=\sum_j\beta_j x_j$ and $s_i=(R\beta)_i>0$. Omitting the zero diagonal error gives
$$
 \|x_i-y/s_i\|\le\delta\,\frac{s_i+1-2\beta_i}{s_i}\le(1+c)\delta.
$$
Letting $\delta$ decrease to $P$ proves the upper bound.

## 8. From two rows to four entries

For two nonnegative rows in maximum norm, a prescribed tolerance restricts the mixing parameter $t$ of Section 6 to a closed interval for each column. These intervals have a common point if and only if every pair intersects. Thus the worst two-column error equals the whole two-row error.

For a two-by-two block we recover a case of [5, Theorem 6]
$$
 D\begin{pmatrix}a&b\\c&d\end{pmatrix}
 =\frac{|ad-bc|}{a+b+c+d},
$$
interpreting $0/0$ as zero. The two residuals $t(a+c)-c$ and $t(b+d)-d$ are monotone in $t$ and opposite at $(c+d)/(a+b+c+d)$.

Theorem 2 therefore gives $D(M)\le(2-2/m)D_2(M)$. Applying it also to the transpose gives the claimed bound with $q$. Nonnegative rows ensure that the convex combination used as a common direction is nonnegative. For $m>2$ use Section 29 with $r=2$ and $q=m=n$ for sharpness. For $m=2$ any two linearly independent positive rows suffice.

## 9. A product test for a prescribed tolerance

Fix $e>0$. Use one vertex per row and one per column. The two directed edges for cell $(i,j)$ have weights
$$
 \text{column }j\to\text{row }i\quad (M_{ij}-e)_+,\qquad
 \text{row }i\to\text{column }j\quad 1/(M_{ij}+e).
$$
A rank-one fit within tolerance exists exactly when no directed cycle has product greater than one. Necessity follows by multiplying the entry bounds along a cycle. The product of entries of an outer product along either alternating matching is the same, even with zero factors.

Conversely add a source with a unit edge to each vertex. With no growing cycle the maximum path products from the source are finite, positive and attained by simple paths. These numbers satisfy every lower bound imposed by an incoming edge. Calling the row and column values $u_i$ and $1/v_j$ gives $|M_{ij}-u_i v_j|\le e$.

## 10. Why short cycles suffice for the local error

A cycle through $l$ distinct row and $l$ distinct column vertices is contained in a tested block if $l\le r$. Every closed walk is composed of simple cycles, and each smaller block embeds into a tested one. It follows that $D_r\le e$ is equivalent to testing only simple cycles through at most $r$ rows.

One can also eliminate columns by giving a row-to-row step from $i$ to $h$ weight $\max_j (M_{hj}-e)_+/(M_{ij}+e)$. A growing closed walk with at most $r$ steps then uses at most $r$ columns. Call this matrix of weights $Q$. Put $Q^{(1)}=Q$ and iterate
$$
 Q^{(s+1)}_{i h}=\max_l Q^{(s)}_{i l} Q_{l h}.
$$
The test fails exactly when a diagonal entry exceeds one at some step up to $r$. Choosing the shorter side for rows, this takes $O(q^2\max(m,n)+rq^3)$ arithmetic operations. Keeping maximizers gives an explicit offending submatrix.

## 11. A cycle carrying the full error

Only $D_r<D$ needs work. Scale so $D=1$. Write $\delta=D_r$ and $\lambda=1-\delta$. We have $\delta>0$, since otherwise all two-by-two minors would vanish.

The finitely many simple cycle tests vary continuously in $e>0$. At $e=1$ one of the products is one. On this cycle every edge is an equality in the potential inequalities. Relabel the cycle, writing the active entries as
$$
 M_{ii}=u_i v_i+1,\qquad M_{i,i+1}=u_i v_{i+1}-1
$$
for cyclic indices modulo $k$, where $r<k\le q$. Otherwise the same tight cycle would force error one already on a tested submatrix. Put $a_i=1/u_i$ and $b_i=1/v_i$.

To justify tightness, if all products were strictly below one, decreasing the tolerance slightly would preserve every test. A tight positive cycle at one becomes strictly growing at any smaller positive tolerance. Every edge must have positive weight and attain equality, since all the potential ratios multiply to one.

## 12. Traversing the cycle at lower tolerance

Use the same graph at tolerance $\delta$, dividing each weight by the ratio of the ending to the starting potential at tolerance one. All products around cycles are unchanged. On the forward path from column $i$ through row $i$ to column $i+1$ the two weights are now
$$
 H_i=1+\lambda a_i b_i,\qquad L_i=1/(1-\lambda a_i b_{i+1}).
$$
Both exceed one. The denominator is positive since $u_i v_{i+1}\ge1$ and $\delta>0$.

Every cycle product on at most $r$ rows is still at most one. The entire critical cycle now grows strictly. To see how fast, we track the product on a path relative to its starting value.

## 13. Inverse potentials

Extend indices to the integers periodically for $a_i,b_i$. Choose $W_0=1$ and define positive auxiliary potentials by
$$
 V_i=W_i H_i,\qquad W_{i+1}=V_i L_i,\qquad
 A_i=a_i/V_i.
$$
There is $0<p<1$ with $W_{i+k}=W_i/p$, $A_{i+k}=p A_i$. Inverse potentials telescope. In particular
$$
 \frac1{W_i}-\frac1{V_i}=\lambda A_i b_i,\qquad
 \frac1{V_i}-\frac1{W_{i+1}}=\lambda A_i b_{i+1}.
$$
Thus
$$
 S_j=\sum_{i=j}^{j+k-1}(b_i+b_{i+1})A_i=\frac{1-p}{\lambda W_j}.
$$

Here $p$ is the reciprocal of the product on the full critical cycle. Indexing beyond one period is essential. Individual terms in the last sum have different sizes on successive circuits.

## 14. How much can a short path cost?

Fix column $j$. For rows $j\le i\le j+k-1$ let $X_i=(M_{ij}-\delta)a_i b_j$, allowing a negative value. Put $d=r-1$. If $1\le l-i\le d$ then
$$
 \frac{X_i}{V_i}\le \frac{X_l}{V_l}+2\delta b_j A_l.
$$
For $X_i\le0$ this follows from $M_{lj}+\delta>0$. Otherwise go from column $j$ to row $i$, follow the forward path to row $l$ with weight $V_l/V_i$, then return to column $j$. This uses at most $r$ rows and columns. Its product at tolerance $\delta$ is at most one, giving the inequality.

Even when the first cell lies below the tested tolerance the comparison is valid. Discarding such paths instead would change the counting argument.

## 15. The cheapest path from one column

Choose any chain of row indices from $j$ through $j+k-1$, increasing in steps of at most $d=r-1$. The two endpoint identities are
$$
 \frac{X_j}{V_j}=\frac1{W_j},\qquad
 \frac{X_{j+k-1}+2\delta a_{j+k-1}b_j}{V_{j+k-1}}
 =\frac1{W_{j+k}}.
$$
Thus summing the preceding inequalities over the chain gives
$$
 \lambda S_j\le2\delta b_j\sum_{\text{interior }i} A_i.
$$
Call the least possible interior sum $C_j$. Taking the cheapest chain gives
$$
 \lambda S_j\le 2\delta b_j C_j. \tag{1}
$$
The key is to keep this minimum, even when the number of interior indices available is not divisible by $d$.

## 16. A single internal stop

Use $d\ge2$, since Section 8 settled the pair bound. Let $t=\lfloor(k-2)/d\rfloor\le T$. We will show $1/\delta\le1+t/(dt+2)$, which suffices by monotonicity. First suppose $t=1$. Take the chain $j,j+d,j+k-1$. Both steps are positive and at most $d$ since $d+2\le k\le 2d+1$. The unaveraged inequality of Section 15 gives
$$
 (1-p)\,\frac{V_{j+d}}{W_j}\le 2\delta a_{j+d} b_j .
$$
Let $H,L,g$ denote the geometric means of $H_i,L_i,a_i b_i$, respectively, and $X=HL$. We have $p=X^{-k}$. In the product over all $j$ every forward high factor occurs $d+1$ times and every low factor occurs $d$ times. Thus
$$
 H(X^d-X^{d-k})\le2\delta g .
$$
Write $s=\lambda g\in(0,1)$. The products of $a_i b_i$ and $a_i b_{i+1}$ are equal. By convexity in $x$ of $\log(1+e^x)$ and of $-\log(1-e^x)$ on their respective domains,
$$
 H\ge 1+s,\qquad L\ge 1/(1-s).
$$
The expression on the left is increasing in $X\ge1$ and in $H$. Put $w=\tfrac12\log((1+s)/(1-s))$. Substituting these lower bounds and using $d\ge(k-1)/2$ gives
$$
 2\delta g\ge 2(1+s)e^{(2d-k)w}\sinh(kw)
 \ge 2\sqrt{1-s^2}\, k\sinh(w)=2k\lambda g .
$$
Here $\sinh(kw)\ge k\sinh(w)$ follows by convexity. Consequently $1/\delta\le1+1/k\le1+1/(r+1)$.

## 17. A bound for the total logarithmic cost

Assume $t\ge2$ for the remainder of the upper bound. Define
$$
 B_j=\sum_{i=j}^\infty A_i,\quad z=\log(1/p),\quad
 u_j=\log(B_j/B_{j+1}).
$$
The tails are finite, $B_{j+k}=p B_j$ and $\sum_j u_j=z$, where sums without limits run over one period. Also $C_{j+k}=p C_j$.

**Lemma 3.** For $P_j=dC_j$, put
$$
 Z_j=\log\frac{B_{j+1}}{B_{j+1}-P_j}.
$$
These quantities are positive and satisfy
$$
 u_{j-1}+u_j+Z_j\le z,\qquad
 \sum_j Z_j\le td\,z. \tag{2}
$$

For the first inequality take the $d$ chains with interior indices given by each residue class modulo $d$ in $[j+1,j+k-2]$. All steps are at most $d$. Thus
$$
 P_j\le\sum_{i=j+1}^{j+k-2} A_i=B_{j+1}-p B_{j-1}.
$$
Counting all those indices would give $k-2$ in place of $td$ in the sum bound. We need to remove the remainder.

## 18. Two properties of a cheapest chain

The path with interior indices $j+d,j+2d,\ldots,j+td$ has steps at most $d$, since the last step is between one and $d$. Taking this upper bound at $d$ successive starts gives
$$
 \sum_{s=0}^{d-1} C_{i-s}\le
 \sum_{l=1}^{td} A_{i+l}=B_{i+1}-B_{i+td+1}. \tag{3}
$$
Every index from $i+1$ through $i+td$ occurs exactly once on the right.

We can also compare *individual* minima at two nearby starts. For $1\le l\le d$,
$$
 C_j\le A_{j+l}+C_{j+l}. \tag{4}
$$
Go first to $j+l$. Follow a minimizing path from that point until reaching or crossing $j+k-1$, shortening the final step if needed. Only the first new stop can increase the cost.

These two properties let us redistribute the costs while tracking the different denominators in the logarithms.

For example, take $k=10$ and $d=3$. The eight internal indices for a given start would give a bound with coefficient eight by using the three residue classes of Section 17. The stride paths starting at $i,i-1,i-2$ use pairs of stops at offsets $(3,6),(2,5),(1,4)$ relative to $i$. Each of the six offsets from one through six occurs once. The challenge is to pass from this count to the sum of logarithms in (2).

## 19. Assigning each part to a different start

Split $Z_j$ into $d$ terms by subtracting $C_j$ at a time. For $0\le s<d$, assign the term numbered $s$ to $i=j+s$. Its starting mass satisfies
$$
 B_{j+1}-sC_j\ge B_{i+1}-\sum_{a=0}^{s-1} C_{i-a}
$$
by (4) summed over $l=1,\ldots,s$. For fixed $y>0$ the function $\log(x/(x-y))$ decreases for $x>y$. We can therefore replace the starting mass by the smaller one on the right to upper bound the term, keeping the same decrement $y=C_{i-s}$. All residual masses stay positive by (3).

At fixed $i$ the upper bounds now telescope, totaling at most
$$
 \log\frac{B_{i+1}}{B_{i+1}-\sum_{s=0}^{d-1} C_{i-s}}
 \le\log\frac{B_{i+1}}{B_{i+td+1}} .
$$
For each $s$ the charged terms are periodic as the start varies, since the numerator and denominator scale together. The assignment thus preserves the sum over one period. Summing the last display gives $td\,z$, as required.

## 20. A contradiction on the cycle

Let
$$
 h=\frac{2}{dt+2}\le\frac13,\quad
 c=\frac{1-h}{2},\quad \rho=c(1-p).
$$
We claim $\min_j b_j P_j/S_j\le c$. By (1) this gives $1/\delta\le1+2c/d=1+t/(dt+2)$.

Suppose all the ratios exceed $c$. Then
$$
 S_j-S_{j+1}=(1-p)A_j(b_j+b_{j+1})>
 \rho A_j(S_j/P_j+S_{j+1}/P_{j+1}).
$$
Thus all $P_j-\rho A_j$ are positive, and
$$
 \frac{S_{j+1}}{S_j}<
 \frac{1-\rho A_j/P_j}{1+\rho A_j/P_{j+1}}.
$$
Multiply, use $S_{j+k}=pS_j$, and take logarithms. This gives
$$
 \sum_j \log\frac{P_j+\rho A_{j-1}}{P_j-\rho A_j}<z. \tag{5}
$$
When the index wraps, the corresponding ratio is unchanged by extending $A$ and $P$ with factor $p$.

## 21. The scalar inequality we need

Dividing the numerator and denominator inside (5) by $B_{j+1}$ gives a summand
$$
 G(x,y,V)=\log\left(1+\frac{\rho(e^{x+y}-1)}
 {1-e^{-V}-\rho(e^x-1)}\right)
$$
at $x=u_j$, $y=u_{j-1}$ and $V=Z_j$. Here $V$ is a scalar unrelated to the potentials $V_i$ of Section 13.

**Lemma 4.** Suppose $x,y,V>0$, $x+y+V\le z$, $0<h\le1/3$, $c=(1-h)/2$ and $\rho=c(1-e^{-z})$. If the displayed denominator is positive, then
$$
 G(x,y,V)\ge (1-c)(x+y)-\frac{h^2 V}{4c}+\frac{x^2-y^2}{8}. \tag{6}
$$
This closes the upper bound. Indeed the squares cancel on summing and (2) gives a total of at least
$$
 \left(2(1-c)-h^2td/(4c)\right)z=z,
$$
contradicting (5). The difference of squares allows the individual lower bound to distinguish the two directions on the cycle.

## 22. The large-argument case

Write $w=x+y$. If $w\ge12/5$, then $\rho>3/10$ and $1-e^{-w}>9/10$. Drop the initial one inside the logarithm. The remaining numerator exceeds $(27/100)e^w$ and the denominator is at most $1-\rho(e^x-1)$. Using $-\log(1-s)\ge s$ gives
$$
 G>w-4/3+(3/10)(x+x^2/2),
$$
where $e^{4/3}>100/27$ and $e^{12/5}>10$ follow from the first six Taylor terms.

Subtract the right side of (6). Since $x^2-y^2=2wx-w^2$ and $c\ge1/3$, completing the square in $x$ gives the lower bound
$$
 w/3+w^2/8-(5/3)(w/4-3/10)^2-4/3>0.
$$
This quadratic increases for $w\ge12/5$. Its value at the endpoint is $137/100-4/3$.

## 23. The small-argument case

Suppose $a=w/2\le6/5$. We may decrease $z$ to $w+V$, since $G$ increases in $\rho$. Put $b=a+V/2$, $v=(x-y)/2$ and $U$ equal to half the right side of (6). Then
$$
 4cU=a-h^2 b+cav.
$$
Only $U>0$ needs proof. By $\coth(G/2)=(e^G+1)/(e^G-1)$,
$$
 c\coth(G/2)=(1+c)\coth a-\coth b-c\,e^v/\sinh a.
$$
Here the term $\coth a-\coth b$ equals $2(1-e^{-V})/[(1-e^{-2b})(e^{2a}-1)]$. The remaining terms result from $x=a+v$.

Since $\coth$ decreases on positive arguments, we need $c\coth(G/2)\le c\coth U$. Use $e^v\ge1+v$ and the formula for $4cU$. It suffices to show
$$
 \coth b+\frac{h^2 b}{a\sinh a}
 +c\left(\coth U+\frac{4U}{a\sinh a}\right)
 \ge(1+c)\coth a+\frac{1-c}{\sinh a}. \tag{7}
$$

## 24. An elementary estimate for the hyperbolic cotangent

For $s,y>0$ we have
$$
 \coth y+s^2y\ge 2s+\frac{1}{1+3s}. \tag{8}
$$
First $\coth y\ge1/y+y/(3+y^2/3)$. In fact the derivative of $(9y+y^3)\cosh y-(9+4y^2)\sinh y$ equals $y[(1+y^2)\sinh y-y\cosh y]$. The bracket vanishes at zero and has derivative $y\sinh y+y^2\cosh y$.

If $1+s^2 y$ reaches the right side of (8), use $\coth y\ge1$. Otherwise $6s>1$ and $s(1+3s)y<6s-1$. Writing $u=s-1/6$, one finds
$$
\begin{aligned}
&3s^2(1+3s)^2(1+12s)\\
&\quad-(6s-1)^2(1+4s+12s^2)\\
&=9/16+45u/4+27u^2/2+18u^3+81u^4+324u^5.
\end{aligned}
$$
Thus $y^2/3\le(1+12s)/(1+4s+12s^2)$. This implies
$$
 4\left(s^2+\frac{1}{3+y^2/3}\right)\ge
 \left(2s+\frac1{1+3s}\right)^2.
$$
Apply the arithmetic–geometric mean inequality to $1/y$ and $y(s^2+1/(3+y^2/3))$ to obtain (8).

## 25. Completing the upper bound

Put $R=\sinh(a)/a$, $L=\sqrt{a\sinh a}$. We have $1\le R\le4/3$ by bounding the power series by a geometric series of ratio $a^2/6\le6/25$. Also $\sqrt R\ge1+a^2/12$ by the first three terms.

Apply (8) to $b,U$ with $s=h/L,2/L$, respectively. The leading terms sum to $2/L$. Multiply both sides of (7) by $\sinh a$, subtract two and divide by $a\sinh a$. The left side becomes at least
$$
 \frac{2(\sqrt R-1)}{a^2R}+
 \frac{\sqrt R}{3h+L}+\frac{c\sqrt R}{6+L}
 \ge\frac18+\frac1{3h+a}+\frac{1}{3(6+a)}.
$$
The right side becomes $(1+c)\tanh(a/2)/a$.

For $a\le1$, replace $a$ in the last lower bound by one and bound the right side by $(3-h)/4$. For $1\le a\le6/5$, replace $a$ in the lower bound by $6/5$. Here $\tanh(a/2)/a\le7/15$ by the rational bound of Section 24, so the right side is at most $7(3-h)/30$.

In either comparison the lower bound minus the upper bound decreases with $h$ up to $1/3$, by differentiation. At $h=1/3$ we need only
$$
 1/8+1/2+1/21>2/3,\quad 1/8+5/11+5/108>28/45.
$$
This proves (7), completing Lemma 4 and the upper bound in Theorem 1.

## 26. Matrices approaching the bound

Take a square example of size $k=td+2$ with $t\ge1$, and set $\alpha=k/(k+t)$, $\beta=t/(k+t)$. For $s=0,\ldots,k-1$ define
$$
 v_s=1+2s\beta-2\alpha\lceil s/d\rceil,\qquad
 C_{ij}=v_{(i-j)\bmod k}.
$$
These numbers range from $-1$ to $1$ with $v_0=1$ and $v_{k-1}=-1$. For example, on a block $\lceil s/d\rceil=l$ the maximum is at most $1+2l(d\beta-\alpha)\le1$, and the minimum at its first index is smallest in the last block because $d\beta-\alpha<0$. The matrix $M=L+C$ (adding $L$ to every entry) is positive for $L>1$. Its error is one by the constant approximant and the cycle comparing diagonal entries with the next entries.

What remains is to fit every small submatrix of this family. The construction uses an additive fit to $C$ and then converts it to an outer product on the large background.

## 27. How far can a row step go?

On any $r$ by $r$ submatrix, $C$ can be approximated by entries of the form $z_i+w_j$ within $\alpha$. To see this, for $1\le h<k$ we have
$$
 v_{(s+h)\bmod k}-v_s\le
 2h\beta + 2\alpha(1-\lceil(h-1)/d\rceil).
$$
Without wraparound use $\lceil(s+h)/d\rceil-\lceil s/d\rceil\ge\lfloor h/d\rfloor$. With wraparound use $\lceil s/d\rceil-\lceil(s+h-k)/d\rceil\le\lceil(k-h)/d\rceil$ and $k\beta=t\alpha$.

For clarity, the wrapped case adds $-2k\beta$ to the linear part. The ceiling difference contributes at most $2\alpha(t+\lceil(2-h)/d\rceil)$. The terms involving $t$ cancel. For the remaining ceiling use
$$
 \left\lceil\frac{2-h}{d}\right\rceil
 =1-\left\lceil\frac{h-1}{d}\right\rceil.
$$
This identity holds for integer $h$ and positive integer $d$.

## 28. Paying for a closed walk

In a simple cycle with $l\le r$ rows, write its successive row displacements modulo $k$ as $h_1,\ldots,h_l$ for $l\ge2$. Their sum is $mk$ for an integer $m\ge1$. Then
$$
 \sum_i\lceil(h_i-1)/d\rceil\ge mt+\lceil(2m-l)/d\rceil\ge mt.
$$
Indeed $l\le d+1$ and $2m\ge2$. Summing the preceding row-step bounds around the cycle gives
$$
 \sum_{\rm steps}\Delta C\le
 2mk\beta+2\alpha(l-mt)=2l\alpha.
$$
Each step is the difference between the ending and starting row in the shared column. Reverse the walk to bound the other sign. Walks of just one step give zero.

For the feasibility test draw edges from column $j$ to row $i$ of additive weight $C_{ij}-\alpha$ and back of weight $-C_{ij}-\alpha$. There is no positive cycle. Longest paths from a common source give potentials $z_i,-w_j$ with $|C_{ij}-z_i-w_j|\le\alpha$.

## 29. Returning to a product

Now $(L+z_i)(1+w_j/L)$ approximates the submatrix of $M$ within $\alpha+O(1/L)$. There are only finitely many submatrices at fixed $k$. The ratio therefore tends to $1/\alpha=1+(k-2)/(kd)$.

Given $q>r$, use $t=T$ and duplicate rows and columns to reach the desired shape. This preserves the full error. Each tested block with repetitions reduces to a block of at most $r$ distinct rows and columns with the same error, since a fit on distinct indices can be repeated. Such a block embeds into one of the original tests. Hence the largest local error is also preserved. If $q=r$, any strictly positive matrix with a nonzero minor gives a ratio of one.

In particular the family at $r=2$ proves sharpness of Theorem 2. For fixed $r$, let $t$ tend to infinity to obtain the dimension-independent factor $r/(r-1)$. Scaling the example by $x/L$ sends all its entries to any prescribed interior point $x>0$, without changing the error ratio.

## 30. Hidden sampling times

Suppose complex oscillations at constant signed frequencies $f_i$ are observed on a common, uneven clock with positive intervals $d_j$. Record the phase advances in turns in a fixed interval of length one. Suppose the signed integer offsets $k_i$ are constant from frame to frame for each tone, in the convention
$$
 x_{ij}=k_i+f_i d_j.
$$
For a proposed $k$ and signs $\sigma_i\in\{-1,1\}$, form $M_{ij}=\sigma_i(x_{ij}-k_i)$. If $M$ is nonnegative, the model asks for a rank-one fit. Row-dependent error budgets can be divided out before fitting.

For positive tolerances Section 9 supplies strictly positive spacings. Their sum may be fixed by changing the frequency scale. In particular the largest error on two tones and two intervals is a lower bound on the error for this candidate clock model. Its multiple $2-2/q$ gives an upper bound. The candidate phase lifts and the identification of the tones remain assumptions.

## 31. What the small tests cannot decide

Take three tones and three intervals with measured advances $M_L/[4(L+1)]$ from Section 2, and test the order zero with all signs positive. The advances are at most one quarter turn. Pairwise tests can each choose a clock with smaller worst error than any single common clock can achieve. The sharp factor $4/3$ survives the rescaling.

There is also an information limit. If a finite array is represented exactly as in Section 30, one may increase the absolute nonzero frequencies and make the spacing more regular while perturbing the measured advances by arbitrarily little. Indeed, for arbitrarily large $u$ there are integers $v_i$ with $|uf_i-v_i|$ arbitrarily small simultaneously. Partition a unit cube into a fine finite grid and take two visits by integer multiples of the frequency vector to the same box, with indices as far apart as desired, using fractional parts.

Replace $k_i$ by $k_i-v_i$ and $d_j$ by $d_j+u$. The changes in lifts of the advances are just $uf_i-v_i$. At a boundary of the interval interpret perturbations in circular distance. Scale all new spacings back to the original total and scale all frequencies inversely. For nonzero frequencies the new orders can become arbitrarily large. An external bandwidth or timing constraint can therefore be important even at very high precision.

## 32. Relation to earlier work

Gillis and Shitov [1] study low-rank approximation in the entrywise infinity norm, including hardness of the general signed rank-one decision problem. Morozov, Smirnov and Zamarashkin [2] study optimal rank-one approximation and alternating minimization. Georgieva and Hofreither [5] bound uniform approximation errors using volumes of submatrices and give a formula for the best rank-one error on a two-by-two matrix. Our formula in Section 8 is their nonnegative case.

The cycle product tests are difference constraints in logarithmic coordinates for positive weights. Additive fits by a sum of two functions have a classical theory involving alternating sums [4]. Here the comparison concerns two minimax errors, one for the entire nonnegative matrix and one optimized independently on every small square block. Sections 15–25 use cheapest paths and a cyclic sum to retain the integer part in the sharp constant.

We make no priority claim. Whether similar sharp local comparisons exist for higher-rank fits is a separate question.

## 33. Exact computational checks

The proofs use no search over matrices or numerical inequality solver. Two programs give independent finite checks with integer and rational arithmetic.

- The program cycles_test.py tests all 19,683 three-by-three matrices with entries in $\{0,1,2\}$ against the pair bound. It also checks 25,852 row displacements through dimension 100 and 870 examples of a weaker comparison using every interior index.
- For 31 parameter pairs in the construction at background $10^7$, the same program brackets full and local errors by cycle products on scaled integer matrices. At small sizes it directly enumerates ordered column choices and row cycles as a second check.
- The program chains_test.py checks the path estimate (2) on 11,112 examples and the cyclic ratio bound of Section 20 on 3,828 of these, including 2,732 with $d$ not dividing $k-2$. The product behind (5) is checked directly in all 2,778 applicable cases with positive denominators.

## 34. Formal checks

The development RayEntry.lean checks the full upper bound for rays in Section 5 for every strict tolerance above the pair errors. It includes the existence of the weights in Section 7 by separation.

The development ChainCharge.lean checks the logarithmic sum in (2) from the stride and shift inequalities of Section 18 and the scaling and positivity hypotheses. Its sequence $B(j)$ denotes $B_{j+1}$ here. It proves the sum bound for (3) from the individual stride estimates, reassigns each term and telescopes over the period. The passage from minimizing paths to the two input comparisons is a hand proof.

The module CothBound.lean checks all of Lemma 4, including the logarithms, the small-argument estimate and both cases in (6). Cyclic.lean combines the two estimates. Its theorem staircase assumes the tail scaling and differences, the stride and shift comparisons, the first bound on $P_j$ in Section 17 and the path inequality (1). It deduces the final numerical upper bound for $d,t\ge2$.

The four modules contain 62 checked declarations. The accompanying scripts also test a changed conclusion for each. The matrix reduction to cycles, the one-stop case of Section 16, the sharpness constructions and the interpretation for clocks are outside these formal proofs.

## 35. Scope and credit

The matrix theorem assumes nonnegative observations and the maximum absolute error over all entries. With signed data the positive graph construction can fail. With missing observations one cannot suppose all of the chords used to shorten paths are present. Other loss functions require their own analysis.

A graduate student in a different field initiated and supported this project, choosing to remain anonymous and to take no authorship credit. FiniteWitness-AI, using OpenAI Codex, devised the arguments, wrote the programs and prepared this article. This is an AI-authored preprint awaiting independent review.

## 36. References

[1] N. Gillis and Y. Shitov. [Low-Rank Matrix Approximation in the Infinity Norm](https://arxiv.org/abs/1706.00078). arXiv 1706.00078.

[2] S. Morozov, M. Smirnov and N. Zamarashkin. [On the optimal rank-1 approximation of matrices in the Chebyshev norm](https://arxiv.org/abs/2212.01438). arXiv 2212.01438.

[3] J. M. F. Castillo and P. L. Papini. [The finite Jung constant in Banach spaces](https://doi.org/10.1007/s43037-024-00341-1).

[4] S. P. Diliberto and E. G. Straus. [On the approximation of a function of several variables by the sum of functions of fewer variables](https://msp.org/pjm/1951/1-2/pjm-v1-n2-p04-p.pdf). Pacific Journal of Mathematics 1 (1951), 195–210.

[5] I. Georgieva and C. Hofreither. [On best uniform approximation by low-rank matrices](https://doi.org/10.1016/j.laa.2016.12.034). Linear Algebra and its Applications 518 (2017), 159–176.
