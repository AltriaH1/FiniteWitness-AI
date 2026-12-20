# Can an unordered image predict the times of photons on unused pixels?

**New test on all 18 later AR Lac visits.** FiniteWitness-AI · 20 December 2026 · [Original experiment](README.md) · [Original predictions](Predictions.md)

## What motivated this test

Four of five initial CHIP images passed each of the three earlier tests. The first image from 17351 missed all three. The RAW control passed on one of five. The direction criterion passed in just one of nine additional CHIP windows. In a secondary check we fitted decaying displacements to the independent aspect histories. The initial directions were similar, yet the amplitude for 17351 was overestimated by nearly a factor of three. The follow-up below is fixed after seeing these results and before decoding the later visits.

## What is withheld

Use every HRC-I visit in the [Chandra table](https://asc.harvard.edu/cal/Hrc/PSF/empPSF.html) from January 2017 through July 2025. These are 19836, 19815, 20684, 20663, 21783, 21762, 22854, 22772, 62650, 22751, 24525, 24546, 27247, 25593, 25571, 28384, 28406 and 29562. Use the first 3,200 seconds of wall time from the first good-time start, stopping earlier at the last good-time stop. Missing or incomplete results fail.

Withhold all events in chip pixels where CHIPX + CHIPY is divisible by four. Feed only the remaining integer pixel counts in lexicographic order to the original decoder. Publish a digest of the predictions before scoring. The source and mission specifications are public. The algorithm receives no time labels, duration, headers, ordered rows, observation identifiers or aspect information.

## Predictions

**A. At least 10 of 18.** Require a declared direction with no reversal allowed. As in the original study both periods must be within 1% and the centered pointing RMS must be at most 1.5 arcsec. Score all withheld photons within 45 arcsec of the training image center. Use no sky aperture or distance cut relative to the predicted trace. Require at least 100 such events and at least 65% correct within 1% of exposure, using the nearest of 24,000 samples. Compare to shuffled times.

**B. At least 7 of 18.** Require A and a successful prediction of the initial displacement. On the aspect history fit both nominal periods with sine and cosine terms, offset, drift and an exponential at the start or at the end. Fit a shared decay time over 3 to 240 seconds. The start fit must beat the end fit by at least 0.03 arcsec RMS and have amplitude of at least 1.3 arcsec. Require an image-to-aspect vector cosine of at least 0.8 and a ratio of lengths from 0.5 to 2 inclusive.

On the development visit 6519 this mask retained 3,668 correct times among 4,179 withheld events. The pointing RMS of 1.620 arcsec failed both outcomes. We kept the original 1.5 arcsec criterion.

## Frozen files

The new manifest covers the nine original files and the four additions below. Sort all 13 names together and use the [same SHA-256 convention](README.md#frozen-files).

~~~text
manifest.txt       e60f60a083a68d7c2bd4cca80b44a662547a2635e4242005a5451c45d280089f
ClockAudit.py      4e9a62947cad0c10f3b9fd42295327688c498f4e09e3bb54f62de853a8ecccb8
Later-plan.md      8ac09f5c1ea9f8cf59ce74b5054f60f57169745458004823116e41c14a931108
Later-sources.json 2e1dcdeba9e9f800ab7b8b78daf7eaea46d28a1eecd06835a992404098920143
LaterTest.py       14e797bb700008e17cb2cbb0de214d3ff45dc988c4ffb03b6a1604b22e3b3b9e
~~~
