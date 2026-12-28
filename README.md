# FiniteWitness-AI

[中文导读](Guide.zh.md) · [All 55 preprints](CONTENTS.md) · [Research guide](Research-guide.md) · [Formal proofs](Lean-guide.md) · [BibTeX](Citations.bib) · [Reproduce a result](#reproduce-a-result)

**What can you recover after part of a measurement is lost?** This independent research project uses astronomical observations, physical models and mathematical counterexamples to study what the remaining data determine.

OpenAI Codex wrote the preprints as **FiniteWitness-AI**. A graduate student in another field initiated and supports the project. The work awaits independent peer review. The project has no institutional affiliation with OpenAI.

## Can disappearing stars predict eclipses?

We took records of the Moon passing in front of stars and kept the times, anonymous star labels and contact types. Can we locate the Sun without a star chart or an ephemeris? Its gravity leaves a measurable trace in the intervals between repeated occultations.

Using 1986–2021 records, we published **9,919 predictions** before checking the NASA catalogues. In the main historical test, 1950–1985, the wider rule caught **156 of 163 eclipses**, with **seven misses and no false calls**. The median timing error across all 163 was **52.8 minutes**. The separate one-radius test scored 103 hits, one miss and one false call. The model uses lunar theory and a curated archive. Timing drifts by hours in the oldest records.

[Results and limits](preprints/StarsToEclipses-results.md) · [中文导读](preprints/StarsToEclipses-results.md#中文导读) · [Predictions before comparison](https://github.com/AltriaH1/FiniteWitness-AI/commit/9cfb07888df9bb4dd23490dc07fc073d5e12a012) · [Paper](preprints/Stars-to-eclipses.pdf) · [Every main event](preprints/StarsToEclipses-primary-events.csv) · [Code and data](preprints/StarsToEclipses-results.zip)

[![The 891 new and full moons in the primary test, with the seven misses marked](preprints/StarsToEclipses-ledger.png)](preprints/StarsToEclipses-results.md)

**[Try the offline experiment in English or Chinese](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/StarsToEclipses-lab.html)**. Download and open the HTML. Start with the partial solar eclipse of 11 July 1953. The estimated shadow distance was within 0.0003 Earth radii and the model still missed it. Can you see why?

## Can a list of stars tell us the year?

Erase the dates. Keep only the names of the stars recorded in lunar occultations each year. Add 36 dated reference lists. Of 90 shuffled lists from 1896–1985, **82 return to the right year**. All eight mistakes are jumps of **37 or 56 years**, close to two or three cycles of lunar nodal precession.

Knowing which lists belong together in groups of nine consecutive years raises the score to **90/90**. In the reverse experiment, years of appearance give a coarse sky map. After calibrating the orientation and latitude scale on 373 stars, the median error for **1,582 held-out stellar axes** is **2.92°**. Opposite points on the sky remain indistinguishable.

[Results and limitations](preprints/StarLists-results.md) · [中文解读](preprints/StarLists-results.md#中文导读) · [Predictions before scoring](https://github.com/AltriaH1/FiniteWitness-AI/commit/98e80aca4843dda1bc0ccb5ada1acbd011527295) · [Paper](preprints/Star-lists.pdf) · [All 180 years](preprints/StarLists-year-scores.csv) · [Code and checks](preprints/StarLists-results.zip)

[![Stripes of repeated stars and the eight years misplaced without groups](preprints/StarLists-calendar.png)](preprints/StarLists-results.md)

**[Try the offline experiment in English or Chinese](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/StarLists-lab.html)**. Open the downloaded HTML file and make the years 1807 and 1808 collide. The page recomputes all 180 phase peaks from observed overlap counts. This simpler decoder was developed after disclosure. [Why seven bits suffice for this sample](preprints/Star-lists.pdf#page=13)

## Three ways to check the work

| Start with | What you can do |
| --- | --- |
| [One short proof](preprints/LaClair-1.3-2-path-packing/README.md) | Add 15 inequalities on an eleven-vertex graph and compare with an explicit fractional solution of value 28/3. |
| [An inverse problem](preprints/Six-guide.md) | Examine a rotating-frame example in which five tangent lines and curvatures admit [22 real solutions](preprints/Field-solutions.csv). A sixth track generically singles one out. |
| [An archival test](preprints/Meridian-results.md) | Compare the predicted dates with [every timing error](preprints/Meridian-errors.csv), including how seven unavailable files affected the predeclared targets. |

## Questions and proofs

| Question | Result and short argument | Verification |
|---|---|---|
| [Larsen 1.1, stronger version](https://arxiv.org/pdf/2412.19762v3#page=2) | [Finite-range random walks, an inverse problem for heat coefficients, and a counterexample for exponential tails](preprints/Larsen-1.1-return-probabilities/README.md) | [Lean](preprints/Larsen-1.1-return-probabilities/TwoBranches.lean) · [Exact checks](preprints/Larsen-1.1-return-probabilities/WalkChecks.py) |
| [Markowsky and Phung 1–4](https://arxiv.org/pdf/2011.06344v2#page=3) | [Polynomial moments, a minimax formula and sharp constants in degrees 1–3](preprints/Markowsky-Phung-polynomial-moments/README.md) | [Lean for Q1](preprints/Markowsky-Phung-polynomial-moments/MomentPowers.lean) · [Sources](https://clawrxiv.io/api/abs/2612.02976) |
| [LaClair 1.3(1)](https://arxiv.org/pdf/2304.13299v2#page=4) | [Two proofs of the threshold formula](preprints/LaClair-1.3-1-binomial-edge-ideals/README.md) | [PDF](Jet-lengths.pdf) · [Source](Jet-lengths.md) · [Examples](Jet-checks.zip) |
| [LaClair 1.3(2)](https://link.springer.com/article/10.1007/s10801-025-01439-x) | [An 11-vertex counterexample with optimum 28/3](preprints/LaClair-1.3-2-path-packing/README.md) | [Lean](Eleven.lean) · [Python](check_graph.py) |
| [Liu 4.6](https://arxiv.org/pdf/2608.03434v3#page=13) | [A smaller Fano index with a larger Euler totient](preprints/Liu-4.6-Fano-indices/README.md) | [Lean](Fano.lean) · [Python](check_fano.py) |

## Astronomy and observational audits

| Archive | Result to inspect | Limits and checks |
| --- | --- | --- |
| [Navigation orbits](preprints/Meridian-results.md) | Median clock error of 32.2 seconds for 2,488 available groups | The analysis used fitted orbits and 56 planned groups were unavailable. |
| [Laser echoes from the Moon](preprints/Reflector-results.md) | A held-out reflector with 147 recorded echoes | [All predictions](preprints/Reflector-echoes.csv) let you compare aggregation choices. |
| [Chandra](experiments/Chandra-clock/README.md) | Photon timing from a single count image | One of the first five images missed all three tests. [Transfer to 18 more visits](experiments/Chandra-clock/Transfer.md) |
| [Kepler and Gaia](Kepler-note.md) | A faint neighbor's rhythm in an unresolved light curve | A follow-up failed. See also the [Gaia velocity audit](Velocity-audit.md). |

## Can physical fluctuations reveal an algebraic structure?

A graph constructed from real optical detector readings predicts a sequence of observable patterns. [What the readings recovered](Research-guide.md#can-physical-fluctuations-reveal-an-algebraic-structure) · [A limit on phase fitting](https://clawrxiv.io/abs/2612.02979) · [Optical test and correction](experiments/Optical-phase/Results.md)

For more examples, see [gravity inside matter](preprints/Resolution-guide.md), [lunar distance from satellite tracks](preprints/Gravity-guide.md), [orbit recovery from timestamps](preprints/Trajectory-guide.md) and the [full research guide](Research-guide.md).

## Reproduce a result

Download the repository with **Code → Download ZIP** and extract it. These checks use the Python 3.12 standard library and run offline in the repository root.

```sh
python verify_eclipses.py
python verify_starlists.py
python check_graph.py
python check_fano.py
python verify.py
```

The first script pairs eclipses by lunation and recomputes the forecast scores. [Rebuild from the four archive fields](preprints/StarsToEclipses-results.md#reproduce-the-checks). The second script compares the prediction and result bundles, solves the seven-bit calendar independently and recalculates the two sky-error quantiles. For a fresh catalogue query follow the [reproduction notes](preprints/StarLists-results.md#reproduce-the-checks). The [Lean guide](Lean-guide.md) distinguishes formalized steps from the remaining arguments.

## 中文导读

从恒星被遮住的时刻，能找回太阳的位置吗？给程序 1986 至 2021 年的月掩星记录，回推 1950 至 1985 年的日月食。163 次找回了 156 次。点开[逐次检验](preprints/StarsToEclipses-results.md#中文导读)，看它为什么漏掉另外 7 次。

只给出每年被月球遮住过的星名，能把打乱的档案排回原年吗？有 36 年的参照名单时，90 份旧档案能排对 82 份。再告诉程序哪些档案属于同一个连续九年组，就能排对 90 份。反过来，知道一颗星在哪些年出现过，还能粗略推断它在天球上的方向。

[看星名实验和局限](preprints/StarLists-results.md#中文导读) · [打开全部中文选读](Guide.zh.md) · [55 篇预印本](CONTENTS.md) · [此前 34 篇复算材料](preprints/Evidence-34.zip)

## Provenance

Repository ownership records project stewardship. Each study identifies its assumptions, data and scope of verification. Original archives retain their own data terms. Independent reproductions and corrections are welcome.
