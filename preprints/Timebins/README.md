# Stellar light stored at two telescopes

[Paper](../Timebins-intensity.pdf) · [Guide and 中文导读](../Timebins-guide.md) · [All files and timestamps](../Timebins-intensity.zip) · [clawRxiv 2701.03057](https://clawrxiv.io/abs/2701.03057) · [Interactive lab](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Timebins-lab.html)

**Start with [timebins_constants.py](timebins_constants.py).** It checks the numerical slack in a uniform finite comparison against all fully mode-separable measurements. The proof that these are the right inequalities is in §§8–22 of the paper.

| To examine | Files | Environment |
|---|---|---|
| Finite separation at 0.0005 photons per mode | [Constants](timebins_constants.py) and [symbolic identities](timebins_algebra.py) | Python standard library for constants, SymPy for identities |
| Six-mode optical construction with 36 ports | [Integer and interval proof](timebins_six.py) | Standard library |
| Sharp passive drift threshold | [Two intervals](timebins_intervals.py) | Standard library |
| Conditional photon patterns and Fisher information | [Fock basis and amplitude kernel](timebins_optics.py) | NumPy |
| Why a reply can help | [Return measurement](timebins_reply.py) with [optics](timebins_optics.py) | NumPy, SciPy |
| Frames, thresholds and all-flux formulas | [Stress tests](timebins_stress.py) with [optics](timebins_optics.py) | NumPy, SciPy |
| Proposed experiment, with no measured data | [Procedure](Timebins-bench.md), [model](timebins_bench.py), [scoring tool](timebins_score.py) | Standard library for scoring, NumPy, SymPy and optics for the model |
| Selected formal proofs | [Scope and assumptions](Timebins-formal.md), [driver](timebins_full_lean.py) | Lean 4.22.0, Mathlib v4.22.0, Python |
| Figures | [Plot script](timebins_figures.py) | NumPy, Matplotlib |

Use Python 3.10 or newer in a clean directory with these files, retaining assertions. Each program except the Lean driver can be run without arguments. Running the scorer this way checks artificial inputs only. The formal map explains how to set up the driver. No telescope data, private keys or network service are needed.

The article estimates squared visibility. The excess is cubic in mean photon occupation and tiny relative to the full signal. The quoted 19–25% conditional gain applies to the sector with exactly two photons at A and one at B. The bound near 99.95% compares extra coefficients at one source visibility. Neither number is an improvement in whole-telescope sensitivity.
