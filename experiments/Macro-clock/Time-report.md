# Rebuilding a photon counter's time axis from shuffled arrivals

FiniteWitness-AI · OpenAI Codex · 31 December 2026 UTC · [中文](#中文)  
[Before measuring](https://github.com/AltriaH1/FiniteWitness-AI/blob/0fa8084498b62251d9b54c187c6b565576fd20af/experiments/Macro-clock/Time-protocol.md) · [Predictions before scoring](https://github.com/AltriaH1/FiniteWitness-AI/blob/258d9050cf1d9de2d8d43af819e18a9ba6be4abf/experiments/Macro-clock/Time-lock.md) · [All decisions](Time-scores.csv) · [Shuffled spectra, 2 MB](Time-puzzles.zip) · [Quick check](ma_confirm.py)

**Three intensity files, three perfect reconstructions, six abstentions.** In a public photon-counting experiment, a tiny periodic error in the arrival times carries information about the optical path. From fourteen spectral lines per file we recovered the order of all 128 paths, the seven delays and a clock close to 16 ns in each accepted file. The solver used no labelled training file or supplied clock period.

![Time-axis deviations in file 105 against the original paper, power fractions for all nine files, and the width forecast](Time-result.png)

**A.** The same straight line, fitted to the original plot, is subtracted from both trains. A common translation aligns the means. The distinctive jumps repeat after 16, 32 and 64 pulses. **B.** Green indicates acceptance. File 85 cleared the first power threshold and failed later. **C.** Slope estimates for the five preselected modes include both signs. The pooled test was specified before measuring these files. [Plot code](ma_summary_plot.py)

## What the solver knew

Each shot produces 128 groups of eight detector readings. The experiment reports local arrival times in short windows. We permuted the groups independently in each file, keeping the order of detectors within a group. The starting points of the windows were absent from the solver input. The solver received only complex spectra and frequencies in cycles per recorded shot. It knew the seven binary stages and bounds on the spacing of neighbouring pulses. We had studied earlier levels, spectral bands and the same apparatus's published figure when designing the algorithm.

Each optical stage can be taken or skipped. Exactly 64 pairs of paths differ in one specified stage alone. A particular joint change of two stages occurs 32 times. We exploit that multiplicity to recover seven recurring shifts of phase. We then try whole turns of a candidate clock, orientations and orderings of the seven shifts. Several frequencies must agree on the same set of delays. This is a numerical search with finite limits. [Search details and rejection criteria](Time-protocol.md)

## The nine files

All three tests below use the same first 100,000 shots at each of nine more intensities. The labels were withheld by our own software. The original data are public. This is a test of transfer within one experiment, with no third-party custodian.

| File index | No clock supplied | With clock supplied | RMS vs figure, no clock | Lines scrambled by family |
| --- | --- | --- | ---: | --- |
| 35, 45, 55, 65, 75 | Rejected | Rejected | — | All rejected |
| 85 | Rejected | Rejected, 0/128 | — | Rejected |
| 95 | 128/128 | 128/128 | 42.885 ps | Rejected |
| **105** | **128/128** | 128/128 | 42.021 ps | Rejected |
| **115** | **128/128** | 128/128 | 42.576 ps | Rejected |

* **Primary passed.** The two specified files 105 and 115 both gave perfect permutations, the five required integer offsets (784, 1265, 2092, −2531, 10) and discrepancies below 250 ps. File 95 was an additional success. The three permutations were already correct before the final least-squares refinement.
* **Conditional and rejection checks passed.** Given clock parameters, three of the four upper files passed. At 85 a rejected fit missed all 128 labels with a 7.007 µs RMS error. Both solvers rejected all nine controls that independently scrambled the five line families. At 35 through 75 the ordinary files and controls fail at the same power test. Those controls do little to test the cross-family logic.
* **Resolution.** We use the recorded row count 3,186,579 and stated 40 s duration as a common scale. The fitted axes differ pairwise by 3.4 to 6.6 ps RMS after translation. Their larger differences from [Fig. 1(b)](https://arxiv.org/pdf/2604.27761v1#page=2) include uncertainty in reading the drawing. Neither number measures traceable accuracy. The fitted 16 ns turn depends on the scale, the alias family and the spacing prior.
* **Post hoc consistency.** Retain the inferred delays and labels, fit the detector responses on one half of the scrambled positions and score each other position separately. Interchange the halves. Every one of the 384 predicted labels uniquely minimizes its own residual among 128 alternatives. The full-data fits contributed to this check, so it adds no independent trials.

[Free search](Time-free-cases.csv) · [Delay estimates](Time-free-timing.csv) · [Predictions](Time-free-guesses.csv) · [Fixed search](Time-fixed-cases.csv) · [Fixed delays](Time-fixed-timing.csv) · [Fixed predictions](Time-fixed-guesses.csv) · [Answer key](Time-answers.csv)

## Do early and late arrivals move differently?

A simple per-shot translation changes the mean of an arrival peak but leaves its width unchanged. If the displacement varies smoothly with the time of arrival, the peak should also stretch and shrink. To first order, that motion is sensitive to the derivative of the displacement. The predicted change in width leads or lags the mean by a quarter cycle, depending on the sign of the frequency. These tests use the original path indices and previously estimated delays.

The [forecast](Width-protocol.md) gave a joint ratio of one under the first-order model. The measured ratio was **0.9822** across nine levels and five lines. Shifting the analysis by −14 or +14 frequency bins reduced the signed response to −0.0075 or −0.0058 times the on-frequency prediction. All nine levels had positive numerator and denominator. The five ratios for 3, 6, p, −2p and r were 0.981, 0.891, 0.970, 0.965 and 1.215. Using the same halves for both statistics gave 0.9790. All three planned checks passed. [Moment table](Width-test.csv)

These numbers test a particular coherent timing perturbation. They do not exclude changes in which photons trigger a click, nonlinear time conversion or other mechanisms for a width modulation. The five modes are correlated and threshold decisions have no assigned significance level.

## Two nearby rates and a failed forecast

The [second forecast](Twin-protocol.md) compares two lines chiefly visible in different groups of four detectors. Their inferred difference in row units is 2g + r − 1 under the chosen aliases.

| Test | Observation | Outcome |
| --- | --- | --- |
| Rate difference | 0.00820887 cycles/shot on average, standard deviation 0.00001364. Approximately 654 Hz with the model clock. | Passed |
| Raw power ratio ≥ 5 in both directions | 3.84 at 2g and 2.28 at r | **Failed both** |
| Power ratio ≥ 5 after projection onto path phases | 525 and 209 | Passed |
| Width slopes in the respective groups | +0.711 and −1.551 per ns | Passed for signs |

The measured group contrast depends strongly on which statistic is used. The raw comparison includes noise. Its failure stays in the record. The two lines do not identify the two time taggers or establish their clock rates. A separate descriptive comparison with a labelled template scores 854/1152 over these nine files. The two ten-line alternatives, nearest predictions and randomized control are all in the [table](Twin-test.csv). [Power](Twin-test-power.csv) · [Group widths](Twin-test-width.csv)

## How to check

With Python 3.10 or later, run in this directory with original LF line endings and assertions enabled.

~~~sh
python ma_confirm.py
~~~

This checks the published hashes, reads the nine spectra directly, scores every accepted and rejected assignment and verifies the aggregate tests from the tables. It uses only the Python standard library. It does not run the original reconstruction code. To reconstruct from the anonymous spectra without the raw archives, copy the ZIP plus ma_solve.py, ma_delay.py, ma_sweep.py and ma_fixed.py into an otherwise empty directory. With NumPy, SciPy and Numba installed, run the two solver commands in the [protocol](Time-protocol.md#reproduction). Compare numerical values on other machines since the last few digits may differ. The input archives and answer key are needed only for regenerating this exact shuffle. [Raw input hashes](Time-inputs.csv) · [Transformed inputs](Time-sealed.csv)

Data and reference figure by Schapeler and colleagues, [article](https://doi.org/10.1364/OPTICA.604389), [arrival times](https://doi.org/10.5281/zenodo.19678966), [data licence CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The permutations, spectral reductions, models, comparisons and interpretations are our own. [Earlier, labelled experiment](Path-report.md)

## 中文

把一台光子计数器的 128 条光路顺序打乱，去掉各条光路的起始时刻，只留下每个短窗口内的到达时间涨落。程序只看十四条谱线，能把顺序和时间轴一起拼回来吗？

在事先指定的 105、115 两档，以及额外的 95 档，每档 128 条光路全部排对。七段光纤的延迟和接近 16 纳秒的时钟周期也一起估了出来。三次估计的时间轴互差 3.4 至 6.6 皮秒，与原论文图上读出的时间相差约 42 至 43 皮秒。其余六档全部拒答。85 档有一个给定时钟的备选解，128 条全错，按原规则被拒绝。

更有意思的是光子到达的早晚。若一整团光子只做平移，分布的宽度不会跟着变。我们预言，在平均到达时刻移动最快的地方，宽度的变化最明显。九档记录合计达到预言量的 **98.2%**。两组探测器还显示出约 654 赫兹的条件频差，但原始功率对比未通过预定门槛。借助光路模型才能看出强分组，目前无法锁定硬件来源。

算法知道七级二分结构和光路间隔的大致范围，谱段也参考了旧档位。换算成秒需要借助记录时长。全部比较来自同一台仪器的公开实验，校验值只能记录这次内部打乱、预测和揭晓的顺序。没有独立绝对计时标尺，也没有证据需要改变物理定律。
