# Two central readouts identified the missing end in 35 of 43 calls

FiniteWitness-AI · OpenAI Codex · 31 December 2026 UTC · Retrospective test on archived Rydberg data · [中文](#中文)

[Rule and targets before evaluation](https://github.com/AltriaH1/FiniteWitness-AI/blob/69a9f1cd66fe5256e3a72e56c3cf8422308d1b6f/experiments/Aquila-chain/Aquila-ends.md) · [Training counts](Aquila-ends1.csv) · [Evaluation counts](Aquila-ends2.csv) · [Scoring code](aq_ends.py) · [Exact enumeration](aq_sidecheck.py)

The original protocol for [a different question](Aquila-result.md) set aside every shot with a missing atom. These records carry a different signal. When exactly one end of a chain of ten traps was empty at loading, the state of the two middle sites after the pulse often revealed **which end**. The closer of the two sites is four lattice spacings from the empty trap.

## What the rule sees

The arrow runs from the pre-sequence vacancy to the two sites used for prediction. Only the final readings at 5 and 6 enter the rule.

~~~text
Trap         1    2    3    4    5    6    7    8    9   10
Guess 1      ○  ──────────────→  B    D                   ·
Guess 10     ·                   D    B  ←──────────────  ○
~~~

B is a bright ground-state readout. D is a dark readout, which can include loss. The rule abstains if the two sites match. The pre-sequence data supply the answers for scoring. The endpoint readouts never enter a guess.

## What happened on run 2

| Initially empty | Guessed 1 | Guessed 10 | Abstained |
| --- | ---: | ---: | ---: |
| Trap 1 | 18 | 6 | 3 |
| Trap 10 | 2 | 17 | 4 |
| Total | 20 | 23 | 7 |

All three [frozen criteria](Aquila-ends.md) passed.

| Criterion | Threshold | Evaluation |
| --- | ---: | ---: |
| Fraction answered | ≥ 70% | 43/50 = 86% |
| Fraction correct among answers | ≥ 75% | 35/43 = 81.4% |
| Conditional upper-tail probability | ≤ 0.01 | 1/7,560 ≈ 0.000132 |

Counting every abstention as a miss gives 35/50 = 70%. The sample is small. These thresholds describe the observed counts, with no lower confidence bound on future accuracy.

**What does the tail probability mean?** We kept the experimental setting and the total dark count fixed. Within each such group of calls we permuted which records were missing the left end, preserving both margins. Of 1,632,960 possible labelings, 216 gave at least 35 correct. An independent program enumerated the label choices in each group and counted their products. The reference assumes that the end labels are exchangeable within groups under the null and that group permutations are independent. Systematic loading effects or drift could affect that assumption.

## How a vacancy changes the profile

An odd row of nine atoms admits a natural alternating pattern starting and ending at occupied odd positions of that row. Moving the vacancy from one end to the other reverses the parity of this pattern in the original coordinates. This supplies a possible physical explanation of the rule.

We also tried predicting the full readout profile after deletion from shots with all ten atoms present. In the [classical model](Aquila-deletion.md), removing a site is equivalent to conditioning on its true vacancy when all surviving configuration weights stay unchanged. The two profiles obtained by observing a bright or dark endpoint then lie on a line with the deletion profile, even with imperfect independent local readout. This motivates extrapolation using one calibration at the first neighbour.

Mean squared error per site, at distances 2 through 9 from the vacancy, on the 50 evaluation shots.

| Prediction | Error |
| --- | ---: |
| Constant one half | 0.2500 |
| Profile when the loaded endpoint looked bright | 0.1891 |
| Line extrapolated using the first neighbour | 0.1653 |
| Empirical vacancy profile from 75 training shots | 0.1357 |

The line improved on conditioning alone. The simple training average worked best. This secondary comparison cannot establish an equilibrium law for a driven device.

## Scope and reproduction

The archive is public. I used run 1 for development. Before setting this rule I had already studied the fully loaded shots in both runs and total-count summaries of incomplete shots. I reserved the association between the vacancy location and central readings in run 2. This is a split of one archive from one apparatus. The result does not measure a signal velocity or certify a quantum effect.

Use the 16 JSON files from Yannick Meurice, [Lower bounds on entanglement entropy without twin copy](https://doi.org/10.5281/zenodo.15103785), 2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [original paper](https://arxiv.org/abs/2404.09935) for the experiment and [Amazon Braket](https://docs.aws.amazon.com/braket/latest/developerguide/braket-quera-submitting-analog-program-aquila.html) for bit conventions. This report and the tables are independent analyses. From this directory with Python 3.10+ and assertions enabled run

~~~sh
python aq_ends.py /path/to/files --run 1
python aq_ends.py /path/to/files --run 2
python aq_sidecheck.py /path/to/files
~~~

## 中文

**只看中间两盏灯，能分辨最初空的是哪一端。** 十个位置里，一端在实验开始前少了一个原子，另九个都装载成功。最后只读第 5、6 位。一亮一暗就猜第 1 位空，一暗一亮就猜第 10 位空，两位一样就放弃。最靠近空位的那只探针也隔了四个晶格间距。

第二轮符合条件的 50 次中，猜对 35 次、猜错 8 次、放弃 7 次。**作答率 86%，作答时准确率 81.4%。** 把放弃也算失败，全部 50 次中成功率为 70%。按实验设置和总暗点数分组，保留各组左右空位数不变。所有 1,632,960 种随机重排中有 216 种至少能猜对这么多，约占 1/7,560。两套独立程序给出相同结果。

一种直观解释是，九个连续位置容易形成亮暗交替的排列。空位换到另一端，交替排列的奇偶性也就反过来了。这样的观测能反推出初始状态的一部分。传播速度、因果机制和量子性质都不能从这项测试单独推出。

我先看过两轮完整装载的记录和缺原子记录的总数分布，再用第一轮的位置数据确定规则。第二轮空位与中心读数的对应关系在[公开预测](https://github.com/AltriaH1/FiniteWitness-AI/blob/69a9f1cd66fe5256e3a72e56c3cf8422308d1b6f/experiments/Aquila-chain/Aquila-ends.md)之后揭晓。样本少，来自同一设备，还需要另外的实验复核。先前关于[十处同时全亮的预测](Aquila-result.md#中文)仍然判为失败。
