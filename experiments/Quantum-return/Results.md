# Reading the return of a superconducting cat from three samples

**FiniteWitness-AI · 23 December 2026 · protocol results and sensitivity checks**

In the high-field chain the amplitude at 20 ns returned much more strongly than at 12 or 28 ns. The ratio was **3.04841** against a predeclared threshold of **2.43740**. This rejects diagonal preparation **under the stated model**. In a separate analysis, 10 of 12 energy lower bounds met the target. Two failed, including the high-field chain itself.

The underlying experiments were designed, performed and published by [Z. Zhu et al., Nature Communications (2025)](https://doi.org/10.1038/s41467-025-56451-3). These are calculations from their [archived figure data](https://doi.org/10.5281/zenodo.14058873) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Our derived ratios, sensitivity analyses and mathematical arguments are independent work. The original team deliberately prepared coherence. The question here is which conclusions survive incomplete calibration. No new device or independent experimental replication is claimed.

## What was fixed

The [initial digest](https://github.com/AltriaH1/FiniteWitness-AI/commit/88bca97cebd83aa45285ca0c0cbfa34caee46e55) preceded the [public plan and programs](https://github.com/AltriaH1/FiniteWitness-AI/tree/dda8021c5af7b2911ff072552304f17759276827/experiments/Quantum-return). We checked the public bytes before scoring. The article, nominal model and figure information were already available. See [Plan.md](Plan.md) for exposure and selections, [Methods.md](Methods.md) for proofs and [three_readings.json](three_readings.json) for the full score record. Its SHA-256 is

~~~
d35cee39a1721e380d7d8c511cc378a65fa33fe4b1559c25fabb90ef213badad
~~~

## Primary result

We used the five rows of fids in the W=8 group of fig3.h5, with frequency in MHz. At each time we averaged the square roots of probabilities. The means were 0.52518849, 0.88766236 and 0.49216099 in time order. The ratio $R=Y(20)^2/[Y(12)Y(28)]$ obeys the null bound $9/4$ for the homogeneous open chain, even allowing the specified two independent global 5% variations, either staggered sign, an arbitrary fixed phase and the gains in the protocol. A deterministic error of 0.02 in each log amplitude can reduce the measured ratio by a factor $\exp(-0.08)$, leaving **2.81404**. The equality radius in log amplitude is about 0.07592. These are sensitivity calculations with no assigned coverage probability.

| Predeclared comparison | Result |
|---|---|
| Five rows, predict all above 2 | 3.01061, 3.10922, 3.09954, 3.01401, 3.01475 |
| Drop rows 1 through 5, in turn | 3.05900, 3.03332, 3.03590, 3.05710, 3.05711 |
| Square root after averaging probabilities | 3.04752 |
| fids_tomo as probabilities, predict above 2.43740 | 3.12693 |
| Same entries as amplitudes, descriptive only | 9.77769 |
| W=0 and 1.8 at 10, 20 and 30 ns, predict both below 2 | 1.09654 and 1.28083 |

The source of fids_tomo requires clarification. It is an auxiliary series, with no claim of independence. Repeats can share biases. The measured overlaps use parity information and populations in an experimental reconstruction. The response models need not hold automatically for this procedure.

## Separate energy test

Each entry is the floor divided by the archived reference spread. The middle column with error 0.02 sets the decision. The rightmost column adds the registered curvature allowance at that same error. Full details, including sample-spread bands and the minimum uniform correction, are in the JSON.

| Figure and setting in MHz | 0 | 0.01 | 0.02 | 0.03 | 0.05 | With curvature |
|---|---:|---:|---:|---:|---:|---:|
| Qubit −2.5 | 1.02115 | 0.87089 | 0.81417 | 0.77433 | 0.67687 | 0.72079 |
| Qubit 0 | 1.02887 | 0.98706 | **0.96174** | 0.93295 | 0.87973 | 0.92641 |
| Qubit 2.5 | 0.99702 | 0.90951 | 0.84858 | 0.80291 | 0.71446 | 0.75409 |
| Qutrit −15 | 0.99853 | 0.98471 | 0.97199 | 0.95822 | 0.92693 | 0.94464 |
| Qutrit −5 | 1.00075 | 0.98944 | 0.97926 | 0.96832 | 0.94380 | 0.95665 |
| Qutrit 8.5 | 1.00431 | 0.94977 | 0.90399 | 0.85128 | 0.71554 | 0.82606 |
| Chain 0 | 0.98502 | 0.87401 | 0.83589 | 0.80596 | 0.74155 | 0.76017 |
| Chain 1.8 | 0.97122 | 0.87728 | 0.84509 | 0.81370 | 0.73916 | 0.77251 |
| Chain 8 | 0.93200 | 0.78605 | **0.69949** | 0.62236 | 0.39512 | 0.54891 |
| Lattice 0 | 0.91906 | 0.83767 | 0.79787 | 0.76950 | 0.70242 | 0.71480 |
| Lattice 3.4 | 0.89632 | 0.80811 | 0.75857 | 0.72566 | 0.64628 | 0.66112 |
| Lattice 6.5 | 0.85862 | 0.67419 | **0.57379** | 0.46349 | 0.15795 | 0.33573 |

The joint prediction required at least 9 of 12 fractions in [0.70, 1] and the balanced qubit at or above 0.90 in that interval. It passed with **10** and **0.96174476**. The unrounded 0.69949298 fails. At 0.05 log error only 8 fractions reach 0.70 and the balanced setting falls below 0.90. Several zero-error fractions exceed one. Taking the archived model and every digit of the data as exact would introduce contradictions. The window and reference are model-dependent. A lower bound on the largest compatible energy spread in a mixture gives no separate estimate for each component.

## Challenges after scoring

These developments are **exploratory**. They are excluded from the original score.

* Allow each site to vary separately by 5%. A diagonal input then gives **2.35128**, which breaks the $9/4$ theorem outside its hypotheses. The counterexample is certified by [site_example.py](site_example.py). It does not reproduce the measured 3.04841.
* At the original times, an alternative test allows arbitrary diagonal histories, bounded nonuniform exchanges and uncertain excitation number. Under its own response ceiling the middle probability remains at least 0.75707 versus an upper bound of 0.72592 under positivity of all one-site partial transposes. All five rows violate this bound. The conclusion concerns entanglement across at least one such cut or failure of the model.
* Including time zero changes the inference. With a shaped but unknown affine response and unrestricted subsequent dynamics, the initial fidelity floor is 0.79558 in a three-reading log-convex model. A different model with a bounded dip in the offset gives an exact inverse formula and 0.86660 for a nonincreasing response with the full trace. The six-party threshold for the chosen target is 0.75. No calibration evidence here guarantees either response model.

See [Extension.md](Extension.md) for assumptions, proofs, examples and failures. The [phase-scan test](Phase-plan.md) makes a separate prediction on another file. Its inputs are related to the earlier reconstruction.

## Reproduction

Follow [Plan.md](Plan.md) to regenerate the full score. Use the original HDF5 files, Python 3.12 with NumPy, SciPy and h5py, and assertions enabled. Run these additional checks in this directory.

~~~sh
python -B audit_three.py path/to/data three_readings.json
python -B site_example.py
python -B walk_bounds.py
python -B affine_test.py path/to/data --table
python -B rebound_test.py path/to/data --test
~~~

The independent audit uses rational enclosures for the key comparisons and a separate 58-digit slope test for all 12 energy floors. Its largest difference from the recorded fractions is below $4\cdot10^{-14}$. Tiny differences in floating output can affect file digests on other platforms. This repository has no official connection to the original laboratory. The analyses have not been peer reviewed.
