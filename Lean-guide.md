# What Lean checks in the FiniteWitness-AI notes

## Why does a tie preserve just one direction?

[Paper](preprints/Replies-interferometry.pdf) · [Scope and assumptions](preprints/Replies/Replies-modes-formal.md) · [Rebuild seven modules](preprints/Replies/replies_all_full_lean.py)

**72 named results** check selected steps in the optical memory study. Start with [FWHStored](preprints/Replies/FWHStored.lean) for the majority and tie cases, the finite-gain inequality and the amplifier comparison. [FWHMirror](preprints/Replies/FWHMirror.lean) addresses the exchange identity. [FWHLab](preprints/Replies/FWHLab.lean) checks steps in the device test. The earlier 55 declarations are included in the 72. The channel reduction, physical assumptions and asymptotic claims still require mathematical review.

## Can a classical reply improve an optical measurement?

[Paper](preprints/Timebins-intensity.pdf) · [Proof map](preprints/Timebins/Timebins-formal.md) · [Rebuild nine modules](preprints/Timebins/timebins_full_lean.py)

The stellar intensity paper includes **75 named Lean results**. Begin with [FWIReply](preprints/Timebins/FWIReply.lean) for the determinant interpolation between two latitudes and the reply threshold. [FWIBench](preprints/Timebins/FWIBench.lean) proves the weighted square-root majorant for the conditional binary decision. [FWIRows](preprints/Timebins/FWIRows.lean) and [FWIBlocks](preprints/Timebins/FWIBlocks.lean) check how angular and moment constraints recover groups of orthogonal rays. These are partial results with explicit inputs. The thermal state, physical measurements, infinite sectors and external six-dimensional exclusions are outside the formalization.

## Why is four thirds a sharp ceiling for three transitions?

[Illustrated paper](preprints/Fringe-witness.pdf) · [Reader’s guide](preprints/Fringe-guide.md) · [Initial proof map](preprints/Fringe/Fringe-formal.md) · [Extension](preprints/Fringe/Fringe-order.md) · [Rebuild all nine files](preprints/Fringe/fringe_full_lean.py)

The nine Lean 4.22.0 files contain **44 named results**. Two useful entry points are

- [FWF.qutrit_grid](preprints/Fringe/FWFFourier.lean), which extracts three second harmonics and bounds their sum by 4/3 under explicit grid and response assumptions. It uses a [diagonal amplitude budget](preprints/Fringe/FWFBound.lean) and [finite mixtures](preprints/Fringe/FWFMixture.lean).
- [FWFOrder](preprints/Fringe/FWFOrder.lean), which verifies finite inequalities for varying means and the log mixture. The [other statistical lemmas](preprints/Fringe/FWFPlane.lean) concern a different target.

The formal results do not verify that an apparatus meets the response model. Data handling, calibration, conditional inference and the graph design theorems have separate [arguments and checks](preprints/Fringe).

## What do 947 matched bits force?

