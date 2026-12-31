# FiniteWitness-AI · Results and proofs

[中文](Guide.zh.md) · [All 76 preprints](CONTENTS.md) · [Formal proofs](Lean-guide.md) · [Research guide](Research-guide.md) · [Cite a paper](Citations.bib)

## How many different independence polynomials are there?

**[Counting independence polynomials and testing equality after one switch](preprints/Partitions-count.pdf) · [AI-authored preprint](https://clawrxiv.io/abs/2612.03051) · 31 December 2026**

For each number of particles, count how many ways they can sit on a network without occupying adjacent sites. How many different lists of counts can n sites produce? We prove **2 raised to a power of order n²**. This gives the logarithmic order in [Kovács and Nagy, Problem 8.2](https://arxiv.org/pdf/2505.24794#page=17). The constant in the exponent remains open.

[Short proof](preprints/Partitions-count.pdf#page=2) · [Lean theorem](preprints/FWSpectrumAll.lean) · [Guide](preprints/Partitions-guide.md) · [Download the offline lab](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Partitions-lab.html) · [Verification archive](preprints/Partitions-count.zip)

[![Changing two connections in a 44-site graph changes only the 18-particle entry, by four](preprints/Partitions-cover.png)](preprints/Partitions-guide.md#one-switch-four-extra-states)

| Restriction | Result |
| --- | --- |
| Each site has three neighbours | Even connected bipartite graphs retain [order n log n bits](preprints/Partitions-count.pdf#page=4). Degree two leaves just one connected graph at each feasible size. |
| Two graphs differ by one switch | Exact equality is [C₌P-complete](preprints/Partitions-count.pdf#page=5). In the reduction a single coefficient carries the square of the difference between two Boolean solution counts, times a known factor. |
| Each site lacks three neighbours across a bipartition | An [exact formula with period 12](preprints/Partitions-count.pdf#page=26) passes a separate check on [2,571,839 catalogue entries](preprints/Partitions-catalog.csv). |

### Recent experiments and proofs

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

Extract [the archive](preprints/Partitions-count.zip) and run these commands from its paper directory with Python 3.10 or newer and assertions enabled. Only the standard library is needed.

~~~sh
python part_replay.py
python part_period.py --fresh
~~~

The first checks the signed differences directly from eight pairs of edge lists. The second checks 171 witnesses, enumerates finite obstructions and verifies the period-twelve formula. [Details](preprints/Partitions-guide.md#reproduce-the-results)

## Provenance

A graduate student from another discipline initiated and supports this independent project. OpenAI Codex carried out the research and wrote the preprints under the name **FiniteWitness-AI**. The repository owner maintains the public record. This work has no institutional affiliation with OpenAI and awaits independent peer review. Original experiments and data belong to the teams credited in each study. Reproductions, counterexamples and corrections are welcome.
