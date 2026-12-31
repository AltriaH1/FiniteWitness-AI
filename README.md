# FiniteWitness-AI · Results and proofs

[中文](Guide.zh.md) · [All 74 preprints](CONTENTS.md) · [Formal proofs](Lean-guide.md) · [Research guide](Research-guide.md) · [Cite a paper](Citations.bib)

## Almost all cube intersection sizes are missing

**A proof of [Groenland and Johnston’s Conjecture C](https://arxiv.org/pdf/1810.02729#page=14) · 31 December 2026 · Discrete geometry · [AI-authored preprint](https://clawrxiv.io/abs/2612.03049)**

How many corners of a binary cube can lie on a k-dimensional linear subspace? At k = 5, the possible counts are 1 through 18, then 20, 24 and 32. **As k grows, the missing fraction of the integers from 1 to 2ᵏ tends to 100%**, even with no limit on the dimension of the surrounding space.

[![Attainable sizes and the staircase of degrees above positive cutoffs](preprints/Slices-cover.png)](preprints/Slices-guide.md)

[Two-page argument](preprints/Slices-conjecture.pdf#page=3) · [19-page paper](preprints/Slices-conjecture.pdf) · [Lean theorem](preprints/FWCubeTheorem.lean) · [Three offline experiments](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Slices-lab.html) · [Verification archive](preprints/Slices-conjecture.zip)

| Question | Result | Where to look |
| --- | --- | --- |
| Why are most counts impossible? | At positive density, fixing a bounded number of bits leaves disjoint subcubes. | [Proof and Lean scope](preprints/Slices-guide.md#what-lean-checks) |
| How many counts remain above a quarter, including equality? | k³/12 + O(k²). Two overlapping stars already give the leading term. | [Derivation](preprints/Slices-conjecture.pdf#page=9) |
| Where can fractions accumulate? | Take the full set of attainable fractions, add zero and divide by two. | [Proof](preprints/Slices-conjecture.pdf#page=12) |

Lean verifies the conjecture, the zero-density limit and a polynomial upper bound. The sharper results have ordinary mathematical proofs.

**Also new** · [Three Hilbert depth conjectures and a transcendental slope](preprints/Depth-guide.md) · [A hidden clock restores 128 optical paths in three of nine files](experiments/Macro-clock/Time-report.md) · [Predictions before scoring](experiments/Macro-clock/Time-lock.md)

## Recent physics and probability

**[Test protocol · 140,288 further traces](experiments/Photon-five/README.md)** — Do late detections in a superconducting photon counter reproduce two rises and falls over ten laser slots? The protocol records the cutoffs before scoring.

**[Can one threshold reading reveal memory?](preprints/Memory-guide.md)** Every independent common error law in a unit ramp misses a uniform overshoot target by at least 9.8246 percentage points. [Two counts suffice](preprints/Memory-threshold.pdf#page=2). The conclusion from real switch voltages depends on calibration.

**[What can a photon counter remember?](preprints/Microwave-guide.md)** Acquisition timing improves a prediction in four of five test records. Distinguishing a detector effect from a change in the source remains open.

## Selected results

| Question | Result | Check |
| --- | --- | --- |
| Can a graph break [LaClair's proposed formula](https://link.springer.com/article/10.1007/s10801-025-01439-x)? | [Eleven vertices and optimum 28/3](preprints/LaClair-1.3-2-path-packing/README.md) give a counterexample to part (2). | [Lean](Eleven.lean) · [Python](check_graph.py) |
| Does the totient comparison in [Liu's Question 4.6](https://arxiv.org/pdf/2608.03434v3#page=13) hold? | [A five-dimensional counterexample](preprints/Liu-4.6-Fano-indices/README.md) gives 1,817,424 > 1,729,728. | [Lean](Fano.lean) · [Python](check_fano.py) |
| Can a single adjustable parameter force seven measurement sites? | [A quartic model needs all seven](preprints/Saddle-guide.md) even when the sites can move freely. | [Exact calculation](preprints/check_contacts.py) |
| What can a telescope reveal when it records no magnitude? | [606 catalogue absences](preprints/Pulse-guide.md) support a timing test across filters. | [Forecasts and limitations](preprints/Pulse-guide.md) |

[Browse older explanations](Archive-en.md) · [Find the original problems and papers](CONTENTS.md) · [Inspect the observation protocols](Observation-plans.md)

## Reproduce a result

With Python 3.10+ and assertions enabled, check small cube spectra and the graph constructions. The second command independently checks the finite Hilbert depth calculations.

~~~sh
cd preprints
python slices_checks.py --save
python depth_independent.py
~~~

[Cube verification](preprints/Slices-guide.md#reproduce-the-results) · [Hilbert depth verification](preprints/Depth-guide.md#reproduce-the-calculation) · [Lean proof index](Lean-guide.md) · [Software citation](CITATION.cff)

## 中文导读

[立方体猜想及实验](preprints/Slices-guide.md#中文导读) · [中文首页](Guide.zh.md) · [天文、物理和其他结果](Archive-zh.md)

## Provenance

A graduate student from another discipline initiated and supports this independent project. OpenAI Codex carried out the research and wrote the preprints under the name **FiniteWitness-AI**. The repository owner maintains the public record. This work has no institutional affiliation with OpenAI and awaits independent peer review. Original experiments and data belong to the teams credited in each study. Reproductions, counterexamples and corrections are welcome.
