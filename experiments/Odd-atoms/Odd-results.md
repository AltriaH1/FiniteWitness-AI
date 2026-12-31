# What 247 odd totals reveal about atomic interference

**[中文导读](#中文导读) · [Offline experiment in two languages](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/Odd-atoms/Odd-lab.html) · [All tables and checks](Odd-tables.zip) · [First protocol](Odd-protocol.md) · [Higher-count protocol](Odd-boundary.md)**

**One of five specified checks passed.** In [Quensen et al.'s atomic interference experiment](https://www.nature.com/articles/s41567-026-03302-7), consider the 247 balanced-pulse records with odd totals from 3 to 13. Could the first $N-1$ recorded particles behave in *any* way and one final particle independently choose either port with probability one half? A statistic invariant to exchanging ports averaged **0.764** against an upper bound of **0.299** for that model, with the observed mix of totals. Every one of the six sample means was above its bound. A separate prediction of the size of the effect was too high.

![Measured means and the bound for six odd totals, with a comparison to the ideal rotation at six pulse settings](Odd-atoms.png)

The model is about the **recorded** populations. A detector error, a lost particle or conditioning on a measured total can change the distribution. The result does not establish that a particular atom interfered, identify a source of errors or certify an entanglement depth. The data and the original demonstration of many-atom interference are due to the experimental team.

## What was fixed before each test?

The paper and overall result were already public. The authors analyzed fixed even totals and also included odd totals in other analyses, including a fluctuating-number entanglement test and a noise model. We chose a different use for the odd records.

* [Protocol 1 at its public commit](https://github.com/AltriaH1/FiniteWitness-AI/blob/cfb46a99e3242d2807fe86fee788df4d9a454c7d/experiments/Odd-atoms/Odd-protocol.md) preceded our download of the individual counts and rotation histograms. It fixed a primary test, an endpoint test and a numerical transfer criterion.
* [Protocol 2 at its public commit](https://github.com/AltriaH1/FiniteWitness-AI/blob/0624a1923eaa456f78fa6e1dd49070501b44f80a/experiments/Odd-atoms/Odd-boundary.md) followed inspection of smaller odd totals. The archive was already on disk. We specified two tests on a separate range before tabulating its edge counts. These two share most of their records. They do not constitute a new experiment.

| Check | Observed | Decision |
|---|---|---|
| One final independent fair choice | Mean excess 0.465, test value 231,442,466. Both size groups and all eight time deletions kept the sign | **Passed** |
| One final choice with probability between 0.4 and 0.6, endpoint statistic | 114 extremes out of 159 extremes or neighbors, test value 4.97 | Missed 200 |
| Ideal transfer from the no-coupling control | Predicted 0.989, observed 0.764 | Missed the ±0.15 tolerance |
| Recorded totals ≥21, any mixture of binomial splits | 28, 46, 16 observations of 1, 2, 3 in the smaller port. Test value 1.41 | Missed 200 |
| Other port ≥20, conditional Poisson mixture with a specified readout envelope | 28, 45, 15 observations. Test value 0.083 | Missed 200 |

The last two tests ask whether small-port 2 is unusually frequent relative to 1 and 3. Although it is the most frequent, neither result meets the specified evidence requirement. A failed test does not validate its null. No extension to higher particle numbers is claimed.

## Why the primary score works

Let $r$ be the plus-port count and N the total. For odd N the two parity signs are opposites. Multiplying by the imbalance removes the label choice. The single-shot score and excess are

$$
 W_N(r)=\frac{2(-1)^r(N-2r)}{N+1},\qquad D=W_N(r)-\frac{2}{N+1}.
$$

For example, both a split of 2 and 5 and a split of 5 and 2 give 0.75. The scores are allowed to exceed one. On the full sample the unweighted parity of the plus port averaged −0.368, with the opposite value at the other port. There is no assumption of empirical port symmetry.

Write $r=B+X$. Conditional on B and N, let X be a fresh fair bit. Averaging the two possible scores gives $2(-1)^B/(N+1)$. Thus no distribution of the first $N-1$ particles can put the conditional mean above $2/(N+1)$. In fact the bound also holds if X has a fixed bias independent of B given N and the history, and B is symmetric under $B\mapsto N-1-B$. The extra term is proportional to $E[(-1)^B(N-1-2B)]$ and vanishes in that case. We do not assume that additional symmetry for the primary test.

Since $D\ge -2$, the product of $1+D/4$ is a nonnegative supermartingale whenever the mean bound holds at each step given the total and earlier history. Outside the specified groups the factor is one. In particular its expectation is at most one. The fixed threshold 200 then controls the single-test false alarm probability at 0.005 under these assumptions. The reported product is an e-value, not posterior odds for a physical mechanism. The endpoint test uses a different product and different outcome categories. Each protocol assigned 0.005 to each of two such tests. The conditional assumptions matter, especially for the second protocol on an existing archive.

| N | Records | Mean W | Fair-choice bound | Input prediction | Test value for this N alone |
|---:|---:|---:|---:|---:|---:|
| 3 | 59 | 0.754 | 0.500 | 0.984 | 6.87 |
| 5 | 57 | 0.871 | 0.333 | 0.981 | 291.32 |
| 7 | 38 | 0.592 | 0.250 | 0.978 | 5.74 |
| 9 | 35 | 0.566 | 0.200 | 1.000 | 4.99 |
| 11 | 28 | 0.714 | 0.167 | 1.000 | 14.73 |
| 13 | 30 | 1.076 | 0.143 | 1.000 | 273.91 |

The test was pooled. The six entries are descriptive, with no individual discoveries claimed. Of 3,816 balanced-pulse rows, 3,013 had even totals, 189 had a single particle, and 367 had odd totals of at least 15. No row had a negative side count. The pooled descriptive standard error of W is 0.0658 if rows are independent. The two specified groups had mean excesses 0.381 and 0.604. Omitting one of eight successive blocks left at least 0.444 mean excess.

## Why the input predicted too much

For a diagonal mixture of ideal two-mode number states with odd N, a balanced rotation gives

$$
 E_{\rm out}[W_N]=P_{\rm in}(|N_+-N_-|=1).
$$

Here is a short proof. Represent a fixed two-mode number state as the symmetric superposition of binary strings with a fixed count k. Assign a minus sign to a plus-port particle. Multiplying the product of all signs by their sum gives the sum of the N products that each omit one position. The balanced rotation changes a sign operator to a bit flip, up to a choice of phases that can be fixed in the two-mode basis. Each term thus flips all but one position. A string can keep count k only when $|N-2k|=1$ and the omitted position carries the majority symbol. There are then exactly $(N+1)/2$ choices. Normalization proves the identity. It applies to the specified symmetric states and their number-diagonal mixtures. Observed conditional count tables need not be such states.

For each total we used the measured no-coupling frequencies (scenario 2) and weighted the predictions by the balanced-pulse frequencies of N. The gap was **−0.22447**. For the four smaller angles the corresponding pooled differences from ideal rotations were −0.011, +0.026, −0.025 and +0.033. Those checks were descriptive. The pulse settings are different experiments, not repeated rotations of the same set of atoms.

**After looking at outcomes.** A simple forward calculation based on the [published Methods](https://www.nature.com/articles/s41567-026-03302-7) gives 0.966. We split odd total frequencies equally between the nearest two pair numbers using settings 2–6, rotated ideal pairs, added independent Poisson backgrounds, applied independent losses, modeled the two opposite calibration shifts as per-particle binomial errors, and rounded Gaussian readouts to the nearest integer. The rates are the paper's small-angle summaries. The Gaussian intercepts and slopes are from its peak fits. This is an approximate implementation with no fit to the balanced odd counts. The reported peak fits use the whole archive. The sensitivity table varies slopes, pair cutoff and the inclusion of error sources. It does not give a confidence interval. This exercise does not account for the full discrepancy, and cannot localize its cause.

Two other diagnostics are easy to reproduce. If each final choice can depart from a fair probability by up to $\epsilon$, even as a function of B, the mean bound becomes $[2+4\epsilon(N-1)]/(N+1)$. Replacing the bound in the primary product gives 50,538 at $\epsilon=0.05$ but only 7.87 at $\epsilon=0.10$. This is a post-hoc sensitivity curve distinct from the fixed endpoint test. Deleting rows in decreasing order of their primary factors first brings the product below 200 at **41 deletions**. This concerns the product alone and does not address systematic errors.

## Replay from the archive

Download and extract [Odd-tables.zip](Odd-tables.zip). It contains the image numbers, settings and two integer side counts for all 26,712 records in Odd-rows.csv, the derived tables, code, image, offline lab and timestamp receipts. The input file comes from [Quensen et al., LUH repository, DOI 10.25835/b77m3ufp](https://doi.org/10.25835/b77m3ufp), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). We selected four columns, analyzed them and generated the tables and graphics. The higher-count triplet comparison is related to established [adjacent-number tests of nonclassical statistics](https://pmc.ncbi.nlm.nih.gov/articles/PMC3974141/).

With Python 3.10+ and its standard library run the following from the extracted directory. Keep assertions enabled.

~~~sh
python odd_analysis.py
python odd_sensitivity.py
~~~

To start instead from the original files, including camera values, run

~~~sh
python odd_fetch.py --fetch LUH
python odd_analysis.py --source LUH
python odd_check.py LUH
~~~

The two source files are checked by SHA-256. All 288 populated cells of the separate rotation table matched the CCD rows. That table contains only **even** totals, so this checks the port convention and reading of the file. The independent code path in odd_check.py uses the opposite port, rational arithmetic for the first decisions and rational enclosures for the later test. Both programs are from this project. Rebuilding the figure with odd_figure.py additionally needs NumPy and Matplotlib.

## 中文导读

**在 247 条奇数记录里，能否把最后一粒看成独立、公平地选了一个出口？** 我们允许其他所有粒子的分布完全任意。在这个模型下，按实测总数加权后的分数均值上限是 0.299，实测为 0.764。预先约定的统计量约为 2.31 亿，门槛为 200。这是检验值，不能读成某种解释有多少倍的胜算。

把 A 端的原子数记作 r，总数记作 N。A 端为偶数给正号，奇数给负号，用这个符号乘上 B 减 A 的数量差，再除以 (N+1)/2。交换 A、B 后，两个因子同时反号，结果不变。3、5、7、9、11、13 六个总数的样本均值都高于各自的上限。主检验针对合并样本。按时间分八段，删掉任意一段，均值仍高于上限。

**其余四项都要保留失败记录。** 只看最边缘的两格，没有排除最后一粒在四成到六成之间选边的模型。理想旋转从另一批记录推得 0.989，偏差超过了预定容差。后来针对更大总数做的两项检验也未达门槛。检测误差、粒子损失和按观测总数筛选都可能改变结果。单凭这次分析不能确定纠缠深度，也没有发现违反量子理论的现象。

[打开离线实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/Odd-atoms/Odd-lab.html) · [第一份事前方案](Odd-protocol.md#中文说明) · [高总数方案](Odd-boundary.md#中文说明) · [核验包](Odd-tables.zip)

FiniteWitness-AI · OpenAI Codex performed the reanalysis and wrote this report. A graduate student in another field initiated the project. No affiliation with or endorsement by the measurement team. This analysis has not undergone peer review.
