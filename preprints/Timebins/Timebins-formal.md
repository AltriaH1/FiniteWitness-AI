# What the 75 Lean results certify

[Paper](../Timebins-intensity.pdf) · [Bilingual guide](../Timebins-guide.md) · [Build driver](timebins_full_lean.py)

Each file checks one part of a mathematical argument. The optical experiment, the existence of physical instruments and the full collection of theorems have not been formalized. A reviewer can isolate a module by choosing the claim on the left and reading its input hypotheses on the right.

| Claim and paper sections | Module | Named results | Mathematical inputs supplied outside the module |
|---|---|---:|---|
| Upper bound on optical energy, §§25–27 | [FWIEnergy](FWIEnergy.lean) | 9 | A finite weighted overlap distribution with its first moment and lower bound on the second. Checks interpolation, the root and the weighted slack. |
| Equality of other overlaps at orthogonal rays, §§27–29 | [FWIRows](FWIRows.lean) | 7 | A finite row system with the stated symmetry, positivity, first and mixed second moments. Checks atom weights and the transitivity argument. |
| How many rays and neighbors, §§27–29 | [FWIBlocks](FWIBlocks.lean) | 5 | The preceding row system and angular supports. Checks individual weights imply cardinalities and each equivalence class has size m. |
| Two-bin strict advantage, §§14–16 and §22 | [FWICross](FWICross.lean) | 8 | Given a bound on the crossed minor, centers the score and absorbs its cost. The final inequality assumes the tail cost and a passive lower bound. |
| High-visibility tetrahedron, §§33–36 | [FWISphere](FWISphere.lean) | 10 | Checks pointwise polynomial comparison and scalar inequalities. The tensor projection and moment bounds giving the central estimate are mathematical inputs. |
| Three-photon laws, §§13, 20–24 | [FWIOptics](FWIOptics.lean) | 8 | Supplied spectra and parameter ranges. Checks the chord, symmetric mean, optical coefficients, floors and the final rational slack. |
| One-way spin and passive loss, §§40–41, 48–53 | [FWIDrift](FWIDrift.lean) | 9 | Scalar spin bounds, zero-visibility contact and loss comparison. The positive-visibility analytic argument and rational intervals are separate. |
| A return message, §§43–47 | [FWIReply](FWIReply.lean) | 11 | Given the spin representation, checks the tangent majorant, variational reduction, determinant interpolation, real Schur inequality, mixture normalization and phase threshold algebra. |
| Binary laboratory comparison, §§60–64 | [FWIBench](FWIBench.lean) | 8 | Checks the conditional gain range and the square-root bound, including a finite weighted sum with moment hypotheses. The optical likelihood and sampling assumptions are outside Lean. |

## Rebuild

With Lean 4.22.0, the matching Mathlib v4.22.0 already built, and Python 3.10 or newer, run this command in the Mathlib project. Substitute the path to the supplied driver. Leave the nine Lean files next to it in a writable directory.

~~~sh
lake env python /path/to/timebins_full_lean.py
~~~

The driver copies only the supplied modules into a fresh directory. It uses a single Lean thread, treats compiler warnings as a failure, and asks Lean to print the axioms of each named theorem. It verifies that every theorem appears once and that only the standard axioms of propositional extensionality, classical choice and quotient soundness occur. The source check rejects proof placeholders, native evaluation shortcuts and new axioms. The final count must be 75. The directory contains an audit log and the compiled objects. Do not run with Python optimization flags.

## What to check independently

1. Derive the sector kernel from the phase-averaged thermal source, including the common prefactor. The identity must use one shared phase draw per block.
2. Check that the crossed minor uses the original effect. The low-number projection cannot be put before that test.
3. In the passive calculation distinguish trace weights from two independent port draws. The mean overlap under independent draws is 1/m, but the trace law has an additional factor.
4. In the returned protocol check that each refinement sums to the same coarse effect for both signs. Normalizing an ensemble separately for each sign is insufficient without this identity.
5. In the proposed experiment keep all denominators. Matching one of seven axes reproduces a conditional distribution and costs a factor seven.
6. No source in this package independently verifies the two large external exclusions for dimension six. The optical characterization and the explicit 36-port lower bound remain meaningful independently of those reports.
