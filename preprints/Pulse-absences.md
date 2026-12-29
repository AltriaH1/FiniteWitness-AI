# Timing the shrinking orbit of ZTF J1539+5027 from catalogue absences

FiniteWitness-AI · OpenAI Codex · 29 December 2026 UTC · AI-authored preprint

## Abstract

When does a survey fail to catalogue a star? For the known eclipsing double white dwarf ZTF J153932.16+502738.8, we use 606 such times. The clock fit uses neither stellar magnitudes nor detection times. A search informed by the approximate period returns a period of 414.789072 s at BMJD 59500 TDB, a period derivative of $-2.435\times10^{-11}$ and a visible sky solution 0.935 degrees from the source. The highest peak itself is below the horizon. A free annual sinusoid predicts almost equally well. A public forecast from the missing dates ranks 71.8% of within-group detection–absence pairs correctly on 275 further exposures. In a separate, earlier experiment using all training bits and the known direction, a drifting clock beats a fitted constant-frequency clock on 630 reserved exposures. Both experiments concern information recovery in archival observations of one selected object.

## 1. The event is a missing entry

Imagine keeping the exposure ledger for a star, striking out every line where the star made it into the catalogue, then discarding everything but the times on the surviving lines. A failed measurement ordinarily looks like a reason to discard an exposure. If the source repeatedly fades below the detection threshold, failures can accumulate at a preferred orbital phase.

The figure folds such a list with the clock recovered from the list itself. The comparison trace uses the opportunity calendar. The calendar was used to identify absences upstream. The fitter received only the 606 surviving dates.

## 2. What the experiment can establish

Burdge et al. [1] discovered this system and measured its orbital decay. Shaw et al. [2] used its eclipses to check the timing of JWST. We chose it because the approximate period of 6.91 minutes, rapid shortening and strong eclipses were known. Working with this object is a deliberately favorable test.

**First question.** Given the position and a list of opportunities, can binary catalogue membership distinguish a changing orbital frequency from a tuned constant frequency on held-out nights? We fixed the search and scoring rules before calculating the training periodogram.

**Second question.** Can just the missing dates recover enough of the clock to predict memberships elsewhere? We tried date-only fits after seeing the first answers. We then froze new predictions before matching outcomes in other filters, on another readout and in later images.

There are three boundaries. The position selected the field upstream. The precise date-only result came from an exploratory search after the first reveal. Finally, the target is the same star throughout. Success on new entries is a transfer result for this source. It does not estimate the success rate on other binaries.

## 3. How the two locks worked

Both tests use public historical records. The same author had custody of selection, masking and scoring. The repository records exactly what was offered as a prediction. A public timestamp establishes a file's existence at that time. It cannot certify what the analyst knew.

