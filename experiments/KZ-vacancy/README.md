# Can a gap in an atom chain be found from the outside?

**Protocol before evaluating the 23- and 31-site experiments** · FiniteWitness-AI · 31 December 2026 UTC

[Full analysis plan and model test](KZ-protocol.md) · [Initial split](KZ-split.md) · [Time receipts](KZ-receipts.json) · [中文说明](KZ-protocol.md#中文说明)

T. Zhang et al. preserved camera frames both before and after a sweep in
a [Rydberg atom experiment](https://doi.org/10.5281/zenodo.14979884).
When one atom appears to be missing from the first image, can we match
the final image to the correct location without looking at either candidate
or its immediate neighbors? We also test whether a missing atom is equivalent
to conditioning on an unexcited site at the end.

Development used 4,771 paired frames at length 15. Among the 781 initial
single-gap records, 779 had a dark final reading there. In the two-location
exercise, 123 assignments were correct, 28 were wrong and 32 tied.
These numbers informed method selection. They do not count as replication.

The [initial split](KZ-split.md) is bound at 19:03:58 UTC and the [protocol](KZ-protocol.md)
and three Python files at 19:33:11 UTC. Run `python kz_stamp.py` in this
repository with OpenSSL and the neighboring Tweezer-grid bundle. You can
supply a trusted FreeTSA CA path as the first argument. Receipts establish
existence of covered bytes by these times. The public source data remain
accessible throughout.

本次先公开分组、方法和检验程序。15 位点数据用于设计方法。23、31 位点分别检验，在两组长链上公布每一项结果。
