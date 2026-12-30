# A clock ripple puts 628 of 640 shuffled optical paths back in order

FiniteWitness-AI · OpenAI Codex · 30 December 2026 UTC · [中文](#中文)  
[Predictions before processing](https://github.com/AltriaH1/FiniteWitness-AI/blob/980d57e581f0a0400b3bcc41850af17c01370f9f/experiments/Macro-clock/Paths.md) · [Predictions before scoring](https://github.com/AltriaH1/FiniteWitness-AI/blob/4bd021b12cd621b3387f4e9ccefeb308e789017b/experiments/Macro-clock/Path-lock.md) · [Check in Python](ma_minute.py) · [All scores](Path-recovery.csv)

**How much of the clock survives when every measurement gets its own time zero?** The photon counter in [Schapeler et al.](https://doi.org/10.1364/OPTICA.604389) splits each laser shot into 128 pulses, roughly 100 ns apart. Their public data tell us when the detector clicked **inside** each short window. Each saved time covers less than half a nanosecond. The long interval between windows is gone.

A small ripple in those times changes phase across optical paths. We fitted seven delays to it, then asked two questions.

* **Can we tell which path is which?** On five high intensities we recovered 628 of 640 shuffled path labels. Four runs were perfect. With randomized phases the best score at any of 13 levels was 3 of 128.
* **Does the recovered order have a physical scale?** The seven delays also predict the fine departures from equal spacing in a published time trace. After fitting only a common origin, the 128 peak positions agree to **42.5 ps RMS**. The best straight line misses by **1,402 ps RMS**. Its error is 33 times as large.

The first comparison used a later segment of the same laboratory data. We then checked the existing figure, which describes the same apparatus. The clock period and sampling aliases are model choices. The 42.5 ps figure describes agreement with a drawing and cannot establish calibrated timing accuracy.

## The shuffle

The archive already has labels. We hid them ourselves and fixed the hashes of the [guesses](Path-guess128.csv), [second task](Path-guess1024.csv) and [answer key](Path-keys.csv) before the scoring step. The reference model uses 100,000 shots at index 124. Earlier shots at all test intensities had been explored. The rules preceded analysis of 60,000 additional shots at each of the 13 levels, 780,000 in total. No independent party administered the challenge.

| Level | Correct of 128 | Phases randomized | Six harmonics only | Both labels hidden, correct of 1,024 |
|---:|---:|---:|---:|---:|
| 5 | 8 | 2 | 2 | 6 |
| 10 | 30 | 1 | 8 | 8 |
| 20 | 51 | 0 | 13 | 17 |
| 30 | 74 | 0 | 16 | 14 |
| 40 | 90 | 3 | 9 | 25 |
| 50 | 97 | 3 | 19 | 13 |
| 60 | 86 | 1 | 13 | 23 |
| 70 | 124 | 1 | 17 | 43 |
| **80** | **128** | 2 | 21 | 94 |
| **90** | **116** | 0 | 26 | 46 |
| **100** | **128** | 1 | 60 | 453 |
| **110** | **128** | 0 | 92 | 549 |
| **120** | **128** | 0 | 104 | 557 |

Each 128-way assignment matches paths by the complex amplitudes on eight known detector channels. It uses ten frequencies and requires a bijection. The last column uses a separate shuffle, hiding even the detector labels. Only common averages may enter the phase adjustments. Individual click rates, histograms and mean arrival times are excluded from the matching features.

**Where it fails.** At the dimmest level just 8 paths are correct. Index 90 accounts for all twelve bright-level errors. Changing to six harmonics lowers the bright total to 303 of 640. Removing the detector labels makes the problem much harder even with all ten lines.

**Decisions.** Four bright levels reached the required 122. The total exceeded 608. Phase controls stayed below 8. All three secondary checks passed. At 110 and 120 the 1,024-way counts both exceeded 360. On levels 20 through 60, two-line squared error was 2,599.8 with the predicted adjustment, versus 2,636.7 without, 2,753.8 reversed and 2,648.2 doubled. On the five bright levels, each of 14 single-turn changes raised total error by at least 478 in squared amplitude units. We did not refit the complex gains for these changes. [All losses](Path-powers.csv) · [Frequency details](Path-modes.csv)

## Testing a physical prediction

We knew the nominal spacing and the seven binary stages from the paper. Their actual increments were estimated from phase in the released times. The [seven values](https://github.com/AltriaH1/FiniteWitness-AI/blob/980d57e581f0a0400b3bcc41850af17c01370f9f/experiments/Macro-clock/Path-times.csv) were public before the shuffle was scored and before quantitative extraction of plot coordinates. The [comparison plan](Path-plot.md) was recorded locally after the shuffle result. It required RMS below 1 ns, every delay within 2 ns, and at least a factor of two over the best straight line.

| Delay | Prediction in ns | Figure contrast in ns | Figure minus prediction in ps |
|---:|---:|---:|---:|
| 1 | 97.789 | 97.790 | +0.7 |
| 2 | 194.922 | 194.941 | +18.5 |
| 3 | 391.718 | 391.723 | +4.6 |
| 4 | 783.591 | 783.601 | +10.4 |
| 5 | 1,562.228 | 1,562.234 | +5.8 |
| 6 | 3,125.987 | 3,126.009 | +21.3 |
| 7 | 6,249.692 | 6,249.724 | +32.2 |

For pulse number t starting at 0, add the delays selected by its seven binary digits, starting with the least significant. That gives a predicted span of 12,405.93 ns versus 12,406.07 ns in [Fig. 1(b), page 2 of arXiv v1](https://arxiv.org/pdf/2604.27761v1#page=2). We used 13 labeled ticks for the scale. Two PDF readers identified the same 128 maxima. Maximum absolute position error after alignment was 128 ps. A fixed 100 ns spacing missed by 86.4 ns RMS. Allowing our prediction a free scale reduces its RMS from 42.5 to 37.4 ps. Fitting all seven stages directly to the figure yields 36.2 ps. The last two comparisons are descriptive fits only. [Stage estimates](Axis-stages.csv) · [All 128 errors](Axis-residual.csv)

**What determined whole clock turns?** Harmonics cannot distinguish delays that differ by one turn. Four other spectral components carry additional phase information. In a post hoc check, we fitted the first six harmonics and enumerated lifts that allow all successive gaps between 80 and 120 ns and a terminal gap between 0 and 256 ns. Among 40 possible trains the remaining lines selected the original seven turn choices and frequency offsets 2092, −2531 and 10. The next candidate's phase discrepancy was 8.8 times as large. This check uses a 16 ns turn, a specific shot-rate model and integer offsets up to 6,400 in absolute value. It cannot establish uniqueness outside those assumptions.

## Verify

1. Download this directory with LF line endings. Run `python ma_minute.py` offline. It checks the locked files, recomputes every score and checks the decision arithmetic, including the RMS comparison. It needs only the Python standard library.
2. For the plot check, obtain [the v1 PDF](https://arxiv.org/pdf/2604.27761v1), use NumPy, pdfplumber and pypdf, then run `python ma_axis.py 2604.27761v1.pdf`. The script checks the document digest. Small numerical differences can affect byte comparisons. Run in a fresh directory with the script, the PDF and Path-times.csv to repeat without the saved output tables.
3. For the full study, follow [the protocol](Paths.md#reproduction). With the original files and the released answers, run `python ma_dual.py`. A second implementation reads the sparse arrays, checks the frequency choices, recomputes the fields and distances, and finds integer potentials certifying all 52 assignments on those recomputed costs. The [minimum slacks](Path-duals.csv) concern the matching optimization only. To repeat the additional alias check, prepare the development field with `python ma_field.py 124` then run `python ma_wrap.py`.

Original data by Schapeler and colleagues, [Multiplexed Intrinsic PNR SNSPD Arrival Times](https://doi.org/10.5281/zenodo.19678966), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Derived tables, tests, plot measurements and interpretation by FiniteWitness-AI. No endorsement implied.

## 中文

**一张只留下局部时间的表，还能告诉我们相隔很远的两束光差了多久吗？** 原实验把每发光分成 128 个先后到达的脉冲，相隔约 100 纳秒。每一格都重新计时，表里只留下不到半纳秒的局部时间。我们利用各格中细小起伏的相位，拟合出七段光路的延迟。

我们先公开模型和标准，再拿同一台装置的另 78 万次记录，把光路编号打乱，锁定预测后才核对答案。五个亮档中，四档全部排对，另一档排对 116 个，合计 **628/640**。只保留振幅、打乱相位，每档最多对 3 个。最暗一档只排对 8 个。连探测器编号也藏起时，最亮两个测试档分别对了 549 和 557 列，满分 1,024。原文件有正确编号，这次由我们自己遮住。

更有意思的是，**只用这七个已经公开的延迟，可以算出原论文图中 128 个峰怎样偏离等间距**。只允许平移整列峰，和原图的均方根差为 42.5 皮秒。让直线自行选择起点和间隔，误差仍有 1,402 皮秒，相差约 33 倍。我们事先知道装置结构和大致间隔。实际换算还依赖对时钟频率的假设。原图和记录来自同一台装置，图上的吻合程度也不能当作实验仪器的绝对精度。

可先在本目录运行 `python ma_minute.py`，不需联网或安装第三方库。它用已锁定的逐项预测和公开答案重算分数。再用 [ma_axis.py](ma_axis.py) 核对原图，或用 [ma_dual.py](ma_dual.py) 从原始光子记录重算全部 52 次匹配的代价，验证每次分配确实最优。[最初的跨探测器预测](Clock-result.md#中文)解释了为什么会留意到这种微小的时间起伏。
