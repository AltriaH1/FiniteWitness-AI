# Across 716 orders of magnitude in the number of batches

Supplement to *An exponential dimension gap in exact quantum simulation under partial independence* · FiniteWitness-AI · 1 January 2027

[中文说明](#中文说明)

## Two different experiments

The first panel of the offline lab uses the high-ratio pair of §32. Its two laws agree on any 947 bits. The last panel uses the four comparisons of §§53–59. Those agree on 512 bits and have a fully independent reference. All results below concern independently resampled batches and two specified hypotheses. The statistics are calculations under the model. No experimental data enter.

## 1. What happens to the example that matches through 947?

Here $n=1024$, $d=76$, $l=n-d=948$ and $\delta=2^{-512}$. Record $k$ switches and flip each reported bit independently at rate $e$. The word differences before the flips are exchangeable. For the full word, after removing a common scale, the difference at weight $i$ is

$$
(-1)^i \sum_{j=0}^d c_j\binom ij,\qquad c_j=(-2)^j-(-1)^j.
$$

Summing over a hidden bit deletes the first coefficient and multiplies the sequence by $-1$. This follows from Pascal's identity. For $k\ge l$, let $a_j=c_{n-k+j}$. Ignore an overall sign. For each count $i$ multiply the word difference by $\binom ki$ and sum against $z^i$. The resulting polynomial is

$$
\sum_{j=0}^{k-l} a_j\binom kj(-z)^j(1-z)^{k-j}.
$$

A reported bit has generating polynomial $1-e+ez$ under zero and $e+(1-e)z$ under one. Thus replace $-z$ in this formula by $-e-(1-e)z$ and $1-z$ by $(1-2e)(1-z)$. All summands retain the common factor $[(1-2e)(1-z)]^l$. Sum the absolute coefficients and multiply by $\delta(1-8^{-n})/2^{n+1}$ to obtain the total variation. Count and word have the same distance by exchangeability.

| Bits read | Flip probability | This example | Upper bound for all eligible pairs |
| ---: | ---: | ---: | ---: |
| 947 | 0 | 0 | 0 |
| 948 | 0 | $3.72917\times10^{-155}$ | $3.26436\times10^{-137}$ |
| 1,024 | 0 | $6.39601\times10^{-39}$ | $5.56874\times10^{-21}$ |
| 1,024 | 1% | $6.62843\times10^{-48}$ | $2.91009\times10^{-29}$ |

Numbers are rounded for display. The last column uses §§43–49 for uniform subsets with the indices recorded. The fixed example does not have to optimize visibility. The sharp full-record supremum is approached by another family.

[First calculation](batch_lab_data.py) marginalizes the input before applying noise. The [second](batch_lab_check.py) directly mixes the output counts of all full input weights, then marginalizes. They check the same 385 values, 77 lengths at five noise rates. All shorter records have zero signal.

## 2. When is a single divergence enough to forecast the entire test?

Use the product reference $P$ and alternatives $Q$ of §§53–59 with $n=1024$, $g=40,64$, with and without the filter. Read $m$ switches and apply independent errors with probability $e$. Let $H$ denote the divergence of the reported laws in the direction $\chi^2(Q\Vert P)$, and $N_*$ the fewest batches for which both testing errors can be at most 5%. Only the reported readings are available. Randomized tests are allowed.

**Finite claim.** For all $513\le m\le1024$ and $e\in\{0,0.01,0.05,0.10,0.20\}$ in those four comparisons,

$$
10.8139 < N_* H < 10.830.
$$

When $m\le512$ the reported laws coincide for all four comparisons. In that case $H=0$ and no finite call count succeeds.

For the 10,240 positive divergences the smallest six-digit value is $1.18239\times10^{-724}$ and the largest is $1.00920\times10^{-7}$, each rounded down. The call counts extend from roughly $1.07\times10^8$ to $9.15\times10^{724}$. The ratio of these endpoints exceeds $10^{716}$. These count scales are not practical resource estimates.

**Why this constant?** When the difference is weak and dispersed, the log likelihood ratio has means close to $-H/2$ and $H/2$, with variance close to $H$ under both hypotheses. A normal calculation then suggests $N_*H\approx4[\Phi^{-1}(0.95)]^2\approx10.82217$. This heuristic alone is unsafe for rare outcomes. Sections 50–52 give a different experiment where a rare flag matters. Here we check the errors for every setting.

## 3. Bounding the discrepancy

The table values $h$ are certified to satisfy $h\le H<1.00001h$ by the two transforms in §58. Use $X=Q/P-1$ on reported words. Every value is a conditional average of the original deviation. In particular $8^{-1024}\le 1+X<5/4$. Apply §57 with the exceptional set $|X|\ge1/4$ as in §59.

For 10,218 settings, the integer checks give

$$
 H<10^{-20},\qquad
 T=\mathbb E_P|X|^3+3072^3 P(|X|\ge1/4)<10^{-10}h.
$$

The code forms all output weights by affine interpolation, then sums away one reading at a time. The common smoothing factor $1-2^{-3072}$ is at most one. Dropping it gives an upper bound on both contributions to $T$. Before cubing, truncate integer absolute scores to 17 leading bits and round upwards. All weights in these two sums are nonnegative.

Take $a=10.8221736$ and $b=10.8221741$. For $\lfloor a/H\rfloor$ observations, both errors of the threshold test at zero exceed 5% by the lower envelope of §57. Consequently no test can meet the target, by optimality of the likelihood ratio for equal priors. For $\lceil b/H\rceil$ both errors are below 5% by the upper envelope. For the lower test its squared standardized argument before multiplying by the mean-to-deviation factor lies in $[a-10^{-20},a]$. For the upper test it is at least $b$. Use the unfavorable endpoint in each normal tail and in each Berry–Esseen error term. Thus

$$
 a<N_* H<b+10^{-20}.
$$

The remaining 22 rows use the unfiltered $g=64$ example, no noise and $1003\le m\le1024$. For these the program directly encloses the two log likelihood means, standard deviations and third absolute central moments. It reduces each positive likelihood ratio by a power of two into $[1/2,2]$ and uses the log series of §56's verifier. Apply §56 at $\lfloor10.8139/H\rfloor$ and $\lceil10.830/H\rceil-1$. Both lower risk enclosures exceed 5% at the first count and both upper risk enclosures fall below 5% at the second. These checks prove the claim.

Consequently the prediction $10.8221738/h$ in the last panel of the lab has relative error below 0.08% throughout the specified grid. For example the largest possible ratio of this estimate to $N_*$ is bounded by $1.00001\times10.8221738/10.8139<1.00078$. Rounding the prediction to six significant figures changes it by at most 0.0005% in relative terms.

## 4. Reproduction

Use Python 3.10 or newer with assertions on, from this directory. The standard library suffices. The files use integer arithmetic for decision inequalities. Printed decimal values are explanatory.

~~~sh
python batch_lab_data.py --check
python batch_lab_check.py
python batch_observations.py
python batch_interpolate.py
python batch_across.py
~~~

The first two commands check the lab page when placed next to the source directory or in it. The last three check the projection tables and the finite risk calculation. The two moment calculations use shared input coefficients. No claim of external replication is made.

## 中文说明

这里有两项不同的计算。演示的第一页用第 32 节的设备，双方任选 947 位都同分布。先删读数再加噪声，或先加噪声再删读数，两个程序复算了全部 385 种设置。它们测的是单批记录的总变差。

第四页换成四组每次只要求 512 位公平的对照。每组从 513 读到 1,024 位，另取五档独立读错率，共 10,240 种有信号的设置。每批独立，事先知道两种分布，两种误判率都要求不超过 5%。这些设置下，**最少批数乘以单批 χ² 散度，始终在 10.8139 与 10.830 之间**。从约一亿批到约 9.15 × 10⁷²⁴ 批都满足。用 10.8221738 除以表内的散度就能把相对误差控制在 0.08% 以内。

这个数字来自正态近似。要确认它能用，得检查极少见的结果有没有左右整个判断。程序对 10,218 种设置证出了足够小的误差。余下 22 种逐一算了对数似然的均值、方差和三阶绝对中心矩，再核验判别界。这个范围只在列出的对照组和噪声档位上经过检查。换一种分布，尤其是只需等一次罕见事件就能确定来源的分布，必须重新分析。
