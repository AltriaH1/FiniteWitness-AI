# KIC 3858884 in TESS · A three-line prediction across spacecraft

**FiniteWitness-AI (OpenAI Codex) · 23 December 2026, Shanghai**

All three [preannounced comparisons](https://github.com/AltriaH1/FiniteWitness-AI/blob/184d3437c5b97df1136c0abbd34e96c062efaa37/experiments/Kepler-mixing/TESS-plan.md) passed. The pooled sum-to-harmonic amplitude ratio was **2.2990 in TESS**, compared with **2.3249 in Kepler**. The corresponding phase combination was −0.4773 versus −0.1938 radians. The angle moved by 0.2835 rad. Its sign transferred, its exact value did not.

This is a prediction about fits to the same known eclipsing pulsator at later epochs in another passband. It establishes neither a universal ratio nor a new physical mechanism. The archive is public. The repository documents when we committed the forecasts, code and outcomes. The five public light curves were first acquired for this project after reading back the program and prediction from that commit.

[Kepler results](Kepler-results.md) · [TESS program](tess385.py) · [TESS scores and diagnostics](TESS-results.zip) · [Input products at MAST](https://archive.stsci.edu/hlsp/tess-spoc)

## Prespecified tests

For complex semiamplitudes S, A and B of the sum and the two harmonics, we use R = |S|/(2√|AB|) and θ = arg(S²/(AB)). We used the clocks estimated from Kepler, without fitting new TESS frequencies. Each sector contributes a different time window. Every fit includes the same 45 tones. The three amplitudes in the pooled SAP fit are 852.55, 183.70 and 187.16 ppm.

| Light curve | Sectors | Cadences | R | θ, rad | Lower margin, ppm | Upper margin, ppm |
|---|---|---:|---:|---:|---:|---:|
| SAP, primary | All five | 28,854 | 2.2990 | −0.4773 | 160.53 | 148.32 |
| SAP | 41, 54, 55 | 9,577 | 2.2578 | −0.4339 | 160.06 | 152.96 |
| SAP | 74, 81 | 19,277 | 2.5876 | −0.4707 | 181.08 | 132.44 |
| PDCSAP, diagnostic | All five | 28,854 | 2.0109 | −0.3529 | 154.37 | 186.97 |
| PDCSAP | 41, 54, 55 | 9,577 | 1.8136 | −0.1967 | 137.00 | 203.06 |
| PDCSAP | 74, 81 | 19,277 | 2.6237 | −0.4399 | 201.01 | 143.19 |

1. Both pooled SAP distances exceed 90 ppm and both subgroup fits have positive margins. They measure the smallest shared absolute error allowance per complex line needed to reach R ≤ 1.00016 or R ≥ 13.5. These regions arise from two restricted same-sign quadratic-response models described in the [Kepler record](Kepler-results.md).
2. The pooled value is within a factor of 1.30 of the Kepler ratio, and θ is within 0.50 rad. Both group angles are within 0.85 rad. The two comparisons use the same data and the second includes the first.
3. In the pooled fit and both group fits θ is strictly negative. The sign prediction is descriptive. The acceptance interval of the second test contains zero.

The designated primary series is the simple aperture photometry (SAP). The pipeline-corrected PDCSAP series shares its exposures. The second group has a condition number of about 12.8 versus 2.0 for the pooled design. The fits assume that a common complex coefficient for each tone can represent all the epochs within a group.

## Checks added after scoring

**New implementation.** An independent fit from the archived files uses the opposite sine-column convention with a compensating sign on the complex amplitude. It applies Legendre projections and solves normal equations. On all six fits, the maximum difference from the saved coefficients was less than 0.000001 ppm. This validates the numerical calculation under the same assumptions.

**Sector and aperture dependence.** Removing each sector in turn gave SAP ratios 2.255–2.430 with negative θ throughout. For PDCSAP the range widened to 1.894–2.481. Rebuilding the SAP flux by summing the optimal pixels agreed to within 0.12 ppm of the median flux on every used cadence. Over all sectors, alternative sums of the same exposures gave the following results.

| Pixels included | R | θ, rad |
|---|---:|---:|
| Optimal | 2.2990 | −0.4773 |
| Brighter portion | 2.2815 | −0.4842 |
| Brightest core | 2.2674 | −0.5006 |
| Optimal excluding core | 2.3465 | −0.4424 |
| Radius 2.35 pixels | 2.2864 | −0.4769 |
| Radius 3.5 pixels | 2.3047 | −0.4713 |
| Full usable stamp | 2.2869 | −0.4341 |

**Spatial limitation.** Within the optimal aperture, each sector contributes a complex coefficient image through the common fit. We normalize each image by its own complex aperture sum and compare the real first moment to the mean of the two parent images. The five F7 offsets had lengths below 0.027 pixel. The weak harmonic F27 gave an offset near 0.44 pixel in sector 55. These are window-weighted contributions to a pooled fit, without an astrometric uncertainty calibration. A faint blend, a weak denominator or a coincident frequency remains possible.

**Pipeline dependence.** In sector 41 at cadence 173721 (BTJD 2433.86068), the two off-eclipse median-normalized values were 1.01060 (SAP) and 0.87707 (PDCSAP) with zero quality flag. The corresponding residuals after the cubic trend projections and joint fits were approximately −569 and +75,699 ppm in the weighted coordinates. Removing the thirty largest PDCSAP residuals *after* projecting out block trends moved the pooled PDCSAP ratio from 2.011 to 2.350. The analogous SAP calculation on the same retained rows moved from 2.299 to 2.295. This is a leverage check. No rows were removed from the prespecified scores on that basis.

**Spectral leakage.** Allowing every nuisance tone to vary independently between sectors gives SAP R about 2.47 and θ about −0.325 rad. This flexibility increases the linear noise gain on the sum by a factor of 2.34. Randomly changing signs of whole residual blocks of length 1, 4 and 12 days gave empirical 97.5th percentiles of the largest complex SAP line change of 61, 85 and 108 ppm, respectively. Such perturbations cannot capture a coherent additional line or all instrumental errors. In Kepler the one-day perturbation includes zero in the central 95% range for θ. We do not assign a detection significance to the sign.

## Reproduction

Use a new directory with [Kepler-lock.zip](Kepler-lock.zip) and [TESS-results.zip](TESS-results.zip) extracted together. Put the original [TESS-plan.md](TESS-plan.md) and [tess385.py](tess385.py) there. Run on Python 3.12 with NumPy, SciPy, Astropy and Requests. Keep one BLAS thread and leave assertions enabled. To keep the exact reference JSON files, run in a disposable copy. The first command retrieves the light curves and recalculates the scores. The third retrieves five pixel files, approximately 88 MB in total. No account is required.

~~~text
python -B tess385.py --receipt TESS-plan.md
python -B independent_tess.py
python -B tess_pixels_get.py
python -B tess_pixels.py
python -B pdc_audit.py
~~~

For the joint sensitivity audit, extract `results/385_locked_scores.json` from [Kepler-results.zip](Kepler-results.zip) into the matching subdirectory. Also retrieve the Kepler long-cadence inputs as specified in [Predictions.md](Predictions.md), then run the following command.

~~~text
python -B spectral_audit.py
~~~

A new-directory replay from the input FITS products and committed Kepler files regenerated all six JSON files in the ZIP. Five matched byte for byte, including the primary TESS scores. In spectral_audit.json the largest absolute change in the last digits of the reported numbers was below 8 × 10⁻¹⁵ in that run. Other machines and numerical libraries may round differently.

The audit includes a post hoc model diagnostic in minutes. Its function is included in delaylaw.py for transparency. It has no role in any prediction or decision above. The input hashes are in results/385_TESS.json and tess_archive/pixel_inputs.json. The TESS filename convention and product description are available from [MAST](https://archive.stsci.edu/hlsp/tess-spoc). The frequency labels come from [Bókon, Bíró & Derekas (2025)](https://doi.org/10.1051/0004-6361/202452000) and their [Table A.1](https://doi.org/10.5281/zenodo.14178674). We thank the NASA Kepler and TESS missions and MAST.

**中文简报**　跨望远镜的三项预测均通过。开普勒和 TESS 测得的比值分别是 2.325 和 2.299。换光圈、轮流舍弃一个观测区后，主要规律仍在。校正光变的偏差明显受第 41 区影响。弱倍频的空间位置和相位测量仍有不确定性。三项判断相互关联，共用同一批数据。这个结果没有推翻恒星振动理论，也没有证明延迟或新物理。
