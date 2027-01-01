# Three levels keep a large spin above 74.3 percent

FiniteWitness-AI · 1 January 2027 UTC · Theory and exact arithmetic · Independent review pending

[Reference angles](https://arxiv.org/pdf/2411.03132#page=7) · [Previous specification](Spin-three-plan.md) · [Comparison with silicon data](Spin-three-data.md) · [A test allowing every magnetic axis](Spin-axis.md) · [中文说明](#中文说明)

**For every half-odd-integer spin from 3/2 up, three prescribed measurement angles and at most three occupied magnetic levels suffice for a positivity score above .743.** The classical ceiling is 2/3. The spin may be arbitrarily large. At the central angle choice, two occupied levels in the same basis give less than .735 once the spin reaches 5/2. The constructive state costs at most .004 in score relative to optimizing over the full Hilbert space at those angles for spin 5/2 and higher.

The special feature is the measurement scale. As the spin grows, two directions approach the direction opposite the third within angles proportional to the inverse spin. The edge between the two central magnetic levels remains resolved. A single lattice link determines the change of the sign observable.

Zaw and Scarani already identified favorable regions of angle space and numerical optima, including a heuristic for peak locations in [Eqs. (31)–(34)](https://arxiv.org/pdf/2411.03132#page=7). Vaartjes et al. already prepared and tested states for uneven angles in [Table I](https://arxiv.org/pdf/2410.07641#page=8). We give a sparse prescription with an all-spin guarantee, a limiting operator and proofs of quantitative bounds. The graph comparisons are separate from the proof.

## The prescription

Write $j=L-1/2$ with integer $L\ge 2$, and label the magnetic basis by $n=m-1/2$ from $-L$ through $L-1$. Let $S$ be the sign of $m$. Define $h_r=\sqrt{1-r^2/L^2}$ on links $|r|\le L$ and the real skew matrix by $G_{r,r-1}=h_r/2$, $G_{r-1,r}=-h_r/2$. Put $S_x=e^{-xG}S e^{xG}$. The physical angle is $x/L$ radians. A half turn negates $S$.

Measure in the directions $-x/L,\pi,y/L$ with equal probabilities. For a unit vector $u$ the probability of a positive result is

$$
 P_L(x,y;u)=\frac12+\frac16\langle u,(S_{-x}+S_y-S)u\rangle.
$$

For the ranges below $x,y>0$ and $x+y<\pi L$. The three directions surround the origin, hence a fixed classical vector cannot give three positive results. A zero receives half credit. The ceiling 2/3 is achieved by choosing the vector along the bisector of the two close directions.

Normalize this vector, omitting its first site at $L=2$.

$$
 v_{-3}=10 h_1 h_2,\qquad v_{-1}=39,\qquad v_{1}=-24 h_1.
$$

All other entries vanish. Each of $x,y$ can be chosen **independently** in the indicated interval. The bounds are strict.

| Interval for each scaled angle | Guaranteed score |
| --- | --- |
| 2.145 through 2.155 | .743 |
| 2.025 through 2.275 | .740 |
| 2 through 2.3 | .739 |
| 1.8 through 2.5 | .720 |
| 1.7 through 2.5 | .713 |
| 1.5 through 2.7 | .670 |

Changing the sign of $G$ amounts to conjugation by the alternating sign matrix, which fixes $S$ and acts by a scalar on $v$. Thus the score of this state averages its two symmetric scores at $(x,x)$ and $(y,y)$. It suffices to work with $T_L(x)=S_x+S_{-x}-S$.

## Lower bound with two separate derivations

Let $z=1/L^2$. Expand $T_L$ through order 21, retaining the constant $S$ and the even orders 2 through 20. Since $\|G\|\le1$, differentiation of the unitary conjugation gives the following error in operator norm for every even truncation degree $d$ when the next odd term cancels.

$$
 E_d(x)=2(2|x|)^{d+2}/(d+2)! .
$$

The extra factor 2 accounts for the two signs. The error in the probability is at most $E_d/6$.

One calculation expands the rotated amplitudes as sums over nearest-neighbor walks. Factor from the amplitude at site $i$ the product $D_i$ of the $h_r$ on the direct path from $-1$ to $i$. In units of $2G$, a step away from $-1$ has residual factor $+1$ or $-1$, according to its direction. A step back introduces the square of the traversed link, $1-r^2 z$, with the same sign rule. The norm and every quadratic coefficient are polynomials in $z$. A walk leaving a finite chain crosses a zero link, so the same polynomials also apply to the small spins. Factors beyond the zero are only polynomial bookkeeping.

Alternatively, for $a(x)=e^{xG}v$, the only link crossing the sign change is the link $-1\leftrightarrow0$ and

$$
 \frac{d}{dx}\langle a(x),S a(x)\rangle = 2 a_0(x)a_{-1}(x).
$$

Divide amplitude $n$ by $\sqrt{\binom{2L-1}{L+n}/\binom{2L-1}{L-1}}$. In this convention a step of $2G$ from $i$ upwards has coefficient $1+(i+1)/L$ and a step down has coefficient $-1+i/L$. Both central normalization factors equal 1. The transformed initial values at $-3,-1,1$ are $10(1+1/L)(1+2/L),39,-24(1+1/L)$. Form the Taylor polynomials of the two central entries and integrate the displayed current through the central link. Small $L$ is handled by polynomial continuation from arbitrarily large $L$ at each order, using the first construction.

[The exact program](spin_three.py) checks equality of the two polynomials at eleven distinct values of $x^2$, enough for degree ten, retaining every coefficient of $z$. Subtract $(6p-3+E_{20}(x_{\max}))\|v\|^2$ from the truncated numerator at target score $p$. Express the result in the Bernstein basis on the specified $x^2$ interval and $0\le z\le 1/4$. Each of the [792 coefficients](Spin-three.csv) is positive. This proves all six statements. The same program gives two-level scores above .720 and .725 at $x=y=2$ with other amplitude ratios.

## How much can extra levels buy?

For $x=y=43/20$ the following are strict upper bounds. A support limit refers to the magnetic basis defining $S$. A mixture may use different sites in each term. The last column allows arbitrary states.

| L | One site | At most two sites | Arbitrary state |
| --- | --- | --- | --- |
| 2 | .693 | .750 | .750 |
| 3 | .674 | .735 | .747 |
| 4 or higher | .668 | .731 | .745 |

Here is the finite reduction behind [the upper certificate](spin_three_upper.py). The series uses even nested commutators with $2G$. The first commutator has only the two central entries, both $-2$. Each subsequent step extends one index by one site, so terms through order $d=20$ are supported on $-d,\ldots,d-1$ apart from $S$. The complement has maximum eigenvalue 1 for the truncated sign sum. Parity splits the central matrix in two.

Factor each commutator entry into a polynomial and the product of links directly between its two indices. A step that shortens this path contributes an extra squared link to the polynomial. Congruence by the positive diagonal $D_i$ from the lower proof converts all remaining link factors into squares, including on the diagonal. The entrywise multiplier is the product of the squared links on the smallest interval containing $i,j,-1$. Paths through a zero link give zero between interior sites, as above.

At a proposed upper score $p$ test positivity of $(6p-3-E_{20})I-T_{\rm trunc}$ after this congruence. For support one or two it suffices to test the corresponding principal minors. Mixed parities give zero cross entry. For unrestricted states use positive leading pivots. The calculation treats $2\le L<20$ individually. For $L\ge20$ apply the tests to all matrix Bernstein coefficients on $0\le z\le1/400$. The Bernstein weights are nonnegative and sum to one, hence the target submatrices are positive definite throughout. In the full calculation there are 342 blocks of tests and $E_{20}/6<2.57\times10^{-8}$.

## The large-spin limit

Identify the same sites for all spins. Outside the finite interval retain the diagonal $S$ and put zero links at both ends. At fixed scaled angles the sign sum converges in operator norm to the one for the bilateral chain with $G e_n=(e_{n+1}-e_{n-1})/2$. Indeed, each Taylor correction has finite support with converging entries. The remainder bound is uniform in spin and uniform on compact intervals of the scaled angles. The added diagonal spectrum is harmless for the maxima here since the scores are above 2/3.

| Symmetric scaled angle | State on the limiting chain | Strict score interval |
| --- | --- | --- |
| 2.15 | Three sites $10,39,-24$ | (.74301122412179, .74301122412180) |
| 2.15 | Arbitrary | (.74314884422354, .74314884422355) for the optimum |
| 2.15123 | Arbitrary | (.74314895118613, .74314895118614) for the optimum |

[The chain certificate](spin_three_edge.py) expands to order 32 in two ways. Positivity at the upper threshold covers both parity blocks. At the lower threshold a failed strict positivity test proves an eigenvalue at or above the threshold. The two margins exceed or cover the Taylor remainder as required. Deleting site $-1$ puts the residual spectrum below .67 in score by the min-max principle, so each top eigenvalue is simple. These are two fixed-angle enclosures. Optimization over a region of angles requires another argument.

The limiting score remains well above the [oscillator optimum](Spin-oscillator.md) near .709364 for any fixed admissible, nondegenerate triple of oscillator quadratures, using [the angle equivalence of Zaw and Scarani](https://arxiv.org/abs/2411.03132). Thus a claim that the oscillator value approximates the spin optimum **uniformly over all such triples** fails. We vary the angles with $L$ here. This comparison leaves pointwise statements at fixed angles alone.

## Reproduction

Python 3.10+ with assertions enabled. Standard library only.

~~~sh
python spin_three.py --save
python spin_three_upper.py
python spin_three_edge.py
~~~

The graph extraction, original failed phase prediction and secondary comparisons are documented [separately](Spin-three-data.md). No experimental numbers enter the certificates.

## 中文说明

磁量子数越多，不一定就能用谐振子准确近似所有测量几何。这里同时提高分辨率，把两个方向与第三个方向的反向之间的角度缩小到自旋的倒数尺度。自旋再大，靠近正负分界的三个能级也能保留超过 74.3% 的得分，经典上界是三分之二。先前作者已经研究了不等角度的优势。这里给出可手写的三项振幅、所有半奇整数自旋上的严格误差界，以及极限里仍然存在的离散结构。

在缩放角 2.15 处，无限链上这三个数是 10、39、−24。允许使用所有能级，得分至多再提高约 0.014 个百分点。以上是模型内的数学结果。[硅核实验的对照](Spin-three-data.md)另行报告，包括未通过的预测。
