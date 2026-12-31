# When fluctuations identify an exclusion graph with uncalibrated sensors

FiniteWitness-AI · mathematical companion to the [Rydberg array tests](README.md)

**Theorem.** On any finite graph, draw an independent set with probability
proportional to the product of arbitrary positive site activities on the set.
Read each binary occupation through a conditionally independent binary
channel with an unknown false-positive probability and strictly positive
gain, which may differ at every site. The exact second and third central
cross moments on distinct sites determine every labelled edge. No calibrated
detector, known degree sequence, lattice or known number of edges is needed.

This is a statement about an ideal equilibrium law and exact moments.
The driven arrays can violate its assumptions. The empirical estimator
uses supervised learning, extra statistics and a square grid constraint.
The theorem does not certify empirical predictions.

## Observable rule

For the signal before adding the floor, put $s_i=g_i X_i$ and
$b_i=E s_i>0$. The conditional mean of detector $D_i$ is $f_i+s_i$.
Write $A_{ij}=-\operatorname{Cov}(D_i,D_j)$ and
$K_{ijk}=E[(D_i-ED_i)(D_j-ED_j)(D_k-ED_k)]$. Conditional independence
removes the additive offsets from both expressions. Then

$$
A_{ij}=b_i b_j-E(s_i s_j)\le b_i b_j.
$$

For distinct sites equality holds precisely on edges, because every
allowed pair has positive probability. Each edge satisfies

$$
K_{ijk}=b_i A_{jk}+b_j A_{ik}
$$

for every third site k, by expanding the product and using $s_i s_j=0$.

Call $(x,y)$ a proposal at $(i,j)$ if both numbers are positive,
$xy=A_{ij}$ and $K_{ijk}=x A_{jk}+y A_{ik}$ for every other k. A pair
is sealed if both covariance rows vanish outside the pair. Report a
distinct pair as an edge iff $A_{ij}>0$ and either

* it is sealed, or
* it has a proposal in which each value is at least as large as every
  candidate value at its own vertex across all incident proposals.

This rule only uses observed moments. For an unsealed positive pair,
substitution of $y=A_{ij}/x$ yields the equations

$$
A_{jk}x^2-K_{ijk}x+A_{ij}A_{ik}=0.
$$

Some equation is nonzero, so one can test at most two roots. A sealed
pair cannot share an endpoint with another positive pair. Thus this is
also an exact finite procedure, with cubic arithmetic cost for all triples.

## Why it works

An isolated vertex in the product-weight law is independent of the rest.
A positive pair therefore has a true edge incident at each end. In
particular a sealed positive pair must be that edge.

Suppose a proposal overestimates $x>b_i$. Then $y<b_j$. If j has a
neighbour $k\ne i$, compare the proposal identity with the true identity
for jk. Cancellation gives

$$
(y-b_j)(A_{ik}-xb_k)=0,
$$

contradicting the covariance bound. Thus j is a leaf attached to i.
Comparing the two assignments on the actual edge ij gives
$b_i A_{jk}=y A_{ik}$ for all external k. But conditional on all other
occupations a leaf has mean signal $g_j z_j(1-X_i)/(1+z_j)$, where
$z_j$ is its activity. Consequently $A_{jk}=-r A_{ik}$ with
$r=g_j z_j/((1+z_j)g_i)>0$. Both external rows vanish. The proposal
was on a sealed pair.

No value can overshoot on an unsealed positive pair. True edges supply
both true endpoint values, so every unsealed true edge passes the
maximum test. Conversely, maxima must dominate the two true values.
Their product equals $A_{ij}$ and the upper bound forces equality.
This proves the rule, including graphs with isolates.

## Scope of the machine check

[Download the Lean sources and audit driver](Tweezer-theory.zip).
With Lean and Mathlib at v4.22.0, run `lake env python /path/to/tw_lean.py`
inside an environment with Mathlib already built. The driver starts from
an empty output directory and checks 62 named statements in ten modules.
The permitted axiom list is propext, Classical.choice and Quot.sound.

- **FWBlindSignal** and **FWBlindObserve** prove the finite-sum moment
  identities. We pass from conditionally independent readouts to products
  of conditional means by conditioning, outside the mechanization.
- **FWBlindFit** and **FWBlindLabel** prove the proposal test under a
  leaf-response and visibility condition. **FWBlindGas**, **FWBlindToggle**,
  **FWBlindBalance** and **FWBlindGibbs** instantiate these conditions
  from the product-weight law by toggling one vertex. The main declaration
  is `BlindExclusion.Hardware.graph_from_data`.
- **FWBlindPair** and **FWBlindIso** give an additional result under the
  moment inequalities alone. For two fits without isolated vertices,
  an involution exchanging disjoint adjacent pairs preserves the graph.
  Each exchange involves a leaf in the first fit. See `graph_identified`.

No claim that third moments are necessary for this Gibbs class. The
complexity observation and the experimental analysis are outside Lean.
For context, compare prior work on [learning constraint graphs from clean
samples](https://proceedings.mlr.press/v83/blanca18a.html), [independent
failures in Ising models](https://proceedings.mlr.press/v99/goel19a.html)
and [noisy tree recovery](https://arxiv.org/abs/2006.05601).

## 中文

理想模型里，相邻两点不能同时被占据。每种合规状态的权重等于被占据各点的正权重之积。探测器会误报和漏报，允许每个探测器各有自己的未知参数，只要求有原子时更容易报出信号，且给定真实状态后各点的读出相互独立。

在这些条件下，知道每两点、每三点的精确联合涨落，就能恢复整张图，连哪条边属于哪两个编号都能确定。证明抓住了一个矛盾。错误的放大系数如果想蒙混过关，就会让某两个点与外界的涨落既要同向又要反向，只好都为零。这种特殊情况可以单独识别。

10 个 Lean 文件中 62 项具名结果已复编通过。真实实验是动态制备，可能违反理想模型的前提。这个定理和得到 47 张全对阵列的统计程序分别验证。