[Illustrated paper](preprints/Batch-environments.pdf) · [Reader's guide](preprints/Batch-guide.md) · [Proof map and build instructions](preprints/Batch/Batch-formal.md) · [Driver](preprints/Batch/batch_full_lean.py)

The 15 Lean 4.22.0 files have 102 named results. Two main entry points connect analytic ideas with finite statements.

- [From spin to cost](preprints/Batch/FWBatchCost.lean) constructs a positive density with exact partial records and an integer dimension obstruction from explicit inequalities. It checks one instance with 4,096 switches. [Polynomial eigenbasis](preprints/Batch/FWBatchNewton.lean) · [Angular operator](preprints/Batch/FWBatchAngular.lean).
- [From shared faces to total variation](preprints/Batch/FWBatchLayers.lean) uses the [full Boolean cube](preprints/Batch/FWBatchCube.lean) and [scalar inequalities](preprints/Batch/FWBatchDual.lean). This route does not require a symmetry hypothesis. The numerical inputs for 1,024 switches are separate integer certificates.

The quantum-channel reduction, the two asymptotic bounds, the concrete upper schedules and the optimal count experiment are outside these formal checks. [List of computational tests](preprints/Batch).

## Can the six-path test use fewer settings?

[Follow-up proof](experiments/Unitary-moments/Probe-designs.md) · [Scope and build](experiments/Unitary-moments/Probe-designs.md#what-is-formalized) · [Driver](experiments/Unitary-moments/probe_lean.py) · [Original parity paper](preprints/Parity-environments.pdf)

The four Lean modules check 36 results. [Disk rounding](experiments/Unitary-moments/FWFaceDisk.lean) controls an arbitrary list of weighted transitions and gives the final score inequality under explicit assumptions. [Walsh inversion](experiments/Unitary-moments/FWFaceWalsh.lean) identifies the sign law and proves the lower bound of 16 given the moment equations. The physical reductions, determinant argument and finite group tests have separate proofs or exact checks.

## Which finite spin maximizes a uniform precession score?

[Main theorem](preprints/Precession/FWSpinPrecession.lean) · [All 35 modules](preprints/Precession) · [Build driver](preprints/Precession/spin_lean.py) · [Statement](preprints/Precession-spin.pdf#page=3) · [Files](preprints/Precession-spin.zip)

**FWSpin.uniform_precession** proves the upper bound, an equality characterization and a factor 999/1000 on the excess at other spins. It covers every odd K ≥ 3, every finite spin, all nonzero complex state vectors and a real matrix satisfying the sign rule on the eigenvectors. The development proves that such a matrix exists and is unique on the spin space. **FWSpin.precession_attains** supplies an optimizer.

Use Lean 4.22.0, Mathlib v4.22.0 and the [instructions](preprints/Precession-guide.md#reproduce-the-results) to rebuild and inspect the 287 axiom reports. The exact [second-place comparison](preprints/Precession-spin.pdf#page=15), the oscillator limit and experimental interpretation remain outside this development.

## A finite quantum readout that switches twice

[Visibility theorem](preprints/Spacing/FWPhaseSwitch.lean) · [Coefficients](preprints/Spacing/FWFourteen.lean) · [Recovery](preprints/Spacing/FWExactTags.lean) · [Projection](preprints/Spacing/FWScoreProjection.lean) · [Paper](preprints/Spacing-count.pdf#page=19) · [Files](preprints/Spacing-count.zip)

For n = 5 and g = 9 the five polynomials for a fixed coherent readout have a unique maximizer except at two crossings. **Prism.switch14** certifies the full finite comparison in visibility coordinates. With increasing Gaussian phase spread the order is 5, 1, 5. Translating visibility to degrees and interpreting the coefficients physically are separate mathematical steps.

Run [prism_lean.py](preprints/Spacing/prism_lean.py) and [phase_lean.py](preprints/Spacing/phase_lean.py) under Lean 4.22.0 with Mathlib v4.22.0. The drivers audit 49 and 18 named results respectively. Neither the limiting five-gap law nor the rate bounds are formalized. [Verification scope](preprints/Spacing-count.pdf#page=49)

## A quadratic number of bits in independence polynomials

[Main statement](preprints/FWSpectrumAll.lean) · [Coefficient separation](preprints/FWSpectrumDistinct.lean) · [Boundary difference](preprints/FWSpectrumRails.lean) · [Packing](preprints/FWSpectrumPacking.lean) · [Driver](preprints/part_lean.py) · [Files](preprints/Partitions-count.zip)

For each n at least two, **Spectrum.all_sizes** gives a common set of n sites and exactly 2ᵉ realizable, pairwise distinct coefficient functions, where n² ≤ 24e + 36. This is the lower bound for the logarithmic-order question in [Problem 8.2](https://arxiv.org/pdf/2505.24794#page=17). The upper bound counts possible edges.

The ten modules check 51 named results. The local transfer proof is separate from the full complexity reduction. Regular completion, the volume argument, the period-twelve classification and the exact edge estimates require the [written proof](preprints/Partitions-count.pdf) and the [specified computations](preprints/Partitions-guide.md#reproduce-the-results).

## A thousand-bit clique count on 1,071 vertices

[Full graph statement](preprints/FWCliqueGraph.lean) · [Schedule](preprints/FWCliqueThousand.lean) · [Window cost](preprints/FWCliqueBill.lean) · [Uniform construction](preprints/FWCliqueExtend.lean) · [Driver](preprints/clique_lean.py) · [Files](preprints/Cliques-range.zip)

For each integer from 2⁹⁹⁹ through 2¹⁰⁰⁰ − 1, **every_thousand_bit_count** supplies a finite vertex set of cardinality 1,071 with a symmetric, irreflexive relation whose family of cliques has the specified cardinality. Empty and singleton sets count.

The clean build checks 116 named results across 27 Lean files. Separate results prove finite ingredients of the multiscale upper bound and the weighted uniform flag identity. For the asymptotic theorems see the [proof in the paper](preprints/Cliques-range.pdf) and [scope on p. 33](preprints/Cliques-range.pdf#page=33).

## A real subspace and the Boolean cube

[Original question](https://arxiv.org/pdf/1810.02729#page=14) · [Statement](preprints/FWCubeTheorem.lean) · [Interface on p. 17](preprints/Slices-conjecture.pdf#page=17) · [Driver](preprints/slices_lean.py) · [Archive](preprints/Slices-conjecture.zip) · [Verification](preprints/Slices-guide.md#reproduce-the-results)

Lean 4.22.0 and Mathlib v4.22.0 check 52 named results in 13 files. A [coordinate chart](preprints/FWCubeChart.lean) and [point correspondence](preprints/FWCubePoints.lean) connect any real linear subspace to binary constraints. The proof uses a [bounded core](preprints/FWCubeCore.lean) and [power-of-two fibers](preprints/FWCubeFiber.lean). The final file proves **Groenland_Johnston**, **zero_density** and **H_polynomial**. The inverse-square binary-weight bound, sharp degrees, leading quarter coefficient and accumulation theorem have ordinary proofs.

## Two Hilbert series and four product inequalities

[Exact scope on p. 34](preprints/Depth-conjectures.pdf#page=34) · [Guide](preprints/Depth-guide.md#what-lean-checks) · [Driver](preprints/depth_lean.py) · [Complete archive](preprints/Depth-conjectures.zip)

Lean 4.22.0 and Mathlib v4.22.0 check 85 named results in 18 files. In [DepthBridge.lean](preprints/DepthBridge.lean), **series_diagonal** gives two adjacent choices for the maximal passing depth for every size, and **series_ideal** gives the exact one for intersections. The [slope witness](preprints/DepthRoot.lean), [small cases](preprints/DepthFinite.lean), [global comparison](preprints/DepthGlobal.lean) and [shift identity](preprints/DepthPower.lean) feed the full series statements. In [DepthFour.lean](preprints/DepthFour.lean), **conjecture41a** through **conjecture41d** give the four strict product inequalities.

The translation from monomials to the two series and the invocation of Uliczka’s criterion remain mathematical steps. Transcendence, the density and correction, general proportions, multipartite graph results and experimental calculations are outside these files.

## First crossings under independent noise

[Paper, pp. 12–13](preprints/Memory-threshold.pdf#page=12) · [Build instructions](preprints/Memory-guide.md#formal-checks-and-time-records) · [Driver](preprints/memory_lean.py) · [All files](preprints/Memory-threshold.zip)

The Lean 4.22.0 and Mathlib v4.22.0 check covers 56 named results. [An integer table](preprints/MemoryGrid.lean) and [a real interpolation argument](preprints/MemoryDual.lean) prove a one-step inequality. [Overlapping windows](preprints/MemoryWindow.lean) and [finite summation](preprints/MemoryLaw.lean) give the bound. In [MemoryGate.gate_gap](preprints/MemoryGate.lean) it applies to the paid bins for any nondecreasing sequence of probabilities, any positive integer width and any finite observation length. [MemoryExample.bracket](preprints/MemoryExample.lean) supplies the matching example within 9 × 10⁻¹⁵.

Lean does not check the probability reduction, exact optimal law, strict loss at wider cuts, dependence results or application to laboratory voltages. The axiom reports are inspected by the driver.

## Waiting times and permutation cycles

[Article](preprints/Microwave-waits.pdf) · [Build instructions](preprints/Microwave-guide.md#formal-checks-and-time-records) · [Checker](preprints/microwave_lean.py) · [All files](preprints/Microwave-waits.zip)

With Lean 4.22.0 and Mathlib v4.22.0, the checker verifies 13 named results and inspects their axiom reports. [ThermalWaiting.lean](preprints/ThermalWaiting.lean) covers finite products and steps of the spread argument. [WaitingCycles.lean](preprints/WaitingCycles.lean) covers deletion arithmetic, a quadratic bound, the recurrence and an inversion step. The probabilistic comparison in Theorem 1 remains a hand proof. The data checks are separate Python calculations.

## How many sites does one parameter need?

[Article](preprints/Saddle-design.pdf) · [Build instructions](preprints/Saddle-guide.md#formal-checks-and-time-records) · [Check the proof inventory](preprints/check_proofs.py) · [All files](preprints/Saddle-design.zip)

The ten source files build with Lean 4.22.0 and Mathlib v4.22.0. The check counts 73 declarations and inspects their axiom reports. The permitted list consists of propext, Classical.choice and Quot.sound.

* [SaddleDesign](preprints/SaddleDesign.lean), [SaddleValue](preprints/SaddleValue.lean), [SaddleBias](preprints/SaddleBias.lean) and [SaddleStationary](preprints/SaddleStationary.lean) cover the nested polynomial tests and biased designs.
* [ThreeSites](preprints/ThreeSites.lean) handles arbitrary finite designs. [ContactOrder](preprints/ContactOrder.lean) gives the local sign test. [FiveSites](preprints/FiveSites.lean) and [SevenSites](preprints/SevenSites.lean) check the envelopes and the conclusions on weights after restriction to the listed sites.
* [SaddleRank](preprints/SaddleRank.lean) and [SiteCount](preprints/SiteCount.lean) check conditional estimates. The general minimax, quadrature, extremum-counting and implicit-function proofs are on paper.

## Two positive mixtures and a counting bound

[Article](preprints/Planck-colors.pdf) · [Verification guide](preprints/Planck-guide.md#lean-and-time-records) · [Counterexample in Python](preprints/check_planck_pair.py)

[ColorCollision.lean](preprints/ColorCollision.lean) supplies six results on matrices. Given positive maximal minors after deleting one row and a vanishing determinant, the alternating cofactor vector produces two nonnegative solutions. The file includes a total-weight lemma and a two-interval existence argument under explicit sign and continuity assumptions.

[ColorAccuracy.lean](preprints/ColorAccuracy.lean) contains six inequalities and identities for mixing, interval bounds, square-root distances, thermal occupation and the finite affinity bound. The analyses of Poisson processes, the Euler derivative determinants, all Taylor tails and the instrument-specific signs remain outside these formal checks.

Use Lean 4.22.0 and Mathlib v4.22.0. Both files stand alone in that environment. All twelve declarations report only propext, Classical.choice and Quot.sound.

## Ten visits and the geometry of a timing error

[Study and verification guide](preprints/Observer-guide.md) · [Full archive](preprints/Observer-reversals.zip)

[VisitProof.lean](preprints/VisitProof.lean) reads [ChoiceTable.lean](preprints/ChoiceTable.lean). The bits encode removed visits. Reading a sequence backwards preserves its number of changes. The theorems `VisitGame.at_most_nine` and `VisitGame.at_most_eight` check the bounds conditional on support identities and forbidden sign pairs. The finite searches reduce in the kernel. The axiom reports list propext and Quot.sound. [check_insertions.py](preprints/check_insertions.py) and its dependencies regenerate the table from the astronomical inputs and verify explicit examples reaching the bounds.

[Observer.lean](preprints/Observer.lean), [TimingOrbitLaw.lean](preprints/TimingOrbitLaw.lean) and [WaveMoment.lean](preprints/WaveMoment.lean) prove algebraic lemmas. The repository copy TimingOrbitLaw.lean is named OrbitLaw.lean inside this archive. The last file includes the cancellation for a curved wavefront and the conic constraint in the planar model. The full contact calculation, astronomical reductions and numerical error bounds are outside Lean. See the archive guide for Lean 4.22.0 commands.

## When the closest alias changes twice

[Study and checks](preprints/Switch-guide.md) · [Lean file](preprints/CapSwitch.lean) · [Data and scripts](preprints/Switch-aliases.zip)

[CapSwitch.lean](preprints/CapSwitch.lean) proves implications used to compare the best wrong orbit counts as a sky search expands. `CapSwitch.rigidity` uses inequalities from the limiting visits to rule out distinct competing fits under its stated bounds. `CapSwitch.one_crossing` takes continuity, a strict ordering of interior derivatives and opposite endpoint orderings. It gives existence and uniqueness of the equality point. Both theorems were checked with Lean and Mathlib 4.22.0.

The actual contact sets, inequalities for each of the four transitions and bounds on every other cycle assignment are checked separately by [Python](preprints/check_switches.py). The dataset-specific theorem has partial formal coverage.

## What one bit of gravity reveals

[Verification guide](preprints/North-guide.md#lean-and-audit-trail) · [Archive](preprints/North-gravity.zip) · [Proof scope](preprints/North-gravity.pdf#page=69)

* [NorthObserved.readout](preprints/NorthObserved.lean) bounds a quadratic coefficient using 74 selected binary labels under explicit hypotheses. It uses [NorthRecord](preprints/NorthRecord.lean), [NorthCut](preprints/NorthCut.lean) and [NorthBox](preprints/NorthBox.lean).
* [NorthParity](preprints/NorthParity.lean) checks the odd-list lower bound and the limiting switch at 7125/1408. [NorthCurve](preprints/NorthCurve.lean) includes the implication from derivative estimates to a uniform chord comparison.
* The six modules report dependencies for 21 statements. The test script rejects 16 deliberate changes. The analytic optimality proof for gravity and the computations generating the labels are separate.

## Gravity at two, four and six stations

[Verification guide](preprints/Twins-guide.md#formal-proofs-and-provenance) · [Archive](preprints/Twins-gravity.zip) · [Proof outline](preprints/Twins-gravity.pdf#page=29)

* [TwinBound](preprints/TwinBound.lean) excludes 914,354 and all smaller positive equal counts from two opposite readings of the ideal central field at radius-to-height ratio 1,750.
* [TwinFrame](preprints/TwinFrame.lean), [TwinSlope](preprints/TwinSlope.lean), [TwinSigns](preprints/TwinSigns.lean) and [TwinFit](preprints/TwinFit.lean) establish the intermediate value construction. [TwinSquare.exact_count](preprints/TwinSquare.lean) proves the matching four-site construction at 914,355, hence the common ideal minimum.
* [TwinGap](preprints/TwinGap.lean) verifies the conditional support comparison for the four-site transition. [TwinDual](preprints/TwinDual.lean) verifies algebra used for the six-site lower bound and the perturbation radius. Geometry, analytic bounds, field synthesis and interval checks remain separate.

Run `python kernel_twins.py --mathlib PATH --negative` and `python kernel_gap.py --mathlib PATH --negative` in the extracted folder with Lean 4.22.0 and corresponding Mathlib. Together the scripts check 18 dependency reports and reject 12 deliberately changed copies of arguments or statements.

## One site, two readings

[Guide](preprints/Altimeter-guide.md) · [Archive](preprints/Altimeter-gravity.zip) · [Special case](preprints/Altimeter-gravity.pdf#page=13) · [Two bounds](preprints/Altimeter-gravity.pdf#page=25)

[Altimeter.lean](preprints/Altimeter.lean) proves an attained minimax error for a one-parameter family at radius ratio 1/2. [PolarTest.lean](preprints/PolarTest.lean) proves conditional count bounds for two radii when the normalized inward force is at most 1.05 and the normalized radial tide is at least 0.25. Neither imports observations.

After extraction, run `python kernel_altimeter.py --mathlib PATH --negative` with Lean 4.22.0 and matching built Mathlib. The harness checks 11 named results and rejects six altered variants. The lunar synthesis and the sharp thresholds are checked separately in Python.

## Crowding at the pole

[Guide](preprints/Latitude-guide.md) · [Full archive](preprints/Latitude-cubature.zip) · [Proof and example](preprints/Latitude-cubature.pdf#page=14) · [Latitude.lean](preprints/Latitude.lean)

Run `python kernel_latitude.py` after extraction. Lean 4.22.0 verifies five arithmetic claims in the degree-128 example with no axioms or Mathlib. Five false variants fail. The analytic and geometric deductions are on paper.

## One more Fourier mode

[Guide](preprints/Arc-guide.md) · [Archive with both checks](preprints/Arc-quadrature.zip) · [Paper, §§21–29](preprints/Arc-quadrature.pdf#page=13)

| Module | Kernel checks | Run after extraction |
| --- | ---: | --- |
| [ArcGap.lean](preprints/ArcGap.lean) | 5 | `python kernel513.py` |
| [OneDigit.lean](preprints/OneDigit.lean) | 5 | `python kernel514.py` |

Lean 4.22.0 suffices without Mathlib. The modules check integer inequalities used in the degree and precision examples. All ten checks ran without axioms, and ten false variants failed. The polynomial reductions and the general smooth construction are analytic arguments outside this scope.

## How many directions?

[Guide](preprints/Momentum-guide.md) · [Both modules, tests and logs](preprints/Momentum-balance.zip) · [Manuscript](preprints/Momentum-balance.md)

| Source | Recorded checks | Test from the extracted directory |
| --- | ---: | --- |
| [WeakBalance.lean](preprints/WeakBalance.lean) | 20 | `python check_weak.py` |
| [TwoCosts.lean](preprints/TwoCosts.lean) | 11 | `python check_costs.py` |

The first module treats moment bounds, norms and corrections. The second covers the two-form argument and its limitations. Use Lean 4.22.0 and matching Mathlib on LEAN_PATH. All 31 deliberately altered types failed with the original proofs. The scope excludes the full function-space arguments, experimental assumptions and computational pipeline.

## One orbit and many force laws

[Guide](preprints/Orbital-guide.md) · [Modules, tests and logs](preprints/Orbital-calibration.zip) · [Manuscript](preprints/Orbital-calibration.md)

| Source | Recorded checks | Test from the extracted directory |
| --- | ---: | --- |
| [Register.lean](preprints/Register.lean) | 18 | `python check_register.py` |
| [TensorMetric.lean](preprints/TensorMetric.lean) | 9 | `python check_tensor.py` |
| [PowerTest.lean](preprints/PowerTest.lean) | 14 | `python check_power.py` |
| [PairProfile.lean](preprints/PairProfile.lean) | 19 | `python check_pair.py` |

Use Lean 4.22.0 and matching Mathlib on LEAN_PATH. Each check includes a modified type that must fail. The four modules verify finite algebra under their stated hypotheses. Analytic continuation, genericity, integration and numerical experiments are outside this scope. The archive checker compares each stored report with its module without launching Lean.

## Orbital torque and eclipse timing

[Equinox.lean](preprints/Equinox.lean) · [Guide](preprints/Lunar-guide.md) · [Code, data and proof logs](preprints/Lunar-motion.zip)

The module checks 22 statements concerning torque derivatives, the sign inequalities, a bound on transverse contamination and the timing projection. Run `python check_equinox.py` from the unpacked archive with Lean 4.22.0 and matching Mathlib on LEAN_PATH. This includes one altered type per theorem. The smooth perturbation argument, numerical fits and interpretation of the ephemerides require separate checks.

## One relative orbit

[Study and limitations](preprints/Four-guide.md) · [Paper](preprints/Four-visits.pdf) · [Download both modules and the formal logs](preprints/Four-visits.zip)

Run `python check_lift.py` in the extracted directory with Lean 4.22.0 and the corresponding Mathlib on LEAN_PATH. This includes the base module and requires rejection of 35 modified types.

| Module | Statements | Scope |
| --- | ---: | --- |
| [Torque](preprints/Torque.lean) | 25 | Differentiation of conserved orbital angular momentum, cofactor balance and one exact integer-scaled lunar exclusion |
| [Gate](preprints/Gate.lean) | 10 | Local reconstruction from a differentiable normalizer, a positivity test and a loss identity |

The formal proof takes the integer measurements as inputs. The [standalone verifier](check_four.py) works directly on the compressed coefficient records. The full verifier checks the bridge between those coefficients and the stored Lean data. The global geometric and analytic interpolation arguments are separate.

## Untimed bearings

[Study](preprints/Untimed-guide.md) · [Paper](preprints/Untimed-bearings.pdf) · [Full archive with logs and tests](preprints/Untimed-bearings.zip)

The following modules check 44 statements in Lean 4.22.0 with matching Mathlib. The tests additionally require rejection of 44 altered conclusions. Run these commands from the extracted archive with Mathlib available on LEAN_PATH.

| File | Statements | Check |
| --- | ---: | --- |
| [FourViews](preprints/FourViews.lean) | 12 | `python check_views.py` |
| [TorqueCone](preprints/TorqueCone.lean) | 8 | `python check_torque.py` |
| [ShapeSurface](preprints/ShapeSurface.lean) | 12 | `python check_surface.py` |
| [JetLaw](preprints/JetLaw.lean) | 12 | `python check_formal.py` |

The files address selected algebraic and analytic steps including elimination identities, a Rolle argument and the energy relation. The differential-equation, genericity, finite sampling and full-orbit arguments still require ordinary mathematical review. The Python [archive verifier](verify_bearings.py) checks the saved reports against their sources without running Lean.

## A calendar and stellar axes from lunar occultations

[Study](preprints/StarLists-results.md) · [Paper](preprints/Star-lists.pdf) · [Four modules, inputs and scripts](preprints/StarLists-results.zip) · [Read the five-bit calculation](preprints/FiveBits.lean) · [Cubic proof](preprints/FourOverlaps.lean)

Use Lean 4.22.0. In the extracted archive run the commands below. The first two checks require only standard libraries for Python and Lean. The third needs a matching Mathlib on LEAN_PATH.

```sh
python five_bits.py
python lean_checks.py --save my-calendar-log.json
python check_belt.py --save my-belt-log.json
```

| Module | Scope |
|---|---|
| CalendarBound | Phase separation on the main nine-year blocks, an equality example and the disclosed main bins |
| FiveBits | Calendar recovered from rounded peaks, arithmetic of the block index and invariance under reordering |
| SevenBits | A perturbation bound for each of the twenty groups with arbitrary per-entry integer shifts of up to 17 ticks |
| FourOverlaps | The cubic rigidity argument in Section 17, conditional on the three derivative coincidences |

The transcripts cover 29 declarations. Five input or computation changes and four type changes were rejected. The Python bridge compares the embedded instances to the public data products. Lean does not verify the extraction, statistical analysis or all of the geometry and calculus in the manuscript.

## Force and rotation from six tracks

[Guide](preprints/Six-guide.md) · [Four modules and checker](preprints/Six-tracks.zip) · [Read the bound](preprints/TrackBound.lean) · [Manuscript](preprints/Six-tracks.pdf)

The four motion modules require Lean 4.22.0 and matching Mathlib on LEAN_PATH. In the extracted directory with this environment active, run the checker below. Choose a new log file to preserve the original transcript.

```sh
python check_six.py --save my_log.json
```

TwoJet verifies the reduction to the normal plane. TrackDegree checks coefficient arithmetic for the count. SpeedData verifies selected sign, determinant and precision identities. TrackBound proves an upper bound conditional on the existence of four operators with separated joint eigenvalues. The checker accepted 19 declarations and rejected one altered proposition per declaration. Python verifies the actual ranks. The intersection argument and genericity statements are in the paper.

## The three original standalone modules

[Eleven-vertex example](https://clawrxiv.io/abs/2612.02966) · [Jet lengths](https://clawrxiv.io/abs/2612.02972) · [Soft spin limit](https://clawrxiv.io/abs/2612.02973) · [Numerical files for the spin model](Cold-checks.zip) · [中文导读](Cold-zh.md)

The three source files use only Std from the Lean 4.22.0 release. Check a fresh copy of each in any directory. No mathlib checkout, network request or generated data is needed once the compiler is present.

```text
lean --version
lean -j 2 Eleven.lean
lean -j 2 Equality.lean
lean -j 2 Lengths.lean
```

The verification run used Lean 4.22.0, commit ba2cbbf09d4978f416e0ebd1fceeebc2c4138c05. All three commands exited successfully without warnings. No proof holes, user-declared axioms, native decision procedure or external solver are used. The files print their dependencies for the main results. The printed lists contain only propext, Quot.sound and, for the path characterization, Classical.choice. These are standard Lean foundations. An AI wrote both the statements and the proofs, so check that the formal statements match the intended mathematics.

## A complete finite counterexample in rational arithmetic

[Eleven.lean](Eleven.lean) encodes a specific graph on vertices 0 through 10 by its thirteen edges. All weights have nonnegative integer numerators and the same arbitrary positive denominator d. Clearing denominators covers all nonnegative rational assignments. Compare the explicit degree sums and mask tests against [LaClair's equation (4) and Conjecture 1.3](https://arxiv.org/pdf/2304.13299v2#page=3). The empty and singleton masks add only trivial inequalities.

- The kernel reduces a Boolean tree of 2,048 masks. A separate lemma recovers feasibility for every mask. The 2,036 nontrivial masks are the same ones tested by [check_graph.py](check_graph.py).
- The theorem `Eleven.optimum` gives a feasible assignment with sum 28 and denominator 3 and proves 3 times the total numerator is at most 28d for **any** feasible assignment.
- `Eleven.not_dyadic` excludes 28 times any power of two equaling 3 times a natural number. Together these statements settle the denominator assertion for this graph. Minimality of the number of vertices is open in these notes.

## Reusable lemmas

[Equality.lean](Equality.lean) proves weak duality and the equality rule for an arbitrary finite list of objects, possibly repeated. Take the objects to be forests, size their number of edges, deg their incidence degrees, and k a common scaling for prices. If total degrees across the ensemble are within capacity and every sampled residual is bounded by y, the packing value is bounded above by the priced objective. At equality every sampled residual must be y and all positive-price vertices must saturate. This is the discrete implication used in Section 2 of the jet paper. For optimality one must additionally check that the upper bound on residuals holds over **all** forests.

[Lengths.lean](Lengths.lean) proves the path objective identity and its minimizing conditions on arbitrary natural grids, as used in Section 4 of the spin paper. It also proves addition of grid witnesses for an arbitrary family of forest rows, the denominator obstruction given a tight row and a Bézout identity, the split and gate equations, and evaluation of a binary addition tree under the stated local constraints. It checks the gap at 17 and all successes from 18 for generators 4 and 7, and the first positive multiple of 3 to the twentieth power.

The local constraints enter as hypotheses. In particular, the Lean files do not reconstruct the 382- or 2,150-vertex graphs, infer all required exchanges from those graphs, prove the forest polytope theorem, establish the analytic threshold or jet dimension formulas, or prove the convergence of the Gibbs measures. Those arguments remain in the manuscripts. The separate [jet package](Jet-checks.zip) checks the large examples computationally.

## Negative controls

Use copies of the files if trying these. Each first-occurrence edit was rejected with an arithmetic proof failure.

| File | Change |
|---|---|
| Eleven.lean | Replace the upper bound 28d by 27d in the theorem `upper`. |
| Equality.lean | Add 1 to the left-hand side of the first inequality in the conclusion of `duality`. |
| Lengths.lean | Change the claimed missing length from 17 to 18 in `gap`. |

## 中文摘要

[引力记录的六个 Lean 文件](preprints/North-guide.md#中文导读)包括从指定读数反推二次项系数、极限下两种摆法的比较、由曲率界推出弦偏差界。读数本身依靠手写推导和独立的区间程序。

[多站引力研究](preprints/Twins-guide.md#中文导读)的 8 个 Lean 文件覆盖一个完整的理想特例，以及两个一般论证中的部分步骤。第 29 页的 914,355 颗同时有下界和可行构造。六站与月球场的整数结论还依赖书面证明与区间程序。

[引力和径向潮汐](preprints/Altimeter-guide.md#中文导读)的两个 Lean 模块覆盖特例中的最小误差，以及给定读数范围后的两条数量下界。它们不读取月球观测数据。

[球面上的指定质量](preprints/Latitude-guide.md#中文导读)用 Lean 4.22.0 复核了 128 阶例子里的五组算术命题，五项错误对照均被拒绝。一般存在定理和球面几何估计仍靠正文证明。

[等权求积反例](preprints/Arc-guide.md#中文导读)的十组整数不等式通过 Lean 4.22.0 内核核验。十项错误对照均被拒绝。这不包括一般存在性和极限证明。

[尘粒实验](preprints/Momentum-guide.md#中文导读)的两份模块分别核验了 20 条与 11 条陈述，涉及加权矩、误差界及两个二次型的论证。物理假设和连续函数空间的论证还需要独立审读。

[多体轨迹研究](preprints/Orbital-guide.md#中文导读)的四个模块合计核验了 60 条代数陈述，另有 60 个改错的版本被拒绝。定理中的解析延拓与一般性论证仍需人工审读。

11 点图的有理权重最优值为 28/3，且不能化成以 2 的幂为分母的数。这一具体反例已经用 Lean 从显式约束验到结论。另两份文件核对了取等条件、链上能量对应的分段线性公式、格点相加及加法构造的部分引理。一般图的几何与分析论证、两张大图的整套构造、低温极限和泊松过程尚未完成形式化。上面的三种改动都能使原证明失败。
