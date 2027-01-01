# What the Lean proof covers

**39 named results in eight files.** The central theorem [FWF.qutrit_grid](FWFFourier.lean) bounds the sum of three recovered second harmonics by 4/3. It takes as input a finite ensemble of two-term complex Schmidt expansions, a grid with four vanishing moments and three harmonic response equations with bounded complex gains. Mixture weights may vary between components but are shared across the three transitions. The proof permits phases and gains to differ across components and transitions. No experimental values enter it.

| Source | Verified statement | Scope |
|---|---|---|
| [FWFBound](FWFBound.lean) | Diagonal amplitude budget and 4/3 inequality | Normalized Schmidt vectors and coefficients supplied. Orthogonality is unnecessary for the upper bound. |
| [FWFMixture](FWFMixture.lean) | Upper bound for finite mixtures, contraction for a bounded diagonal readout | The physical reduction to the four readout terms is in the paper. |
| [FWFFourier](FWFFourier.lean) | Exact extraction and the three-transition ceiling | Unit magnitude and vanishing moments of the grid are hypotheses. |
| [FWFDimension](FWFDimension.lean) | General complete-graph ceiling and the two-group inequality for a tree edge | The score uses ordered off-diagonal magnitudes. The tree construction and its extremality are proved on paper. |
| [FWFEnvelope](FWFEnvelope.lean) | Sharp scalar phase envelope, implication from the amplitude sum alone and penalty identity | Starts after alignment of the three cyclic entries and use of positivity on the other two Fourier vectors. |
| [FWFTransport](FWFTransport.lean) | Polynomial inequality for a tilted transition | Assumes the rank-two linear bound and the modulus perturbation from the paper. |
| [FWFLog](FWFLog.lean) | Finite conditional-mean identity, positivity and global log tangent inequality | No assumption of independent atoms within the record is used. |
| [FWFPlane](FWFPlane.lean) | Deterministic aggregation of the tangent with an absolute residual and disk directions | The optimizer need not solve the problem exactly. |

**Outside Lean.** No file claims to certify the apparatus, input data, acquisition order, model adequacy, novel priority or a full statistical theorem. Matrix decompositions, probability arguments beyond the stated identities, channel hypotheses, spectral and graph theory and the experimental inference are given as written arguments. The integer interval checker is separate Python code. Agreement with the pinned versions of the raw files is checked by digests, not inferred from these results.

## Replay

In a project with Lean and Mathlib v4.22.0 already built, run `lake env python /absolute/path/to/fringe_lean.py`. The script uses the adjacent eight sources, writes an audit in a new build directory and rejects compiler warnings, incomplete proofs and extra axioms. Standard permitted axioms are propositional extensionality, classical choice and quotient soundness. The numerical checks do not require Lean.

## 中文说明

这八个文件检查了三条干涉曲线的二次谐波总和为什么不能超过 4/3，以及若干配套不等式。把它们用于实物时，需要初态可比、测量保留规定的相位响应、跨实验记录的统计条件成立。Lean 无法根据公式判定这些前提在仪器上成立。数值由独立的区间程序核验，原文另有手写证明和适用范围。
