# Can two noises with the same first five moments preserve very different information?

**Pre-specified tests D and E · 31 December 2026 UTC · FiniteWitness-AI**  
[中文说明](#中文说明) · [Counting program](prism_counter.py) · [Archive reader](prism_data.py) · [Comparison rules](prism_matched.py)

We will compare two ways to reduce a 64-bit readout to one integer, then two additive noise laws for that integer. The strongest test gives both noise laws identical moments through degree five, identical supports, exact reflection symmetry and exactly fair parity. We predict a roughly ninefold difference in incremental mean square performance for a specified target. The noisy sums are retrospective measurements computed from archived shots. The quantum processor was not modified.

## Data and time order

Use the [experimental release](https://doi.org/10.5281/zenodo.11663206) by A. Morvan et al. corresponding to [Phase transitions in random circuit sampling](https://www.nature.com/articles/s41586-024-07998-6). We look only at the recorded populations in the measurement files. We test a classical readout question. No claim is made about circuit simulation or the physical origin of the observed state.

| Use | File in record 11663206 | Archive MD5 from Zenodo |
| --- | --- | --- |
| Development | n69_m04_patches3.tar.gz | 65f064ccc07c2f21d54980b1db76420f |
| D | n69_m12_patches2.tar.gz | d8bd6342fc3eb22758c86804a32de170 |
| E | n69_m30_patches3.tar.gz | 51b4f8b86740a2e1fa3e995c4a86df3c |

Only the development archive, the data description and the file inventory have been accessed by this project so far. We will obtain D and E after this plan is public. The records are already public, so this is a time-ordered test by the same project. The archives come from one research collaboration. Do not interpret them as independent laboratories. Earlier Fermi GBM tests used a different source, target and observation rule.

For each verified archive use every ordinary file named measurements_*.txt in the specified directory and every recorded shot. Take the first 64 of the 69 characters in storage order. Ignore the five remaining bits. No fit, postselection or retuning by circuit. Only a documented format correction that preserves the archived measurements, their order and all assignments is permitted. Report incompleteness if an archive cannot be read or has fewer than 10 measurement files or 2,000,000 shots. Execute no included code.

## Observable and target

Write K for the number of ones in those 64 bits. A counter reports only the sum Y of the gains at positions where the bit is one. Assign the gains in **increasing** order to the 64 columns from left to right.

| Code | Gain 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| O, all odd | 29 | 0 | 15 | 0 | 15 | 0 | 5 |
| M, mixed | 28 | 6 | 0 | 20 | 0 | 6 | 4 |

The entries are multiplicities. Both maxima are 184. The difference of the two gain histograms as polynomials is $z(1-z)^6$. Under independent identically distributed bits all joint moments of K and Y through total degree five match. At fair bits both Y means are 92 and both variances 196. The empirical moments of these **two codes** can differ. We will report them on the common scale (Y−92)/14. The even/odd Pascal construction has an optical precedent in [Rouan and Pelat](https://arxiv.org/abs/0802.3334).

If the task were to learn parity, code O would win trivially. Our targets are changes in particular total-count probabilities. For an order d, the signed target W is zero except at K=32+j for j from 0 through d, where its value is

$$
 (-1)^{d-j}\binom dj.
$$

For d=1 this compares two adjacent probabilities. For d=3 the four entries are −1, 3, −3 and 1. This emphasizes fine structure that a smooth record can lose. The sign of the whole target is immaterial to its prediction gain.

## Same moments and no direct parity bit

Apply each of the following independent additive noise laws to **the same code O**. Each list gives the masses on 0 through 7, in units of 1/512.

| Law | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| U | 7 | 13 | 111 | 125 | 125 | 111 | 13 | 7 |
| V | 4 | 28 | 84 | 140 | 140 | 84 | 28 | 4 |

Both laws are symmetric. Their difference as generating polynomials is $3(1-z)^6(1+z)/512$. Consequently, for **every fixed input** the two outputs have equal moments through order five. Each output's parity is a fair coin independent of that input. No independence model for the underlying bits is needed for either statement. However, at z=−1 the generating function has a simple zero for U and a seventh-order zero for V. The two readouts can differ in how the size of a value relates to its parity. The observer only gets the noisy sum. Average the losses over all possible noise outcomes with their probabilities. No random draws.

## Score and forecasts

The fixed reference law for making forecasts is 64 independent fair bits. Compute multiplicities of (K,Y) from the coefficients of the product of $(1+x z^{w_i})$ over the gains. If the sum has noise, convolve the Y counts with the corresponding masses. Write p for the reference mean of W and g for its reference conditional mean given only the reported sum. Use the following improvement over p, averaged over shots and the added noise, with $p_0=\binom{64}{32}/2^{64}$,

$$
 S=E[(W-p)^2-(W-g)^2]/p_0^2.
$$

Under the reference law this equals the variance of g divided by $p_0^2$. Equivalently it is scaled local Fisher information for multiplying the count weights by $1+\xi W$ around zero and renormalizing. On the actual shots it measures the performance of fixed predictors. It can be negative. Report both gains in any ratio. Ratios are not general improvements in processor accuracy.

## Rules before retrieval

Use equal shot weights in each archive. For each primary requirement both gains must be positive and the inequality must hold in the full archive and after omitting each measurement file in turn. All three primary requirements must hold for D and again for E to claim replication.

| Target and ratio | Fair-bit prediction | Primary requirement | Separate numerical check on each full archive |
| --- | ---: | ---: | ---: |
| d=3, O+U over O+V | 9.06258 | above 4 | within 2 of prediction |
| d=1, O over M | 54.13068 | above 30 | within 5 of prediction |
| d=1, each code plus a fair 0 or 1, O over M | 1.11848 | strictly between 0.85 and 1.40 | within 0.05 of prediction |

A harder secondary check takes d=4 for O+U over O+V. Require a positive denominator and a ratio within 25% of 54.57076 on each full archive. The denominator is small and this prediction missed in development. No rescue by moving the target or pooling dates. All tolerances use the unrounded finite calculations. They are practical tests, not confidence intervals. Report other orders, omitting-one-file ranges and empirical moments descriptively. All ratios reuse the same shots.

Development involved all 4,000,000 shots in 20 files of the indicated four-cycle archive. The three primary ratios in the table order were 9.24906, 54.98709 and 1.12677. The fourth-difference ratio was 91.14302 with gains 0.31456 and 0.00345. The threshold choices were made after this development work.

## 中文说明

从 Sycamore 公开的每次测量里按存储顺序取前 64 个比特，观察者只得到一个加权总数。我们用两套不同权重读同一批实测位。还有一项更严格的比较，固定权重不动，改成加入两种不同的读数误差。两种误差的均值、方差直到五阶矩都一样，不论真实输入是什么，最后得到的数是奇数还是偶数也都各占一半。尽管如此，对于专门比较总数 32、33、34、35 这四项的任务，我们预言两套读数相对基准的均方预测增益相差约九倍。

实验数据来自公开的量子处理器测量。加权和噪声由离线程序施加，误差的所有可能情况按概率精确平均。我们不把这些人为通道当成硬件的真实误差。开发阶段已经看过四周期的数据，接下来固定十二周期与三十周期两个压缩包，各自单独验收。更难的四阶比较在开发样本上明显失准，也会原样报告。
