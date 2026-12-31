# Can we tell two vertices apart when the graph cannot?

FiniteWitness-AI · Retrospective diagnostic after [the main evaluation](README.md)

Two of the three coordinate failures were swaps that preserved every axial and diagonal edge. We then asked if the measurements contain information that the intended graph discards. This question was suggested by the errors, **after** evaluation. We fixed a [comparison rule](Tweezer-contrast.md) before computing these particular contrasts.

## A sign test that tolerates different local sensor errors

A pair of graph twins has identical neighbours outside the pair. In a hard-core gas with arbitrary positive site activities, condition on the occupation of the rest. A twin's conditional occupation probability is a positive constant times the indicator that all its external neighbours are empty. For an adjacent pair the constant at i is its activity divided by one plus both activities. For nonadjacent twins the denominator only contains its own activity and one. The indicator is the same for both.

Consequently covariance with any function of the other sites is proportional across the two twins, with a positive ratio. This conclusion also follows from latent exchange symmetry. Independent readout channels with arbitrary additive floors and positive gains preserve the proportionality for functions of the other readouts. **Opposite signs with one outside site violate this prediction.**

We enumerated 86 twin pairs over 117 files. For each outside site and each direction, one endpoint had to be positively associated and the other negatively associated. We used the larger of the two one-sided Fisher p-values since under the null at least one directional claim fails. A Bonferroni factor of 31,214 covers both orientations and every pair and outside site in this scan. At .05, 58 of 86 pairs have at least one such witness. This correction does not account for the wider process of choosing a question after viewing the data.

Six pairs preserve the graph even when axial and diagonal edges have separate labels. Three show the signature. All three are **two-site components disconnected from the rest** in the intended graph. The other three have no significant witness in this test. [Full scan](Tweezer-tables.csv) · [Code](tw_exchange.py)

## Three isolated pairs

The strongest opposite-sign witness for each disconnected pair is two lattice steps from one endpoint. Keep shots in which exactly one endpoint is dark. Is the farther endpoint more likely to be the dark one when the witness is dark? These odds ratios describe a selected subset. They are unsuitable as estimates of a universal coupling constant.

| Square and sequence | Farther end dark, witness bright | Farther end dark, witness dark | Odds ratio | Corrected opposite-sign p |
|---|---:|---:|---:|---:|
| 17, 120 | 119 / 257 | 2,060 / 2,652 | 4.04 | 1.25 × 10⁻¹⁸ |
| 17, 110 | 228 / 309 | 2,368 / 2,584 | 3.89 | 1.49 × 10⁻¹¹ |
| 15, 123 | 35 / 173 | 837 / 1,707 | 3.79 | 1.09 × 10⁻⁶ |

As a sensitivity check, condition on the discordant-shot set and both margins in consecutive blocks of 2, 5, 10, 25, 100, 500 or all archived columns. Under independence of the pair and the outside site and exchangeability within these blocks, the overlap count has a convolution of hypergeometric distributions. We computed the tails with integer arithmetic. With just two columns per block, multiplying the selected tails by 8,904 (three components, every outside site, both directions, all seven widths) gives approximately 2.9 × 10⁻¹¹, .00055 and .045 respectively. [Unadjusted tails](Tweezer-dimers.csv) · [Exact calculation](tw_dimers.py)

These checks assume a sampling model. They do not eliminate correlated detector errors, common drive or shot-dependent preparation. The archive order need not be physical time. The nearest-neighbour graph is a design abstraction. The [physical Hamiltonian](https://arxiv.org/abs/2202.09372) already includes interactions extending beyond that graph. None of these comparisons establishes an unexpected force.

## 中文

在预定的近邻图里，有三对原子各自构成独立的小岛。它们和外面的点没有连边。三对都能找到一个外部点，它变暗时，两个端点一个更容易暗，另一个更不容易暗。用 17×17 的第 120 号阵列举例，只看两个端点恰有一个暗的时刻，外部点亮时较远一端暗的比例为 119/257，外部点暗时为 2,060/2,652。

这个检查是看完错例才想到的，外部点也经过挑选。它说明简化的近邻图漏掉了测量中的联系。真实的里德伯相互作用本来就有远程尾部，制备和读出也可能造成影响。不能据此宣称发现新物理。
