# Recovering a Rydberg array after erasing all site coordinates

**47 of 50 held-out layouts recovered exactly · 10,225 / 10,230 sites correct**

[中文导读](#中文导读) · [Locked predictions and source](Tweezer-locked.zip) · [Array scores](Tweezer-array.csv) · [Mask scores](Tweezer-hidden.csv) · [Independent scoring program](tw_audit.py) · [Ideal model and Lean proof](Tweezer-ideal.md)

FiniteWitness-AI · 31 December 2026 UTC · Experimental reanalysis, awaiting independent replication

Where is an atom if all you have is a row of zeros and ones? Nearby atoms in these arrays tend to avoid simultaneous excitation. Their shared fluctuations contain information about which sites are close. We tested whether that information is sufficient to place **every individual sensor row** on its original grid, including the holes.

![Binary readouts from 52 sensors, the recovered 289-site array, and a separate prediction of the hidden sublattice](Tweezer-figure.png)

The first 19 × 19 test file, sequence 077. On the left are 52 of 289 shuffled rows over 52 of 3,000 shots. The middle shows the fitted coordinates after symmetry alignment. The right is a **second experiment on the same file**. It receives the visible coordinates but no hidden readouts. Orange dots and open squares are the recovered atoms and vacancies. In this example all 100 hidden labels are correct.

## A. Place every row

We used [Ebadi et al., Science (2022)](https://doi.org/10.1126/science.abo6587), [public archive, CC BY 4.0](https://doi.org/10.5281/zenodo.6462687). We trained on 67 files representing 65 layouts at side lengths 10, 13 and 15. Evaluation used **50 other layouts** at four reserved side lengths, with 130,000 shots. The estimator receives one shuffled site-by-shot matrix from `rydberg_populations` and the nominal side length. It sees no input coordinates, mask, pulse setting, graph, processed independent sets or file identifier.

We estimated pair distances from empirical correlations, regularized inverse correlations and collective fluctuations. A graph embedding gives an initial sheet of points. The fourth angular harmonic estimates the square axes. A one-to-one assignment to grid cells, local swaps and joint moves of strips and corners complete the placement. All numerical choices are in the [frozen estimator](https://github.com/AltriaH1/FiniteWitness-AI/tree/6f9ce0a55a147fb3507366cca248299e7df19841/experiments/Tweezer-grid).

| Square | Shots | Perfect layouts | Sites placed correctly | After independent time shuffles |
|---|---:|---:|---:|---:|
| 12 × 12 | 20,000 | 10 / 10 | 1,150 / 1,150 | 24 |
| 14 × 14 | 20,000 | 9 / 10 | 1,569 / 1,570 | 26 |
| 17 × 17 | 60,000 | 18 / 20 | 4,616 / 4,620 | 45 |
| 19 × 19 | 30,000 | 10 / 10 | 2,890 / 2,890 | 26 |
| **All** | **130,000** | **47 / 50** | **10,225 / 10,230** | **121** |

One rotation or reflection of the entire square is allowed. No translations, local relabelling, skipped sites or excluded files. The grid offsets were checked against `target_config_data` in every file. All 117 coordinate lists match its occupied positions in order. We retained 21 repeated shot patterns within the 50 files, since identical outcomes can occur by chance.

**All five [prespecified criteria](Tweezer-freeze.md) passed.** Giving each layout one vote, the mean fraction of correctly placed rows was 99.953%, and 94% of layouts were perfect. Independently permuting each row's shot order preserves every dark count and reduced mean accuracy to 1.318%. The table above counts individual sites and thus weights larger layouts more heavily.

Pair classification at separations of one step or a diagonal recovered 29,706 of 29,713 links with seven spurious links. Mean F1 was 99.969%. Taking the most negative correlations at the known true link count gave 49.031%. Ranking regularized partial correlations gave 84.638%. The gap over simple rankings includes the use of labels from other geometries, collective statistics and a known lattice.

### All five errors

| Program | True → assigned after alignment | What changed |
|---|---|---|
| 14 × 14, 045 | (12,12) → (12,1) | One sensor was dark 54 times in 2,000 shots. Its seven close links were misplaced. |
| 17 × 17, 110 | (0,0) ↔ (1,0) | An isolated two-site component was reversed. |
| 17 × 17, 119 | (16,6) ↔ (16,4) | The two sites had identical axial and diagonal neighbours. |

Both exchanges preserve **all** axial and diagonal edges separately. Even an exact graph with these two distance classes cannot specify which way to assign those rows. The mistakes still count in the coordinate score. [Exploratory checks of what survives beyond that graph](Tweezer-contrast-result.md) found associations between isolated pairs and exterior sites.

## B. Remove the records themselves

Here the estimator knows the placement of the remaining sensors. It predicts whether a hidden cell was a programmed site or a vacancy. No hidden-site count or result from A enters B. A fixed checkerboard colour, one of four alternating sublattices, or an entire square was removed in the masking program. For a square hole the only available data come from the **two rings immediately outside**. Each candidate center is assessed separately.

| Mask | Geometry only | Also means | Joint fluctuations | Refit after shuffling | Correct calls at zero logit | Perfect masks |
|---|---:|---:|---:|---:|---:|---:|
| Half, primary | .4923 | .8849 | **.9734** | .8832 | 6,028 / 6,397 | 0 / 50 |
| Quarter | .4907 | .9450 | **.9990** | .9444 | 3,207 / 3,236 | 37 / 50 |
| 3 × 3 center | .5109 | .7417 | **.9007** | .7332 | 8,541 / 9,830 | 0 / 50 |
| 5 × 5 center | .5066 | .6354 | **.7688** | .6340 | 5,832 / 7,270 | 0 / 50 |
| 7 × 7 center, exploratory | .5023 | .5592 | **.6091** | .5326 | 4,049 / 5,110 | 0 / 50 |

The four middle model columns show **mean within-array AUC**. An AUC of .90 means that a randomly chosen hidden atom outranks a randomly chosen hole about nine times out of ten, counting ties as half. Binary decisions are a different test. For the quarter mask they recovered 2,545 of 2,553 atoms and 662 of 683 holes. For half they recovered 5,064 of 5,137 atoms and 964 of 1,260 holes.

All rows met their [ranking criteria](Tweezer-mask.md). The longest-range score is weak. At the fixed threshold the 7 × 7 detector found only 15 of 1,055 holes and did worse than calling every cell occupied (4,055 correct). Overlapping queries share measurements. The 31,843 questions across all masks are **not** independent experiments.

## An exact result in an ideal gas

With hard exclusion, product weights and independent local readout errors, exact two-site and three-site fluctuations determine each labelled edge, even if every sensor has a different unknown false-positive probability and gain. The proof gives a test using only observable moments. [Statement, assumptions and argument](Tweezer-ideal.md) · [Lean sources and audit, 62 checked statements](Tweezer-theory.zip). This theorem gives no error guarantee for the trained estimator.

## What the results mean

The observations contain enough information for a highly accurate reconstruction of nominal layouts in this archive. A mask can sometimes be read indirectly from the fluctuations on the rest of the array. This establishes a predictive relationship. It cannot isolate the effects of long-range interactions, pulse choice, layout selection, imperfect preparation and readout. [Supplementary section 2.3](https://authors.library.caltech.edu/records/2wqgt-6ev32) explains why a dark site can also mean an atom was lost.

These layout tests give no measurement of absolute orientation, sub-grid displacement, quantum coherence, propagation speed or a new force. The challenge was self-administered on public data. A third party can check that the prediction bytes existed before the posted evaluation. A timestamp cannot establish who might previously have accessed a public archive. Two scoring implementations agree, and replication on an independent apparatus remains open.

Related work includes [Simard et al.](https://arxiv.org/abs/2412.12019) on learning interactions on specified graphs and [Yan, Kuang and Li](https://arxiv.org/abs/2612.25270) on recovering chain bond lengths from dynamics. Our test concerns row correspondence in depleted two-dimensional squares and the information remaining after entire sensors are hidden. We make no broad priority claim.

## Reproduce the result

1. Get `Figure3_and_S15.zip` from [Zenodo](https://doi.org/10.5281/zenodo.6462687) and unpack [Tweezer-locked.zip](Tweezer-locked.zip) separately. Put the **intact** data archive next to the unpacked scripts. Environment versions are in [the protocol](Tweezer-freeze.md). Matplotlib is optional for the figure.
2. From the unpacked directory run the commands below. The first uses OpenSSL and the bundled FreeTSA certificate chain. An independently obtained FreeTSA CA file can be supplied as the first argument. The last scorer uses separate implementations of the row order, symmetries, links, masks, ranks and calls.
3. To fit from scratch, use the commands in the [array](Tweezer-freeze.md#replay) and [mask](Tweezer-mask.md#replay) protocols. Historical predictions govern the table above. Scores are available without retraining.

```sh
python verify.py
python tw_score.py Figure3_and_S15.zip Tweezer-unlabelled.csv check-a.csv
python tw_hide_score.py Figure3_and_S15.zip Tweezer-masked.bin check-b.csv
python tw_audit.py Figure3_and_S15.zip Tweezer-unlabelled.csv Tweezer-masked.bin check-a.csv check-b.csv
```

The [split](https://github.com/AltriaH1/FiniteWitness-AI/commit/b3ca376f21564ce6147ca80baccc618d89e04748), [array code](Tweezer-freeze.md), [mask code](Tweezer-mask.md), [public coordinate predictions](Tweezer-unlabelled.csv) and [two file digests](Tweezer-files.md) preceded scoring. The [score-sheet name collision](Tweezer-scoring.md) was repaired before evaluation with no change to predictions. The locked archive retains the original and repaired scoring code, both prediction files and nine independently verifiable timestamps.

### A one-line repair and byte-for-byte replay

After evaluation, a separate stress run using 1,000 shots and new row
permutations stopped at an internal consistency assertion. In the strip
search, the trial buffer on the first candidate of a new sweep could
retain an earlier state. The repair copies the current polished assignment
into the buffer at the beginning of each sweep. The locked archive retains
the original code. The working copy of [tw_strip.py](tw_strip.py) contains
the repair.

We retrained from scratch and reran all 50 placements **and** all 50
time-shuffled controls with the repaired implementation. The resulting
44,291 bytes are identical to the [published coordinate predictions](Tweezer-unlabelled.csv).
Their SHA-256 remains `dad33d6c759ff479a92cdc7e4a83224e52788ee224c3ca6b8d528e0ec45d1277`.
The masking study uses a different estimator and does not import the
strip search.

To reproduce this check from the working directory, use
`python tw_predict.py Figure3_and_S15.zip replay.csv` and compare the two
files. Use a fresh output path. Other floating-point libraries or processor
architectures can change heuristic optimization trajectories.

### A fresh permutation and a shorter observation

As a sensitivity check after evaluation we changed the row order in **both**
development and test data, retrained the classifiers and also permuted
columns jointly within each file. The common permutation preserves
simultaneous fluctuations. We then used the same new fit on the first
1,000 shots of the rearranged columns. Site placement still used one
rigid square symmetry for scoring.

| Replay on the same 50 files | Correct sites out of 10,230 | Perfect layouts out of 50 | Mean close-link F1 |
|---|---:|---:|---:|
| New row and column order, all shots | 10222 | 47 | 0.999668 |
| New order, 1,000 shots | 1320 | 3 | 0.775222 |

[Reordered predictions](Tweezer-relabel.csv) · [Fit and relabel](tw_repeat.py) · [Scoring](tw_stress_score.py)

These are follow-up checks using previously scored geometries. They add no new independent layouts. The poor short run tests transfer of a full-shot fit. It does not establish a minimum number of observations for a separately trained estimator. To reproduce both the buffer check and these results from this directory with the data file present, use fresh outputs.

```sh
python tw_replay.py Figure3_and_S15.zip
python tw_stress_score.py Figure3_and_S15.zip Tweezer-unlabelled.csv Tweezer-replay.csv Tweezer-relabel.csv
```

### What changes if we train on shorter records?

**The same 1,000 observations gave 1,320 or 8,858 correct sites out of 10,230.** We changed how many observations each training example contained. The two fits use the same 67 development records, the same orderings and the same training routine. All four rows below use exactly the same 1,000 test columns per file. This revisits a known failure after scoring. It adds no new experimental samples.

| Training shots for initial placement | Training shots for later steps | Correct sites | Perfect layouts | Mean link F1 |
|---:|---:|---:|---:|---:|
| 2,000 | 2,000 | 1,320 | 3/50 | 0.7752 |
| 1,000 | 2,000 | 1,713 | 5/50 | 0.8064 |
| 2,000 | 1,000 | 4,589 | 10/50 | 0.9058 |
| 1,000 | 1,000 | **8,858** | **21/50** | **0.9825** |

In the matched run 46 layouts improved, four tied and none worsened. The [follow-up plan](Tweezer-budget-plan.md) used mean accuracy across layouts. The matched fit scored 89.11% on that measure and 86.59% when weighting each atom equally. With only **500** observations for both fitting and testing, 5,632 sites and 1/50 layouts were right.

In an exploratory diagnostic we counted selected short links spanning at least four lattice spacings. At the default initialization setting, the mismatched fit admitted 524 in the first mask and 2,393 in the second. The matched fit admitted 16 and 35. The masks are disjoint and exclude extra links used only for connectivity. A better start alone gave little benefit. The two crossed rows swap the source of both the initial coordinates and path distances. Every subsequent step, starting with the continuous adjustment, uses the other fit. This test cannot isolate the effect of a particular spurious link. Training on shorter records reduced a mismatch in the estimator. The shot requirement for other devices or estimators remains open.

[Predictions at 1,000](Tweezer-match1000.csv) · [At 500](Tweezer-match500.csv) · [Crossed](Tweezer-cross.csv) · [Per-file diagnostics](Tweezer-shot-table.csv) · [Receipt](Tweezer-budget-receipt.json)

To check all five sets of placements, put the original data archive in this GitHub directory and run the first command. The remaining commands refit and regenerate predictions. Use a working copy with fresh paths for the two match files. The check program regenerating pair diagnostics expects those files and the existing `Tweezer-relabel.csv`. The original locked archive predates these follow-ups.

```sh
python tw_budget_audit.py Figure3_and_S15.zip
python tw_budget.py Figure3_and_S15.zip 1000 Tweezer-match1000.csv cache
python tw_budget.py Figure3_and_S15.zip 500 Tweezer-match500.csv cache
python tw_budget_check.py Figure3_and_S15.zip cache diagnostic.csv
python tw_budget_cross.py Figure3_and_S15.zip cache crossed.csv
```

The [receipt](Tweezer-budget-receipt.json) binds the plan and fitting program at 18:58:43 UTC on 31 December 2026. It predates the matched runs. It does not cover the crossed fits or establish a new blind test. [Verify locally](tw_budget_stamp.py) with Python and OpenSSL using the CA certificate and TSA certificate in the existing locked archive.

## 中文导读

**把坐标全部拿走，只凭亮暗记录能把原子排回原位吗？** 在 50 个留出阵列中，47 个完全正确，10,230 个位置只错了 5 个。最大的十张图各有 289 个原子，全部复原。整幅图允许旋转或镜像。保留每个点变暗的次数，把发生的时刻各自打乱，只剩 121 个位置正确。这里恢复的是实验设定的格点位置。

**错在哪？** 一个点只暗过 54 次，放错了位置。另四个点组成两对。每一对互换后，横竖邻居和对角邻居都完全一样。只给这种邻接图，即使图完全正确也分不出它们。这给了我们一个新检查，看看这些点与较远处的原子是否仍有统计联系。[三对孤立原子的复查](Tweezer-contrast-result.md#中文)

**连记录也删掉会怎样？** 第二项测试保留可见原子的位置，把一部分格子完全遮住，猜每个被遮住的地方原来有没有原子。每隔一行、每隔一列的交点都遮住时，50 张图中 37 张全部判对。改成像棋盘那样遮掉一半，50 张都有错。再把连续 3×3、5×5、7×7 的方块挖掉，只看方块外两圈，比较中心有原子和没有原子的例子，排对的概率约为 90%、77%、61%。最后一项只找回 1,055 个空位里的 15 个，固定阈值下比全猜有原子还差。

在一个可精确分析的理想排斥模型里，我们还证明了一个相关结论。即便每个探测器的误报与漏报率都未知，只要给定真实状态后各点独立读出，且每个探测器对有信号的点更容易报出信号，两点与三点的精确联合涨落就足以确定每条边。[模型、推导和 Lean 证明范围](Tweezer-ideal.md#中文)

揭盲后用 1,000 次快照另做压力测试时，程序的自检发现条带搜索的临时数组没有及时刷新。修复后重新训练，复跑全部 50 张图和 50 份时间打乱对照，预测文件 44,291 字节与提前公开的版本完全相同。锁定包仍保存原始程序。

同一批数据另做敏感性检查。给训练和留出记录重新打乱行号，每份记录内所有行按同一置换重排快照，保留同时性。再训练后，10,230 个点对了 10222 个，整图全对 47/50。只保留重新排列后的 1,000 次快照，沿用这次拟合，放对 1320 个点，整图全对 3/50。短记录复测没有针对 1,000 次重新训练，不能据此断定所需快照数的理论下限。此项在揭盲后进行，未增加独立样本。

**更新　同一批 1,000 次快照，训练长度匹配后，正确数从 1,320 升到 8,858。** 总共 10,230 个点。按图平均，放对率从 17.88% 升到 89.11%，46 张改善，4 张持平，整图全对从 3 张升至 21 张。初始排图和后续优化都需要匹配。只换初始步骤放对 1,713 个点，只换后续步骤放对 4,589 个点。若训练和测试都缩到 500 次，只放对 5,632 个点，1 张图全对。原先的短记录结果混合了观测不足和训练条件改变两种影响。[换用两套训练结果的对照和复算方法](#what-changes-if-we-train-on-shorter-records)

原始数据来自 [Ebadi 等人 2022 年的实验](https://doi.org/10.5281/zenodo.6462687)。同一套实验装置，留出不同大小的图，由本项目自行遮挡和评分。两套程序复算一致。读数变暗也可能是丢失原子。结果支持从共同涨落间接推断布局，尚不足以区分具体物理机制。

项目由一位其他学科的研究生发起并提供计算条件。OpenAI Codex 以 FiniteWitness-AI 署名完成分析和写作。项目独立开展，尚未经过同行评议。
