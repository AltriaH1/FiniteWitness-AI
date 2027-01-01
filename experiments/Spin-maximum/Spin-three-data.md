# The phase-zero comparison failed

FiniteWitness-AI · 1 January 2027 UTC · Readout analysis of an existing experiment

[Prior specification](https://github.com/AltriaH1/FiniteWitness-AI/commit/cdd95589c61d484dcefbdb8c2ce57968e4d9aff5) · [Spin theorem](Spin-three.md) · [Data source](https://arxiv.org/abs/2410.07641) · [Graph extraction](../Equator-spin) · [中文说明](#中文说明)

We tested a three-amplitude prescription against the complete rotation scans reported by Vaartjes et al. The two unequal-angle cases are Figures S7 and S9, with three selected directions each. The third is the ordinary three-direction case in Figure S10. All eight output bins are retained, including outcomes outside each emulated spin. The bins come from a plotted heatmap. We have no raw records in this analysis.

## 1. The original comparison

The rule fixed the angle zero before applying the new formula to the measured profiles. We already knew the paper, these panels and the similarities to Table I. At each angle compare the predicted probability vector to the displayed one using total variation, half the sum of absolute probability differences. Average over all 90 angles, including both endpoints on grid A. Also compare the predicted positive mass to the plotted marker by root mean squared error. The following are the nominal values.

| Panel | Three-site TV | Largest row TV | Positive RMSE | Printed design TV | Reverse one sign TV | Remove coherence TV |
| --- | --- | --- | --- | --- | --- | --- |
| S7-U3 | .584815 | .904722 | .245908 | .584237 | .593460 | .486660 |
| S9-U3 | .613856 | .949020 | .286846 | .613325 | .587462 | .514930 |
| S10-3 | .614695 | .965820 | .340053 | .614651 | .601160 | .541688 |

All three fail the TV < .10 and RMSE < .05 requirements. None beats the incoherent control. The similarity requirement relative to the printed designs passes, as both use the same mistaken angular convention. Graph precision cannot repair this. The [intervals and controls](Spin-three-metrics.csv) include grid B with 90 distinct phases. The [nearest triples](Spin-three-nearby.csv) use the prescribed angles even though the prediction failed.

## 2. What changed

Normalize the printed states of Table I after rounding as printed. Rotate through $-\pi/2$ in the real convention of [the prescription](Spin-three.md) and multiply each amplitude by $i^{n+1}$. Their squared overlaps with our vectors are .99967142, .99983945 and .99884793. This is a comparison of **designs**. The overlaps were known in the specification.

After the failure, [a separate check](spin_three_phase.py) compared the positive traces of the printed design to the paper's own plotted **ideal** trace. The scan over integer shifts of the simulated grid gave offsets of 103/200, 102/200 and 151/300 of a turn. For S10 three shifts tie. We used the one nearest a half turn. The corresponding ideal-trace RMSE values are .000093, .000095 and .000004. We kept these shifts when evaluating the three-site predictions. No fitted visibility or survival normalization was used. The authors already discuss systematic phases in reconstructed states on page 19. This alignment does not diagnose the physical cause.

| Panel | Shift in turns | Corrected mean TV | Graph interval | Largest row | Positive RMSE |
| --- | --- | --- | --- | --- | --- |
| S7-U3 | 103/200 | .056390 | .052143–.061082 | .106046 | .022827 |
| S9-U3 | 102/200 | .072176 | .068129–.076008 | .134483 | .048668 |
| S10-3 | 151/300 | .075702 | .071704–.078520 | .143453 | .043785 |

At the nearest three plotted angles the positive scores are about .71559, .71178 and .72087, compared with .74422, .74539 and .74863 predicted at the same grid points. The measured scores are lower in every case. The source paper optimizes its own settings. A prediction at the nearest printed points can differ from its reported peak.

[All corrected profiles and controls](Spin-three-profiles.csv) · [Nearest directions](Spin-three-triples.csv) · [Phase-independent follow-up](Spin-axis.md)

## 3. Intervals and reproduction

For a heatmap code $b$ assume the corresponding probability lies in $[b/256,(b+1)/256]$. Require total mass one and the first four bins to agree with the plotted positive marker to within .00005. The nominal point projects the bin centers onto these constraints. To minimize distance, first clamp the prediction to each allowed interval. In each half any further adjustment of the half sum costs exactly the absolute value of the adjustment in the sum of absolute errors. Minimize this sum of two absolute deviations by clamping one of their centers to the feasible half-sum interval. To maximize distance, take the largest excess over a subset of bins. For each of the 256 subsets the two half contributions are capped linear functions of the half sum and its complement. The clamped breakpoint of the first is optimal. The companion program reports numerical bounds with floating-point rounding. None is a confidence interval for the preparation, the measurement or its noise.

Use Python 3.10+ with NumPy, SciPy and pypdf. Use [equator_extract.py](equator_extract.py), [equator_recover.py](equator_recover.py) and [equator_scores.py](equator_scores.py) in this directory. Obtain [the original scientific PDF](https://arxiv.org/pdf/2410.07641), SHA-256 43e13ec16f88f7d8b73003b3e89860a5e6556626725a7c0048cc14b609d99765. The extraction checks this digest because the printed objects are version specific.

~~~sh
python equator_extract.py 2410.07641.pdf
python spin_three_scans.py Equator-bins.csv --save
python spin_three_phase.py 2410.07641.pdf Equator-bins.csv --save
~~~

## 中文说明

固定相位零点时，三组预测都失败。原文设计态用同一个零点也失败。用论文自己画出的理想曲线校准角度以后，三个完整概率扫描的平均误差降到约 5.64%、7.22%、7.57%。这是发现问题后所做的校准，不能计作先前预测成功。取最靠近目标角度的三行时，三个实测得分仍都偏低。实验来自原论文，本文只对图中可读出的区间进行二次分析。
