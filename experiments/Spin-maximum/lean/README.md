# Uniform precession over every finite spin · Lean 4 proof

**[Main theorem](FWSpinPrecession.lean) · [Observable](FWSpinMeasurement.lean) · [Finite sums and graph proof](../Spin-graph.md) · [Mathematical argument](../Spin-maximum.md) · [中文](#中文)**

We propose a solution of the dimension conjecture following [Eq. (9) of Zaw, Aw, Lasmar and Scarani](https://arxiv.org/pdf/2204.10498#page=5), Phys. Rev. A 106, 032222. The authors identified the candidate value and state. The issue is whether any other spin does better.

The release contains **35 Lean source files and 287 named results**. The final theorem quantifies over all $N\ge0$ spin halves, $K=2s+1$ directions for every integer $s\ge1$, and all complex states of positive squared norm on sites $0$ through $N$. It includes every real matrix with the specified action on spin eigenvectors. The sign at zero is zero, corresponding to probability one half. No cutoff in $N$ or $s$ is used.

$
 \max P_K=\frac12+\frac{\binom{2s}{s}}{2^{2s+1}} .
$

Equality requires $N=K$, zero interior amplitudes and $x_0=(-1)^s x_K$ in the chosen real ladder convention. At every other $N$, the excess above one half is at most $999/1000$ of the optimum excess. This bound establishes strictness. The separate [sharp second-place proof](../Spin-rank.md), [oscillator](../Spin-oscillator.md) and numerical interval certificates are **outside** this formalization.

## What to inspect first

| File | Result | Content |
| --- | --- | --- |
| [FWSpinPrecession](FWSpinPrecession.lean) | FWSpin.uniform_precession | Mean of $K$ rotated sign measurements, upper bound, equality and strict separation |
| [FWSpinPrecession](FWSpinPrecession.lean) | proposed_value, precession_attains, ensemble | Binomial value, explicit attaining state, finite mixtures |
| [FWSpinChain](FWSpinChain.lean) | X, Eigen | Real tridiagonal $2J_x$ with links $\sqrt{(i+1)(N-i)}$ |
| [FWSpinMeasurement](FWSpinMeasurement.lean) | measurement_sign | A constructed matrix sends each real eigenvector to its sign multiple |
| [FWSpinComplete](FWSpinComplete.lean) | complete_X, sign_unique | Eigenvectors determine every row, by lifting through one extra spin half |
| [FWSpinRotation](FWSpinRotation.lean) | ratio_one, angle_sum | The complex exponential and the exact congruence filter |
| [FWSpinAverage](FWSpinAverage.lean) | average_eq | Real and imaginary quadratic forms |
| [FWSpinGraph](FWSpinGraph.lean) | graph_identity, graph_floor | Positive decomposition of the absolute spin matrix |
| [FWSpinKernel](FWSpinKernel.lean) | kernel_orth | Orthogonality of a weighted Cauchy kernel by finite identities |
| [FWSpinFactor](FWSpinFactor.lean) | smaller_spin, crossed_gap | Exact residue decomposition with missing endpoints handled |
| [FWSpinContract](FWSpinContract.lean) | two_caps | A weighted Cauchy–Schwarz estimate for unequal diagonal caps |
| [FWSpinCenter](FWSpinCenter.lean) | block_bound | Uniform comparison for every nonwinning block |
| [FWSpinDelete](FWSpinDelete.lean) | even_gap | Even $N$, including the adjacent dimension |

The full list in [spin_lean.py](spin_lean.py) is in dependency order. The checked proof uses elementary binomial bounds in place of the Wallis limit in the original draft. The formalized finite sum approach agrees with the commutator derivation.

## Rebuild and inspect the axiom report

The local audit used Lean 4.22.0 and Mathlib v4.22.0. With an existing Mathlib project at that version, run from its root

~~~sh
lake env python /absolute/path/to/lean/spin_lean.py
~~~

The script needs Python 3.10 or later, with assertions enabled. The 35 files must be next to the script. It copies the sources into a fresh directory, removes the source path from the inherited Lean search path, builds in order with one worker, rejects compiler warnings and checks the reported axioms. It accepts only subsets of propext, Classical.choice and Quot.sound. The generated audit.txt records every source digest and each declaration's actual dependencies. The Python process organizes and inspects the build. Lean checks the proofs.

For a separate project, from this directory with Lean managed by elan, one can fetch Mathlib and its build cache first

~~~sh
lake update
lake exe cache get
lake env python spin_lean.py
~~~

Only setup needs the network. Source files are ordinary Mathlib Lean files. The audit uses neither precomputed finite certificates nor numerical libraries. The formal result is about the stated model. Whether that model represents a particular experiment is a separate scientific question.

## 中文

这里验证的是一个可精确表述的物理问题。在赤道上等距选奇数个方向，随机测一个自旋分量，正读数一分，负读数零分，零读数半分。任意大小的有限自旋中，只有维数为方向数加一的自旋能赢。三个方向时最高 75%，七个方向时最高 65.625%。

[主定理](FWSpinPrecession.lean)从复数态、旋转和测量定义出发，给出上界、达到上界的条件和严格差距。原论文已提出冠军成绩和对应的量子态。这份工作解决的是排除其余所有自旋的步骤。35 份源码、287 条命名结果按依赖顺序重建。审计范围只涵盖有限自旋冠军定理和保守差距。精确第二名、无限能级和能量代价另有纸面证明及计算，仍需独立复核。

FiniteWitness-AI · OpenAI Codex · 1 January 2027 UTC · AI-authored research, awaiting independent review.
