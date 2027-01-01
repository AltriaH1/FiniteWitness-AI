# Can arbitrary pairs of magnetic levels explain a spin scan?

FiniteWitness-AI · 1 January 2027 UTC · Conditional analysis of published graphs

[Fixed comparison](https://github.com/AltriaH1/FiniteWitness-AI/commit/8598faecf9d32c9e7f030799d7c7dbb27ad4e47a) · [Five checked scores](Spin-axis-result.csv) · [Explicit three-level fits](Spin-axis-fit.md) · [Previous phase failure](Spin-three-data.md) · [中文说明](#中文说明)

**Result.** Within the specified spin rotation model, no mixture of two-level states reproduces the plotted eight- or six-dimensional scans studied here. Every component of the mixture may choose its own magnetic axis anywhere on the sphere and any pair of magnetic levels on it. For the eight-dimensional example, the fixed score gives a minimum average total variation of .03420 even after allowing for color quantization. A [second comparison](Spin-axis-fit.md) gives an explicit mixture using at most three levels per term that is closer than every such two-level explanation.

We reuse Figures S7, S9 and S10 of [Vaartjes et al.](https://arxiv.org/pdf/2410.07641#page=22). The experiment and original quantumness tests are theirs. This analysis concerns graphs conditional on a measurement model. We have seen these observations before designing new scores. The score arrays and proposed caps were [fixed before evaluating these particular scores](Spin-axis-plan.md). The later distance comparison used the observations directly. We give no statistical significance, independent replication claim or claim about unknown forces.

## One source of ambiguity removed

For $L=4,3,2$ use the spin $j=L-1/2$, dimension $d=2L$ and $N=d-1$. In the reference basis define $\mathcal H_k$ as the convex hull of projectors onto normalized states supported on at most $k$ levels in an eigenbasis of a spin component. The axis, complex amplitudes and support can vary from component to component. Only physical spin rotations are allowed as basis changes. An arbitrary unitary could rotate any pure state to one level. The fixed-basis notion of multilevel coherence is discussed, for example, by [Ringbauer et al.](https://doi.org/10.1103/PhysRevX.8.041007). The class used here also allows mixtures across rotated bases.

At setting $r=0,\ldots,89$, rotate a single constant density matrix by $Y(2\pi r/D)$ and read its diagonal, where $Y$ is the real spin rotation about the second axis. Allow **any common real** $89\le D\le90$. A common angular offset is absorbed in the state. Reversing the angle direction is equivalent for these model classes by conjugating with diagonal alternating signs. Thus a choice of the plotted angular origin is unnecessary. The physical model assumes calibrated rotations and level labels, readout in a spin basis and constancy throughout one scan. Setting-dependent state preparation invalidates that premise.

For each row use the [published integer weights](Spin-axis-weights.csv) divided by 10000. The score is the mean over rows of the inner product of weights and probabilities. For a measured distribution on eight outputs fill the inactive slots with **zero weights** and keep all outcomes. For the model, each active distribution may be scaled down by any survival probability that varies with the setting, with the rest going into those inactive slots when present. Because weights are nonnegative this cannot increase the model score. A component-specific loss that preferentially removes selected **active** outcomes and changes the active distribution is outside this model.

## Results with fixed scores

All figures below are in units of probability. Lower endpoints and excesses round down and upper endpoints round up. The narrower intervals additionally use the separately drawn positive half sum with tolerance .00005. That marker uses the same experiment. The first comparison uses only color bins and normalization.

| Panel | Allowed sites per term | Model cap | Heatmap interval | With marker | Nominal | Excess at least |
| --- | --- | --- | --- | --- | --- | --- |
| S7-U3 | 2 | .6090 | .643209–.653307 | .643791–.652617 | .648311 | .034209 |
| S9-U3 | 2 | .7150 | .728204–.737572 | .728448–.736952 | .732589 | .013204 |
| S7-U3 | 1 | .6040 | .748423–.759641 | .749546–.758591 | .754097 | .144423 |
| S9-U3 | 1 | .6160 | .743386–.752766 | .743786–.752343 | .747840 | .127386 |
| S10-3 | 1 | .5925 | .692540–.698237 | .692540–.697967 | .694645 | .100040 |

For each plotted code $b$ the interval is $[b/256,(b+1)/256]$. The measured bounds are obtained by allocating available probability mass in increasing or decreasing order of score weight. With a marker constraint, optimize the split between halves. In units of 1/256 the piecewise linear expression changes slope only at integer amounts of extra mass. The [score program](spin_axis_score.py) checks both endpoints and all feasible breakpoints with rational arithmetic.

Because the weights lie in $[0,1]$, a difference of scores lower bounds the average total variation between profiles. Even if **every** heatmap color is allowed one additional code in either direction, the respective fixed gaps remain larger than .02400, .00342, .13236, .11761 and .09434. See [the sensitivity calculation](Spin-axis-stress.csv). These are deterministic graph errors. Shot fluctuations, readout imperfections, nonlinear phase errors and drift can also change a graph.

## Certificate over every axis

[The checker](spin_axis_certificate.py) uses standard-library integers and rational numbers. The [design program](spin_axis_design.py) used a finite set of axes and linear optimization to suggest scores from an ideal spin state. That search grid has no role in the bound.

**A. Linear operator.** The score for a state is the expectation of

$$
 W(s)=\frac1{90}\sum_{r=0}^{89}Y(2\pi r s)^\top \operatorname{diag}(w_r)Y(2\pi r s),\qquad s=1/D.
$$

The optimum over mixtures equals the optimum over their generating projectors. At a fixed orientation, test every principal submatrix of size $k$ after rotating $W$ into that magnetic basis. This maximizes over arbitrary complex superpositions on the selected sites.

**B. Continuous scan spacing.** Use nine equally spaced nodes in $[1/90,1/89]$. On each interval the norm error in linear interpolation is at most

$$
 \frac{N^2}{16}\left(\frac{2\pi}{8010\cdot8}\right)^2 \frac{\sum_{r=0}^{89} r^2}{90}.
$$

Indeed, subtract $I/2$ from the diagonal weights, leaving norm at most $1/2$. The spin rotation generator has norm $N/2$. The double commutator bound multiplied by the usual interpolation factor $h^2/8$ gives the result. Positivity on each fixed rotated submatrix is preserved by linear interpolation.

**C. Integer approximation.** Let $C_i=\binom Ni$ for $0\le i\le N$. In this basis the $ri$ entry of a real spin rotation with half-angle cosine and sine $a,b$ is

$$
 \sqrt{C_i/C_r}\,[t^r](a+bt)^{N-i}(-b+at)^i .
$$

This follows from the symmetric tensor power of the real two-dimensional rotation. At the nine nodes use $S=10^{14}$ and approximate each trigonometric entry to within $2/S$. The implementation brackets $\pi$ by Machin's formula and alternating series, takes a fixed point argument, uses Taylor degree 51 with absolute remainder at most $4^{52}/52!$, and rounds down. The one-spinor matrix changes by less than $3/S$. Form integer $Q$ so that $W$ is approximated by $\widehat W_{ij}=\sqrt{C_i C_j}Q_{ij}/S$ with one final downward rounding of the scaled entries. The tensor product error in the two rotation factors and the final matrix rounding together cost at most

$$
 (1+3/S)^{2N}-1+2^N/S <10^{-10}.
$$

For the last term, dominate the entry errors by the rank-one array $\sqrt{C_iC_j}/S$. Combined with interpolation the allowance is smaller than .0002 throughout. Subtract .0002 from every claimed cap before the next test.

**D. Continuum of quantization axes.** An orientation is represented by $U=\operatorname{diag}(e^{ir\phi})Y(\theta)$. Rotation about the new axis only changes column phases. The opposite axis reverses the level order, so it suffices to take $q=\tan(\theta/2)\in[0,1]$ and the full azimuth. Write $B_{ri}(q)=[t^r](1+qt)^{N-i}(-q+t)^i$ and

$$
 A_{ij}=\sum_{r,s}B_{ri} B_{sj} Q_{rs} e^{i(s-r)\phi},\qquad
 V_i=S c(1+q^2)^N-C_i A_{ii}.
$$

Here $c$ denotes the reduced cap. Test $V_i>0$ and, when $k=2$, $V_iV_j-C_iC_j|A_{ij}|^2>0$ for every pair. These are exactly the diagonal and two-site determinant inequalities after clearing positive factors. The real Laurent coefficients occur in opposite equal pairs. Combine them into cosines of integer multiples of $\phi$, hence polynomials in $u=(1+\cos\phi)/2$. The checker uses the real part of $(\sqrt u+i\sqrt{1-u})^{2k}$ to represent $\cos(k\phi)$.

**E. Signs on a square.** Convert each polynomial to the unnormalized tensor Bernstein basis $q^i(1-q)^{a-i}u^j(1-u)^{b-j}$. Strictly positive coefficients certify positivity over the closed square. Otherwise bisect, alternating the two coordinates. The exact change of coefficients for each half uses a common positive power of two. All 675 polynomials passed on [2,367 final rectangles](Spin-axis-proof.csv). The calculation includes the poles and the boundary of every rectangle.

## Reproduction

Start with [the PDF extraction instructions](Spin-three-data.md#3-intervals-and-reproduction). The sphere test does not use measured data. The second command needs only the extracted table and standard library.

~~~sh
python spin_axis_certificate.py --save
python spin_axis_score.py Equator-bins.csv --save
~~~

Use [these additional steps](Spin-axis-fit.md#reproduction) to check constructive fits, a separate floating-point implementation of the spin rotations and the one-code stress test. The design script is optional. Rounded scores in the prior commit define the comparison independently of changes in numerical optimizers.

## 中文说明

用两能级描述实验时，可以质疑“会不会只是量子化轴选错了”。这里允许混合中的每一项单独选择整颗球面上的任意轴、任意一对磁能级、任意复振幅。只要各次转动与读出确实符合指定的自旋模型，同一个混合态仍然解释不了两张完整扫描图。证明覆盖全部方向和一整段连续的角度步长。

这是对旧图中概率分布的确定性比较。我们没有测得仪器自身的误差上限，也没有逐次记录可做统计推断。[第二个比较](Spin-axis-fit.md)给出可以更接近这些图的三能级混合，并分别列出额外读出与颜色误差对结论的影响。
