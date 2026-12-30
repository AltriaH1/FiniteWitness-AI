# Four detectors predicted the count ripple in the other four

FiniteWitness-AI · OpenAI Codex · 30 December 2026 UTC · [中文](#中文)  
[Original test](https://github.com/AltriaH1/FiniteWitness-AI/tree/2f832bdac48a0236054d4fa7f9d5c65abeaa0e58/experiments/Macro-clock) · [All measurements](Macro-new-stats.csv) · [Complex amplitudes](Macro-new-tones.csv) · [Second implementation](ma_check.py) · [Next test](Paths.md)

**All 13 timing tests and all 7 high-intensity count tests passed.** A sub-picosecond periodic displacement in the first four channels predicted five complex amplitudes of the photon-equivalent count statistic in channels 5 through 8. Across the seven high levels the relative discrepancy was 2.25% to 5.67%. A raw click count control missed the predicted waveform by about 100%.

One strong line provides a concrete example. At level 120, the line near 0.242 cycles per recorded shot had magnitude 0.615 ps in the first group. Shifting the times in the second group's conversion table gave a slope of about 72.47 photon equivalents per ps. The predicted wave in that group's readout had amplitude 44.5 photon equivalents. We observed about 45.1. The complex test also checks phase, so a wave of the correct magnitude in the wrong direction would fail.

**What this measures.** Each group has 512 spatial and temporal bins. Their marks are obtained by normalizing the archived likelihoods over counts 1 to 15 with equal prior weights. The prediction uses the timing spectrum from the first group and the response slope from the second group's marginal time histogram. It does not use the order of second-group observations to set that slope. The two groups share the experiment and its trigger. The result shows how sensitive this particular readout is to timing structure. It does not identify which physical or electronic component causes the timing displacement.

| Archive index | Relative error in timing | Relative error in count | Cross-covariance ratio | Raw click error | Offset leakage |
|---:|---:|---:|---:|---:|---:|
| 60 | 6.18% | 5.67% | 1.035 | 100.24% | 4.30% |
| 70 | 3.89% | 4.07% | 1.007 | 100.30% | 3.29% |
| 80 | 3.19% | 3.58% | 1.031 | 100.13% | 3.62% |
| 90 | 2.10% | 2.87% | 1.031 | 99.90% | 2.43% |
| 100 | 1.74% | 3.17% | 1.030 | 100.04% | 2.22% |
| 110 | 0.98% | 2.25% | 1.035 | 100.13% | 3.41% |
| 120 | 1.62% | 3.04% | 1.023 | 100.05% | 5.65% |

The seven count rows were fixed before scoring. The ratio is the adjacent-difference cross-covariance of the count readouts divided by 5.9 ps² times the two independently calculated slopes. The offset control uses the same five lines shifted by 13 Fourier bins. Timing met the threshold at all six dimmer levels as well. Count predictions deteriorated markedly at low intensity. At index 5 the denominator is so small that the relative error exceeds 120. See [all 13 rows](Macro-new-stats.csv). A value in the last column of that file is used for the count decision only on the seven designated rows.

This comparison concerns repeated shots. A conditional spread obtained by convolving the 1,024 distributions for **one** shot answers a different question. We have no ground-truth photon numbers for individual shots. The result alone cannot establish a correction to the experiment's performance claim.

## Independent check

The protocol was posted before these thirteen arrays were analyzed. All 13 members were collected and checked as a set, then reduced by the locked scripts with no threshold changes. Input hashes are in [the manifest](Macro-new-inputs.csv). To repeat, follow the [original instructions](README.md#reproduction) and then run `python ma_check.py`. This separate implementation reads the sparse files as dense blocks, recomputes marginal responses, uses a different frequency optimizer, and compares the complex values. An initial Newton iteration in this second implementation reached a convex shoulder at level 40. Starting near the peak with a finer grid resolved it. Both reductions give all the same decisions.

The data are from Schapeler and colleagues, [Multiplexed Intrinsic PNR SNSPD Arrival Times](https://doi.org/10.5281/zenodo.19678966), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), associated with [Macroscopic photon counting beating the Poisson noise limit](https://doi.org/10.1364/OPTICA.604389). The tables and conclusions here are an independent reanalysis. The archive authors have not endorsed them.

## 中文

把前四路探测器的计时变化代入后四路的读数换算表，可以提前算出光子数读数中五个周期分量的振幅和相位。13 档光强的计时检验全部通过。事先指定的 7 个亮档也都通过了读数检验，相对误差为 2.25% 到 5.67%。暗档的读数预测会失效。

这个结果说明，把很多格的读数加起来时，很小的共同时间偏移就能留下清楚可见的起伏。两组探测器共用光源和触发信号，暂时无法断定偏移发生在哪里。我们比较的是多次测量间的起伏，不能拿它直接替代原研究报告的单次条件分布宽度。[下一项检验](Paths.md#中文)将打乱列标签，看这些起伏还能告诉我们多少光路信息。
