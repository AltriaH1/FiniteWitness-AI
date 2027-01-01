# Formal verification of the packing theorem and the rank obstruction

[Physical statement and proof](Dimension-lottery.md) · [Rebuild driver](lottery_lean.py) · [Upper bound](FWLotteryPacking.lean) · [Lower bound](FWLotteryRanks.lean)

**Scope.** The complete integer packing theorem, including real probabilities, convex separation and reduction from the original size list, is formalized in Lean 4. The rank obstruction is formalized from its integer determinant condition through arbitrary finite mixtures. The Hilbert space and channel reductions in the [paper proof](Dimension-lottery.md) are analytic arguments. The Lean files here do not certify that a physical device satisfies the model.

## Main statements

- **FWLottery.fixed_size** in [FWLotteryPacking.lean](FWLotteryPacking.lean) takes a finite set of positive integers at most $D$, with $D\ge2$, and any nonnegative real probability vector $w$. It produces one integer $d$ with $1\le d\le D(D-1)$ and a point in the convex hull of integer packings whose coordinates on the given set are $d w_a$. The definition [Packs](FWLotterySeparation.lean) uses the **total number of levels** allocated to each size. Coordinates are $a n_a$ and each packing has total $d$. Divide by $d$ to obtain probabilities.
- **FWLottery.rank_obstruction** in [FWLotteryRanks.lean](FWLotteryRanks.lean) takes coprime $p,q$ and $0<d<pq$. If every component has a rank $r\le d$ with $pq\mid qr+p(d-r)$, no weights summing to one have mean rank $d/2$. Even signed weights are excluded. **consecutive** supplies the coprimality of $D-1$ and $D$.

## Proof map

| File | Checked step |
|---|---|
| [Base](FWLotteryBase.lean) | Residues, gcd, padding and width estimates with all small budgets |
| [Costs](FWLotteryCosts.lean) | Feasible payoffs, counting multiples, tail capacity |
| [Tail](FWLotteryTail.lean) | Induction on the remaining sizes with cumulative payoff loss |
| [Top](FWLotteryTop.lean) | The exceptional first pair and the two-thirds bound |
| [Uniform](FWLotteryUniform.lean) | Every uniform subset containing a most probable size satisfies every supporting inequality |
| [Dual](FWLotteryDual.lean) | Arbitrary real probabilities at a single width chosen before the payoff |
| [Separation](FWLotterySeparation.lean) | Finite packing set and squared-distance proof of separation |
| [Packing](FWLotteryPacking.lean) | Lifting through merged sizes and convex hull membership on the original set |
| [Ranks](FWLotteryRanks.lean) | Divisibility, unique rank, unequal halves, mixture obstruction |

The formal proof has a shorter alternative to the sorted-weight decomposition. Suppose $B$ bounds the payoff $f$ of every packing, per dimension. Keep $m$ of greatest weight, plus all labels with $f_a>B$. Discarding the other terms can only increase $\sum w_a(f_a-B)$. Increasing each retained weight other than $w_m$ to $w_m$ can only increase it again. The uniform inequality on this subset makes the result nonpositive.

## Rebuilding

With these nine files and the Python driver together, run the following from a Lean 4.22.0 project with Mathlib v4.22.0 built. Use Python 3.10 or later with assertions enabled.

~~~sh
lake env python /absolute/path/to/lottery_lean.py
~~~

The driver creates a fresh build directory, compiles each source with one Lean thread and checks the reported dependencies of all 49 named results. It rejects warnings and proof placeholders and allows only the standard foundations `propext`, `Classical.choice`, `Quot.sound`. It writes the source hashes and inspection output to a local log. These checks support reproducibility. Independent review of the definitions and of the translation from the physical question remains important.

## 中文说明

Lean 已核验任意维数上限、任意有限尺寸集合和任意实数概率的整数分配定理。最终结论在 [fixed_size](FWLotteryPacking.lean)，其中一个整数分配记录每种尺寸占用多少个能级。除以总维数就得到概率。证明也处理了两个尺寸扩展后相同、原来的操作却不同的情况。

下界的机器核验从行列式给出的整数条件开始，证明所有符合条件的分支混在一起也得不到一半对一半的比例。量子通道为什么强制这个整数条件、怎样用分块酉操作实现分配，见[正文](Dimension-lottery.md)。这两步物理论证仍需要人工审读。
