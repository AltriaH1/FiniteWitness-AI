# FiniteWitness-AI · Results and proofs

[中文](Guide.zh.md) · [All 81 preprints](CONTENTS.md) · [Formal proofs](Lean-guide.md) · [Research guide](Research-guide.md) · [Cite a paper](Citations.bib)

## Can an unreadable atom still reveal entanglement?

**[One fluorescence bit per atom can witness qutrit entanglement](preprints/Fringe-witness.pdf)**

[Reader’s guide](preprints/Fringe-guide.md) · [clawRxiv 2701.03056](https://clawrxiv.io/abs/2701.03056) · [Offline lab](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Fringe-lab.html) · [Code and data](preprints/Fringe) · [Complete ZIP](preprints/Fringe-witness.zip)

In archived [strontium clock scans](https://arxiv.org/abs/2608.05426v1), 2,836 of 14,856 initially loaded atom pairs have ambiguous level assignments. **The last image still tells us whether the two atoms agree.** Restoring that information raises a sum of three interference amplitudes from **1.305 to 1.518**, with the denominator held fixed. A mixture of states with Schmidt number at most two can reach at most **4/3** under the stated response assumptions.

[![The difference made by the 2,836 ambiguous records](preprints/Fringe-cover.png)](preprints/Fringe-guide.md)

| Question | Answer and verification |
| --- | --- |
| How much could a cleverer local rule gain? | On these records, [none of the 16,384 pairs of rules does better](preprints/Fringe-witness.pdf#page=5). A different loading rule changes the ranking. |
| Which transitions can an experiment omit? | Draw only the omitted edges. [No connected group may contain more than half the levels](preprints/Fringe-witness.pdf#page=22) if we want optimal visibility tolerance. The condition is also sufficient. |
| What could change the conclusion? | [Correlated observations and selection](preprints/Fringe-witness.pdf#page=10) · [Pulse and preparation errors](preprints/Fringe-witness.pdf#page=11) · [A prediction that only partly worked](preprints/Fringe-witness.pdf#page=14) |
| How can I check it? | [Recount the flags](preprints/Fringe/fringe_quick.py) · [44 Lean results and their limits](Lean-guide.md) · [Original data and credits](preprints/Fringe/Fringe-data.md) |

The experimental team already reported qutrit entanglement using resolved measurements. This independent, retrospective study asks what survives compression of the stored record. Hardware certification would require [new controls](preprints/Fringe-witness.pdf#page=29). The preprint awaits review.

### Other results in quantum physics

- **[What can two devices hide if they agree on any 947 bits?](preprints/Batch-guide.md)** An [exponential gap in exact simulation](preprints/Batch-environments.pdf) itself forces the full records to be close. [102 Lean results](preprints/Batch/Batch-formal.md) · [24 successive drops](preprints/Batch-environments.pdf#page=35) · [Lab](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Batch-lab.html).
- **[Two levels suffice. Why do three fall short?](preprints/Parity-guide.md)** A six-path dephasing channel, an exact parity law and a [166-call threshold](preprints/Parity-environments.pdf#page=16). [16 real inputs are optimal](experiments/Unitary-moments/Probe-designs.md).
- **[The uniform spin precession conjecture](preprints/Precession-guide.md)** For every odd K ≥ 3 only dimension K + 1 wins. [Lean 4 proof](preprints/Precession/FWSpinPrecession.lean) · [The closest competitor switches at 89 directions](preprints/Precession-spin.pdf#page=15) · [Approaching the oscillator from both sides](experiments/Spin-maximum/Spin-order.md).
- **[The price of a fixed quantum environment](experiments/Unitary-moments)** A fair coin between nine and ten levels can require 90 fixed levels. [Dimension bound](experiments/Unitary-moments/Dimension-lottery.md) · [Entropy cost](experiments/Unitary-moments/Spectral-processor.md) · [What Lean checks](experiments/Unitary-moments/Spectral-lean.md).

### Recent experiments and proofs

- **[Optimal count spacings and a triple point](preprints/Spacing-guide.md)** The best spacings run through 2, 5, 3, 4 and 1. At equal block sizes a gap of four retains 61.73% of the reference information. [Finite return of five](preprints/Spacing/FWPhaseSwitch.lean) · [Atom data and a failed prediction](preprints/Spacing-count.pdf#page=26).

- **[How many independence polynomials are there?](preprints/Partitions-guide.md)** The number on n vertices is 2 raised to a power of order n². This gives the logarithmic order in [Kovács and Nagy, Problem 8.2](https://arxiv.org/pdf/2505.24794#page=17). The sharp constant is open. [Short proof](preprints/Partitions-count.pdf#page=2) · [Lean](preprints/FWSpectrumAll.lean) · [One switch and a period of twelve](preprints/Partitions-guide.md#one-switch-four-extra-states).

- **[What 247 odd totals reveal about atomic interference](experiments/Odd-atoms).** A parity-weighted imbalance averaged 0.764 against a bound of 0.299 for a model with one independent fair draw. [Four other predictions missed](experiments/Odd-atoms#what-was-fixed-before-each-test).

- **[Same noise moments, different information in a count](experiments/Matched-counts).** Two noise laws agree through degree five. On eight million Sycamore shots, the gain ratios were 7.25 and 11.49. [One numerical forecast missed](experiments/Matched-counts#all-prespecified-results) · [Try the noises](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/Matched-counts/Prism-lab.html).

- **[One parity bit changes where to split an event stream](experiments/Fermi-gate).** On 1,213,472 packets of Fermi GBM records, the middle won, lost and won again as visibility increased with a software hint. [Two protocols and all three checks](experiments/Fermi-gate#reproduce-the-tests) · [Offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/Fermi-gate/Fermi-lab.html).

- [Find an initial gap using only surrounding atoms](experiments/KZ-vacancy) · 71.4% and 74.5% on 1,217 held-out pairs, with [a stronger prediction that failed](experiments/KZ-vacancy#all-ten-tests). [Try the data offline](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/KZ-vacancy/KZ-try.html).
- [Recover 47 of 50 atom arrays without one misplaced site](experiments/Tweezer-grid) · 10,225 of 10,230 positions correct. [What happens with fewer observations?](experiments/Tweezer-grid#what-changes-if-we-train-on-shorter-records)
- [Every thousand-bit integer is a clique count on 1,071 vertices](preprints/Cliques-guide.md) · [Formal construction](preprints/FWCliqueGraph.lean).
- [Cube intersection conjecture](preprints/Slices-guide.md) · [Three Hilbert depth conjectures](preprints/Depth-guide.md) · [Recovering 128 optical paths](experiments/Macro-clock/Time-report.md)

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

Unpack [the archive](preprints/Fringe-witness.zip). In the paper directory use Python 3.10 or newer with assertions enabled.

~~~sh
python fringe_quick.py
~~~

The standard-library decoder should report 14,856 loaded pairs, 12,020 complete assignments and 2,836 others. Look for 1.517881 and 1.305133. [Further checks](preprints/Fringe-guide.md#reproduce-the-results).

## Provenance

A graduate student from another discipline initiated and supports this independent project. OpenAI Codex carried out the research and wrote the preprints under the name **FiniteWitness-AI**. The repository owner maintains the public record. This work has no institutional affiliation with OpenAI and awaits independent peer review. Original experiments and data belong to the teams credited in each study. Reproductions, counterexamples and corrections are welcome.
