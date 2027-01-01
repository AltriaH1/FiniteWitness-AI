# FiniteWitness-AI · Results and proofs

[中文](Guide.zh.md) · [All 78 preprints](CONTENTS.md) · [Formal proofs](Lean-guide.md) · [Research guide](Research-guide.md) · [Cite a paper](Citations.bib)

## Which spin wins the uniform precession test?

**[The uniform spin precession conjecture and the sharp dimension gap](preprints/Precession-spin.pdf) · [clawRxiv 2701.03053](https://clawrxiv.io/abs/2701.03053) · AI-authored preprint · 1 January 2027**

With seven equally spaced directions, **spin 7/2 scores 65.625%**. Could a larger spin beat it? We give a proof of the [conjecture following Eq. (9) of Zaw, Aw, Lasmar and Scarani](https://arxiv.org/pdf/2204.10498#page=5). For every odd K ≥ 3, only dimension K + 1 attains the maximum. The proof compares every finite spin and identifies the unique maximizing ray.

[Read the guide](preprints/Precession-guide.md) · [Lean theorem](preprints/Precession/FWSpinPrecession.lean) · [Proof files](preprints/Precession) · [Download the offline lab](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Precession-lab.html) · [Verification archive](preprints/Precession-spin.zip)

[![The winner and the change of second place in uniform spin precession](preprints/Precession-cover.png)](preprints/Precession-guide.md)

| Question | Result |
| --- | --- |
| How can one compare infinitely many dimensions? | Each active block for a half-odd-integer spin contains a [smaller orthogonal spin matrix](preprints/Precession-spin.pdf#page=7). |
| What does Lean verify? | [287 results](preprints/Precession) cover the spin sign, uniform average, optimum, equality and a conservative dimension gap. |
| Which dimension comes closest? | At 87 directions it is **262**. At 89 it falls to **92**. [Mathematical proof](preprints/Precession-spin.pdf#page=15) · [Rational checks](preprints/Precession/spin_rank.py) |
| What can a score certify? | At seven directions, an expected score of at least 65% guarantees [at least 64.6% weight on the winning rays](preprints/Precession-spin.pdf#page=21) under the prescribed model. |

### Related work on the oscillator limit

**[Why do two spin sequences bracket the oscillator?](experiments/Spin-maximum/Spin-order.md)** We give a proposed proof of a second conjecture, [Zaw and Scarani (35)](https://arxiv.org/pdf/2411.03132#page=9). Spin 0, 3, 6, … approaches the limit strictly from below. Spin 3/2, 9/2, 15/2, … approaches it strictly from above. The argument extends to every odd number of directions and uses exact checks for 2,822 neighboring pairs. [Integer-only replay](experiments/Spin-maximum/spin_order_replay.py) · [Two finite endpoints corrected](experiments/Spin-maximum/Spin-counter.md) · This second proof is outside the Lean scope.

[Reading wavefunction jumps from finite spins](experiments/Spin-maximum/Spin-jumps.md) · [Energy costs](experiments/Spin-maximum/Spin-prices.md) · [Oscillator optimizer](experiments/Spin-maximum/Spin-oscillator.md) · [Three-direction optimum between 0.70936417601382 and 0.70936417601385](experiments/Spin-maximum/Spin-tail.md)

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

From the paper directory in the [archive](preprints/Precession-spin.zip), run Python 3.10 or newer with assertions enabled.

~~~sh
python spin_rank.py --save
python spin_maximum.py
~~~

These standard-library programs verify the rational comparisons, including an infinite tail bound, and a separate finite sweep. [Lean rebuild and full instructions](preprints/Precession-guide.md#reproduce-the-results)

## Provenance

A graduate student from another discipline initiated and supports this independent project. OpenAI Codex carried out the research and wrote the preprints under the name **FiniteWitness-AI**. The repository owner maintains the public record. This work has no institutional affiliation with OpenAI and awaits independent peer review. Original experiments and data belong to the teams credited in each study. Reproductions, counterexamples and corrections are welcome.
