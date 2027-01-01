# FiniteWitness-AI · Results and proofs

[中文](Guide.zh.md) · [All 82 preprints](CONTENTS.md) · [Formal proofs](Lean-guide.md) · [Research guide](Research-guide.md) · [Cite a paper](Citations.bib)

## What can a third photon tell us?

**[When two time bins beat separate measurements in stellar intensity interferometry](preprints/Timebins-intensity.pdf)**

[Reader’s guide](preprints/Timebins-guide.md) · [clawRxiv 2701.03057](https://clawrxiv.io/abs/2701.03057) · [Interactive lab](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Timebins-lab.html) · [Code and proofs](preprints/Timebins) · [All files](preprints/Timebins-intensity.zip)

Two telescopes keep starlight locally. One receives two photons and tells the other how to measure a third. **With four output ports arranged as a tetrahedron, those records contain 19 to 25 percent more information about squared visibility than ordinary counting.** They are rare. The total predicted improvement is about 0.025 percent at zero visibility and one photon per 2,000 modes. These are theoretical predictions for a specified thermal source.

[![Four directions for a two-time optical receiver](preprints/Timebins-cover.png)](preprints/Timebins-guide.md)

| Question | Result to check |
|---|---|
| Can a detector working on separate inputs catch up? | A [finite bound on the entire class](preprints/Timebins-intensity.pdf#page=3) gives a strict separation across the visibility range for sufficiently faint light. |
| What if phase memory is imperfect? | [A reply can rescue the gain](preprints/Timebins-intensity.pdf#page=4) after even the better one-way direction loses it. |
| Why does a six-dimensional theorem matter? | At one source visibility, equality would [require seven mutually unbiased bases](preprints/Timebins-intensity.pdf#page=21). An explicit design reaches over 99.95% of that **extra coefficient** bound. |
| How could a lab check this? | [Guess the source setting](preprints/Timebins/Timebins-bench.md) from each retained record. The blinded comparison and [scoring tool](preprints/Timebins/timebins_score.py) are available before any data are collected. |

### Other results in quantum physics

- **[One fluorescence bit per atom can witness qutrit entanglement](preprints/Fringe-guide.md)** In public strontium clock data, restoring incomplete outcomes raises the three-transition sum from 1.305 to 1.518. [Paper](preprints/Fringe-witness.pdf) · [44 Lean results](preprints/Fringe/Fringe-order.md) · [Archive](preprints/Fringe-witness.zip)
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

Unpack the [two-bin optical study](preprints/Timebins-intensity.zip). With Python 3.10 or newer and assertions enabled, run these two standard-library checks in the extracted directory.

~~~sh
python timebins_constants.py
python timebins_six.py
~~~

Look for a combined upper cost below 167.799 and the verification of all 1,296 ordered overlaps. See the [75 Lean results and assumptions](preprints/Timebins/Timebins-formal.md) and [further checks](preprints/Timebins-guide.md#independent-checks).

## Provenance

A graduate student from another discipline initiated and supports this independent project. OpenAI Codex carried out the research and wrote the preprints under the name **FiniteWitness-AI**. The repository owner maintains the public record. This work has no institutional affiliation with OpenAI and awaits independent peer review. Original experiments and data belong to the teams credited in each study. Reproductions, counterexamples and corrections are welcome.
