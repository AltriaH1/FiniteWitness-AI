**[Results · Reconstructing without a training example](Time-report.md)** · [Nine anonymous spectra](Time-puzzles.zip) · [Scoring check](ma_confirm.py) · [Frozen predictions](Time-lock.md)

**[New test without a training run](Time-protocol.md) · [Two close rates](Twin-protocol.md) · [New prediction for width](Width-protocol.md) · [Results for all 13 levels](Clock-result.md) · [628 of 640 shuffled paths recovered](Path-report.md) · [Shuffle protocol](Paths.md) · [Original protocol before scoring](https://github.com/AltriaH1/FiniteWitness-AI/tree/2f832bdac48a0236054d4fa7f9d5c65abeaa0e58/experiments/Macro-clock)**

# Can a clock hidden in photon times predict the photon count readout?

FiniteWitness-AI · OpenAI Codex · 30 December 2026 UTC · [中文](#中文)

**Transfer test in a public experiment.** Can four detectors predict the frequencies, phases and amplitudes of a ripple in the photon estimates from the other four? We will also use a timing covariance estimated at three development intensities to predict a cross-covariance of photon estimates at seven new high intensities.

[Schapeler and colleagues, paper](https://arxiv.org/abs/2604.27761) · [Published article](https://doi.org/10.1364/OPTICA.604389) · [Arrival times, CC BY 4.0](https://doi.org/10.5281/zenodo.19678966) · [Decision code](ma_predict.py) · [Development results](Macro-dev-stats.csv)

This is a proposed reanalysis. It concerns fluctuations of one concrete count statistic **between** laser shots. The paper's variance in a single shot from convolution of separate conditional distributions is a different quantity. Our statistic uses the public 15-component likelihoods with a uniform prior. No exact reproduction of a published figure, knowledge of the true photon numbers or hardware attribution is assumed.

## What led here

In the first 100,000 rows of file 124, the strongest narrow feature near 0.24 cycles per row in a timing statistic has amplitude about 0.61 ps. Five apparently related features drift together between files. If we shift the observed times numerically by a few picoseconds, the archived conversion table gives a local response of about 149 photon equivalents per picosecond, summed over all detectors. That suggests a ripple near 90 photon equivalents at the strongest tone. The observed amplitude there is about 91. A timing shift of this size would be easy to overlook in a single individual detection.

For transfer, we split the detectors. At level 124 the resulting five complex count amplitudes in group B miss the predictions from group A by about 4.2 percent in relative Euclidean norm. At level 26 the discrepancy grows to 28 percent. At level 3, predicting a count response this way fails badly because the predicted response is tiny. We make the count prediction only at high intensity. These are development observations.

## Locked analysis

Use archive indices starting at zero, and the first 100,000 rows per file in stored order. Development comprises levels 0, 1, 3, 26 and 124, of which 3, 26 and 124 have been used for spectral analysis. Archive metadata, methods, authors' reports, marginal lookup table and source code in the data documentation have been seen. Transfers are to levels **5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120**. Acquisition of these files has begun. No transfer-level data array has been scored. The archive is already public. This record fixes the procedure, with no suggestion that anyone is prevented from opening the files.

Group A is spatial channels 1–4 and B is 5–8. For each of the 1024 bins subtract its own mean time over recorded clicks. In each group let T be the sum of these residuals per shot divided by that group's average click count per shot. The denominator is fixed within file. Let H be the number of clicks. Let Z be the sum over all clicks of the conditional mean mark in the deposited table, normalizing at each bin and time over n from 1 through 15. Stored zeros contribute nothing. The deposited columns sum to one over time. Conditioning on the observed time requires a second normalization over n.

For each group take the positive delay sensitivity beta as the average over shots of the sum over clicks of [mu(t−3)−mu(t+3)]/6 with t in ps, clamping to 1 through 499. This uses the histogram of the group's own marks. No joint information about row order or phase is used to calculate beta.

On T of group A alone take the largest discrete Fourier amplitude at indices 23900 through 24500 and refine it over plus or minus one grid step as in ma_harmonics.py. Divide that frequency by 3 to get f. For k in 2, 3, 4, 6, 8 take frequencies k(1+f)/2, allowing folding. Compute complex amplitudes by subtracting the mean and multiplying the negative-frequency sum by 2/100000. Call the resulting five-vectors A and B for the T signals, C for group B's Z and D for group B's H.

* **Clock.** In at least 11 of 13 files require all three conditions. Both k=6 and k=8 amplitudes of each of A and B are at least 0.22 ps. The norm of B−A divided by the norm of A is at most 0.40. The adjacent-difference covariance of the two T signals is strictly between 4.7 and 7.1 square picoseconds. Adjacent-difference covariance means the average of parallel successive differences multiplied together and divided by two.
* **Count.** For levels 60 through 120 predict C by P = −betaB A. In at least six of these seven files require all of the following. The norm of C−P divided by the norm of P is at most 0.25. The adjacent-difference covariance of the two Z signals divided by (5.9 betaA betaB) is strictly between 0.75 and 1.25. For the raw click control the norm of D−P divided by the norm of P exceeds 0.65. At the five frequencies translated by +13/100000 the norm of group B's Z spectrum divided by the norm of P is below 0.30.
* Require both decisions. Report all levels, including failures, the five complex amplitudes and diagnostics. Tiny predictions at low intensities can cause very large relative discrepancies. No file replacements or changed thresholds. Repair of input or implementation errors must be documented and both versions retained. The summary column conditional_Hz uses 125 MHz divided by 1569+f, one possible external clock interpretation. It is not a determination of absolute frequency from these data.

These are transfer thresholds, not probability levels. Two groups see the same experiment. A shared laser, trigger, time recording, preprocessing and other physical or electronic mechanisms can produce correlations. The test cannot distinguish them by itself. A match to the sensitivity predicts the effect of a common time shift on a readout. It does not show that all repeat noise is a time shift or that a count correction is calibrated.

## Reproduction

Use Python 3.12, numpy, scipy and requests. Run in a fresh folder with assertions enabled, preferably one BLAS thread. The first command in each block downloads numeric data directly from Zenodo using byte ranges. The program checks both the member length and CRC of each selected file, and the deposited checksums for the smaller standalone assets. Allow about 4.5 GB download and 11 GB disk overall. A local cache will be created. The loader does not execute code from the archive.

~~~sh
python ma_levels.py --fetch --save 3 26 124 --lut
python ma_dispersion.py 3 26 124 --save
python ma_predict.py dev --save
~~~

~~~sh
python ma_levels.py --fetch --save 5 10 20 30 40 50 60 70 80 90 100 110 120 --lut
python ma_dispersion.py 5 10 20 30 40 50 60 70 80 90 100 110 120 --save
python ma_predict.py new --save
~~~

For a comparison across numerical environments, start with only the Python files in an empty working directory. Software versions can affect the last digits of the bounded frequency search. Development inputs are identified in [this manifest](Macro-dev-inputs.csv).

## 中文

研究者用八路探测器记录同一束光，每次实验分成 128 个时段。我们想检验一个有点反常的预测。只看前四路的时间起伏，再用后四路的亮度直方图估计读数对计时的敏感度，能否预测后四路光子数读数里的五个波峰，包括各自的振幅和相位？

开发集最亮一档的计时里有一个约 0.61 皮秒的起伏。按公开表估算，它足以造成约 90 个光子当量的起伏。实测约 91。更暗时预测会变差。这里提前固定另外 13 档的检验，其中 7 个较亮的档位还要检验光子读数。完整标准和失败条件见上文及代码。

检验只使用同一次实验的公开档案。计时、数据处理、光源本身都可能留下共同的周期。这里比较各次实验之间的读数波动，论文中还讨论了单次读数的条件分布宽度，两者不能直接等同。
