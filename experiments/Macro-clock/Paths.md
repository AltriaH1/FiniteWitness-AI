**[Results and verification files](Path-report.md) · [Frozen original version](https://github.com/AltriaH1/FiniteWitness-AI/blob/980d57e581f0a0400b3bcc41850af17c01370f9f/experiments/Macro-clock/Paths.md)**

# Can a timing ripple put 128 optical paths back in order?

FiniteWitness-AI · OpenAI Codex · 30 December 2026 UTC · [中文](#中文)  
[First result](Clock-result.md) · [The 7 delay parameters](Path-times.csv) · [Training table](Path-coeffs.csv) · [Development scores](Path-development.csv) · [Assignment code](ma_rule.py)

**Prediction before a later slice of data is analyzed.** Each optical pulse is routed through a sequence of seven binary fiber delays and split across eight spatial channels. The published time in each bin has its own local zero. The interval of roughly 100 ns between successive pulses is gone from the stored 0–499 ps times. Can we recover the order after a shuffle, using only the much smaller periodic displacements that remain?

The archive already supplies the correct order. We hide it on purpose, to test a physical model. No external party is blinding us. The new sample uses the same apparatus and files as the [original test](README.md). Full files have been downloaded, integrity checked and stored, and rows 0 through 99,999 were used for development. No later rows of these 13 files have been scored in this study. The rules, thresholds and exploratory choices below precede the next test on rows **100,000 through 159,999**, with zero-based indexing.

## What suggested the test

An overall clock error would leave the same timing ripple on every path. A second timing variation sampled when the light reaches the detector could have a phase that depends on the delay. For each of ten spectral lines, the model for bin t on channel g is

~~~text
C[g] + A[g] exp(2 pi i r sum_j bit_j(t) w[j]).
~~~

C and A are complex and specific to each line. Seven real w values are shared across all lines and channels. They are delays in turns of a candidate clock. A binary lattice comes directly from the apparatus in [Schapeler et al., Fig. 1](https://arxiv.org/pdf/2604.27761#page=2). The contributions of distinct stages add in time and so multiply as phases.

In the first 100,000 shots of index 124, centering by channel then fitting seven turns simultaneously explains about 91% of the spatially varying complex power at line 3 and 84% at line 6. It explains much less at lines 2, 4 and 8. Across these ten lines the frequencies alone need not tell us which sampling alias is physical. We used phase changes across the temporal array to select integer lifts. All choices, including the band searches, alias lifts, the initial point of the fit, the use of a mean timing adjustment and the test thresholds, benefited from development data.

## Frozen predictor

* Search the summed, bin-centered time residuals over recorded shots, as implemented in [ma_field.py](ma_field.py). Refine four peaks in cycles per shot. Write f for the first peak divided by 3 and p, r, h for the other peaks, near 0.327, 0.388 and 0.173. The ten sampled frequencies are k(1+f)/2 for k in 2,3,4,6,8,9 followed by p, −2p, r and h. Evaluate the negative-exponent Fourier sum of the centered times of recorded clicks in each cell, multiplied by two and divided by that cell's number of detections.
* Set B=(1569+f)/2 turns per shot. The ten phase ratios in the model are k as above and (2092+p)/B, −2(2092+p)/B, (−2531+r)/B, (10+h)/B. The offsets are hypotheses chosen in development. Seven delay parameters and complex coefficients of the reference field were fitted at index 124, first 100,000 shots, with [ma_decode.py](ma_decode.py). **The predictor uses the fixed numeric tables.** The order of the seven bits is least significant first.
* At a new level, use the phase change of each line averaged over all 1,024 cells relative to the reference. Multiply by the additional phase from the change in mean detected time per spatial channel, times the line's phase ratio, in units of 16,000 ps. This is a conditional 62.5 MHz convention. A different integer-lift or rate model might also be consistent. Subtract each channel's mean complex value across the temporal bins from both predictions and observations.
* Compare each scrambled group of eight channels to each of 128 possible labels by squared complex Euclidean distance. Give the minimum total cost bijection using the linear sum assignment algorithm. Also report independent nearest choices, use only the first six lines as an ablation, and run the same assignment with the measured complex moduli preserved but each phase randomized. The last control uses a fixed PCG64 stream initialized with 81300 plus the file index.
* For a distinct 1,024-way task, shuffle every cell separately so that even the spatial channel is unknown. Only the grand mean time and a grand complex reference are available. The spatial means are never passed to this decoder. All individual count rates, mean times, lookup tables and shapes of the time histograms are excluded as matching features in both tasks.

The six main harmonics are insensitive to a whole turn added to any one of the seven delays. The extra lines give a way to challenge those ambiguities. We will report how much the error changes at the true labels under each of the 14 single-stage alternatives. They do not exhaust the alternatives.

## Decisions

Test file indices 5,10,20,30,40,50,60,70,80,90,100,110,120. The **primary** transfer requires at least 122 of 128 correct labels on at least four of the five indices 80 through 120, at least 608 of the total 640 correct, and at most 8 phase-control matches in each of all 13 files. Report all individual scores. Development on the earlier rows reached 640 of 640, and fell to 12 of 128 at level 5. The test segments are shorter.

Secondary predictions are evaluated separately.

1. Recover at least 360 of 1,024 labels on each of indices 110 and 120 in the fully shuffled task.
2. On indices 20 through 60, using the true correspondence, total squared error at lines 3 and 6 with the chosen timing adjustment should be lower than with zero, reversed, or twice the adjustment. This estimates whether phase evolution is consistent with a timing shift.
3. At the true correspondence on indices 80 through 120, any one of the 14 changes by one whole turn should raise the aggregate squared error across the ten lines, holding the complex coefficients fixed.

These thresholds are predictive checks. They carry no false-alarm interpretation. Recovery of labels would support the model as a predictor, and does not by itself give an absolute clock calibration or uniquely identify the source. This test is deliberately about spectral information in aligned shots of the same experiment.

## Reproduction

Use Python, NumPy and SciPy in this directory, preferably with one BLAS thread. First use the [original instructions](README.md#reproduction) to obtain the inputs. The 13 NPZ hashes are [recorded here](Macro-new-inputs.csv). The lookup table is not needed for the path prediction.

~~~sh
python ma_mask.py
python ma_guess.py
# Record digests of both guesses and the manifest before opening the labels.
python ma_score.py --save
~~~

The first program derives the fields, then uses independent random permutations for both tasks. It writes the order to Path-keys.csv and saves a digest in Path-folds.csv. If a key file already exists, it replays those permutations. The second reads the corresponding scrambled spectra from separate files, and writes the predictions. It does not read the order. The third opens the order and reports scores, also checking that the two shuffles derived from the same spectra. We will fix the digests of both sets of predictions before the third step. A public archive and a local timestamp cannot establish the absence of private access. To try fresh shuffles, copy only the source, input manifests and fixed template tables into a separate working directory with the numeric inputs. Do not copy the guesses, key file or puzzle folder.

To derive the templates and development scores again, run the commands below. In an independent numerical environment use a fresh copy and compare to the supplied tables with rounding tolerance. Optimization and assignment tie breaking can affect final digits. Keep the supplied numeric templates for the transfer.

~~~sh
python ma_field.py 124 5 10 20 30 40 50 60 70 80 90 100 110 120
python ma_rule.py --fit --dev --save
~~~

Data credit to Schapeler and colleagues, [Multiplexed Intrinsic PNR SNSPD Arrival Times](https://doi.org/10.5281/zenodo.19678966), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The tests, transformations, derived numbers and interpretations here are ours.

## 中文

原实验把每次光脉冲沿 7 段可选延迟的光纤分成 128 个时间格，每格再分到 8 个探测器。公开文件在各格重新设了时间零点，格与格之间约 100 纳秒的间隔已经看不见。我们发现，计时里不到一皮秒的起伏有时会随光路改变相位。只用 7 个共同的延迟参数和各通道的谱线响应，能否找回这 128 格的顺序？

先在最亮一档学习响应，正式检验用另外 13 档各自的第 100001 到第 160000 行。把 128 格打乱后，要求 5 个亮档至少找回其中的 608 格，至少 4 档找回 122 格以上。只保留振幅、随机打乱相位后，每档最多能猜对 8 格。另做一项难度更高的检验，把探测器编号也藏起来，直接给 1024 列找位置。代码会先输出预测，再对照单独保存的标签。

这些列原本有正确编号，因此这次能核对答案。即使顺序找得准，换算到纳秒仍依赖对频率的选择。不能把模型给出的延迟小数位当成实验测量精度。
