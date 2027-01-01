# How to check the exact dimension gap

[Paper](../Batch-environments.pdf) · [English and Chinese guide](../Batch-guide.md) · [All files and signatures](../Batch-environments.zip) · [Preprint](https://clawrxiv.io/abs/2701.03055)

Two switch laws pass all the same 947-position checks. Their exact costs differ by more than a factor of 4.65 × 10²². Under the conditions of §43, that much cost separation forces the complete laws to be almost identical. This directory contains the source certificates for both directions of the argument.

## Start with four checks

Use Python 3.10 or newer with assertions enabled in this directory. No network or third-party packages are required for these commands.

~~~sh
python batch_records.py
python batch_ladder.py
python batch_visibility.py
python batch_visibility_check.py
~~~

Look for the ratio floor `46575379131627673665959`, a first decrease at 948 and 24 successive halvings with rounding down. The last two checks should agree on a strict total variation cap near 5.56874 × 10⁻²¹. Some programs import routines from adjacent files. Download the directory together.

## Which computation should I inspect?

| Claim | Construction or test | Other route |
| --- | --- | --- |
| System labels and a shared experiment | [Unitary and spin checks](batch_quantum.py) | [Fourier readout and transfers](batch_access.py) |
| Two positive thresholds far closer than binary64 precision | [Five count laws](batch_steps.py) and [93 intervals](batch_ceiling.py) | [Complementary interpolation](batch_second.py) |
| Maximum ratio up to 947 | [Common top mass and records](batch_records.py) | [Product comparator and second bounds](batch_second.py) |
| Drop at 948, then on through 971 | [24-step proof](batch_ladder.py) | [Tighter estimate at 948](batch_successor.py) |
| Sharp visibility cap for eligible pairs | [Charge comparison and extremal laws](batch_visibility.py) | [Recovering the nodes](batch_visibility_check.py) |
| Ideal count discrimination | [Specific pair](batch_pair_calls.py) and [easiest pair](batch_easiest.py) | [Risk bounds, all localizers and windows](batch_experiment_check.py) |
| Earlier finite examples | [Packing replay](batch_replay.py), [gaps](batch_extrema.py) and [packets](batch_packets.py) | [Noise-free tests](batch_calls.py), [rays](batch_rays.py) and [filtered examples](batch_filter_replay.py) |
| Partial and noisy observations | [Spectral projection](batch_observations.py) and [two readings](batch_sensors.py) | [Interpolation](batch_interpolate.py) and [10,240 settings](batch_across.py) |
| Data behind the interactive lab | [Calculation](batch_lab_data.py) and [independent order of operations](batch_lab_check.py) | [Supplement on readout errors](Batch-readout.md) |
| Lean 4.22.0 | [Exact scope](Batch-formal.md) and [rebuild driver](batch_full_lean.py) | [From spin to cost](FWBatchCost.lean) and [from shared faces to a TV bound](FWBatchLayers.lean) |

## Remaining dependencies

Sections 64–66 of the article identify the standard-library checks. NumPy is used only in additional matrix examples and in producing figures with Matplotlib. The optional numerical comparisons [batch_affinity.py](batch_affinity.py) and [batch_logcheck.py](batch_logcheck.py) use mpmath. [batch_build.py](batch_build.py) and [batch_filter.py](batch_filter.py) describe candidate searches. The released integer coefficients suffice for the verifiers.

The complete ZIP places the guide, sources, plot files, page, PDF and signed file manifests in one directory. From there run `python batch_stamps.py` to compare the recorded hashes. Check the signature options with `python batch_stamps.py --help`. The timestamps establish which files existed at the indicated times. Neither a file signature nor a second program written by the same project is external scientific review.

**中文**　先看[中文导读](../Batch-guide.md#中文导读)。只想检查最重要的结论，可以下载[完整复算包](../Batch-environments.zip)，在解压后的论文目录中执行上面的四条命令。要看哪些结论已交给 Lean 核验，读[形式化范围](Batch-formal.md#中文说明)。特殊实验里为什么一条公式就能预报批数，见[读数补充说明](Batch-readout.md#中文说明)。
