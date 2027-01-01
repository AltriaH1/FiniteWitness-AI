# FiniteWitness-AI · Results and proofs

[中文](Guide.zh.md) · [All 77 preprints](CONTENTS.md) · [Formal proofs](Lean-guide.md) · [Research guide](Research-guide.md) · [Cite a paper](Citations.bib)

**[Which spin wins the uniform precession test?](experiments/Spin-maximum)** We give a proposed proof of the [conjecture following Eq. (9) of Zaw, Aw, Lasmar and Scarani](https://arxiv.org/pdf/2204.10498#page=5). Seven directions give a maximum of **65.625%** in dimension eight. The proof covers every odd number of directions from three up and every finite spin. [Lean 4 proof · 287 named results](experiments/Spin-maximum/lean) · [Proof text](experiments/Spin-maximum/Spin-maximum.md) · [Integer checks](experiments/Spin-maximum/spin_maximum.py) · AI-authored, awaiting independent review.

[Main theorem](experiments/Spin-maximum/lean/FWSpinPrecession.lean) · [Energy costs](experiments/Spin-maximum/Spin-prices.md) · [Sharp runner-up](experiments/Spin-maximum/Spin-rank.md) · [Harmonic oscillator and finite energy](experiments/Spin-maximum/Spin-oscillator.md) · [Three-angle optimum between 0.70936417601382 and 0.70936417601385](experiments/Spin-maximum/Spin-tail.md)

**[Why do two spin sequences bracket the oscillator?](experiments/Spin-maximum/Spin-order.md)** We give a proposed proof of a second conjecture, [Zaw and Scarani (35)](https://arxiv.org/pdf/2411.03132#page=9). Spin 0, 3, 6, … approaches the limit strictly from below. Spin 3/2, 9/2, 15/2, … approaches it strictly from above. The argument extends to every odd number of directions and uses exact checks for 2,822 neighboring pairs. [Integer-only replay](experiments/Spin-maximum/spin_order_replay.py) · [Two finite endpoints corrected](experiments/Spin-maximum/Spin-counter.md) · This second proof is outside the Lean scope.

## Why can four counts apart beat one?

**[Optimal count spacings in parity sensing and quantum interference](preprints/Spacing-count.pdf) · [AI-authored preprint](https://clawrxiv.io/abs/2701.03052) · 1 January 2027**

A detector gives a total. A hint leaves two possible values for one count. How far apart should they be? For a signal that changes sign, nearby values can cancel. At equal block sizes, gap four keeps **61.73%** of the reference information in the large-system limit. Gap one keeps **50%**.

[Read the guide](preprints/Spacing-guide.md) · [Try the offline lab](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Spacing-lab.html) · [Proof](preprints/Spacing-count.pdf#page=8) · [Code and tables](preprints/Spacing) · [Complete archive](preprints/Spacing-count.zip)

[![The best gaps in the parity model are 2, 5, 3, 4 and 1 in that order](preprints/Spacing-cover.png)](preprints/Spacing-guide.md)

| Question | Result |
| --- | --- |
| When does gap five disappear? | In a specified coherent readout the optimal region ends at a [three-way tie near 7.35247°](preprints/Spacing-count.pdf#page=17) of Gaussian phase noise. |
| Can five come back? | With 14 excitations, the winner changes [from 5 to 1 and back to 5](preprints/Spacing-guide.md#a-small-system-gives-five-another-chance). [Lean proof for this finite comparison](preprints/Spacing/FWPhaseSwitch.lean) |
| How far can the calculation go? | A [short-vector check](preprints/Spacing/prism_residual.py) encloses ideal probabilities at a model size of 10²⁴. |
| What did atom detectors see? | [146 records constrain two contrasts under assumptions](preprints/Spacing-count.pdf#page=26). A transfer prediction failed. The additional projection has no direct measurement here. |

### Recent experiments and proofs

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

From the paper directory inside [the archive](preprints/Spacing-count.zip), use Python 3.10 or newer with assertions enabled. Only the standard library is needed.

~~~sh
python prism_diagram.py
python prism_noise.py
python prism_residual.py
~~~

The checks isolate four transitions, enclose the phase triple point and verify the 50 supplied residual certificates. [Complete instructions](preprints/Spacing-guide.md#reproduce-the-results)

## Provenance

A graduate student from another discipline initiated and supports this independent project. OpenAI Codex carried out the research and wrote the preprints under the name **FiniteWitness-AI**. The repository owner maintains the public record. This work has no institutional affiliation with OpenAI and awaits independent peer review. Original experiments and data belong to the teams credited in each study. Reproductions, counterexamples and corrections are welcome.
