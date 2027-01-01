# Formal supplement for high-order independence

[中文说明](#中文说明)

**102 named results in 15 files.** One entry point is [`spin_to_cost`](FWBatchCost.lean). It builds a distribution with a large required integer allocation directly from numerical inequalities. No eigenbasis is passed to this theorem. It uses auxiliary results in the same directory. A second entry point is [`layered_visibility`](FWBatchLayers.lean). It derives an observational limit from a much smaller scalar table. Both use mathematical hypotheses listed below.

## First route through the proof

Here `K` denotes the **integer** first available index after the gap, called $g$ in the article. It is distinct from the real turning point $K$ there. Assume

$$
0 < g < n,\quad 0<h\le n,\quad g+s\le m\le n/2,\quad
0\le\varepsilon,\quad g\varepsilon\le1/2,
$$

$$
 [4m(n-m)+2n]^s\le [h(h+1)]^s\varepsilon^2 .
$$

The theorem constructs real densities $w(i)$ relative to uniform word weights. Every word with $i$ ones has probability $2^{-n}w(i)$. They sum to one and are strictly positive. The zero word retains its original weight. For $1\le i<g$, $w(i)=8^{-n}$. The remaining densities differ from one by at most $2g\varepsilon$. Summing out $h$ positions returns uniform weights. Finally **every** finite random packing of positive dimension $d$ with these mean occupied fractions has $d\ge 2^g 3^n$.

In [`half_batch_4096`](FWBatchCost.lean), Lean checks all the numerical hypotheses at $n=4096$, $h=2048$, $g=128$, $m=190$, $s=62$, $\varepsilon=1/256$. The conclusion provides a positive law with the stated marginal and cost properties. This example does not require fitting an experiment or reading an input array.

## Second route through the proof

The [Dual](FWBatchDual.lean), [Cube](FWBatchCube.lean) and [Layers](FWBatchLayers.lean) files concern the maximum observable distance when a cost ratio is required. No symmetry of the two word laws is assumed. A word is the set of positions at which it is one. A zero observation outside $U$ means that the full word is a subset of $U$.

* **Input faces.** Assume $p,q$ agree on the probability of each such observation for $|U|>d$. The theorem `cube_extension` recovers the signed difference everywhere from low layers. The proof pairs terms that differ by a single free position. The theorem `cube_weight` computes the remaining coefficient by counting subsets in an interval.
* **One row.** The identity `cube_row` expresses every output difference as one common sign times a sum with nonnegative coefficients. It is an identity for individual words. The separate triangle estimate in `charge_row` does not require an invariant input.
* **Reduction to a small table.** The theorem `charge_by_layer` shows that the charge on a column depends only on the number of ones. In `layered_visibility` give the normalizing identity for a nonnegative function of count, the shared positive mass at zero, a lower bound on the combined probability at counts one and two for the first law, upper bounds on the second through count $d$ and the scalar inequalities. The conclusion is a strict bound on the total variation of the **complete word distributions**.
* **Testing.** Theorems `tv_to_errors` and `no_two_errors` pass to independent observations, including randomized decisions and atoms of probability zero.

For the application $d=76$, $n=1024$, the truth of the scalar premises depends on the integer calculations. The parameter $d$ in these files denotes a polynomial degree, not an environment size. Write $H$ for the product of the 512 linear factors in `batch_visibility.py`, $y$ for the binomial law and $Z$ for 76 plus a binomial count on 948 switches. Set $h_i=H(i)/\mathbb E_Z H$, $\tau=\mathbb E_y H/\mathbb E_Z H$, $\beta=2/27$, and $\mathrm{cap}(j)=2^{j-74}$. The two charge arrays use the sum and difference of the weighted and unweighted column totals. The chances at layer zero are removed from the early table because they agree. Exact inequalities on the other layers are in `compare()`. The table of numbers and the hypothesis that the cost gap forces these initial probabilities are **outside Lean**.

## How to check it

Use Lean 4.22.0 and Mathlib v4.22.0, with Mathlib already built. From that project run the following, pointing at this directory.

~~~sh
lake env python /path/to/batch_full_lean.py
~~~

The Python 3.10+ driver creates a clean build directory beside the sources, copies only the Lean sources in dependency order, and produces a log with file digests and axiom reports. It rejects warnings, unchecked proof markers, missing reports, unexpected declarations in the axiom list and differences in the theorem count. The allowed set is `propext`, `Classical.choice` and `Quot.sound`. There is no network step in the driver.

## Audit map

| File | Count | What is checked |
|---|---:|---|
| [Gap](FWBatchGap.lean) | 4 | Two packings forced by mean inequalities, then coprimality |
| [Marginal](FWBatchMarginal.lean) | 9 | Summation over hidden coordinates and cancellation of signed Newton polynomials |
| [Carry](FWBatchCarry.lean) | 8 | Divisibility of prefixes and the iterated ceiling lower bound |
| [Packing](FWBatchPacking.lean) | 7 | From counts to the gap argument, also with a positive attenuation parameter |
| [Risk](FWBatchRisk.lean) | 8 | Overlap of product experiments, testing obstruction and local transfer identities |
| [Projection](FWBatchProjection.lean) | 6 | Inverting the restricted family of columns with a leakage estimate |
| [Spectrum](FWBatchSpectrum.lean) | 5 | Matrix paths, spectral tail and interpolation under a given spectrum |
| [Angular](FWBatchAngular.lean) | 4 | The tridiagonal spin operator, finite row cap and initial-segment bound |
| [Newton](FWBatchNewton.lean) | 9 | Exact action on the binomial basis and construction of each eigenvector |
| [Hahn](FWBatchHahn.lean) | 5 | Distinct eigenvalues, normalization, orthogonality, completeness and spectrum |
| [Profile](FWBatchProfile.lean) | 7 | From the concrete spectrum to a positive density with exact partial records |
| [Cost](FWBatchCost.lean) | 6 | Binomial mass, normalized law, integer allocation bound and 4096 example |
| [Dual](FWBatchDual.lean) | 8 | Dual bound for word distributions, partial observations and product tests |
| [Cube](FWBatchCube.lean) | 10 | Signed reconstruction from subrecords on a finite Boolean cube |
| [Layers](FWBatchLayers.lean) | 6 | Sum over supersets, count-level prices and the full variation bound |

For the explicit basis write $B_k(i)=\binom ik$. The key identity in [Newton](FWBatchNewton.lean) is

$$
 A B_{k+1}=(k+1)(k+2) B_{k+1}-(k+1)(n-k) B_k .
$$

Each eigenvector starts with constant coefficient one. The coefficient recursion is well defined for the degrees used. The orthogonal basis constructed from these vectors is exactly what the earlier interpolation lemma needs.

## What remains outside Lean

The main formal result starts with an integer packing problem. The reduction from channels using determinants and the reverse construction with direct sums are in the paper. The derivation of the tridiagonal matrix from spin commutators, the asymptotic regime and matching upper bound, the 1024-position extremal computations, the Poisson limit, Gaussian error bounds and numerical experiments also require separate verification. A clean build checks the formal statements as written. It cannot establish novelty, referee the article or establish the model in nature.

## 中文说明

本目录最值得先看的文件是 [FWBatchCost.lean](FWBatchCost.lean)。最后两条定理把格点算符、精确抽查、全正概率和整数分配的代价下界连了起来。它们已经不需要读者提供特征向量。以 4,096 次开关为例，任意 2,048 位的记录都和独立公平硬币一致，所有满足该分配要求的固定维数至少为 $2^{128}3^{4096}$。代码里的整数 K 是论文里的缺口终点 $g$。

另一个入口是 [FWBatchLayers.lean](FWBatchLayers.lean) 的 `layered_visibility`。它不预设开关位置可以互换。它从低层概率的约束、零词概率相同、部分记录相同和一张标量表出发，推出完整字串的总变差上界。这张表在 1,024 位时要用 Python 的整数程序检查，物理代价迫使低层概率受限的论证写在正文。

15 个文件共 102 条具名结论。用上面的命令可从一个已编好 Mathlib 的空项目复查。形式化范围之外仍有重要问题，包括量子操作与整数分配的等价性、匹配的渐近上界、1,024 位的有限计算和统计检验。论文与配套程序给出了相应论证，仍需同行审读。