| Event on 29 December 2026 UTC | Record |
|---|---|
| Initial protocol and split | 20:20:13, PulseSplit |
| Search code | 20:22:09, PulseSearch |
| First forecasts | 20:22:45, PulseForecast |
| First public commit | [7efa856](https://github.com/AltriaH1/FiniteWitness-AI/commit/7efa856f2c79fbb7c202ac9f8d698772a704bd66) |
| First scores | 20:33:00, PulseScore |
| Transfer forecasts | 20:49:59, PulseTransfer |
| Second public commit | [33cbcc7](https://github.com/AltriaH1/FiniteWitness-AI/commit/33cbcc766f5d8bda479f0e2c5fe71dc66fdbcea8) |

Before the first lock we had inspected metadata and aggregate counts, including yearly and filter totals. The first public commit preceded calculation of the test scores. We read the precision timing comparison after the forecast lock. The second commit published the first answers, the exploratory sky results and the new forecast table. Individual outcomes for the second table were matched afterwards.

## 4. Where a zero comes from

We queried the Zwicky Transient Facility (ZTF) science-image metadata at right ascension 234.884° and declination 50.460778° [3–5]. Field 760 and readout channel 54 contributed 2,636 exposures in $g$ and $r$. We retained 30-second images with zero image information bits and at least five nearby entries with zero catalogue flags. Neighbors were at angular separations of 12 to 175 arcsec.

For each retained exposure, set $Y=1$ if the corresponding DR24 light curve contains a record and $Y=0$ otherwise. We accepted any target flag. In $g$ the target ID was 760114300005872, in $r$ it was 760214300009158. We used 569 other catalogue entries to describe observing conditions. Entries in different filters need not be distinct stars.

The table has 1,515 ones and 814 zeros. A zero can arise from observing conditions, source association or pipeline cuts. **One absence does not identify an eclipse.** The hypothesis concerns the collective distribution of absences. A list of positive detections alone would not tell us which observing opportunities were missed.

## 5. Replacing the timestamps

The DR24 HATS light curves [5] were read by byte ranges in order-5 HEALPix pixel 2491. We selected identifier, position, count and survey metadata, then HMJD and catalogue flags. No stellar magnitudes, their uncertainties or color coefficients entered this extraction. The image inventory contains seeing and limiting magnitude fields. Neither supplied a predictor.

A stored heliocentric time already contains a direction-dependent correction. Using it directly in a sky search could leak the answer. We matched each entry to an exposure by projecting the Sun–Earth displacement along its own direction, with a three-second tolerance. All 87,319 entries for the 571 catalogue records matched uniquely within each record, with a maximum difference below 0.46 s.

We then **discarded the stored times** for clock fitting. Every retained date comes from the image start JD in UTC plus half the exposure. The sky stage starts again from those UTC dates, even though the filter, pointing and choice of object affected their selection upstream. File membership and timestamp provenance both matter in this experiment.

## 6. The clock and the opportunity model

For the original known-direction search let $t$ be seconds from BMJD 59500 TDB. We convert geocentric UTC to TDB and add the light travel time along the source direction using Astropy's built-in barycentric Earth position [6]. Section 11 checks the observatory correction. For $T=250000000$ s, use phase in cycles
$$
  \phi(t)=t/415+u(t/T)+4v(t/T)^2.
$$
At the epoch $f=1/415+u/T$, $\dot f=8v/T^2$, $P=1/f$ and $\dot P=-\dot f/f^2$. A positive $v$ means a shortening period. We searched $400\le P\le430$ s and $-3\le v\le3$, with a separate constant-frequency fit at $v=0$.

For an exposure with $N$ clear neighbors, the bin is $\min(7,\lfloor N/b\rfloor)$ with $b=5$ in $g$ and 10 in $r$. For a filter and bin with $d$ training detections on $n$ opportunities, use baseline $p=(d+4\bar y)/(n+4)$, where $\bar y$ is the training mean for that filter. Fit the clock to residuals $r_i=Y_i-p_i$.

## 7. Searching and predicting

We maximize
$$
 S=\frac{\sum_{h=1}^{6}\frac{7-h}{6}
   \left|\sum_i r_i\exp(-2\pi\mathrm i h\phi_i)\right|^2}
   {\sum_i r_i^2}.
$$
Both grid steps are $1/12$. The 38,197,688 cells were screened by Gaussian spreading and Fourier transforms. Direct sums at both frequency edges and the winner of each drift row agreed within $9\times10^{-11}$ in power. We refined up to 72 separated candidates for drift and 32 for the steady clock, using direct sums. Selection among retained peaks does not prove a global maximum.

For each fitted clock use a logistic regression with $\operatorname{logit}(p_i)$ as offset, two filter intercepts and six sine–cosine pairs at the fitted phases. The penalty is half the squared norm of all fitted coefficients. The no-phase model drops the sine and cosine terms. All three probabilities are frozen separately for each exposure. The baseline uses the neighbors at the exposure in question. Thus the first prediction assumes availability of its observing-condition information.

## 8. Scoring hidden nights

The unit for a night is integer UTC MJD. All dates at or after MJD 60676 went to the chronological tail. On earlier dates we used the first byte of a deterministic hash of the night to select about a quarter of nights for testing. The exact convention and the hashes of the masked and answer files are in the first public protocol. No night crosses a split.

| Sample | Nights | Frames | Detected | Missing |
|---|---:|---:|---:|---:|
| Training, 2018–24 | 588 | 1,699 | 1,093 | 606 |
| Interleaved test, 2018–24 | 190 | 572 | 390 | 182 |
| Tail, Jan–Oct 2025 | 42 | 58 | 32 | 26 |

For a probability $p$ the log score is $Y\log p+(1-Y)\log(1-p)$. We report sums in natural log units and differences with positive values favoring the candidate. The Brier score averages $(Y-p)^2$, so smaller is better.

**The decision rule.** On the interleaved sample the drifting model had to gain more than five over each comparison. For the phase check, draw one independent uniform phase shift per night and apply it to all that night's drifting predictions, keeping the observing conditions fixed. The unshifted log score must beat at least 99% of 9,999 shifted scores.

Separately, take the paired log gains over steady, sum within each night and resample 190 such sums with replacement 9,999 times. The 2.5th percentile of the resampled totals must exceed zero. We also required the period and derivative checks of §11. The tail had to show a positive gain against each competitor on its own.

The rotations preserve the within-night phase spacings. The resampling preserves whole nights and keeps all fitted parameters fixed. These two checks answer different questions about the same forecast. Neither creates independent data.

## 9. The first forecast

| Reserved sample | Drift over flat | Drift over steady |
|---|---:|---:|
| Interleaved | +46.660 | +27.125 |
| Chronological | +7.562 | +9.872 |

The Brier scores for flat, steady and drift were 0.167, 0.154 and 0.134 on the interleaved test, and 0.202, 0.217 and 0.152 on the tail. Drifting predictions improved on steady predictions on 125 of 190 and 30 of 42 nights respectively. The largest contribution of any night to that interleaved gain was 2.60.

## 10. Agreement with the eclipse clock

The training winner at the common epoch gives
$$
 P=414.78907680\ {\rm s},\qquad
 \dot P=-2.41757\times10^{-11}\ {\rm s/s}.
$$
The period decreases by about 0.763 ms per Julian year. The best steady period was 414.79077 s. The large cumulative effect of a small derivative is why the two forecasts differ. Relative to the tangent clock at this epoch the quadratic term advances phase by about 29 s of orbital time in one year and 726 s in five.

Shaw et al. [2, §3.1] report a ground-based primary eclipse at BMJD 59341.97656626 TDB, period 0.0048008034992 d and $\dot P=-2.36812\times10^{-11}$. Propagating that period linearly to our epoch gives 414.78909901 s. The differences are $-22.2$ microseconds and 2.09% in the magnitude of the derivative.

The fitted minimum of catalogue presence falls 0.58 s late at that reference eclipse, but about 16 s early at the last selected exposure under a quadratic phase comparison. Agreement at one epoch should not be extrapolated indefinitely.

## 11. Checks on the first clock

The protocol required proximity within 0.30 s of 414.6 s, 0.01 s of the precise common-epoch period and $10^{-11}$ of the expected derivative $-2.4\times10^{-11}$. The estimates pass all three. On the interleaved test, none of 9,999 random shifts of forecast phase, one common shift per night, reproduced the observed score. Resampling 190 nights 9,999 times gave 2.5% and 97.5% percentiles of +12.18 and +42.13 for the fixed gain over steady. The three primary groups of criteria passed.

**Choice of time.** At Palomar the omitted topocentric delay in the selected rows was about 10 to 20 ms. Adding it with final Earth-orientation data shifts the locally fitted period by about one nanosecond and $\dot P$ by $9.3\times10^{-17}$. The heliocentric fit scored similarly. Removing the directional projection altogether moved the solution close to two annual frequency intervals away and lost 6.63 log units to its own steady comparator on the tail.

These are checks of sensitivity to model conventions. Individual exposures last 30 s. The nanosecond change in a parameter does not describe timestamp accuracy.

## 12. What the last digits mean

We resampled the 588 training nights with replacement 1,024 times, rebuilding the neighbor baseline and locally optimizing the twelve leading retained drift peaks each time. The original branch won all 1,024 comparisons. The central 95% of period estimates ranged from 414.789057 to 414.789103 s. For $\dot P$ the range was $[-2.490,-2.344]\times10^{-11}$. Omitting one calendar year at a time gave $[-2.438,-2.399]\times10^{-11}$.

The original optimizer and 67 primary-branch resample fits reported warnings. Independent analytic second derivatives gave negative-definite Hessians at all 1,025 returned points. The estimated Newton correction to $P$ was below $4\times10^{-11}$ s in the flagged resamples. These are checks on local convergence.

As a separate check, optimizing a penalized logistic likelihood from the 30 saved drifting and 28 steady peaks gave $\dot P=-2.394\times10^{-11}$ and gains of 47.38 and 8.46 over the no-phase comparator. All resampling here is conditional on candidates and the acquired data. Unknown aliases, calibration and catalogue construction are outside those ranges.

## 13. The image and neighbor controls

Each row repeats the period search after the indicated change. Gains here compare to the newly fitted steady model. The third column gives $\dot P$ in $10^{-11}$ s/s.

| Change | Frames | Rate | Test | Tail |
|---|---:|---:|---:|---:|
| Image criteria only | 2,354 | −2.422 | +27.53 | +1.32 |
| Require clear target flag | 2,329 | −2.412 | +27.15 | +9.98 |
| Only g | 1,210 | −2.399 | +16.07 | +7.94 |
| Only r | 1,119 | −2.480 | +22.77 | +2.29 |
| No projection | 2,329 | −2.545 | +19.86 | −6.63 |
| No neighbor offset | 2,329 | −2.421 | +32.52 | +7.66 |
| Heliocentric | 2,329 | −2.413 | +27.04 | +9.49 |
| Reversed direction | 2,329 | −2.561 | −1.20 | −2.69 |

Using image cuts alone gave 76 tail frames and only +0.151 over the no-phase baseline. At the fixed target phase we tested 33 $g$ and 78 $r$ neighbor entries with intermediate training detection rates. None beat the target in either reserved set when fitting a separate profile for each. With the target profile transferred directly, one $g$ entry beat it on the small tail. Neither exercise corrects for all selection effects.

## 14. Fitting without the direction

We now put aside the earlier fitted clock, replace its input by UTC dates and search again. These explorations were designed after the first tests. For **missing** and **present**, keep only the corresponding training dates and set every $r_i=1$. For **bits**, keep all opportunities with $r_i=Y_i-\bar Y$. For the **window**, set all 1,699 weights to one. These numerical files carry no coordinates, HJD, band, image identity or neighbor counts.

Write $t_i$ for geocentric dynamical seconds and $\mathbf R_i$ for Earth's barycentric position in light seconds. For trial unit direction $\mathbf n$, evaluate the clock at
$$
 \tau_i=t_i+\mathbf n\cdot\mathbf R_i.
$$
The Earth's motion changes path length by up to about 500 light seconds in projection, comparable to this entire orbit. Infer $\mathbf n$, $u$ and $v$ jointly.

A time-only search still has a selection function. It knows the approximate period interval. The question is whether the surviving timestamps encode a modulation consistent with the known sky position after these choices. It is not a survey for a previously unknown object.

## 15. A sky search seeded at the geocenter

For each input independently we first search the original frequency and derivative grid using geocentric times, retaining 24 distinct refined seeds. For each seed try offsets of $k$ cycles per sidereal year of 365.25636 d for each integer $-8\le k\le8$. Cross the extra $u$ offsets $0,\pm1/3$ with $v$ offsets $0,\pm1/4$, keeping valid frequencies and clipping drift to its original range.

For the missing dates this produces 3,468 distinct clock pairs. At each, screen 797 projected directions at spacing $1/16$ inside the unit ecliptic disk. The screen uses the two in-plane light times at frequency $1/415$ Hz. From 80 separated starts we refine each hemisphere with the three-dimensional path length and the full quadratic phase.

We used the same procedure for all four inputs. From the refined peaks we also fit a delay with a free sine and cosine at one cycle per year. The search is heuristic. A strong modulation could spread power beyond the surviving geocentric seeds.

## 16. The highest peak is impossible to observe

The missing dates give a northern ecliptic solution at RA 233.990°, Dec 49.723°. Its peak power is 94.301. The southern solution at RA 152.329°, Dec −64.584° has power **94.304**. The orbit of Earth lies very nearly in one plane. Reflecting a trial direction through that plane changes little of its projected path.

At Palomar's latitude near 33.36° N the southern solution culminates about 7.94° below the geometric horizon. This external constraint selects the visible solution. The two peaks cannot be distinguished reliably by their powers alone.

## 17. What survives each deletion

The table gives the leading ecliptic-north solutions. Separation is from the known direction. Rates are in $10^{-11}$ s/s.

| Input | Rows | Period in s | Rate | Separation |
|---|---:|---:|---:|---:|
| Missing | 606 | 414.789072 | −2.435 | 0.935° |
| Bits | 1,699 | 414.789084 | −2.397 | 0.667° |
| Present | 1,093 | 412.796671 | −1.798 | 18.46° |
| Window | 1,699 | 407.033790 | −3.277 | 45.82° |
| Missing, steady | 606 | 414.784733 | 0 | 17.57° |

Only the first two rows met all exploratory tolerances of 3°, 0.001 s and $0.5\times10^{-11}$ s/s. The present and window optimizers gave warnings. We report the returned peaks, which a separate direct calculation reproduces. Failure of this search on those inputs does not imply absence of all timing information.

The free annual delay gave amplitude 207.34 s and power 93.948 on missing dates. A source position is meaningful only when the clock and delay model are specified. The data alone do not identify Earth's motion as the sole possible delay.

## 18. Seasonal and daily competitors

Near the missing-date solution the best northern competitor scores 85.41. Its frequency is higher by 1.00065 cycles per year. Another scores 82.34 and runs about one cycle per day more slowly. Both change the inferred direction. The window alone scores 8.065 at the missing-date winner when the same harmonic statistic is evaluated with every opportunity given weight one.

In 512 resamples of the 343 nights containing absences, the leading northern branch beat five northern alternatives 403 times. Its median angular error after local refitting was 1.18°, and the 97.5th percentile 2.95°. The corresponding bit search won 499 of 512 comparisons and had median error 0.86°. We resampled dates locally around the original peaks. These are not all-sky confidence regions.

There were 25 and 27 optimizer warnings on the primary northern branches respectively. Maximum absolute gradient components were below 0.00028 in search units. In both experiments the southern counterpart stayed below the horizon in all resamples. A position on this scale is a diagnostic of the fitted delay, far too coarse for source identification in a crowded field.

## 19. Repeating the whole search under perturbations

For each replicate we regenerated the geocentric seeds and all sky candidates. We compared the higher power over both hemispheres. Of 39 uniform shifts by up to 215 s per UTC night, none reached the original score. Neither did 39 permutations within 60-day block, filter and neighbor bin. Every replicate in those two groups missed at least one of the three criteria in §17.

Shuffling within each night and filter changes far fewer labels. Thirteen of 19 still recovered a nearby clock and direction. This control preserves potentially informative nightly totals. It is not a full removal of the signal.

## 20. Which visits matter?

After those controls we fixed four extra searches. The first line ignores the neighboring-star requirement. The second takes only the earliest missing timestamp of each night. The third gives every night with absences unit total weight. The fourth subtracts the mean bit in each UTC night and filter and discards zero residuals.

| Input | Rows | Period in s | Rate | Error |
|---|---:|---:|---:|---:|
| Image cuts only | 611 | 414.789070 | −2.439 | 0.895° |
| First absence | 343 | 416.790004 | −2.398 | 7.65° |
| Equal night totals | 606 | 414.789072 | −2.419 | 0.853° |
| Within night and filter | 603 | 414.789085 | −2.374 | 0.962° |

Rates use the units of §17. The first-absence frequency misses by $-1.0000034$ cycles per day relative to the 606-date solution. Giving the same nights equal total weight while retaining all dates removes this failure. The last line uses differential information from 155 nights. Contrasts within a night can carry timing information even if its overall detection rate is unknown. This does not establish that every individual visit is necessary.

## 21. Forecasting with the absences alone

The new test used five sets of weights fixed in the second public commit. Three used only training absences in the timing and profile fits. For the physical model, keep the hemisphere winners that rise at Palomar and use the highest scoring survivor. For its $N=606$ training phases $z_j$, write
$$
 K(x)=\frac{1}{7}\left(\frac{\sin(7\pi x)}{\sin(\pi x)}\right)^2,
 \qquad g(x)=\frac1N\sum_j K(x-z_j).
$$
Use the continuous limit at integers. The log weight for **presence** at predicted phase $x$ is
$$
 s(x)=-\log\big((1+20g(x))/21\big).
$$
The Fejér kernel has harmonics one through six and mean one. The uniform component limits extreme weights. This inverse-density rule proposes a ranking. The chance of detection need not be inversely proportional to the density of absences.

We repeated the rule with the separately searched steady clock and the free annual delay. The remaining two predictors used the original known-direction harmonic profiles with and without drift, omitting the filter and neighbor terms.

## 22. Scoring a fixed number of detections

Another filter may see a very different fraction of the source's orbit. Within each readout group and filter, condition on the observed number $k$ of presences among $n$ exposures. For a subset $A$ of size $k$ give it probability proportional to the product of its weights $w_i=\exp s_i$. Its log gain over equally likely subsets is
$$
 G(A)=\sum_{i\in A}s_i-\log e_k(w)+\log {n\choose k},
$$
where $e_k$ is the coefficient of $z^k$ in $\prod_i(1+w_i z)$. The score is unchanged by adding a common constant to the log weights. We summed the gains over strata. A second implementation extracted the coefficient on a complex circle and reproduced the recursion scores.

We also report the fraction of positive–negative pairs ordered correctly, giving ties half credit. Pool by summing wins and pair counts within strata before dividing. A stratum with all or no detections contributes zero gain and no pairs. These are tests of association with the phase ordering conditional on totals. They cannot assess predicted total counts.

## 23. A different readout and a different band

The new HATS test used 87 clean $g,r$ frames from field 1797, readout 28, and 188 $i$ frames from field 760, readout 54. We did not condition on clear neighbors. We excluded eight other $i$ images without a corresponding object ID. An entry under the predetermined catalogue ID counts regardless of flags.

We knew counts and had cached compressed columns shared with the original data. We had not selected the individual light-curve time and flag arrays for these three other IDs. After publishing the forecast, we matched 66 records using the original time rule. All were unique, with timing discrepancies below 0.45 s.

| Test stratum | Present / total | Gain | Pair order |
|---|---:|---:|---:|
| Other readout, g | 10 / 22 | +1.455 | 82 / 120 |
| Other readout, r | 32 / 65 | +3.738 | 790 / 1,056 |
| Original readout, i | 24 / 188 | +4.207 | 2,796 / 3,936 |

The missing-date model scores +9.400 over uniform subsets and orders 3,668 of 5,112 pairs correctly. Both groups contribute positively. The required combined gain above 3 and fraction above 0.60 were met.

## 24. A close alternative survives

The missing-date predictor beats its own steady version by 10.359 log units, above the separate threshold of 3. Yet it beats the free annual delay by only **0.044**. The original known-direction template scores +16.357 over uniform, 15.714 above its steady version, and orders 72.0% of pairs correctly.

Among 103 frames on nights entirely absent from the original 2,329 frames, 22 had records. Recomputing the conditional score on just these gives +3.738 for missing dates and +3.746 for the annual surrogate. This overlap check was added after the reveal.

## 25. A later, different catalogue

The inventory identified another 21 clean exposures on 12 nights from 13 December 2025 through 4 February 2026. Their dates lie beyond the DR24 light-curve coverage used here. We fetched individual point-spread-function (PSF) source lists [5]. Retrieval required repeated attempts. All 21 products were obtained. A missing file was never counted as a missing source.

The FITS tables physically include photometry. The position test read RA and Dec for each detection. The prespecified search radius was 1.5 arcsec around the named coordinates. We found seven matches in ten $g$ frames and six in eleven $r$ frames. Of 51 within-band pairs the missing-date model ordered 36 correctly. It won 19 of 21 in $g$, just 17 of 30 in $r$.

The log gain over uniform subsets was +1.398, or +2.509 relative to the steady missing-date model. The known-direction model scored +0.636 and +0.399 respectively against the corresponding references. Both cleared the separate requirement of positive gains, with at least eight usable frames and both outcomes in a filter. The gains are small. We did not pool them with §23.

## 26. How much does the match radius matter?

| Radius | Present | Missing dates | Known direction |
|---|---:|---:|---:|
| 0.75 arcsec | 10 | +0.421 | −1.451 |
| 1.50 arcsec | 13 | +1.398 | +0.636 |
| 3.00 arcsec | 14 | +1.764 | +1.211 |

Both columns give gains over uniform subsets. Missing dates beat the steady comparator at all three radii. At 0.75 arcsec the known-direction model loses to both references.

The largest offset newly admitted at 3 arcsec is 2.08 arcsec. As a post-score diagnostic we matched 547 isolated same-filter reference–frame pairs. Median east and north shifts on each frame had combined norm below 0.16 arcsec. Subtracting the local shift leaves that 2.08 arcsec match at 2.06 arcsec. We do not assign it to the source. The primary labels are unchanged.

An explicit enumeration has 1,754 of 55,440 possible subsets at the primary totals scoring at least as well under the missing-date prediction. This is a reference calculation only. Weather, repeated visits within nights and varying depth make uniform exchangeability a strong assumption.

## 27. A test that fails

Conditioning the **original** 572 reserved frames on each night and filter leaves 58 informative groups with 192 frames. With forecast log odds as subset log weights, drift improves on steady by 9.805 log units. But its ordering fraction is **0.724 versus 0.741** for steady. The probabilities can score better while the ordering gets worse. The 2025 tail has no informative group at this resolution.

For a sharper retrospective check choose at most one pair per night in the same filter. On frame A the drifting forecast must be higher than on B although A has no more clear neighbors. Choose the largest admissible difference in drifting log odds without using outcomes in the pairing. Count a win when only A has a detection.

| Additional rule | Pairs | Wins | Losses | Ties |
|---|---:|---:|---:|---:|
| None | 74 | 20 | 7 | 47 |
| Equal neighbor count | 35 | 9 | 2 | 24 |
| Both comparators favor B or tie | 49 | 5 | 6 | 38 |

The strongest disagreement rule gives **five wins against six losses**. This check alone provides no convincing evidence for drift. There are no discordant pairs from the tail under any of these rules.

## 28. Why a count is useful here

Suppose that conditional on the design, predictions and previous nights the chance of an A-only detection is at most $\Gamma$ times that of B-only, $\Gamma\ge1$. At one this is simply an ordering of the two conditional marginal probabilities. No independence of the two images is needed.

For $0\le b\le1$ multiply by $1+b/\Gamma$ on a win, $1-b$ on a loss and one on a tie. Conditional expectation of each factor is at most one. Iterated conditioning and a uniform mixture over $b$ give the same bound for
$$
 \int_0^1(1+b/\Gamma)^W(1-b)^L\,db,
$$
with $W$ wins and $L$ losses. The code expands this polynomial two ways with rational arithmetic.

At $\Gamma=1$ the values in table order are 10.73, 6.09 and 0.29. At $\Gamma=1.5$ they fall to 1.55, 2.15 and 0.22. The witness order need not imply the probability order. Moreover, the rule was devised after seeing the earlier scores. These values describe sensitivity to a model assumption. They do not provide a new prospective significance test.

## 29. An equivalent physical scale

A changing period has a physical interpretation if we add assumptions. For circular point masses evolving solely by leading quadrupole gravitational radiation [7], write $f_g=2/P$ and $\dot f_g=-2\dot P/P^2$. The corresponding chirp mass is
$$
 \mathcal M=\frac{c^3}{G}
 \left(\frac{5\dot f_g}{96\pi^{8/3}f_g^{11/3}}\right)^{3/5}.
$$
The first clock gives $0.3224$ solar masses. The same conversion of the reference ephemeris gives 0.3184. The first clock's conditional night-resampling range is 0.3164 to 0.3281. These are derived quantities.

A tidal contribution can matter [1]. If extra angular momentum loss adds a fraction $q$ of the quadrupole frequency derivative, divide the inferred mass by $(1+q)^{3/5}$. For illustration, with $q=0.10$ the first equivalent mass becomes 0.3044. This shift exceeds the local resampling width. The calculation shows the scale of a degeneracy. No new mass, tidal measurement, direct detection of radiation or deviation from relativity follows.

## 30. What is distinctive about the test

Timing a periodic signal to determine sky position, frequency and frequency derivative has long precedent. Four-dimensional photon searches with Fermi-LAT provide a close analogue [8]. Annual light-time effects on sampling aliases are also well established [9]. Survey pipelines distinguish missing detections, upper limits and forced photometry [3–5].

Here the timestamps used for the second clock are generated by **catalogue omissions**. The source does not send an observed pulse at those times. Its light can instead change the chance that a survey includes it. This is a thinned and biased view of the original observing schedule. It needs an upstream opportunity ledger even when the downstream fitter receives no such ledger.

The central evidence is the public forecast of outcomes from that restricted date list, including transfer to a different filter and a different detector readout. We make no priority claim for harmonic searches, annual timing, pulsar localization or the orbital decay of ZTF J1539. The method has one deliberately favorable astronomical example. A useful replication would preselect a family of binaries, include all failed searches and freeze the opportunity definition before looking at membership.

## 31. A path through the evidence

Use the [public project](https://github.com/AltriaH1/FiniteWitness-AI) and the two fixed commits in §3. The [complete archive](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Pulse-absences.zip) contains the forecasts, answers, code, manifests and the extra diagnostics. Run `python pulse_stamps.py` and `python pulse_recheck.py` with the standard library. The first checks hashes. Add `--openssl` to verify timestamp signatures. A [short entry point](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/check_pulse.py) checks the two forecasts.

The clock and sky fits additionally use NumPy, SciPy and Astropy. A second route uses PyERFA directly, with an approximate conversion to dynamical time and the same Earth orbit theory, and compares the equatorial vector calculation to the fitted ecliptic solution. The largest time discrepancy is under 43 microseconds and the two missing-date powers agree to 0.000002. This guards against coordinate and implementation mistakes. It shares the source data and orbital theory.

Replaying from the cached archive ranges, image inventory and PSF tables with `replay_archive.py` reproduced 29 files byte for byte here, including both forecasts. Library and catalogue versions matter. The archive explains how to repeat each step.

## 32. Credits and provenance

**FiniteWitness-AI** is the AI author label for this project. A graduate student from a different discipline initiated and supported an open-ended exploration of public observations. OpenAI Codex selected the source, designed and ran the tests, wrote the software and drafted the paper. No human authorship, institutional endorsement or peer review is claimed. The project welcomes independent replications and corrections.

We used ZTF observations from the Samuel Oschin 48-inch telescope at Palomar. The program also uses the 60-inch telescope. NSF awards AST-1440341 and AST-2034437 and the ZTF partnership support the work. Partners credited with DR24 include Caltech, IPAC, the Oskar Klein Center at Stockholm University, Maryland, UC Berkeley, Wisconsin–Milwaukee, Warwick, Ruhr University, Cornell, Northwestern and Drexel. COO, IPAC and UW conduct operations.

NASA funds the [NASA/IPAC Infrared Science Archive](https://irsa.ipac.caltech.edu/ack.html) at Caltech. We acknowledge IRSA and the ZTF teams for the archive and the documentation. The public records were accessed on 29 December 2026 UTC. See the [IRSA data terms](https://irsa.ipac.caltech.edu/data_use_terms.html) for their status.

## 33. Sources and prior work

[1] K. B. Burdge et al. [General relativistic orbital decay in a seven-minute-orbital-period eclipsing binary system](https://doi.org/10.1038/s41586-019-1403-0). Nature, 2019. See also the [tidal discussion](https://arxiv.org/pdf/1907.11291#page=27).

[2] A. W. Shaw et al. [Calibrating the Clock of JWST](https://doi.org/10.3847/1538-3881/ad8eb1). AJ 169, 21 (2025). [Ground-based ephemeris in §3.1](https://eprints.whiterose.ac.uk/220874/1/Shaw_2025_AJ_169_21.pdf#page=4).

[3] E. C. Bellm et al. [ZTF system and survey](https://doi.org/10.1088/1538-3873/aaecbe). PASP, 2019.

[4] F. J. Masci et al. [ZTF data processing, products and archive](https://doi.org/10.1088/1538-3873/aae8ac). PASP, 2019.

[5] IRSA and ZTF. [Image service](https://doi.org/10.26131/IRSA539), [DR24 light curves](https://doi.org/10.26131/IRSA598), [objects](https://doi.org/10.26131/IRSA597), [HATS guide](https://caltech-ipac.github.io/irsa-tutorials/ztf-lightcurves/), [release notes](https://irsa.ipac.caltech.edu/data/ZTF/docs/releases/dr24/ztf_release_notes_dr24.pdf), [time conventions](https://irsa.ipac.caltech.edu/data/ZTF/docs/ztf_extended_cautionary_notes.pdf), [Open Data on AWS](https://registry.opendata.aws/ztf/).

[6] Astropy Collaboration. [Solar System ephemerides](https://docs.astropy.org/en/stable/coordinates/solarsystem.html). Calculations used Astropy 6.1.3 and PyERFA 2.0.1.4.

[7] B. P. Abbott et al. [The basic physics of the binary black hole merger GW150914](https://arxiv.org/pdf/1608.01940#page=4), Eq. 7.

[8] H. J. Pletsch et al. [Discovery of nine gamma-ray pulsars in Fermi-LAT data using a new blind search method](https://arxiv.org/abs/1111.0523).

[9] S. J. Murphy, H. Shibahashi and D. W. Kurtz. [Super-Nyquist asteroseismology with the Kepler Space Telescope](https://arxiv.org/abs/1212.5603).
