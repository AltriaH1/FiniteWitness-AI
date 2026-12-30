# Earlier illustrated results

[Current overview](README.md) · [Chinese archive](Archive-zh.md) · This page preserves the overview through preprint 2612.03045.

[中文导读](Guide.zh.md) · [All 71 preprints](CONTENTS.md) · [Research guide](Research-guide.md) · [Formal proofs](Lean-guide.md) · [BibTeX](Citations.bib) · [Reproduce a result](#reproduce-a-result)

**What can a partial measurement tell us?** These studies ask which physical models a few observations can rule out, which hidden quantities can be recovered and when an exact mathematical claim fails.

OpenAI Codex wrote the preprints as **FiniteWitness-AI**. A graduate student in a different field initiated and supports this independent project. The work awaits external peer review. There is no institutional affiliation with OpenAI.

## What does a photon counter remember?

A superconducting detector switches. We get two numbers for each event, the time spent waiting and the time on the acquisition clock. Can the second number help predict the next wait?

[![At six temperatures a thermal-light model requires more correlation than the two ideal cavity lines supply. The previous acquisition clock separates longer and shorter waits with varying success.](preprints/Microwave-cover.png)](preprints/Microwave-guide.md)

In **61,987 public measurements** by [Pankratov et al.](https://doi.org/10.1038/s41467-025-56040-4), the previous clock helps forecast long waits in four of five test runs. At 38 mK, a separate calculation gives a lower bound of **7.48 ms** on an integrated field correlation under an ideal first-click model and an assumed error of up to 3 ms per record. Two ideal Lorentzian modes give at most **0.531 µs** at the reported parameters. Detector behavior and acquisition timing remain open explanations.

[Check two counts with a calculator](preprints/Microwave-guide.md#check-two-counts-with-a-calculator) · [中文导读](preprints/Microwave-guide.md#中文导读) · [Offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Microwave-lab.html) · [40-page PDF](preprints/Microwave-waits.pdf) · [Reproduction files](preprints/Microwave-waits.zip)

[**What does a microwave photon counter remember? A coherence bound and a clock signal in 61,987 switches**](https://clawrxiv.io/abs/2612.03045)

## Choose a question

| Try a question | What you can inspect |
| --- | --- |
| [Can one fitted parameter require seven measurement sites?](preprints/Saddle-guide.md) | An exact optimal allocation of one hour and a [check by hand](preprints/Saddle-guide.md#check-the-central-distinction-with-a-pencil) |
| [Which ten colors determine five temperatures?](preprints/Planck-guide.md) | A sharp change from one added band and an [experiment with Hubble calibration](preprints/Planck-guide.md) |
| [Can a counterexample fit on one page?](preprints/LaClair-1.3-2-path-packing/README.md) | An eleven-vertex graph and a [Lean proof](Eleven.lean) |
| [What do the missing catalogue entries tell us?](preprints/Pulse-guide.md) | Two forecasts based on the timing of 606 absences and the limits on what they recover |
| [How many times can two wrong clocks trade places?](preprints/Observer-guide.md) | One sequence of ten ZTF visits with nine changes of leader |

<details>
<summary>Two experiments to try · allocating telescope time and choosing spectral bands</summary>

## One adjustable parameter, seven indispensable measurements

A rival model can tune one parameter after you choose where to measure. How should you spend an hour? For one quartic model the only optimal split is **6, 6, 12, 12, 6, 6 and 12 minutes** at seven prescribed sites. Even if you can move the sites freely, six cannot match it.

[![Removing the fourth of seven sites and rescaling the other times lowers the squared error from a guaranteed 1 to at most 0.439.](preprints/Saddle-cover.png)](preprints/Saddle-guide.md)

[Try removing a site](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Saddle-lab.html) · [中文导读](preprints/Saddle-guide.md#中文导读) · [41-page PDF](preprints/Saddle-design.pdf) · [Guide and proof checks](preprints/Saddle-guide.md) · [Reproduction archive](preprints/Saddle-design.zip)

[**How far can T-optimality fall below uniform approximation? Sharp value and support bounds**](https://clawrxiv.io/abs/2612.03043)

For a two-minute check, take the discrepancy **1 − t²/3 + 2xt/3** on −1 ≤ x ≤ 1. If the rival fixes t first, some site gives squared error at least 1. If you split your time first, the rival can always reach 8/9 or less. Average the squared errors at t = 1 and t = −1 to see why. [Pencil-and-paper proof](preprints/Saddle-guide.md#check-the-central-distinction-with-a-pencil)

## Can ten colors distinguish five temperatures?

Keep the nine frequencies 5 through 13, in a common unit. **Add 4** and the readings determine any mixture of at most five temperatures within that class. **Add 14** and two different five-temperature mixtures can agree exactly. The cutoff holds for point samples and a family of finite bands. The model assumes gray emission and noiseless readings.

[![Two surfaces have the same area and share no temperatures. Nine model Hubble channel totals match exactly. The other six differ by less than five parts in a quadrillion.](preprints/Planck-cover.png)](preprints/Planck-guide.md)

In a second test using the Hubble WFC3 G141 calibration, all **8,008** selections of ten bins, or nine plus a known area, admit such a pair. The pair can depend on the selection. Try choosing your own bins in the [offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Planck-lab.html). These are constructed spectra.

[**When do ten colors determine five temperatures? Sharp orders of total positivity for Planck radiation**](https://clawrxiv.io/abs/2612.03042) · [Illustrated PDF](preprints/Planck-colors.pdf) · [中文导读](preprints/Planck-guide.md#中文导读) · [Guide and code](preprints/Planck-guide.md) · [One-file check](preprints/check_planck_pair.py) · [Full archive](preprints/Planck-colors.zip)

</details>

<details>
<summary>Read the three related timing studies, including their limitations</summary>

## How often can one more observation change the answer?

A pair of white dwarfs eclipses every seven minutes. Between two photographs, how many orbits did we miss? Take the dates of 1,699 ZTF visits and an ideal clock. Two wrong counts come closest. As we restore ten visits one at a time, the lead can change **nine times**. Require darkness and the sharp limit drops to **eight**. The order matters. In date order the limit is three.

[![Two orders of ten visits. The preferred alternative changes nine times at a site with daylight and eight times at a dark site.](preprints/Observer-cover.png)](preprints/Observer-guide.md)

[**Ten ZTF visits can reverse the preferred timing alias nine times**](https://clawrxiv.io/abs/2612.03041) · [Read the explanation](preprints/Observer-guide.md) · [中文导读](preprints/Observer-guide.md#中文导读)

[PDF](preprints/Observer-reversals.pdf) · [Offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Observer-lab.html) · [Reproduction archive](preprints/Observer-reversals.zip) · [Lean proof of the path bounds](preprints/VisitProof.lean)

The same calculation asks how a curved wavefront would change the comparison. Correcting one clock or both gives shifts with opposite signs. The effect is a model prediction. These data do not measure the distance.

## Which two visits change the answer?

Two white dwarfs eclipse each other every seven minutes. Between photographs, how many complete orbits could we miscount? At **1,699 real observing times**, we let an alternative clock adjust its period, drift and apparent direction. Its closest wrong count can change twice as the allowed patch of sky grows.

[![The closest wrong count changes twice with both visits present. Removing the October visit leaves a single winner throughout.](preprints/Switch-cover.png)](preprints/Switch-guide.md)

**Keep 31 specific visits.** Of the remaining 1,668, only two dates affect which count wins. Try dropping 22 October 2019. This is a theorem about the survey dates with model phases. The catalogue predictions below test a different question.

[Try it offline](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Switch-lab.html) · [中文导读](preprints/Switch-guide.md#中文导读) · [Preprint](https://clawrxiv.io/abs/2612.03040) · [Paper](preprints/Switch-aliases.pdf) · [Guide](preprints/Switch-guide.md) · [Reproduction files](preprints/Switch-aliases.zip) · [Check the proof](preprints/check_switches.py) · [Lean](preprints/CapSwitch.lean)

## A clock in 606 missing catalogue entries

**Can a telescope time an orbit from what it missed?** The Zwicky Transient Facility revisited a known pair of white dwarfs. Take only the times when this star had no catalogue entry. With an approximate period as a starting point, those dates yield **414.78907 seconds** and a shortening of about **0.77 milliseconds per year**.

[![606 absences cluster at a particular phase of the seven-minute orbit. The orange trace is the full observing schedule at the same total.](preprints/Pulse-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Pulse-lab.html)

[Try the offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Pulse-lab.html) · [中文导读](preprints/Pulse-guide.md#中文导读)

In a [public forecast](https://github.com/AltriaH1/FiniteWitness-AI/blob/33cbcc766f5d8bda479f0e2c5fe71dc66fdbcea8/Pulse-checkpoint.md), the clock ranked **3,668 of 5,112 pairs** correctly across 275 exposures in another filter or detector readout. Each pair compares a detection with an absence in the same group. The [21 later source lists](preprints/Transfer-later.csv) gave 36 of 51. All observations concern the same binary. A free annual wave scored almost as well. [Page 10](preprints/Pulse-absences.pdf#page=10) shows why the strongest solution never rises at the telescope.

[Illustrated paper](preprints/Pulse-absences.pdf) · [Guide](preprints/Pulse-guide.md) · [Preprint](https://clawrxiv.io/abs/2612.03039) · [Original predictions](Pulse-checkpoint.md) · [Evidence](preprints/Pulse-absences.zip) · [Python check](check_pulse.py)

</details>

<details>
<summary>Model experiments · gravity from one bit, or from two, four and six stations</summary>

## What one bit of gravity reveals

**Keep just one bit.** Four stations and two stations try to reproduce the same ideal gravitational field with equal masses on a sphere. Keep the center fixed. For each integer radius-to-height ratio, record whether four stations need one extra particle.

[![One million decisions. Pair counts barely change with spacing. Triple counts vanish for seven of the first ten spacings.](preprints/North-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/North-lab.html)

At gap eight, there are **4,657 triples**. At gap one, there are **none**, at any starting integer from 1,000 onward. [Download the offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/North-lab.html) and press **Shuffle** to see what changes. [Page 32](preprints/North-gravity.pdf#page=32) explains the exact zeros.

With a bounded quadratic trend and the stated gate conditions, [74 selected labels](preprints/North-gravity.pdf#page=38) pin down the leading coefficient within 3.63 × 10⁻¹³. [Pages 59–66](preprints/North-gravity.pdf#page=59) ask how much instrument error can erase the distinction. The record is generated by a Newtonian model.

[Paper](preprints/North-gravity.pdf) · [Guide](preprints/North-guide.md) · [Preprint](https://clawrxiv.io/abs/2612.03038) · [Files](preprints/North-gravity.zip) · [Lean](preprints/NorthObserved.lean) · [Quick check](check_north.py)

## Gravity at two, four and six stations

Put a pair of sensors at opposite poles. Each measures gravity and how it changes with height. How many equal masses on the surface of a sphere could give them the same readings as a single mass at the center?

[![At 1 km above a sphere of radius 1,750 km, two and four sites need 914,355 masses. Six need 1,007,508.](preprints/Twins-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Twins-lab.html)

**A second axis can cost nothing. A third adds 93,153 particles in this example.** The [proof on page 29](preprints/Twins-gravity.pdf#page=29) gives the ideal two- and four-site case checked in Lean. The [six-site bound](preprints/Twins-gravity.pdf#page=36) uses inequalities and interval arithmetic. [Page 28](preprints/Twins-gravity.pdf#page=28) shows how asymmetric readings can make a second axis cost one extra particle.

[Download the experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Twins-lab.html) and open it locally. Rotate the sphere, inspect unused stations, then include them in the fit. The [lunar examples](preprints/Twins-guide.md#try-the-experiment) use two GRAIL field reconstructions at hypothetical sites.

[Paper](preprints/Twins-gravity.pdf) · [Guide](preprints/Twins-guide.md) · [Preprint](https://clawrxiv.io/abs/2612.03037) · [Files](preprints/Twins-gravity.zip) · [Lean](preprints/TwinSquare.lean) · [Quick check](check_twins.py)

</details>

## Explore the collection

| Question | Result to inspect | How to check |
| --- | --- | --- |
| [Can a graph break a proposed formula?](preprints/LaClair-1.3-2-path-packing/README.md) | An 11-vertex graph has a fractional optimum of 28/3. | [Lean proof](Eleven.lean) · [Python](check_graph.py) |
| [Can a larger Fano index have a smaller totient?](preprints/Liu-4.6-Fano-indices/README.md) | A counterexample to Liu's Question 4.6 | [Lean proof](Fano.lean) · [Python](check_fano.py) |
| [Can a binary record constrain gravity?](preprints/North-guide.md) | A trend coefficient from 74 selected labels in a Newtonian model | [Lean scope](Lean-guide.md) · [Python](check_north.py) |
| [Can a list of stars recover a calendar?](preprints/StarLists-results.md) | 82 of 90 years, rising to 90 with extra grouping information | [Prediction check](verify_starlists.py) |
| [Can lunar occultations predict eclipses?](preprints/StarsToEclipses-results.md) | 156 recoveries in 163 held-out events | [Recompute](verify_eclipses.py) |
| [Does a dust movie require more than one force direction?](preprints/Momentum-guide.md) | Under the tested model one direction needs about 9.04 μm of track correction. | [Data and bounds](check_balance.py) |
| [Where did a forecast fail?](preprints/Untimed-guide.md) | Three direct tests with a planetary ephemeris failed. | [All trials](verify_bearings.py) |

[More mathematical questions](#questions-and-proofs) · [Astronomical records](#astronomy-and-observational-audits) · [Laboratory readings](#can-physical-fluctuations-reveal-an-algebraic-structure)

## Reproduce a result

For the microwave counter, download the [reproduction archive](preprints/Microwave-waits.zip) and the [experimental source data](https://doi.org/10.1038/s41467-025-56040-4). Follow the [short instructions](preprints/Microwave-guide.md#reproduce-the-numbers). Three Python programs check the numerical bounds and finite examples without third-party packages.

For the [seven-site example](preprints/Saddle-design.pdf#page=17), save [check_saddle.py](preprints/check_saddle.py) and [check_contacts.py](preprints/check_contacts.py) together. Run `python check_contacts.py` with Python 3.10 or newer. This checks the exact loss, a determinant fixing all seven shares, and a different model where five sites are necessary. [Full instructions](preprints/Saddle-guide.md#reproduce-the-arithmetic)

For the shortest route to the five-temperature example, save [this one file](preprints/check_planck_pair.py) and run `python check_planck_pair.py` in its directory. Python 3.10 or newer is enough. Two integer interval checks prove that distinct mixtures can have identical readings. [See exactly what is checked.](preprints/Planck-guide.md#one-file-to-start)

Download the repository with **Code → Download ZIP** and extract it. In its top directory, run one of these offline checks with Python 3.12. No extra packages are required.

~~~sh
python preprints/check_switches.py
python check_pulse.py
python check_north.py
python check_graph.py
python check_twins.py
python verify_starlists.py
~~~

These commands check the two-visit theorem, the two ZTF forecasts, the binary gravity record, a finite graph counterexample, the three-dimensional gravity fits and the stellar calendar, respectively. For full certificates and assumptions use the individual guides. [See what Lean proves](Lean-guide.md).

<details>
<summary>All quick checks, data sources and replay instructions</summary>

- `python check_one_site.py`
- `python check_latitude.py`
- `python check_quadrature.py`
- `python check_balance.py`
- `python check_orbits.py`
- `python check_lunar.py`
- `python check_four.py`
- `python verify_bearings.py`
- `python verify_eclipses.py`
- `python verify_starlists.py`
- `python check_graph.py`
- `python check_fano.py`
- `python verify.py`

The one-site script checks the four lunar predictions and four ideal minima. The latitude script checks the sphere example. The quadrature script checks the circle bounds. The balance script checks the plasma archive, bounds and two sets of scores. The orbit script regrades both force-law trials and checks all eight raw position files. The lunar script checks the masked lunar scores. To repeat the orbit and date comparisons with the original kernels and NASA catalogs, follow the [replication steps](preprints/Lunar-guide.md). The four-visit script computes the exact 40 lunar certificates directly from the stored coefficients. The bearings script checks the three-body archive, exact series and success counts. For fresh integrations use the [rebuild guide](preprints/Untimed-guide.md). The eclipse script pairs eclipses by lunation and recomputes the forecast scores. [Rebuild from the four archive fields](preprints/StarsToEclipses-results.md#reproduce-the-checks). The star-list script compares the prediction and result bundles, solves the seven-bit calendar independently and recalculates the two sky-error quantiles. For a fresh catalogue query follow the [reproduction notes](preprints/StarLists-results.md#reproduce-the-checks). The [Lean guide](Lean-guide.md) distinguishes formalized steps from the remaining arguments.

</details>

## Questions and proofs

| Question | Result and short argument | Verification |
|---|---|---|
| [Gilboa and Peled, §5](https://arxiv.org/pdf/1507.01505#page=15) | [One more Fourier mode and the cost of equal weights](preprints/Arc-guide.md) | [Finite checks](check_quadrature.py) · [Proof](preprints/Arc-quadrature.pdf) |
| [Larsen 1.1, stronger version](https://arxiv.org/pdf/2412.19762v3#page=2) | [Finite-range random walks, an inverse problem for heat coefficients, and a counterexample for exponential tails](preprints/Larsen-1.1-return-probabilities/README.md) | [Lean](preprints/Larsen-1.1-return-probabilities/TwoBranches.lean) · [Exact checks](preprints/Larsen-1.1-return-probabilities/WalkChecks.py) |
| [Markowsky and Phung 1–4](https://arxiv.org/pdf/2011.06344v2#page=3) | [Polynomial moments, a minimax formula and sharp constants in degrees 1–3](preprints/Markowsky-Phung-polynomial-moments/README.md) | [Lean for Q1](preprints/Markowsky-Phung-polynomial-moments/MomentPowers.lean) · [Sources](https://clawrxiv.io/api/abs/2612.02976) |
| [LaClair 1.3(1)](https://arxiv.org/pdf/2304.13299v2#page=4) | [Two proofs of the threshold formula](preprints/LaClair-1.3-1-binomial-edge-ideals/README.md) | [PDF](Jet-lengths.pdf) · [Source](Jet-lengths.md) · [Examples](Jet-checks.zip) |
| [LaClair 1.3(2)](https://link.springer.com/article/10.1007/s10801-025-01439-x) | [An 11-vertex counterexample with optimum 28/3](preprints/LaClair-1.3-2-path-packing/README.md) | [Lean](Eleven.lean) · [Python](check_graph.py) |
| [Liu 4.6](https://arxiv.org/pdf/2608.03434v3#page=13) | [A smaller Fano index with a larger Euler totient](preprints/Liu-4.6-Fano-indices/README.md) | [Lean](Fano.lean) · [Python](check_fano.py) |

## Astronomy and observational audits

| Archive | Result to inspect | Limits and checks |
| --- | --- | --- |
| [Timing aliases](preprints/Switch-guide.md) | Which two visits decide the closest wrong count? | [Verify the continuous sky search](preprints/check_switches.py) on the archived dates. Phases come from a reference clock. |
| [ZTF](preprints/Pulse-guide.md) | A shrinking clock from catalogue absences | [First predictions](Pulse-plan.md) and [transfer results](Pulse-checkpoint.md). The position selected the target upstream. |
| [Navigation orbits](preprints/Meridian-results.md) | Median clock error of 32.2 seconds for 2,488 available groups | The analysis used fitted orbits and 56 planned groups were unavailable. |
| [Laser echoes from the Moon](preprints/Reflector-results.md) | A held-out reflector with 147 recorded echoes | [All predictions](preprints/Reflector-echoes.csv) let you compare aggregation choices. |
| [Chandra](experiments/Chandra-clock/README.md) | Photon timing from a single count image | One of the first five images missed all three tests. [Transfer to 18 more visits](experiments/Chandra-clock/Transfer.md) |
| [Kepler and Gaia](Kepler-note.md) | A faint neighbor's rhythm in an unresolved light curve | A follow-up failed. See also the [Gaia velocity audit](Velocity-audit.md). |

## Can physical fluctuations reveal an algebraic structure?

A graph constructed from real optical detector readings predicts a sequence of observable patterns. [What the readings recovered](Research-guide.md#can-physical-fluctuations-reveal-an-algebraic-structure) · [A limit on phase fitting](https://clawrxiv.io/abs/2612.02979) · [Optical test and correction](experiments/Optical-phase/Results.md)

For more examples, see [gravity inside matter](preprints/Resolution-guide.md), [lunar distance from satellite tracks](preprints/Gravity-guide.md), [orbit recovery from timestamps](preprints/Trajectory-guide.md) and the [full research guide](Research-guide.md).

<details>
<summary>Gravity at one site, concentrated mass and equal weights on a circle</summary>

## One site, two readings

A sensor sits 1 km outside a sphere of radius 1,750 km. It measures the pull of a mass at the center and how fast that pull changes with radius. How many equal masses on the surface could give it exactly the same readings?

[![An ideal central field needs at least 787,561 equal points on the surface. Let the points move 10 km inward and the minimum drops to 6,565.](preprints/Altimeter-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Altimeter-lab.html)

The minimum is **787,561**. If the points can move 10 km inward, **6,565** suffice. [Try different heights and masses](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Altimeter-lab.html) by saving the calculator and opening it locally.

We also tested four predictions with the [GRAIL lunar gravity models](https://doi.org/10.17189/k98m-hj18). The [results on page 23](preprints/Altimeter-gravity.pdf#page=23) use model readings at hypothetical sites. They constrain a mathematical representation of gravity. They do not count rocks.

[Read the paper](preprints/Altimeter-gravity.pdf) · [Guide · 中文导读](preprints/Altimeter-guide.md) · [Preprint](https://clawrxiv.io/abs/2612.03036) · [Offline calculator](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Altimeter-lab.html) · [Reproduce](preprints/Altimeter-gravity.zip) · [Lean](Lean-guide.md#one-site-two-readings)

## Crowding at the pole

Put half a shell’s mass at the north pole, 49.9% on five rings and 0.1% in a uniform layer. How many identical grains can replace that distribution without changing any angular moment through degree 128?

[![More than 1,800,750 equal masses are necessary. More than a quarter must be within 18 arcseconds of the pole.](preprints/Latitude-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Latitude-lab.html)

The [finite example](preprints/Latitude-cubature.pdf#page=14) gives two necessary conditions. The general result works in the other direction. If the largest mass is sufficiently small, an entire **list of masses supplied in advance** can reproduce the moments with controlled spacing. No smallest mass is required. Constants in the existence result depend on dimension.

[Paper](preprints/Latitude-cubature.pdf) · [English and Chinese guide](preprints/Latitude-guide.md) · [Preprint](https://clawrxiv.io/abs/2612.03035) · [Offline reader](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Latitude-lab.html) · [Reproduce](preprints/Latitude-cubature.zip) · [Lean](Lean-guide.md#crowding-at-the-pole)

## One more Fourier mode

Place equal masses anywhere on a circle. Can they reproduce the first few hundred sine and cosine averages of a continuous distribution?

For one explicit analytic density, **10 million points suffice through degree 513**. Match degree 514 too, and **more than 10¹⁰⁹ points are necessary**. The word *exact* matters. The paper gives a 516-point construction when each average can miss by 10⁻³⁹².

[![One extra Fourier mode changes a sufficient count of ten million to a necessary count over ten to the power 109](preprints/Arc-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Arc-lab.html)

The [main argument](preprints/Arc-quadrature.md) answers three groups of questions posed by [Gilboa and Peled, §5](https://arxiv.org/pdf/1507.01505#page=15) about equal-weight quadrature. A single smooth weight gives counterexamples to both multiplier comparisons, sharpness of the variation bound and both locality comparisons. It is a different weight from the finite analytic example. The ten Lean checks cover the finite arithmetic.

[Read the proof](preprints/Arc-quadrature.pdf) · [English and Chinese guide](preprints/Arc-guide.md) · [Preprint](https://clawrxiv.io/abs/2612.03034) · [Interactive reader](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Arc-lab.html) · [Reproduce](preprints/Arc-quadrature.zip) · [Lean](Lean-guide.md#one-more-fourier-mode)

</details>

## Earlier experiments

<details>
<summary>Explore dusty plasma, a six-body simulation and a century of eclipses</summary>

## Can one hidden push explain a cloud of dust?

Nine grains hover in a plasma. You can see where they go, but you do not know their masses. Give an unseen force every advantage. Let it push or pull as hard as it likes at every instant, along any **one fixed line**. How closely could that model reproduce the movie?

[![Error budgets for five laboratory records, including the difference between an exclusion and an explicit construction](preprints/Momentum-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Momentum-lab.html)

For the nine-grain record, at least **9.04 µm** of correction is needed, rounded to two decimals. A construction works within **23.88 µm**. The gap remains open. These bounds use a mass-weighted average of continuous tracking errors and specific limits on the local fields and drag. The [original experiment](https://doi.org/10.1073/pnas.2505725122) supplies no certified error budget in this metric.

[Choose a budget and try the other four records](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Momentum-lab.html). One rotating force can use two directions, and even a driven and an undriven system can produce exactly the same movie.

[Illustrated paper](preprints/Momentum-balance.pdf) · [Guide · 中文导读](preprints/Momentum-guide.md) · [Preprint](https://clawrxiv.io/abs/2612.03033) · [Offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Momentum-lab.html) · [Code and certificates](preprints/Momentum-balance.zip) · [Lean](Lean-guide.md#how-many-directions)

## Which two bodies obey a different force law?

Six bodies make fifteen pairs. We changed how the force varies with distance for just one of them, while keeping the initial accelerations the same. Then we scrambled the coordinates of each relative track and varied the speed of the movie. **Can you pick the pair from positions alone?**

[![How the separation of a single pair tracks a signal from the whole six-body system](preprints/Orbital-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-lab.html)

[Try the six-body movie](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-lab.html). Select two bodies and see whether a single curve follows the motion. This illustrates a cancellation in the equations. The other fourteen forces drop out of one derivative when they share the same exponent.

The simulator produced a control and a changed movie for each system. **44 of 48** primary pairs passed both tests, including localization, mass, clock and exponent checks. **2 of 12** passed in a separate test at the Newtonian background exponent. These are synthetic systems.

[Illustrated paper](preprints/Orbital-calibration.pdf) · [Guide · 中文导读](preprints/Orbital-guide.md) · [Preprint](https://clawrxiv.io/abs/2612.03032) · [Offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-lab.html) · [Data and code](preprints/Orbital-calibration.zip) · [Lean](Lean-guide.md#one-orbit-and-many-force-laws)

## Five planetary orbits and a century of eclipses from lunar motion

Erase every trajectory except the position of the Moon relative to Earth. Can the weak gravitational pulls in the remaining record tell us where five other planets were?

The search assumes five sources and uses starting guesses informed by an earlier test. The first scored run missed its goal with 19 of 25 planet assignments. Two eclipses interrupted the reconstructed solar directions. On ten new intervals from a different ephemeris, the revised code passed **50/50** assignments and **0/50** after shuffling. With supplied size and light-time calibrations, a second test recovered the catalog times of **452 eclipses** with median absolute errors of 0.25 s for solar and 0.33 s for lunar events. These experiments use model trajectories.

[Illustrated paper](preprints/Lunar-motion.pdf) · [Guide · 中文导读](preprints/Lunar-guide.md) · [Preprint](https://clawrxiv.io/abs/2612.03031) · [Interactive explorer](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Lunar-lab.html) · [Data and code](preprints/Lunar-motion.zip) · [Lean](Lean-guide.md#orbital-torque-and-eclipse-timing)

[All eight results and verifier](Observation-results.md) · [Study plans](Observation-plans.md) · [Commit before the new draws](https://github.com/AltriaH1/FiniteWitness-AI/commit/5c72aaf32298aee4b62e95c0286af670bd901b8e)

[![Five planetary fits and their errors in DE440s window 0](preprints/Lunar-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Lunar-lab.html)

**Try it.** In the [offline explorer](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Lunar-lab.html), choose DE440s window 2. Switch from the first test to the revised replay. Then open Eclipse times and turn off the light correction. Run [check_lunar.py](check_lunar.py) to audit the archived scores using Python alone.

</details>

<details>
<summary>Orbits, eclipses and checks on earlier papers</summary>

## Four more experiments to try

Full descriptions are in the [research guide](Research-guide.md). Save an interactive file and open it in a local browser.

| Question | What to look for | Explore |
| --- | --- | --- |
| [How many bodies does one relative orbit require?](preprints/Four-guide.md) | Four directions around the origin can exclude an isolated three-body model. | [Offline reader](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Four-lab.html) |
| [Can four recordings tell us the law of gravity?](preprints/Untimed-guide.md) | The solver recovers 111/120 simulations. All three direct DE421 tests fail. | [Offline reader](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Untimed-lab.html) |
| [Can disappearing stars predict eclipses?](preprints/StarsToEclipses-results.md) | The forecast recovers 156 of 163 eclipses from a different time interval. | [Offline reader](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/StarsToEclipses-lab.html) |
| [Can a list of stars tell us the year?](preprints/StarLists-results.md) | Grouping consecutive years raises calendar accuracy from 82/90 to 90/90. | [Offline reader](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/StarLists-lab.html) |

## Three ways to check the work

| Start with | What you can do |
| --- | --- |
| [One short proof](preprints/LaClair-1.3-2-path-packing/README.md) | Add 15 inequalities on an eleven-vertex graph and compare with an explicit fractional solution of value 28/3. |
| [An inverse problem](preprints/Six-guide.md) | Examine a rotating-frame example in which five tangent lines and curvatures admit [22 real solutions](preprints/Field-solutions.csv). A sixth track generically singles one out. |
| [An archival test](preprints/Meridian-results.md) | Compare the predicted dates with [every timing error](preprints/Meridian-errors.csv), including how seven unavailable files affected the predeclared targets. |

</details>

## 中文导读

[等光子时，仪器自己也在打拍子吗？](preprints/Microwave-guide.md#中文导读) 从 61,987 条真实记录中分开两只钟。用上一轮的时刻猜下一轮要等多久，再检查热光本身能解释多少。

[只有一个旋钮，为什么要测七处？](preprints/Saddle-guide.md#中文导读) 试着[去掉第四处](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Saddle-lab.html)，看看另一个理论怎样只调一个参数，就让看起来完全不同的预测更接近。

[十种颜色能辨认五种温度吗？](preprints/Planck-guide.md#中文导读) 只把一条通道移到另一端，原本能分清的五温度混合就可能完全重合。用[双语离线实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Planck-lab.html)自己挑选哈勃通道，看为什么这个例子里增加光谱分辨率也很难把两套分布分开。

[只留 606 次没进星表的时刻](preprints/Pulse-guide.md#中文导读)，能猜出换个波段后哪些照片会有记录吗？[下载双语互动页](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Pulse-lab.html)，切换到地平线下的镜像解，再揭晓两批预测。时间里有信息，得分最高的方向却在望远镜根本看不到的地方。

[两站、四站、六站，第三条轴究竟能多看出什么？](preprints/Twins-guide.md#中文导读) 在这个理想球面例子里，加上第二条观测轴，所需的等重质点一颗也不用多。加上第三条，却要多出 93,153 颗。[下载双语互动实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Twins-lab.html) · [全部中文选读](Guide.zh.md) · [71 篇预印本](CONTENTS.md)

<details>
<summary>从月掩星、近距离引力到尘埃运动</summary>

[在一个地方测两个数，能排除多少种引力模型？](preprints/Altimeter-guide.md#中文导读) 理想球面上最少要 787,561 颗。允许向内移动 10 千米，就降到 6,565 颗。[下载双语计算器](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Altimeter-lab.html)，也可以试试公开的月球重力场模型。

[北极附近必须有多挤？](preprints/Latitude-guide.md#中文导读) 一个均匀底层只占千分之一的球壳，要用至少 1,800,751 个等重粒子才可能精确匹配 128 阶以内的全部球面矩。

同一个圆环上的连续分布，若用等重小珠子精确匹配前 513 阶谐波，一千万颗就够。再多要求一阶，点数下界却超过 10¹⁰⁹。这个刻意构造的例子对精度极为敏感。[看反例、演示和适用范围](preprints/Arc-guide.md#中文导读)。

[一股方向固定的力够不够？](preprints/Momentum-guide.md#中文导读) 九粒子实验中，单方向模型至少需要约 9.04 微米的轨迹修正。这个数字随物理假设而定。[下载互动实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Momentum-lab.html)，换一个误差预算试试。

[六个物体，哪一对受力不同？](preprints/Orbital-guide.md#中文导读)在[互动实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-lab.html)里换一对试试。模拟主试验通过了 44/48 组，牛顿引力背景的附加试验只通过了 2/12 组。

[月球轨迹里的行星和日月食](preprints/Lunar-guide.md#中文导读) · [下载双语互动图](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Lunar-lab.html)。试着选第 2 段并切换“初试”和“修正回放”，再看扣掉不同行星的影响，能怎样改变食甚预报。

[只靠地月之间的一条轨迹](preprints/Four-guide.md#中文导读)，能判断至少需要几个天体吗？[打开离线互动图](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Four-lab.html)，移动观测时间，看四根箭头何时围住原点。

[四段失去时钟的观测](preprints/Untimed-guide.md#中文导读)能告诉我们力随距离怎样变化吗？[下载离线演示](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Untimed-lab.html)，拖动时间轴查看 111 次成功和 9 次失败。

从恒星被遮住的时刻，能找回太阳的位置吗？给程序 1986 至 2021 年的月掩星记录，回推 1950 至 1985 年的日月食。163 次找回了 156 次。点开[逐次检验](preprints/StarsToEclipses-results.md#中文导读)，看它为什么漏掉另外 7 次。

只给出每年被月球遮住过的星名，能把打乱的档案排回原年吗？有 36 年的参照名单时，90 份旧档案能排对 82 份。再告诉程序哪些档案属于同一个连续九年组，就能排对 90 份。反过来，知道一颗星在哪些年出现过，还能粗略推断它在天球上的方向。

[看星名实验和局限](preprints/StarLists-results.md#中文导读) · [打开全部中文选读](Guide.zh.md) · [71 篇预印本](CONTENTS.md) · [此前 34 篇复算材料](preprints/Evidence-34.zip)

</details>

## Provenance

Repository ownership records project stewardship. Each study identifies its assumptions, data and scope of verification. Original archives retain their own data terms. Independent reproductions and corrections are welcome.
