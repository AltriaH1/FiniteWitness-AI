# Scope of the 55 Lean results

[Paper](../Replies-interferometry.pdf) · [Bilingual guide](../Replies-guide.md) · [Build driver](replies_full_lean.py)

The files below certify parts of the derivations. The photon thresholds, optical protocols, SLD reduction as a whole, normal limit, clipping argument and experimental assumptions still require reading the paper. In particular the 55 declarations do not constitute a formal proof of Theorems 1–4.

| Sections | Source | Results | What is checked |
|---|---|---:|---|
| §§16–17 and accompanying notes | [FWHTangent](FWHTangent.lean) | 9 | Product of excess inverse weights, scalar equivalence and attaining factors with positive deficits, centering, weighted Cauchy inequality, auxiliary dilution and tail bounds. The operator square and meaning of the tangent inputs are on paper. |
| §§31–35 | [FWHCutoff](FWHCutoff.lean) | 9 | Two-coordinate reflection norm, diagonal, projection estimate after scalar reduction, dual bound with positive deficits, stable comparison, numerical strict gains above 0.078% and 0.21%. Exact fractions are also checked in the Python program. |
| §§31–33 | [FWHMirror](FWHMirror.lean) | 8 | A finite arbitrary-index complex double sum has zero imaginary part under the stated Hermitian and symmetric hypotheses. This file also checks real coordinate projection, the row bound and the summing step. Identifying the filtered optical matrices, grouping real and imaginary parts and the final duality argument are outside Lean. |
| §§36–51 | [FWHPhase](FWHPhase.lean) | 11 | Coefficient-ratio identity, monotone products, angle rationalization, two-sector comparison, inverse block square and regularization, shifted indices and normal exponent identities. No integral, code recovery, centrality as a whole or limit theorem is formalized. |
| §§53–65 | [FWHSize](FWHSize.lean) | 8 | Scalar slack and separation estimates, a quadratic comparison, a square-root gap estimate, tail and mixture inequalities. The Hilbert-space estimates, control uniform in the pilot and physical construction are on paper. |
| §§18, 20, 24–30 | [FWHLab](FWHLab.lean) | 10 | Tap and seed fractions, averaging a linear variational test across poles, finite gain criterion, a three-input inequality and two exact rational comparisons conditional on the stated input bounds. These do not verify any physical device. |

## Recheck

Use Lean 4.22.0 and a project with Mathlib v4.22.0 already built. From that project run

~~~sh
lake env python /path/to/replies_full_lean.py
~~~

Keep all six Lean files beside the driver. It copies sources into a new build folder, uses one Lean thread, and starts the search path with that folder. The only local module import is FWHCutoff from FWHMirror. It checks each theorem name against a request for its axioms. Look for 55 cumulative results and inspect the report in the new folder. The driver rejects warnings, placeholder proofs and reported dependencies beyond propext, Classical.choice and Quot.sound. It does not install dependencies, fetch files or audit the compiler.

## A suggested review

Read the hypotheses in mirror_global, mirror_rows and cutoff_dual. They show where finite algebra ends and where the optical identification and optimization have to be checked. Next compare lab_table with lab_example. The former assumes three exact error probabilities. The latter assumes two contrast bounds. The calibration, the dilation identity and the interpretation of the reported source values remain distinct steps.

For independent computational comparisons run the scripts listed in the guide. Floating point and finite trials serve as error checks. The strict integer cutoffs use exact arithmetic.
