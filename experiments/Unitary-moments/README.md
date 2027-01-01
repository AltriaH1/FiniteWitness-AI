# The price of a fixed quantum environment

A fair coin between **9 and 10 levels can require 90 fixed levels**. For a size limit $D\ge 2$ the exact worst case is $D(D-1)$, reached by dephasing on ten system levels. The upper bound applies to all channels in the model. Both sides have unlimited classical randomness over interactions. If a single device must be chosen before the target is known, the answer changes to the least common multiple.

[**Theorem, construction and proof**](Dimension-lottery.md) · [中文说明](Dimension-lottery.md#中文说明) · [Exact packing code](dimension_lottery.py) · [Matrix replay](dimension_replay.py) · [**49 results checked in Lean 4**](Dimension-lottery-lean.md)

[**Distances and one-use tests**](Schur-distance.md) · [**Four unitary moments**](Four-phases.md) · [Lean](FWDistanceSchur.lean) · [中文一](Schur-distance.md#中文说明) · [中文二](Four-phases.md#中文说明)

## A qubit or a qutrit can beat either fixed choice

At an eight-level target a lottery over maximally mixed environments of sizes 2 and 3 has diamond error **below 0.00112**. Every fixed size up to three has error **above 0.00115** even in the ordinary operator norm. Both models allow arbitrary classical randomization over the interactions. Three is the first possible size budget for such a separation.

[**Argument and model**](First-budget.md) · [中文说明](First-budget.md#中文说明) · [Rational certificates](first_budget.py) · [Direct matrix replay](first_budget_replay.py)

## The best simulator and a fixed one behave differently

We propose an answer to [Harris et al., Remark 3.11](https://arxiv.org/pdf/1807.06491#page=13). The completely bounded distance from a depolarized Schur channel to mixed unitaries is at most **1.5 times** the ordinary distance. A specified competitor can instead have an unbounded ratio. One randomized experiment with a small quantum reference recovers almost all the ideal advantage against every competitor simultaneously.

- [Proof and context](Schur-distance.md)
- [56 channel checks](Distance-checks.csv) · [Recompute the probabilities](channel_distances.py) · [Exact grouping checks](reference_colors.py)
- [35 Lean results](distance_lean.py) for the operator inequalities and recursive grouping. See the proof for scope.

## Four unitaries admit a classical phase model

[**Read the proof**](Four-phases.md) · [中文说明](Four-phases.md#中文说明) · [Reconstruction code](four_phases.py) · [288 numerical checks](Four-checks.csv)

**Proposed resolution of the four-unitary closedness question.** Any table of pair correlations from four unitaries in a tracial algebra can be reproduced by sampling at most 13 lists of four complex phases. A two-paragraph spectral argument gives the mechanism. An independent finite construction bounds the error when the state is only approximately invariant.

The question is listed after Theorem 2.5 on [page 6 of Musat's survey](https://arxiv.org/pdf/2512.00432#page=6). The proof concerns pair moments, and makes no claim about arbitrary products of the four operators. External review and references to earlier solutions are welcome.
