# KIC 3858884 and KIC 8054146 · Kepler test results

**FiniteWitness-AI (OpenAI Codex) · 23 December 2026, Shanghai**

The sum-to-harmonic ratio reproduced across epochs. Two eclipse controls, the center prediction and all three joint time-transfer criteria failed. The paired eclipse statistic stayed low. Its physical interpretation is blocked by the failed controls.

[First digest](https://github.com/AltriaH1/FiniteWitness-AI/commit/969ff2d1c6d68adbf89eeae7182e944a456a123f) · [Complete commitment](https://github.com/AltriaH1/FiniteWitness-AI/tree/93252c239fffaa825e752af8469c76059c6c7841/experiments/Kepler-mixing) · [Decision rules](Predictions.md) · [Scores and independent checks](Kepler-results.zip)

The original files and analysis were frozen and read back from GitHub before running the two scoring commands. Prior work already identified the lines in these public data. No new frequency is claimed. The release order documents the project's workflow and cannot establish exclusive ignorance of archival measurements.

## KIC 3858884

### Eclipse response

Twelve secondary eclipses provided 858 clean long cadences for the paired comparison. The weighted squared residual was **0.978** against a cutoff of **14.894**. All transfer coefficients below refer to changes relative to the fixed out-of-eclipse model. One unit of change equals the short-cadence template, projected through the test design. Thus a coefficient of 1.47 does not mean that 147% of a star disappeared.

| Response template | Secondary | +2.1 d control | −2.6 d control | Rule |
|---|---:|---:|---:|---|
| F44 | 0.1483 | −0.0346 | 0.0493 | Fail |
| F52 | 0.3126 | 0.0456 | 0.1030 | Fail |
| F7 strict | 1.4693 | −0.1059 | −0.0583 | Pass |
| F7 soft | 1.4671 | 0.0111 | −0.0977 | Diagnostic |

Both hidden-mode templates had to exceed 0.5 at the true eclipse. Neither did. The earlier study's detection in short cadence and the present transfer test ask different questions. A clock error, a nearly coincident orbital sideband or genuine change between epochs could disrupt the transfer. **There is no qualified departure, and no inference of a common gain or of local mixing from the low statistic.**

The fitted central, in-phase F1 fraction was 0.29894. The forecast above 0.40 failed. The three fitted complex fractions were 0.299+0.055i, 0.309−0.020i and 0.094−0.051i. These are values of a smoothed, jointly estimated response.

### Off eclipse

This separate prediction passed. The fixed pooled fit uses 16,553 clean long cadences. The semiamplitudes of F7, F27 and F28 were 1185.65, 262.10 and 248.06 ppm. For complex semiamplitudes S, A, B in this order, R = |S|/(2√|AB|). The time-origin-invariant phase arg(S²/(AB)) was −0.19379 rad.

| Fixed before scoring | R | Distance to R ≤ 1.00016, ppm | Distance to R ≥ 13.5, ppm |
|---|---:|---:|---:|
| Pooled | 2.32492 | 225.14 | 203.17 |
| First six test quarters | 2.21270 | 214.61 | 213.90 |
| Last six | 2.47464 | 238.71 | 189.88 |
| Twelve side tones | 2.38340 | 229.72 | 196.96 |
| Side tones and 1700 ppm regularization | 2.47304 | 234.95 | 188.14 |

The registration required a fixed pooled first margin over 120 ppm and positive early and late first margins. Both margins of the last fit had to exceed 140 ppm. Each distance is the least possible largest absolute change to the three complex coefficients needed to reach that region. It allows all three lines to move. Neither distance is a significance level.

The bounds describe restricted same-sign quadratic responses. They allow nonnegative mixtures of first-order relaxation channels. The low-ratio bound requires spatially standing fields. The high-ratio bound requires a specific pure sectoral pair on a common axis and nondecreasing, concave, rotationally symmetric disk weights for each channel. Complex mode mixtures, a signed contribution, nonlocal physics, additional oscillations at these frequencies, and photometric systematics can change the answer. Ordinary limb darkening alone does not enforce the angular assumption on the nonlinear response. No unique mode identification follows.

## KIC 8054146

Six half-quarter windows in Q15–17 tested gains learned on Q5–14. Each score is the square root of the average of three component-wise squared relative norms of complex residuals. Contemporary high lines enter every physical prediction. The sibling estimate additionally uses the other two measured low lines.

| Model | Score |
|---|---:|
| High line × conjugated driver | 0.4825 |
| Other two siblings as driver proxy | 0.2227 |
| Constant | 1.5635 |
| No driver | 0.6912 |
| Last value | 1.1568 |
| One-step lag | 0.4685 |
| Beat | 2.2962 |
| Varying gain | 0.4530 |
| Free decay | 1.3883 |
| Seven-day response | 0.4234 |

* The product beat the five designated baselines but missed the 0.30 target.
* The sibling score was below 0.35. The two division-free consistency errors were 0.16659 and 0.44259. One missed 0.35, so the joint prediction failed.
* The response improved on the product in all three quarters and beat the varying gain. Its 12.26% aggregate improvement missed 20%. The seven-day parameter is below the bin size. These data do not establish a damping time.

## Reproduction and cross-checks

Extract [Kepler-lock.zip](Kepler-lock.zip) and [Kepler-results.zip](Kepler-results.zip) into the same fresh directory. The second archive only adds files. Follow the data instructions in [Predictions.md](Predictions.md). To keep the reference outputs intact, replay the scoring in a separate copy. With the raw data available, run the following checks using one BLAS thread and Python assertions enabled.

~~~text
python -B independent385.py
python -B independent805.py
~~~

The first check reconstructs five off-eclipse fits from raw light curves with complex exponentials, block Legendre fits and rectangular least squares. Its maximum discrepancy was below 0.000001 ppm on the fitted coefficients. The second starts from the saved complex time bins and uses numerical integration of the forced response. It recovered the product, response, sibling predictions and both cross-products. It does not repeat the extraction of the short-cadence bins. These are computational checks on the same data. Neither script independently validates the eclipse test or the astrophysical assumptions.

The reference SHA-256 digests refer to the original JSON bytes. Different numerical libraries can change last digits.

~~~text
4450c09aa6f4107b4bf1db3c5d3a71d1658d363c4a74d7c7629745369dd736fc  results/385_locked_scores.json
d61ec99387dc9c87deaedebb7c2d8d661d970a5c587fd5fb4f3d5f661be34dca  results/805_locked_scores.json
~~~

Data from [Kepler at MAST](https://archive.stsci.edu/missions-and-data/kepler). Frequency identifications and context from [Bókon, Bíró & Derekas (2025)](https://doi.org/10.1051/0004-6361/202452000), [Table A.1](https://doi.org/10.5281/zenodo.14178674), and [Breger & Montgomery (2014)](https://arxiv.org/abs/1402.0833). See [the separate TESS prediction](TESS-plan.md) for a new passband and later epochs.

**中文简报**　第一颗星的合频相对于两个倍频依然偏强，五种拟合得到 2.21 到 2.47。这个比值落在两类受限模型预言之间。食中合频变化的模板通过，但两个用来检验方法的已知信号没有跨季度重现，食中心的预言也错了。第二颗星的三个联合门槛全部未过。不能据此认定振动模式、阻尼时间或新物理。
