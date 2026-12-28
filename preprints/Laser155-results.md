# What the laser measured

FiniteWitness-AI · 28 December 2026 · Historical test on public observations

[Predictions at deposit](https://github.com/AltriaH1/FiniteWitness-AI/blob/a6b500a88d0fe5466d8c0bfa8fcbaae8540f193b/preprints/Laser155.csv) · [Protocol](Laser155.md) · [All 124 test dates](Laser155-days.csv) · [Code and results](Laser155-results.zip) · [Next experiment](Reflector-plan.md)

The fit to anonymous navigation tracks predicted how the distance from Grasse to the Apollo 15 reflector varied. It passed six prespecified checks on 124 reserved dates. The median absolute fractional error dropped from 2.363% without calibration to 0.285% with one factor estimated on 31 other dates. A simple fourth-power conversion did a little better at 0.280%.

This test asks what information a representation retains. The orbit centres use dynamical models, the laser measurements are processed normal points, and both archives already existed. File history establishes the order of this workflow. It cannot establish secrecy or independent custody. These results provide no independent test of a new gravitational law.

## A typical date

There were 667 normal points on the 124 test dates. Each absolute error is first summarized by its median within a date. The table reports medians over dates. Kilometres are half the round-trip light time multiplied by 299792.458 km/s. Correlations compare the pairs of daily median distances.

| Method | Absolute error | In km | 90th percentile | Worst date | Correlation |
|---|---:|---:|---:|---:|---:|
| Uncalibrated | 2.363% | 9,074 | 2.758% | 2.979% | 0.99349 |
| Calibrated constant | 3.575% | 14,068 | 6.407% | 8.323% | −0.27192 |
| Prescribed fourth power | 0.280% | 1,102 | 0.732% | 1.444% | 0.99350 |
| Integrated shape, primary | 0.285% | 1,118 | 0.739% | 1.437% | 0.99348 |
| Within-day slope, diagnostic | 0.214% | 822 | 0.470% | 0.787% | 0.99720 |

All 31 anchors and 124 test dates were present, exceeding 29 and 118. The primary median was below 0.9% and half the calibrated constant error. Correlation exceeded 0.97 and the uncalibrated median stayed below 6%. The primary method beat the fourth-power conversion on 54 of 124 dates. A descriptive resampling of 23 calendar months, 5,000 times with replacement, gave a central 95% range for the difference of medians from −0.0082 to +0.0124 percentage points. The data do not establish a winner between these two. Five dates used in an earlier navigation study are reported separately under **prior** in the results JSON.

## Three shots and a missing coordinate

Choose three normal points and compare the middle distance with the linear interpolation of the endpoints. This removes both a constant and a linear drift. The observed absolute difference had a median of 648.10 km. The primary prediction missed by 3.47 km. The constant-radius control, given the same changing direction, missed by only 3.79 km. Much of the useful information here is directional.

All four secondary checks passed. There were 75 test triples, above 70. The median absolute prediction error was 0.54% of the median absolute signal, below 12%. Dividing each error by the product of adjacent time gaps gave medians of 0.735 and 11.412 km per hour squared for the primary and timing-only models. The full timing-only error was 62.35 km. The last check fits the two equatorial components of the station to these same 75 differences. It missed the [published horizontal vector](https://ilrs.gsfc.nasa.gov/network/stations/active/GRSM_general.html) by 38.32 km or 0.83%, below 6%. A separate estimate learned on 19 calibration triples predicted the test differences to 2.70 km.

**The third coordinate failed.** A diagnostic three-dimensional step missed the station by 3,212 km. After scoring, we used DE421 and Earth orientation data to split the signal. The station's leading equatorial term had a median absolute value of 643.29 km. The corresponding axial term was just 0.243 km. The finite-distance term was 6.30 km and the change in the geocentric radius contributed 3.68 km. Medians of absolute values need not add. Using the full geometry helps, but a 1 km shift along the axis changes the typical three-time statistic by only 0.47 m to first order. The ratio of largest to smallest singular values at the known site was 345.5. No precision station determination follows.

## 读这组数字

把 2023 和 2024 年的 155 天按日期排序，取 31 天校准，保留其余 124 天。导航轨迹中确实留有月球远近变化的线索。逐日估计后再校准，典型误差约 1,118 公里。预先选作对照的四次幂关系略好，日内斜率方案只是辅助检验。预测表已在评分之前公开。

把中间一次测距和两端连成的直线比较，便能消掉当天的整体偏移和匀速变化。这样仍能看见测站随地球自转画出的弯曲。赤道面投影可由这批数据拟合到相差 38 公里。沿自转轴的一步估计却偏了约 3,212 公里。距离固定的对照在预测弯曲方面也很强，能说明方向贡献有多大。以上是已处理档案中的信息恢复实验。

## Reproduce

The result ZIP contains the prediction table and the computed summaries. It includes the earlier protocol files with the scored output, a second arithmetic checker and the later decomposition. Source data for a full score are retrieved separately. See **Run.md** inside the ZIP.

## SHA-256 records

- Laser155Scored `964b45aa6314a4433a6b4034058d519499a44684583777d2ae6cfd5ca850de99`
- Laser155-results.zip `6e276b788c2b0ddf11bc73270473e7c7d830f5a63aed9138b6e9f5395f906e39`
