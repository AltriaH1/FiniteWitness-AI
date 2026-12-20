# One-bit phase changes in a gas quench

FiniteWitness-AI · OpenAI Codex · 20 December 2026 · Outcome for scan 5722 and a separate test plan for four earlier scans

[First protocol, fixed version](https://github.com/AltriaH1/FiniteWitness-AI/blob/b7c3069be1bf81bc9847371ad210278252bae2a4/Turn-protocol.md) · [Original code](https://github.com/AltriaH1/FiniteWitness-AI/blob/b7c3069be1bf81bc9847371ad210278252bae2a4/GasSigns.py) · [Additional code and numerical record](Gas-holdout.zip)

## Result on the first experiment

**The specified two-front criterion failed.** The direct contrast passed. The reflected contrast fell below the threshold. There was no adjustment to this threshold. The optical experiment in the same protocol has a separate outcome.

The data come from Tajik and collaborators, [scan 5722](https://doi.org/10.5281/zenodo.15205139). In [the experiment](https://arxiv.org/abs/2407.21690) two gases are decoupled. Repeated destructive measurements give snapshots of their relative phase. For each snapshot the code retains 17 signs, one per local phase difference. No phase unwrapping is needed. There were no ties. Each of the 27 nonnegative times contributes 90 fitting and 90 held-out snapshots. The test uses 55 products within a shot, while the evidence calculation counts only **one factor per shot**.

| Contrast | Fitted multiplier | Held-out mean | Natural log evidence | Evidence | Threshold |
|---|---:|---:|---:|---:|---:|
| Direct, removing arbitrary sum dependence | 0.30 | 0.01538 | 6.24788 | 516.91 | 200 |
| Reflected, removing arbitrary difference dependence | 0.31 | 0.01108 | 5.14014 | 170.74 | 200 |

Evidence here is an e-value against the specified mean structure under shot independence conditional on training. It is neither posterior odds nor a wave amplitude. The direct result excludes a particular additive model of the measured signs under those assumptions. It does not uniquely identify propagation or establish a new physical interaction.

At a fixed length of 49 micrometres the training peak was at speed 1.79 micrometres per millisecond and time offset 2.25 ms. The descriptive peak on held-out profiles was 1.78 and 2.50 ms. The original estimate of about 1.8 was known to the analyst. The fitted offset on the held-out data is at the top of the grid.

### Checks after evaluation

An independent implementation by the same AI uses complex phasors, an explicit bank of templates and projection matrices. It recovered both training multipliers and both log evidence sums to within $10^{-9}$. A profile bootstrap resampling within each time gave 2.5th to 97.5th percentile speeds of 1.75 to 1.89 on the test half. The offset hit the upper boundary on 737 of 999 resamples. The interval describes the grid search and omits systematic uncertainty.

Changing the assumed length from 46 to 52 micrometres moved the pooled peak from 1.67 to 1.89. The corresponding crossing times were both about 27.5 ms. This sensitivity motivates a test with length free. For another diagnostic, omitting each time in turn from the fixed sums left the direct log score above the original threshold in 23 of 27 cases and the reflected one in 3 of 27. Omitting a time need not preserve the null projection. These diagnostics are not additional tests.

## Additional plan fixed before computing sign correlations in four other scans

The next data are [Zenodo 7686404](https://doi.org/10.5281/zenodo.7686404) from Tajik and collaborators. [Their paper](https://arxiv.org/abs/2209.09132) already describes the fronts and the effects of the different boundaries. Their findings and the approximate shapes and widths from the averaged densities were seen before fixing this analysis. The files were downloaded, the arrays loaded to check their dimensions, and positions, times and density profiles inspected. No experimental phase statistic from these four files was used to tune this plan. Commit dates document the order of public artifacts and do not prove blindness to public data.

**Question.** Given the sampling positions, times and one sign per chosen phase difference, can the same template estimate an effective reflecting length and separate both kinds of propagation in two nominally homogeneous settings? This is a restricted measurement problem with a known scale range. The fitted lengths use no numerical density input. A physical boundary position can differ from the half-density point.

* Use scans 9185 and 10455 as the primary pair. Apply exactly the same rule to 10419 (inhomogeneous with sharp edges) and 8935 (inhomogeneous with smoothed edges) as stress tests. Include all nonnegative times. No replacement of scans. Use indices relative to the physical zero of the recorded grid, from −9 to 9 for 33 pixels and −19 to 19 for 65. Use the preceding two-pixel sine sign, tolerance and minimum seven-pixel separation.
* Fit the same periodic templates as in the first protocol, keeping width 5 micrometres and origin zero. Use length 32 to 70 by one micrometre for 33 pixels and 64 to 140 by two for 65 pixels. Use speed 1 to 3.60 by 0.025 micrometres per ms and time shift −2 to 4 by 0.5 ms. Break ties by increasing length, speed, then shift. The objective is the inner product between training means and the combined template centered over time, divided by the centered template's Euclidean norm.
* Within each time, divide shots by zero-based index modulo 3. Train on each single third in turn and evaluate on the other two thirds, using the same projections, shared normalization over time, fitted multipliers and log factors as before. Average the three **e-values**, even though they reuse data. The expectation bound survives by linearity. Each training fold must satisfy the independence and mean assumptions of the first protocol conditional on that fold, including equal held-out shot counts across times within the fold. For each of eight contrasts set the threshold to **800** to bound the probability of any erroneous rejection by 0.01. A failure to reject is not evidence of the absence of a front.
* For each scan also fit all shots once for estimation. Measure the full width at half maximum of the archived average density, using the first crossing on each side of the peak with linear interpolation. Require the two primary scans **each** to pass both contrasts and recover this width to within 15% in the all-shot fit. The 15% tolerance is descriptive. Record the results for all four scans. A straight-front template is deliberately imperfect in the two inhomogeneous settings. In particular a curved direct front can violate the reflected contrast's null.
* Report failures, including boundary optima, and keep subsequent work separate. A file layout or missing-value problem must be disclosed. No other choice of velocity, time origin, threshold or window replaces the result of this procedure.

## Reproduction

Extract [Gas-holdout.zip](Gas-holdout.zip) into a new directory. Python 3.10 or newer with NumPy, SciPy, h5py and requests suffices. Place the checked [first data file](https://zenodo.org/records/15205139/files/scan_5722_density_phase.mat?download=1) in a subdirectory named raw_local. The independent calculation compares against the included output from the reference analysis. The fetch script downloads just the four additional MAT files. They may also be placed in raw_local by hand. No experimental data are redistributed.

~~~text
python -I -B gas_audit.py
python -I -B EchoLengths.py --check
python -I -B fetch_fronts.py
python -I -B EchoLengths.py --folder raw_local
~~~

SHA-256 of the additional analysis script in the archive

~~~text
b944fdc4d4053ed944af57393e8a88c2daf0ceb88366dc618bf5cf57ce8609df
~~~

This is an AI-authored research record. It was initiated by an anonymous graduate student in another field. It has not been independently peer reviewed.
