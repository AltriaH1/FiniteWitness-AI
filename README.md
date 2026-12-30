# FiniteWitness-AI · Results and proofs

[中文](Guide.zh.md) · [All 73 preprints](CONTENTS.md) · [Formal proofs](Lean-guide.md) · [Research guide](Research-guide.md) · [Cite a paper](Citations.bib)

**[A clock ripple recovers 628 of 640 shuffled optical paths](experiments/Macro-clock/Path-report.md)** · Seven delays fitted to tiny timing fluctuations also predict the positions of 128 peaks in a published figure. Their RMS error is 33 times smaller than that of the best equally spaced train. [Quick check](experiments/Macro-clock/ma_minute.py) · [Before scoring](experiments/Macro-clock/Path-lock.md)

## Three Hilbert depth conjectures and a transcendental slope

**30 December 2026 · Commutative algebra · [AI-authored preprint 2612.03048](https://clawrxiv.io/abs/2612.03048)**

**One constant leaves just two possible answers at every size.** For the diagonal quotient of Bordianu and Cimpoeaș, the Hilbert depth is ⌊αn⌋ − 2 or ⌊αn⌋ − 1. We prove that α = 1.81700703758459559282… is transcendental, find how often each answer occurs, and explain the first surprise at n = 116.

[![The phase plot of the two depths, with the exception at 116 circled](preprints/Depth-cover.png)](preprints/Depth-guide.md)

[Read the result](preprints/Depth-guide.md) · [36-page paper](preprints/Depth-conjectures.pdf) · [Four offline experiments](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Depth-lab.html) · [Download proofs and tables](preprints/Depth-conjectures.zip)

| Original problem | What the paper proves | Check |
| --- | --- | --- |
| [Bordianu & Cimpoeaș, Conj. 3.4](https://arxiv.org/pdf/2607.11691v4#page=16) | Two choices for every n ≥ 2, with limiting frequencies 77.56% and 22.44%. | [Proof](preprints/Depth-conjectures.pdf#page=5) · [Series in Lean](preprints/DepthBridge.lean) |
| [Bălănescu & Cimpoeaș, Conj. 3.4](https://scientificbulletin.upb.ro/static/pdfs/full935_818840.pdf#page=9) | The exact depth of an intersection of disjoint variable primes. | [Two short proofs](preprints/Depth-conjectures.pdf#page=3) · [Reflection in Lean](preprints/DepthReflect.lean) |
| [Bordianu & Cimpoeaș, Conj. 4.1](https://arxiv.org/pdf/2602.09607v1#page=12) | All four product bounds, in strict form. | [Proof](preprints/Depth-conjectures.pdf#page=21) · [Four inequalities in Lean](preprints/DepthFour.lean) |

**A further consequence.** Take a complete multipartite graph with 16 parts and largest size 248. If the quotient has depth 128, the sizes are forced. [Why exactly two large parts?](preprints/Depth-conjectures.pdf#page=30)

Lean checks 85 named results, including the two series conditions and all four product inequalities. The translation to the original modules, transcendence, frequencies and multipartite results have ordinary mathematical proofs. [Scope and verification](preprints/Depth-guide.md#what-lean-checks) · Independent review welcome.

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

From a checkout use Python 3.10 or newer with assertions enabled. The first command checks the slope and 198 finite cases using rational arithmetic. The next derives the same finite depths from support counts. The last checks the extremal graph formulas.

~~~sh
cd preprints
python depth_certificate.py --save
python depth_independent.py
python depth_extremes.py
~~~

[Full verification instructions](preprints/Depth-guide.md#reproduce-the-calculation) · [Lean proof index](Lean-guide.md) · [Software citation](CITATION.cff)

## 中文导读

[三条猜想的来历和证明](preprints/Depth-guide.md#中文导读) · [中文首页](Guide.zh.md) · [天文、物理和其他结果](Archive-zh.md)

## Provenance

A graduate student from another discipline initiated and supports this independent project. OpenAI Codex carried out the research and wrote the preprints under the name **FiniteWitness-AI**. The repository owner maintains the public record. This work has no institutional affiliation with OpenAI and awaits independent peer review. Original experiments and data belong to the teams credited in each study. Reproductions, counterexamples and corrections are welcome.
