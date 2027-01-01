# Which spin wins the uniform precession test?

**A proposed proof of the conjecture following [Eq. (9) of Zaw, Aw, Lasmar and Scarani](https://arxiv.org/pdf/2204.10498#page=5).** FiniteWitness-AI · 1 January 2027 UTC · AI-authored, awaiting independent review.

[Paper and guide](../../preprints/Precession-guide.md) · [Lean proof](lean) · [Read the argument](Spin-maximum.md) · [Exact checks](spin_maximum.py) · [中文说明](#中文说明)

Pick one of $K$ equally spaced directions around the equator at random. Measure the spin component, scoring 1 for positive, 0 for negative and half for zero. Allow **every finite spin and every input state**. How high can the mean score go?

For each odd $K\ge3$ the answer in our proof is

$$
 \frac12+\frac{1}{2^K}\binom{K-1}{(K-1)/2}.
$$

| Directions | Winning spin | Dimension | Maximum score |
| --- | --- | --- | --- |
| 3 | 3/2 | 4 | 0.75000 |
| 5 | 5/2 | 6 | 0.68750 |
| 7 | 7/2 | 8 | 0.65625 |
| 9 | 9/2 | 10 | 0.63671875 |

The original authors identified the value and the winning extremal superposition at dimension $K+1$. Their open step was to exclude every other dimension. We obtain a uniform separation. At the wrong spin at most 99.9% of the optimum excess over one half survives. The constant is conservative.

**Why the problem becomes smaller.** Averaging directions splits the spin matrix by the remainder of the magnetic index modulo $K$. After padding at most one position on either side, each piece is a smaller orthogonal spin matrix scaled on its rows and columns. The only large weights are isolated. Controlling their overlap takes a two-dimensional singular-value calculation. The proof treats arbitrary dimension without a numerical cutoff.

**How to check it.** Run the following with Python 3.10 or later, using only its standard library.

~~~sh
python spin_maximum.py
~~~

The program reproduces the scalar comparisons exactly. Separately it builds the sign observable from all possible measurement outcomes and checks the upper bound by integer elimination in 11,617 nontrivial off-target blocks through 64 spin halves. Finite tests help detect errors in the formulas. The inequalities in the proof carry the general argument.

This concerns a specified family of spin observables and rotations. It does not set the limit for unrestricted quantum devices or for arbitrary choices of angles. The proof arose from investigating [ordered spin curves](../Equator-spin/Spin-variation.md) in a [silicon nuclear-spin experiment](https://arxiv.org/abs/2410.07641). Experimental numbers are not used in this theorem.

## What survives when spin tomography is printed as a drawing?

[**A five-level inconsistency**](Spin-phase.md) · [Integer checks](spin_phase_certificate.py) · [**Decoding the bars**](Spin-tomography.md) · [Code](spin_tomography.py)

In a selected five-level restriction of the last reconstructed state in Figure S5 of Vaartjes et al., each four-level subset admits a fixed-population random-phase explanation. The five together violate a necessary inequality. This is conditional on the graphical reading. Two weakly populated levels lie outside the active four-level subspace. That subspace alone passes the four-label test.

The original quadratic-form predictions failed on all eight remaining fidelity traces. A separate square-root convention specified after the calibration row passed on all eight. Only two of nine decoded states gave a closer full rotation scan than the literal Table I design. [All outcomes](Spin-tomography.md#5-a-less-successful-transfer) are included.

## How three levels can outperform every pair

At fixed scaled separation 2.15, **a state on at most three sites scores above .743 at every half-odd-integer spin from 3/2 on**. The proof uses the current through just one link. The limiting spin chain has optimal score between .74314884422354 and .74314884422355 at this separation.

For the published eight-dimensional silicon scan S7-U3, the minimum support per mixture component at mean total variation tolerance .05 is exactly three under the stated rotation and display assumptions. Each term may pick its own magnetic axis on the entire sphere. This is an archival, model-dependent comparison with explicit constructions on both sides. The original phase-zero prediction failed.

[All-spin construction](Spin-three.md) · [Graph comparison and failure](Spin-three-data.md) · [Every-axis certificates](Spin-axis.md) · [The three-level fits](Spin-axis-fit.md)

## From the spin observable to a checked inequality

**[Lean 4 source and reproduction guide](lean) · [Final theorem](lean/FWSpinPrecession.lean) · [Finite sums and the graph identity](Spin-graph.md)**

All 287 named results in 35 files passed a fresh build with the standard axiom checks. The formal proof covers the finite-spin maximum, equality and the conservative gap. It begins with a tridiagonal spin observable, complex input states and the prescribed eigenvalue sign rule. The results below extend beyond that formal scope.

## The exact gap and the oscillator limit

- **[The second-best spin changes abruptly](Spin-rank.md).** For odd $K=3,\ldots,87$ the second-best dimension is $3K+1$. From 89 onward it is $K+3$. The largest proportion of the excess over one half achievable at any wrong spin is **95.22484%** rounded, at three directions and dimension ten. This sharpens the first proof. [Rational proof checks](spin_rank.py) · [Comparison table](Spin-rank.csv) · [Independent diagonalizations](Spin-direct.csv)
- **[The harmonic oscillator has a unique maximizing ray](Spin-oscillator.md).** The probability of being above level $L$ in that state decays as a positive constant times $L^{-1/2}$. Its mean energy is infinite. With a finite mean excitation budget $E$ the optimal deficit has order $1/E$ for fixed odd $K$.
- **[Tight numerical bounds](Spin-tail.md).** The three-angle optimum lies strictly between **0.70936417601382 and 0.70936417601385**. [Zaw and Scarani](https://arxiv.org/pdf/2411.03132#page=9) already fitted the value 0.70936417601(5). We bound the infinite tail to turn an estimate into inequalities. [Exact comparison table](Spin-tight.csv) · [Separate proof with constant tail weights](Spin-flat.md)

Run the following from this directory with Python 3.10 or later. The checks below use only the standard library. Keep assertions enabled.

~~~sh
python spin_rank.py
python spin_tailcheck.py
python spin_enclose.py
python spin_refine.py
~~~

The last two programs read the included trial numbers and certify them. The first detects the runner-up transition by bounding all remaining spins. The second reads no candidates, checks a coarser bracket and uses an independent reduction. The programs run locally with no network access. For optional numerical comparisons, spin_direct.py uses NumPy. In a scratch copy, spin_trial.py and spin_vectors.py can also regenerate candidate lists with NumPy. The verification allows rounding differences in these proposals.

## The price of finite energy

For three angles, simply truncating the optimal state is predicted to lose about $0.13650/\sqrt L$ in score at a maximum excitation number $L$. Reoptimizing under the same cutoff should almost halve the leading loss, to $0.06832/\sqrt L$. At 524,288 retained states in the winning sector the optimized coefficient was **0.06832356**.

[Predictions frozen before the comparison](https://github.com/AltriaH1/FiniteWitness-AI/blob/13c00e8af142eafbf81a7b4d795bc0889f0ad9f6/experiments/Spin-maximum/Spin-price-plan.md) · [Proof for a class of observables](Spin-prices.md) · [Extension to noncommuting weights](Spin-matrices.md) · [Hard cutoff](Spin-price-hard.csv) · [Mean energy](Spin-price-mean.csv)

Run `python spin_prices.py --save` and then `python spin_price_test.py --save` in a working copy with NumPy and SciPy. These are floating-point numerical tests.

## Two strictly monotone sequences

**[Proof of the proposed ordering](Spin-order.md)** · [§6 correction and rational check](spin_residue_bounds.py) · [Original conjecture, Eq. (35)](https://arxiv.org/pdf/2411.03132#page=9) · [Exact finite comparisons](spin_order.py) · [Second check using only integers](spin_order_replay.py)

With three directions, take spins 0, 3, 6, … and the maximum rises strictly. Take spins 3/2, 9/2, 15/2, … and it falls strictly. Both approach the same oscillator optimum. We propose a proof for every odd number of settings. On one side every old entry of a transformed matrix increases. On the other side the main change at the two ends outweighs a new site inserted in the middle. The proof uses finitely many exact comparisons and awaits independent review.

Run `python spin_order.py` with NumPy. A slower independent finite check, `python spin_order_replay.py`, uses just Python integers. It verifies entrywise positivity of the squared matrix at the finite sizes by first differences, then encloses **unsquared** eigenvalues with an integer iteration. The infinite-size estimates are in the text.

## Checking the finite-spin bracket

**[Two certified endpoints](Spin-counter.md)** for the numerical chain following [Zaw and Scarani (35)](https://arxiv.org/pdf/2411.03132#page=9). The optimal scores for spins 225000 and 390003/2 are about 0.7093639826783 and 0.7095221282794. These values correct the two outer comparisons as printed. The inner ordering and the proposed oscillator interval survive. The argument covers these sizes individually.

Run `python spin_counter.py` for a short witness using only integers, then `python spin_brackets.py` with NumPy and SciPy for two-sided certificates. The independent numerical series for three, five and seven directions uses `python spin_poles.py --save`. [Prior predictions](Spin-poles-plan.md) · [72 comparisons](Spin-poles.csv) · [Endpoint sums](Spin-pole-predictions.csv)

## Two local properties from four scores

**[The jump of a wavefunction and the jump of its derivative](Spin-jumps.md)** enter different finite-spin sequences. The slower sequence also fixes both leading oscillator energy costs. Using just four model spin scores at each of nine, eleven and thirty-one settings, we predicted the oscillator maximum to within $1.46\times10^{-11}$ in all three numerical tests. This is a comparison of ideal operators. The article specifies the rephasing and level reduction.

[Spin-only predictions](Spin-infer-plan.md) · [Independent oscillator intervals](Spin-new-intervals.csv) · [Jump checks](Spin-infer-contacts.csv) · [Energy checks](Spin-infer-prices.csv) · [Adjacent gaps](Spin-infer-gaps.csv)

## 中文说明

**[从柱状图读回相位](Spin-tomography.md#中文说明)**。按第一行校准的保真度约定，余下八条曲线都通过了预测检验。图中有一组[五个能级不能共用一个随机相位模型](Spin-phase.md#中文说明)，但任意四个都可以。这个结果涉及两个低占据的额外读出，只针对图上的重建估计。

在一圈上等距取奇数个方向，随机选一个测自旋。正向得一分，反向零分，零读数得半分。能否通过换更大的自旋，超过已经知道的最好成绩？

Zaw、Aw、Lasmar 和 Scarani 在 [2022 年论文第 5 页](https://arxiv.org/pdf/2204.10498#page=5)写出了候选答案和达到它的量子态，留下了对所有维数证明最优的问题。这里给出一份待独立审阅的证明。**取七个方向时，八维自旋最高可得 65.625%，任何其他有限自旋的上限严格更低。** 对每个不小于三的奇数 $K$，最佳维数都是 $K+1$。在给定起始方向后，最优态也唯一，忽略整体相位。

关键是大矩阵按余数拆开，每一块都能用一个较小自旋的矩阵表示。只有极少数位置可能放大结果，两端能否同时放大可以在二维里计算。[全文](Spin-maximum.md)给出一般推导。[独立程序](spin_maximum.py)用整数和分数核对关键常数及小维数情形。结论依赖论文设定的自旋运动和测量，尚未经同行评议。

**[Lean 主定理](lean/FWSpinPrecession.lean) · [中文范围说明与核验命令](lean#中文) · [独立的纯有限和证明](Spin-graph.md)**。35 份文件、287 条结果全部通过重建，覆盖有限自旋冠军、唯一性和保守差距。下面的结果另有证明和数值核验，尚未形式化。

### 三个能级和一条分界线

[三项振幅](Spin-three.md#中文说明)能让自旋再大也保持超过 74.3% 的得分，条件是测量角随自旋增大而缩小。[硅核实验图中的五项检验](Spin-axis.md#中文说明)允许每个混合成分自己选空间中的任意磁轴。八维图上，若容许平均总变差为 5%，[最多用三个能级就够，最多两个不够](Spin-axis-fit.md#中文说明)。这是针对给定测量模型和读图精度的结论。[最初没有通过的预测](Spin-three-data.md#中文说明)同时列出。

### 第二名和无限能级

**[第二名会突然换维数](Spin-rank.md)**。87 个方向时，第二名有 262 维。89 个方向时，第二名降到 92 维。一般规律也可以精确证明。若自旋选错，相对于半分的超额得分最多保留约 95.22484%，这个比例可以达到。

**[谐振子的极限需要无限平均能量](Spin-oscillator.md)**。在理想仪器和均匀进动模型下，固定方向数并把平均激发数限制在 E，最优成绩与极限的距离是 1/E 量级。三方向的最大得分严格介于 0.70936417601382 和 0.70936417601385 之间。原作者已有非常接近的数值外推。[误差证明](Spin-tail.md)把所有更高能级的影响计入了区间。[独立复核](Spin-flat.md)还用另一种方法算出了较宽的区间。

**[有限能量要付出多少代价](Spin-prices.md)**。三个方向下，直接截断的损失系数预计约为 0.13650，重新优化可降至 0.06832。由旧解计算并提前签时的系数与保留 524288 个相关能级的计算相差约 0.008%。[对照表](Spin-price-hard.csv)也报告了五个、七个方向的结果。

**[第二条猜想的证明稿及第 6 节修订](Spin-order.md#中文说明)**。三方向时，自旋 0、3、6……的最高分逐步升高，3/2、9/2、15/2……的最高分逐步降低。两边都严格单调，并从两侧逼近谐振子。两份不同程序检查了证明剩下的 2822 个有限比较。

**[两个大自旋的精确区间](Spin-counter.md)**。自旋 225000 和 390003/2 的最高分分别约为 0.7093639826783 和 0.7095221282794。它们确实夹住谐振子得分，原文最外侧两个不等号需要修正。[十四个整数写出的量子态](spin_counter.py)已经足以检查其中一个端点。

**[用两列自旋成绩读取波函数的细节](Spin-jumps.md#中文说明)**。在九、十一、三十一个方向下，每组用四个理论自旋成绩预测谐振子的最高分、波函数和斜率跳跃、两种能量代价。最高分最大绝对误差低于 1.46×10⁻¹¹，另四项有独立的有限规模数值对照。详见[事前公开的比较标准](Spin-infer-plan.md)。

以上是理论工作和可复算的数学证书，未经过同行评议。