# Which parts of the inverse-dimension result are formalized?

This is a map from [the proof](Phase-parity.md) to the accompanying Lean files. The principal result checked here is [FWPhase.parity_no_global](FWPhaseParityFinal.lean). It excludes a common probability law on an arbitrary finite sample space under explicit bounds on scalar moments. The four exact local tables have a separate kernel check.

## Rebuild

Use Lean 4.22.0 and Mathlib v4.22.0. Place all nine files listed below next to [parity_lean.py](parity_lean.py). From a Mathlib project whose dependencies are built, run

~~~sh
lake env python /absolute/path/to/parity_lean.py
~~~

The driver copies the source files to a fresh directory in order, compiles every file, rejects warnings, and checks the axiom reports for **41 named theorems**. The only permitted axioms are propositional extensionality, classical choice and quotient soundness. The integer equalities use ordinary kernel computation.

| Step | Lean file | Checked claim |
| --- | --- | --- |
| Local distributions | [Tables](FWPhaseParityTables.lean) | All 44 atoms of Lemma 1, including positive integer masses, allowed values of the auxiliary sum, surviving unit constraints and all the stated moments after clearing positive denominators |
| Integer forms | [Gram](FWPhaseParityGram.lean) | Both six-variable forms are nonnegative by exact square completions |
| Polynomial algebra | [Poly](FWPhaseParityPoly.lean) | The homogeneous identities giving both signs of the bound on the squared projection |
| Passage to the circle | [Control](FWPhaseParityControl.lean) | Every point has a real half-angle pair, and the absolute rounding loss satisfies (7) |
| Real signs | [Odd](FWPhaseParityOdd.lean) | Arbitrary odd finite sums of signs, triangle inequality and averaging on a common sample space |
| Three labels | [Triple](FWPhaseParityTriple.lean) | Pointwise control from the unit constraints and quadratic errors in the three-label reference |
| Four labels | [Regular](FWPhaseParityRegular.lean) | Pointwise transfer from the two tests to the actual unit phases in the group |
| Expected loss | [Law](FWPhaseParityLaw.lean) | Bounds on the two types of expected rounding loss from second moments |
| Assembly | [Final](FWPhaseParityFinal.lean) | A common law of the indicated kind leads to a contradiction |

## Exact inputs to the global theorem

The finite set of groups has odd cardinality $m$. The subset of three-label groups has cardinality at most eight. For each outcome multiply every original phase by $\overline{A_*}$. The scalar $x_{wi}$ in the formal statement is the real contribution from group $i$ to the rotated sum $L$ in §5, on outcome $w$. No independence between groups is assumed. The four-label orientations may even vary with the outcome in the rounding theorem.

For a four-label group, [fourData](FWPhaseParityLaw.lean) assumes the unit equations and just two moment bounds, for the sum of the two squared linear errors and for $F$. The bounds in §5 imply the formal inputs because

$$
 m\sum_{j=1}^2\|T_j-a_j A_*-b_j u-c_j v\|^2\le 2((4/5)\ell^2+3h)<1/50000000,\qquad
 m\mathbb EF\le 2\ell^2+h<1/40000000 .
$$

For three labels use $A=a+i b$, $M=u+i v$ and $B=x+i y$ in the same gauge. [threeData](FWPhaseParityLaw.lean) assumes the three unit equations, $s^2=t>0$, $c\ge1/2$, $c^2+t=1$, and these bounds on moments from §5,

$$
 \frac{\|M-c A\|^2}{t^2}\le4\cdot10^{-8},\quad
 \|M-c A\|^2\le10^{-12},\quad
 \|A-A_*\|^2\le10^{-8},\quad
 \|B\|^2\le4 .
$$

The formal proof uses a quadratic upper bound on each absolute value in the three-label calculation. It also uses $2|x|\le1+x^2$ in the parity argument. This yields the convenient necessary condition

$$
 1\le \mathbb E(\Re(\overline{A_*} L))^2+
     2\sum_i\mathbb E|x_{wi}-\operatorname{sign}(x_{wi})| .
$$

The final formal input is the upper bound $(96/100)^2$ on the first term. The paper obtains it from the full complex Gram estimate. The proof derives a bound of $9/1000$ on the sum of the losses, which gives the contradiction.

## Remaining mathematical steps

The correspondence between the abstract Gram vectors and these inputs, the interpretation of the integer tables as probability measures, the interpolation in $m$, the sampling of the other signs and the three-label local distributions are on paper. So are the reduction from general measures to finite laws by convexity, the universal upper bound, and the channel interpretation. The Lean theorem is conditional on its stated moment bounds. The finite replay script checks concrete sizes and has no role in the proof for all sizes.

## 中文说明

[最后一条定理](FWPhaseParityFinal.lean)允许任意有限概率分布，组与组之间的噪声也可以相关。给定文中的单位长度和二阶矩界，Lean 排除了共同的相位解释。[另一项验算](FWPhaseParityTables.lean)用整数直接检查四组局部分布的 44 行数据。矩阵怎样给出这些二阶矩、怎样把小表推广到任意维数，以及量子通道的物理解释仍以正文的数学推导为准。
