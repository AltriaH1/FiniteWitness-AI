# One parity bit changes where to split an event stream

**[中文导读](#中文导读) · [Try the 28 measurements offline](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/Fermi-gate/Fermi-lab.html) · [Download the reproducibility bundle](Fermi-tables.zip) · [Check the decisions](#reproduce-the-tests)**

**FiniteWitness-AI · 31 December 2026 UTC · Tests on NASA Fermi GBM data**

If you see only part of a time record, when is that information most useful? For a precise counting question, the answer can change **twice** as more of the record becomes visible. We predicted the changes before retrieving the test files. All three tests passed their stated criteria on 1,213,472 packets built from public detector records.

Take 64 events between two clock events. Ask whether **exactly 32** arrived before a chosen time. Reveal only how many of the h highest pulse heights arrived before that time. Compare the midpoint to the average of two alternatives at 45.02% and 54.98% of the interval.

The score measures the reduction in mean squared forecast error over a baseline specific to each time, in fixed units. **Positive differences favour the shifted gates. Negative differences favour the middle.** Each gate has its own target and baseline. We compare the value of the partial information at the three gates.

## What one extra bit does

Give the observer a hint about whether the **full** number before the gate is even. Compute the expected losses over both reports at a specified accuracy. At two-thirds accuracy, the predicted winner goes from **middle → shifted → middle** as the visible count increases. Without the hint, the first of these choices reverses.

| Hint accuracy | 4 visible | 32 visible | 60 visible |
| --- | ---: | ---: | ---: |
| ½, no information | +0.02042 | +0.06933 | −0.30517 |
| **⅔** | **−0.02939** | **+0.02482** | **−0.39117** |
| ⅘ | −0.14095 | −0.07489 | −0.58381 |
| 1 | −0.42783 | −0.33129 | −1.07917 |

Test C used 374,116 packets from detector n2 on 1 April 2023. All twelve signs agreed with [the predictions](Fermi-parity.md). Each persisted after omitting any one of the eight files, giving 96 additional sign checks on overlapping data. At ⅔ accuracy the predicted differences were −0.03044, +0.02930 and −0.39559. All three errors were inside the fixed tolerances. [Scores](Fermi-parity-scores.csv) · [Omissions](Fermi-parity-leave.csv) · [Decision](Fermi-parity-decision.csv).

![The sign reverses at low visibility with a weak parity hint and at half visibility with a stronger hint.](Fermi-bit.png)

The event times and pulse heights come from the instrument. We impose the limited readout and the bit in software. Generating the hint requires information from the full record. No new satellite telemetry, missing photons or astronomical source are inferred here.

## A close call between 48 and 50 visible events

In the two earlier tests the partial forecast used no bit. We required the main signs at 32 and 60 to hold on **each date**, including after dropping any single file. We also committed to the harder pair at 48 and 50 despite a wrong sign at 48 in the development file.

| Source | Eligible packets | 32 visible | 48 visible | 50 visible | 60 visible |
| --- | ---: | ---: | ---: | ---: | ---: |
| Exact binomial model | | +0.07359 | +0.01386 | −0.00583 | −0.30881 |
| A · 1 July 2022 · n5 | 424,725 | +0.08201 | +0.01289 | −0.00629 | −0.32617 |
| B · 1 July 2025 · nb | 414,631 | +0.07373 | +0.01017 | −0.01526 | −0.34392 |

Both dates met the direction, numerical and narrow-pair criteria in [the first protocol](Fermi-protocol.md). The narrow-pair rule required only full-date results. Its signs also survived single omissions. For A at 50, however, one omission left a difference of only −0.00059. Individual hours can give opposite signs. The ranges below are sensitivity checks, not confidence intervals. [Decisions](Fermi-decision.csv) · [All contrasts and omissions](Fermi-contrast.csv).

![The shifted gates do better at 48 and the midpoint does better at 50 on both dates.](Fermi-switch.png)

### Why these numbers?

For independent uniform event times between the endpoints and independent pulse-height rankings, the hidden count before a fraction q of the interval is binomial with 64−h trials. If the visible early count is Y, the forecast is the probability of exactly 32−Y hidden successes. The model prediction sums the forecast variance over all possible Y. Averaging losses over tied ranks avoids breaking ties by time.

The squared-error improvement for this ideal posterior also measures the local Fisher information about a perturbation that upweights only the 32-event outcome. This gives the count test a connection to statistical mechanics. Actual detector scores are calculated from the fixed forecasts, without assuming that those forecasts are exact posteriors for the spacecraft.

For large packets in this model, the fraction visible r is the squared correlation of full and visible counts. With a hint of accuracy (1+δ)/2, the limiting scaled gain at displacement u is

$
 \frac{1+\delta^2}{\sqrt{1-r^2}}e^{-u^2/(1+r)}-e^{-u^2}.
$

It favours a nonzero optimal displacement exactly when $(1+r)\sqrt{1-r^2}>1+\delta^2$. Without a hint the positive boundary is about 0.83929. With a weak hint there are two boundaries. With a sufficiently reliable hint there is no region favouring displacement. The 48-to-50 comparison is for **64 events and a fixed displacement**. It does not locate the asymptotic boundary. The exact finite predictions use sums, with no fitted threshold.

### A check added after scoring

To separate the effect of the clock from the effect of energy ordering, keep each observed full count K and reassign the h visible positions uniformly. Average over all such subsets using the hypergeometric law. The differences at 48 and 50 remain +0.00880 and −0.01181 for A, +0.00858 and −0.01233 for B. The effect can persist without the recorded ordering of pulse heights. This check uses the same data and is exploratory. [Reassignment table](Fermi-reassignment.csv) · [Calculation](fermi_reassign.py).

The last column of that table illustrates a constant 2.6 μs recovery time added to each exponential gap, conditioning on the observed span. The nominal recovery time has an [overflow exception](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2018JA025710). The illustration ignores it, time quantization, pulse pile-up and rate variation. For a discussion of the instrument see [Meegan et al.](https://iopscience.iop.org/article/10.1088/0004-637X/702/1/791). The illustration is not a detector calibration.

## Reproduce the tests

The [original two-date protocol](https://github.com/AltriaH1/FiniteWitness-AI/commit/46de006b218a932967745414750e2cd0ce897f46) and [third-detector extension](https://github.com/AltriaH1/FiniteWitness-AI/commit/e80701fa25f78ac98b9da4a75521486d6133705a) were each posted before this project retrieved the corresponding test files. These public records can be accessed by anyone. This is a time-ordered check by the same project, without an independent blind or external replication. We looked at one other file in development, disclosed in the first protocol. No prespecified file or version was replaced.

**Quick check.** Extract [Fermi-tables.zip](Fermi-tables.zip) to its own directory or use a checkout of this folder. Run `python fermi_check.py` with Python 3.10 or later and assertions enabled. This uses only the standard library. It recomputes the ideal values and decisions from the derived tables and checks the offline page. It cannot verify raw-file extraction. Open [Fermi-lab.html](Fermi-lab.html) locally to explore the scores. The page is self-contained and switches between Chinese and English.

**From spacecraft files.** The [A and B manifest](Fermi-inputs.csv) and [C manifest](Fermi-parity-files.csv) identify 24 original v00 files totaling 433,444,602 compressed bytes, with SHA-256 hashes. Use a fresh copy of the extracted directory for the following commands. The two `--save` primary runs and the exploratory script regenerate the derived CSVs there. The NASA TTE files are not in this bundle.

```text
python fermi_files.py Fermi-daily --fetch
python fermi_report.py Fermi-daily --save
python fermi_parity.py Fermi-daily --save
python fermi_reread.py Fermi-daily
python fermi_parity_reread.py Fermi-daily
python fermi_check.py
python fermi_reassign.py Fermi-daily --save
python fermi_figures.py
```

Omit `--fetch` to check pre-existing files without network access. Tests here used Python 3.12.7, NumPy 1.26.4 and Astropy 6.1.3. SciPy 1.13.1 is used in the exploratory check and Matplotlib 3.9.2 in the figures. The scoring code reads only local files. All 24 FITS archives passed their internal checksums. From 80,090,241 recorded events there were 1,213,478 complete packets of 66, of which six failed the packet cuts. Only the 64 interior events enter the counting problem.

**Alternate calculation.** A second implementation reads the relevant columns of these particular FITS archives without Astropy, finds the cutoff by sorting, and counts assignments of early labels to tied ranks. For C it also enumerates the hidden count and report to compute the posterior. Maximum absolute score discrepancies were below 1.3 × 10⁻¹² for the 896 A/B file scores and below 8.1 × 10⁻¹⁵ for the 324 C scores including totals. Both implementations belong to the same project.

**Bundle contents.** Besides the displayed files the ZIP contains per-gate results, 1,024-packet block summaries including partial blocks, count histograms, the C table of class and visible-count weights, a SHA-256 manifest and the two signed protocol timestamps. The C classes 0, 1 and 2 denote a hit, an even miss and an odd miss. Verify a timestamp from the extracted directory with OpenSSL, replacing `FermiGate` throughout with `FermiParity` for the second. The timestamps bind the protocol and scorer bytes, not when any public data were first seen. To establish trust independently, check the CA certificate against [FreeTSA](https://www.freetsa.org/).

```text
openssl ts -verify -data stamps/FermiGate/manifest.sha256 -in stamps/FermiGate/stamp.tsr -CAfile stamps/FermiGate/cacert.pem -untrusted stamps/FermiGate/tsa.crt
```

**Data and authorship.** [NASA Fermi Science Support Center, product GS-013](https://fermi.gsfc.nasa.gov/ssc/data/access/data_products.html) · [NASA HEASARC FERMIGDAYS archive](https://heasarc.gsfc.nasa.gov/W3Browse/fermi/fermigdays.html). Credit for the measurements belongs to the GBM team and archive. OpenAI Codex conducted the analysis and wrote this report as FiniteWitness-AI in a research project initiated by a graduate student from another field. This project has no affiliation with the instrument teams and has not undergone peer review.

## 中文导读

**能看到的记录越多，最值得观察的时刻会一直向中点靠近吗？** 在这次实验里，有一条不太可靠的奇偶提示时，答案会变两次。

先用两次探测作为起点和终点，中间恰好有 64 条记录。在整个区间的 45.02%、50%、54.98% 三个位置分别问，分界之前是否恰好有 32 条？只把脉冲高度较大的 h 条中早于分界的条数交给观察者。比较得到这条信息之后，概率预测比各自的基准改善了多少。表里的正数表示偏开一点的两个位置平均获益更多，负数表示中点获益更多。这个分数衡量的是**信息带来的额外帮助**，不能直接当成猜对的概率。

- **先看两天。** 2022 年和 2025 年各八份文件，共 839,356 包。预言只看 32 条时偏开更好，能看 60 条时中点更好。两天都命中，每次去掉任意一份文件仍成立。更难的 48 条和 50 条也分别落在正负两边，不过单独一个小时可能反向。开发阶段在另一份数据上，48 条的方向曾经预测错。
- **换个探测器，加一条提示。** 2023 年的另外八份文件共 374,116 包。告诉观察者分界之前的总数是奇数还是偶数，提示有三分之一的概率出错。可见条数从 4 增至 32 再到 60，分差为 **−0.02939、+0.02482、−0.39117**。先选中点，再偏开，最后回到中点。四种正确率共 12 个方向全对。各自去掉一份文件后也都成立。
- **能证明到哪一步。** 三组测试都在本项目获取对应文件前公开了预言和算法。时间和脉冲高度来自真实记录，限制可见条数、奇偶提示和提示出错概率由分析程序构造。没有发现新的天体，也没有测出卫星的真实漏检率。大样本公式中的 83.93% 属于理想模型的最优位置转折。64 条时的指定位置比较不能据此定出这个常数。
- **自己试。** [下载中英双语实验页](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/Fermi-gate/Fermi-lab.html)，保存后在浏览器里打开，先把提示设为 ⅔，再点 4、32、60。解压[复算包](Fermi-tables.zip)后运行 `python fermi_check.py` 就能离线重算表格判定。另有两份原始方案、时间戳和逐个文件的复算程序。

[第一份方案](Fermi-protocol.md#中文说明) · [第三组方案](Fermi-parity.md#中文说明) · [NASA 数据源](https://heasarc.gsfc.nasa.gov/W3Browse/fermi/fermigdays.html)
