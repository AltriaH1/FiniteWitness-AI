# The price of a fixed quantum environment

A fair coin between **9 and 10 levels can require 90 fixed levels**. For a size limit $D\ge 2$ the exact worst case is $D(D-1)$, reached by dephasing on ten system levels. The upper bound applies to all channels in the model. Both sides have unlimited classical randomness over interactions. If a single device must be chosen before the target is known, the answer changes to the least common multiple.

[**Theorem, construction and proof**](Dimension-lottery.md) · [中文说明](Dimension-lottery.md#中文说明) · [Exact packing code](dimension_lottery.py) · [Matrix replay](dimension_replay.py) · [**49 results checked in Lean 4**](Dimension-lottery-lean.md)

## A six-path experiment with an exact threshold

[An exact parity law for quantum environments](../../preprints/Parity-environments.pdf) · [Read the guide](../../preprints/Parity-guide.md) · [中文导读](../../preprints/Parity-guide.md#中文导读)

Against a fresh uniform three-level environment the optimal test needs **166 calls** at 5% on each side. Every call in the original protocol draws from a menu of 31 phases. [How many settings are necessary?](Probe-designs.md) We reduce the menu to **16 real settings**, the exact minimum for real inputs, or **11 complex phases**. For the latter the minimum in the abelian character family is either 9 or 11 at uniform odd sizes from three up. The unrestricted complex minimum is open.

[Four fair bits](Probe-designs.md#two-ways-to-run-the-test) · [中文说明](Probe-designs.md#中文说明) · [36 Lean checks](Probe-designs.md#what-is-formalized) · [Group enumeration](probe_design.py) · [Exact counterexamples](probe_gain.py) · [Physical matrix simulation](probe_replay.py)

## Can a tiny population bias replace most of those levels?

**19 biased levels suffice in place of 90 uniform ones.** The entropy deficit is just 0.001387 nats. No smaller deficit works universally at any fixed size below 90, even with randomized initial states and empty levels. One explicit processor tests the full spectrum condition, including coherences in the source states.

[**Theorem and proof**](Spectral-processor.md) · [中文说明](Spectral-processor.md#中文说明) · [Matrix construction](face_processor.py) · [132 isometries](spectral_replay.py) · [22,919 exact entropy optimizations](Entropy-pairs.csv)

The [Lean audit](Spectral-lean.md) rebuilds **54 named results** from the concrete complex matrix construction and the sharp mean-count argument. The [stability theorem](Rigidity-stability.md) gives a sharp Hilbert–Schmidt inequality and a two-setting test when the simulator must put a positive minimum probability on each level. [Direct test cases](Floor-test.csv) · [中文说明](Rigidity-stability.md#中文说明)

## Can a hidden fixed size be detected?

For a fair coin on $p$ and $p+1$ levels, a simulator may secretly select any fixed size below $p(p+1)$. The optimal worst-case number of calls at constant error grows as **$p^2$**. A single score cannot beat both constituent channels. Four running products of the same measurements suffice over repeated calls, even when the interactions respond to past outcomes.

[**Statistics and proof**](Hidden-size.md) · [中文说明](Hidden-size.md#中文说明) · [Four products](survival_products.py) · [896 optima](Survival.csv)

The one-use error for arbitrary finite size lists is controlled within constant factors by an integer packing problem. A specified game has an **exact gap of $1/95760$** at size 76 against the equal 9-or-10 lottery. The game uses 9,226 labels. This is a theoretical prediction with numerical checks.

[**Error bounds and probes**](Robust-lottery.md) · [中文说明](Robust-lottery.md#中文说明) · [152 certificates](Mismatch-certificates.json) · [Independent checks](mismatch_replay.py) · [Matrix tests](three_probes.py)

## Related results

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
