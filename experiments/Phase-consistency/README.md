# Every proper set of phases can agree while the full set fails

[**Exact moment threshold**](Phase-moments.md) · [**Sharp order**](Phase-parity.md) · [**First construction**](Phase-consistency.md) · [**Noise threshold**](Phase-noise.md) · [**Lean verification**](FWPhaseEvery.lean) · [Numerical checks](spin_phase_family.py) · [中文](#中文说明)

**Proposed theorem.** For every dimension $n\ge5$ there is a positive definite correlation matrix whose restriction after deleting *any* one label admits a joint random-phase distribution. The full matrix admits none. Each smaller test passes in the interior of its allowed set.

The distinction matters for dephasing. On every proper coordinate subspace the corresponding quantum channel is a random diagonal unitary. On the full space it cannot be any mixture of unitaries. Each subspace may use a different distribution.

## The worst-case white fraction scales as one over the dimension

How far can separate tests lead us astray? Let $R_n$ be the supremum, among these locally compatible matrices, of the minimum white fraction needed to obtain one global model. We propose a proof of $R_n=\Theta(1/n)$. [The sharp order](Phase-parity.md) follows from an odd number of signs encoded by continuous phases, [four rational probability tables](Phase-parity-atoms.csv) and [two integer matrices](FWPhaseParityGram.lean). [Lean checks](Phase-parity-lean.md) cover the four integer tables, both rounding bounds and the finite-law contradiction given explicit moments. The constants remain widely separated. [All 568 complete deletion matrices](Phase-parity-replay.csv) at orders 28 through 43 were also reconstructed directly.

## A transition at just over half the groups

[The new moment test](Phase-moments.md) asks how many groups each term may touch in a **common** matrix of higher moments. With $m=2r+1$ groups, all sums of terms involving up to $r$ groups pass, even at arbitrary frequency. Allow $r+1$ groups per term and every assignment fails at a finite frequency cutoff. The proof compares [an angular speed limit](FWPhaseSpeedAngle.lean) with [a constraint on the final angle](FWPhaseSpeedEnd.lean). See the [finite signed phase example](phase_moment_replay.py) and [table](Phase-moment-replay.csv). This is a specific, reference-fixed hierarchy.

## Four ways to check the earlier examples

1. [A five-label example](Phase-consistency.md#2-the-matrix) needs only two orthogonal phases, an auxiliary phase and two more labels. [The exact boundary](Phase-consistency.md#3-exchangeable-phases-and-the-exact-boundary) follows by conditioning on one fair sign.
2. [A formal separation](FWPhaseEvery.lean) starts with the scalar correlations needed from an arbitrary finite law. Run [the verifier](phase_law_lean.py) in a Lean 4.22.0 Mathlib environment. It checks 36 named results in six files. The local probability constructions have a paper proof and [404 numerical checks](Phase-family.csv).
3. [A sharp asymptotic](Phase-noise.md) brackets the least fraction of white noise permitting a global distribution. With $m=n-4$ the scaled minimum tends to $81/6400$ in the constructed family. [The table](Phase-noise.csv) gives both bounds separately.
4. [A more noise-tolerant family](Phase-resilience.md) changes two entries of the parameter table. Its minimum white fraction is of order $1/m^2$ instead of $1/m^4$. [Exact inequalities and numerical reconstructions](spin_phase_resilience.py) cover a further 399 deletion tests and 18 complete repair mixtures.

The question arose from [a reanalysis of a nuclear-spin drawing](../Spin-maximum/Spin-phase.md). The theorem does not depend on the drawing, its calibration, or experimental data. We use the recent [four-label result by McBee](https://hexagonmath.org/2612.01724v1) in the graphical application only. The all-size example is elementary.

## 中文说明

[高阶相关矩阵的精确临界组数](Phase-moments.md#中文说明)只比一半多半组。例如总共九组时，四组级检验通过，五组级检验排除所有可能的补全。这里同时使用不同组的交叉项。

[最坏情形的噪声比例](Phase-parity.md#中文说明)为总维数的倒数这一量级。[Lean 复核范围](Phase-parity-lean.md#中文说明)包括 44 行整数数据、两种连续相位的误差界，以及在文中二阶矩假设下排除整体相位分布。

一张相关表有五个或更多的能级。每次删去任意一个，剩余部分都能找到一套共同的随机相位解释。所有能级放在一起，却不允许任何这样的分布。我们给出每个维数的[矩阵和概率模型](Phase-consistency.md#中文说明)、[整体不可能的 Lean 验证](FWPhaseEvery.lean)和[白噪声临界比例的极限](Phase-noise.md#中文说明)。[第二组例子](Phase-resilience.md#中文说明)把白噪声容限提高到平方倒数的量级。这是待独立复核的数学结果。[旧实验图上的例子](../Spin-maximum/Spin-phase.md#中文说明)受读图和层析误差限制。
