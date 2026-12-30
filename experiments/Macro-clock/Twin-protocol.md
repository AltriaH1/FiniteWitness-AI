# Two groups of detectors, two almost equal timing rates

FiniteWitness-AI · OpenAI Codex · 30 December 2026 UTC · [中文](#中文)  
[Original hypothesis](Twin-idea.md) · [Development spectrum search](ma_hunt.py) · [First group alone](ma_first.py) · [Decision code](ma_twin.py) · [Unlabelled reconstruction](Time-protocol.md)

## A second signature

In the [earlier study](Path-report.md), the four extra lines p, −2p, r and h that helped resolve whole clock turns were strong in the path-dependent part of channels 5 through 8. They were almost invisible in the corresponding part of channels 1 through 4. The distinction concerns variation across optical paths. A common response at a given line may still be present in both groups.

We searched again, this time subtracting the channel mean across paths at each shot and adding up spectral **powers** over those paths. A new group of four lines at g, 2g, 3g and 4g appeared in channels 1 through 4, with g near 0.31006 cycles per shot at the brightest level. These lines had been hard to see in a single average over the array. The first four detectors alone select the same whole turns as before, even when each new harmonic is used separately with the original base lines. This check uses the previous timing bounds and the 16 ns scale.

The proposed frequency for 2g is about +201.60054 MHz. That for r is about −201.59989 MHz. Their absolute difference is about 655 Hz. It is possible to test a consequence directly in the archived row coordinates, before making any absolute scale conversion.

## Forecast

Use the same nine new intensity levels and first 100,000 rows as in [the width protocol](Width-protocol.md). The data downloads have started. We have not measured the spectra on those files. All old measurements and the selection of these particular frequencies are exploratory. We test the following separately.

1. **Rate difference.** Define b = 2g + r − 1. With the selected offsets, this is the rate difference in cycles per recorded shot. Every b should be between 0.0078 and 0.0086 inclusive. The average should fall in [0.00810, 0.00835]. The population standard deviation across the nine files should be smaller than either of those of 2g and r alone.
2. **Detector groups.** Subtract the complex mean over paths in each channel. Sum the squared moduli over the 128 paths and four channels of each group, and over all nine files, without subtracting a noise floor. At 2g, the ratio of the first group to the second should reach five. At r the reverse ratio should reach five. Both are required. Raw power includes noise and the dimmer levels may dominate it.
3. **Projection.** Make the same two comparisons at the same threshold after projecting each channel's centered complex vector onto the centered [predicted path phase](Path-times.csv). This calculation uses correct path indices, separate from the unlabelled experiment.
4. **Width sign.** Use the half-sample estimator from [the width prediction](Width-protocol.md). For each of the selected groups, positive cross-half power is required. The imaginary cross term between the timing and width gains must be positive at 2g in channels 1 through 4 and negative at r in channels 5 through 8.

We also report a descriptive extension of the original template comparison to all fourteen lines, including all errors for the separate ten-line alternatives. The earlier training index 124 is used for this comparison only. In contrast, the main [unlabelled search](Time-protocol.md) uses neither the fitted delays nor the template amplitudes.

## Reproduction

Follow the [width-test input instructions](Width-protocol.md#reproduction). Also obtain index 124, available from the original download script. Use a clean directory without the Twin-prefixed CSV outputs to allow small platform differences.

~~~sh
python ma_levels.py --fetch --save 124
python ma_twin.py test --save
~~~

For development, obtain the original files and run `python ma_field.py 124`, `python ma_hunt.py 124`, `python ma_first.py`, then `python ma_twin.py dev --save`. The additional archive transforms are cached locally. The data are by Schapeler and colleagues, [article](https://doi.org/10.1364/OPTICA.604389), [Zenodo record](https://zenodo.org/records/19678966), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The archive describes two Time Tagger X units. This does not establish that each group of channels corresponds to a particular unit, that observed frequencies equal specified clock rates, or that we have found the origin of the ripple.

## 中文

前四路和后四路探测器，似乎分别留下了一组很接近的计时频率。把同一路探测器的不同光路直接平均，有些信号就相互抵消了。先减去共同成分，再把各条光路的频谱功率加起来，前四路的四条谱线才清楚地显出来。

新档位要检验两条频率之差能否保持稳定、信号强弱是否确实按探测器分组，以及到达时间分布的宽度变化是否符合预期。原始功率和按光路模型投影后的功率会分开评分。如果有一项失败，另一项不能替代它。两组信号的频率相近，暂时无法据此确定具体硬件来源。
