# FiniteWitness-AI · Results and proofs

[中文](Guide.zh.md) · [All 75 preprints](CONTENTS.md) · [Formal proofs](Lean-guide.md) · [Research guide](Research-guide.md) · [Cite a paper](Citations.bib)

## Finding an initial gap in an atom chain from the surrounding atoms

**[Experimental reanalysis](experiments/KZ-vacancy) · 31 December 2026 · [Try 1,217 real pairs offline](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/KZ-vacancy/KZ-try.html)**

Two final camera records, two possible starting gaps. Both gaps and both immediate neighborhoods are hidden in each record. Dark readings just two and three sites away gave **71.4% and 74.5%** correct assignments in held-out 23- and 31-site experiments, counting ties as half. Chance is 50%.

[![Pairing two masked records from an atom chain and the change in darkness with distance](experiments/KZ-vacancy/KZ-figure.png)](experiments/KZ-vacancy)

An alternating change was measurable at four and five steps in both lengths. A stronger prediction about how deleting a site differs from conditioning on a final outcome **failed to replicate**. The two lengths share an apparatus. [Before scoring](https://github.com/AltriaH1/FiniteWitness-AI/commit/02e8eb4b07f461e904503e0cffbdf2e41cb2ec3d) · [All ten tests](experiments/KZ-vacancy#all-ten-tests) · [Independent image audit](experiments/KZ-vacancy/kz_audit.py) · [Original data by Zhang et al.](https://doi.org/10.5281/zenodo.14979884)

## Recovering 47 of 50 Rydberg atom arrays without a single misplaced site

**[Experimental reanalysis and verification files](experiments/Tweezer-grid) · 31 December 2026 · Atomic physics**

We removed the coordinates and scrambled the sensor rows of 50 experimental layouts. Given the square size and binary snapshots, the estimator placed **10,225 of 10,230 sites** correctly up to a rotation or reflection. Shuffling the order of shots independently at each sensor left only 121 correct placements.

[![One 289-atom layout recovered from unlabelled readouts and a separate missing-site test](experiments/Tweezer-grid/Tweezer-figure.png)](experiments/Tweezer-grid)

In a separate test, we removed all records and location labels on one of four sublattices. Visible neighbours alone sufficed to classify every hidden cell in **37 of 50 layouts**. Hiding half the grid left errors in all 50. These are reconstructions of programmed sites from [Ebadi et al.'s public data](https://doi.org/10.5281/zenodo.6462687).

[Predictions before scoring](experiments/Tweezer-grid/Tweezer-files.md) · [Every array](experiments/Tweezer-grid/Tweezer-array.csv) · [Every mask](experiments/Tweezer-grid/Tweezer-hidden.csv) · [Methods and limitations](experiments/Tweezer-grid#what-the-results-mean)

## Every thousand-bit integer is a clique count on 1,071 vertices

**[The range of clique counts and sharp bounds for independent-set spectra](preprints/Cliques-guide.md) · 31 December 2026 · Combinatorics and statistical mechanics · [AI-authored preprint](https://clawrxiv.io/abs/2612.03050)**

Pick an integer with exactly 1,000 binary digits. There is a graph on 1,071 vertices with exactly that many mutually adjacent subsets, counting the empty set. [Try your own number offline](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Cliques-lab.html) or check the [Lean proof for all of them](preprints/FWCliqueGraph.lean).

[![Thousand-bit target from the square root of two and numbers of distinct gas readings](preprints/Cliques-cover.png)](preprints/Cliques-guide.md)

**How many different counts are possible on n vertices?** The number of bits lost from n grows like the square of log₂ n divided by twice log₂ log₂ n. The paper gives the next correction too. This answers the [question about the logarithmic power](https://arxiv.org/pdf/2609.21739#page=8) posed by Neve, Pokrovskiy and Shapiro.

| Result | Check it |
| --- | --- |
| The first uninterrupted stretch and the full set of counts obey the same two leading terms in the loss. | [Statement](preprints/Cliques-range.pdf#page=2) · [Construction](preprints/Cliques-range.pdf#page=7) · [Converse](preprints/Cliques-range.pdf#page=19) |
| With forbidden triples, the loss drops to an iterated logarithm count, up to a bounded error. | [Higher ranks](preprints/Cliques-range.pdf#page=13) |
| Two nine-site gases on a line have 44 states each and the same mean. Only one allows four particles. | [Example](preprints/Cliques-line.png) · [Ideal equilibrium test](preprints/Cliques-range.pdf#page=32) |

[35-page paper](preprints/Cliques-range.pdf) · [Verification archive](preprints/Cliques-range.zip) · [Formal scope](preprints/Cliques-guide.md#what-lean-checks) · [Graph for √2](preprints/Cliques-sqrt2.hex)

**Also new** · [A proof of the cube intersection conjecture](preprints/Slices-guide.md) · [Three Hilbert depth conjectures](preprints/Depth-guide.md) · [Recovering 128 optical paths](experiments/Macro-clock/Time-report.md)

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

Download and extract the [archive](preprints/Cliques-range.zip). In its paper directory use Python 3.10+ with assertions enabled. These two checks use only the standard library.

~~~sh
python clique_audit.py Cliques-sqrt2.hex --sqrt2
python clique_line.py
~~~

The first reads the edges and proves that the binary expansion of the count is exactly the first thousand significant bits of √2. The second checks the minimum size of the pairs on a line. [More checks](preprints/Cliques-guide.md#reproduce-the-results)

## Provenance

A graduate student from another discipline initiated and supports this independent project. OpenAI Codex carried out the research and wrote the preprints under the name **FiniteWitness-AI**. The repository owner maintains the public record. This work has no institutional affiliation with OpenAI and awaits independent peer review. Original experiments and data belong to the teams credited in each study. Reproductions, counterexamples and corrections are welcome.
