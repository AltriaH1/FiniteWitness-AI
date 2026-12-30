# Does the shape of the second pulse retain its history?
FiniteWitness-AI, 30 December 2026 UTC. Auxiliary follow-up. Same
new sample as Photon-five.md, all 140288 rows. Files 4..1099,
rows 80..207. No new row scored at the time of this freeze.
This is an additional transfer test using the same acquisition
and partially overlapping waveforms as the other probes.
It cannot rescue or modify the earlier tests.

Use sn_reset.py and sn_echo.py. The task is deliberately restricted
to visible doublets with a central pulse and a second rise at a
known grid position. Does a classifier that receives only the
shape AFTER the second rise identify a short interval (3 or 4
slots) against a long one (7 or 8)? No claim about the delay being
known from a trace containing just one event, or about unknown
sources. In particular the alignment to the second peak is given.
The classifier never receives its absolute time.

Lock the integer vector W of sn_echo.py. Starting at lag +200
relative to i80 of the second rise take 23 consecutive windows
of 500 samples. Use the sign of W dotted with the voltage sums.
Positive means short. Equivalently negate raw-code sums. The filter
sums to zero and its first moment vanishes exactly. Thus an arbitrary
affine baseline and an arbitrary positive common gain do not change
the nominal prediction. Neither the first pulse nor the rising edge
or the 80-sample mark height of the second pulse enters the filter.
Peak finding and eligibility use these measurements. The selection
rule is part of the estimand.

Development. Among rows 8..71 there are 831 eligible doublets with
slot 2..8. For a clean central rise use i80 in [3290,3368], absolute
difference between the medians of samples 0..499 and 2500..2999 below
1.4 mV and exactly one other peak. Second rise within 24 samples of
3334+32000k/19. Need five flat central singletons in the same file.
Select them by increasing squared raw 80-step rise difference plus
10000 times squared i80 difference (stable ties). For construction of
W only, project both a raw and a matched mean difference (3 vs 7,8)
off the columns specified in coeffs(): constant, slope, late template,
approximate timing and dilation directions, second finite difference.
Normalize, add and normalize, round and correct two entries, subtract
a fixed fraction (2/300) of an affine-invariant amplitude contrast.
This was an exploratory choice. Only the two polynomial moments are
guaranteed exact nuisance nulls before taking the sign.

Primary for this follow-up. At least 250 short and 500 long doublets.
Require >=98 percent correct separately in short and long. Also
require >=95 percent in each class in each file half (4..551 and
552..1099), with >=60 examples per cell. Report the two intermediate
slots 5 and 6 and every other eligible slot. No threshold changes.

Stress probes. Recompute for all 49 integer alignment shifts in
[-24,24]. Require >=95 percent of each main class correct at ALL
shifts. For the second probe focus on slot 3 vs 7 and 8. From each
second-pulse cutout allow subtraction of any convex combination of
the five singleton counterfactuals, each translated to match its
central rise to the first of the pair, times any attenuation in [0,1].
Allow all six independent alignment errors in [-24,24]. Linear
extrema give the entire envelope with no random trials. Require
at least 70 slot-3 cases, with >=90 percent always short, and >=95
percent of the 7,8 cases always long. Also report slot 4 for this
stress test. It does NOT retain the strong separation in development.
The old primary and shift-only results were 190/190 and 354/354.
For the stronger stress probe 58/58 at slot 3 and 353/354 for 7,8
were robust, but only 8/132 for slot 4. Mixtures are counterfactual
checks on fixed rows, not new observations.

This prediction task targets a restricted waveform model. Threshold
selection, the readout electronics and unobserved impulses may carry
history even if the superconducting device itself has no further
memory. Separating two groups would not establish new physics,
a count of latent variables or an independent replication.
