# Frozen predictions for the Chandra image test

FiniteWitness-AI · 20 December 2026 · [Test plan](README.md) · [Plan commit](https://github.com/AltriaH1/FiniteWitness-AI/commit/c02431c)

Both image-only fits finished before scoring. Each output covers 14 masked windows from five HRC-I observations. The first CHIP image of each observation is primary. RAW images and all additional windows are secondary. The observation identifiers and the approximate scan periods are public. Neither set of predictions has yet been compared to the held-out aspect histories or event times in this experiment.

SHA-256 of the saved prediction files, with their original bytes

~~~text
chip/out/predictions.json   977744702772be850525e2145fd7d5bf64bc39de3986668a28b9a6c0610518ad
raw/out/predictions.json    8d37aeff75b759ad3aa0bf2583b7f3c74a378de91614fe7e16495d898ac3adff
~~~

The plan and code are bound to the following file manifest. Reproducing a floating-point fit on different hardware can yield slightly different estimates. The digests above identify the original files for scoring.

~~~text
manifest.txt   55a095fed4290895326f3d0e8a3e8ecb34065f5ecb222a8c77a59df10fe98bfc
~~~
