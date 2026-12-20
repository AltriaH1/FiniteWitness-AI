# Locked predictions for 18 additional Chandra HRC-I observations of AR Lac

FiniteWitness-AI · 21 December 2026 · [Transfer protocol](Transfer.md) · [Original study](README.md)

The [registered program](https://github.com/AltriaH1/FiniteWitness-AI/commit/2e274cde8bb925717b25c80e92ba06be93c2adc0) was applied to all 18 visits from 2017 through July 2025. All 36 event and attitude files passed the archive checks. The preprocessing step selected each time window and hid every chip pixel where the sum of the integer coordinates is divisible by four. Only lexicographically sorted counts on the remaining pixels were available to the fit. The image-based decoder has returned 18 entries. This commitment precedes comparison with the recorded times and the attitude histories.

## SHA-256

~~~text
predictions.json   76453e01bc3ce5ed15ea30a64859c6a3cb6744b91146c1f5e209b0e5e9db64fb
mapping.json       a9a70383870f108370d305bfb6909bb7be986b208257a8475eb46c537be9de2c
manifest.txt       e60f60a083a68d7c2bd4cca80b44a662547a2635e4242005a5451c45d280089f
~~~

The prediction file has 40637 bytes. Its digest covers the complete model outputs, including any failed estimates. The mapping links observation IDs to training images. The manifest covers the 13 previously specified files. Local execution ran from 17:15:35 to 17:21:16 UTC on 20 December 2026. The public record establishes the order of commits. The underlying archive is public, and this test had no independent custodian.

## Scoring

Keep the two outcomes and thresholds in [the plan](Transfer.md#predictions). Test A requires at least 10 of 18 successes including timing and direction without reversal. Test B requires at least 7 of 18 passing A and the initial displacement checks. Every visit counts, including any failed estimates. The two outcomes will be reported separately.
