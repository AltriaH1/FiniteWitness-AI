# Scope of the combined 72-result Lean build

[Article](../Replies-interferometry.pdf) · [Bilingual guide](../Replies-guide.md) · [Combined driver](replies_all_full_lean.py) · [Original six modules](Replies-formal.md)

The complete build contains seven source files. It subsumes the separately timestamped 55-result build. The two totals should not be added. Use Lean 4.22.0 with Mathlib v4.22.0 built, and from that project run

~~~sh
lake env python /path/to/replies_all_full_lean.py
~~~

The driver runs offline, checks source lists and compiler output, and reports dependencies for every named result. Inspect the new build directory and its audit.txt. The allowed foundational dependencies are propext, Classical.choice and Quot.sound. The individual statements specify their assumptions. Any finite computation or modeled device must still be related to those statements by the arguments on paper.

## First six files

The [first scope note](Replies-formal.md) maps the 55 declarations in FWHTangent, FWHCutoff, FWHMirror, FWHPhase, FWHSize and FWHLab to the manuscript. In particular the finite complex double sum of §32 and the exact conditional numerical comparisons in §30 have machine-checked components. No external paper is taken as a Lean axiom.

## Seventh file

[FWHStored](FWHStored.lean) adds 17 declarations.

| Sections | Declarations | Boundary |
|---|---:|---|
| §§39–40 | 6 | The count implications for even and odd cutoffs, distinct endpoints, scaling a nonzero complex amplitude and the two scalar tie identities. Identifying the occupancy support and extending a map to Hermitian predictors are done on paper. |
| §§66–68 | 4 | The one-transition and two-part identities, the product expression under the gain formula, and a quadratic upper bound given a chord. The optical second moments and convexity are proved in the text. The two bounds for the 464-photon example use independent integer computations in replies_two.py. |
| §70 | 3 | The commutator coefficient, thermal vacuum expression and comparison of nonnegative weights. This does not formalize a bosonic amplifier or the Hellinger argument. |
| §§71–74 | 4 | The conditional rank comparison, diagonal and off-diagonal estimates, and the linear binary score given a contrast bound. The Haar expectation inputs, trace norm steps and decoding argument are on paper. |

## How to review the parts outside Lean

1. Start in §§16–20. Check where a strict comparison, as opposed to a closed inequality, is essential in the one-pair receiver.
2. For the fixed-number construction compare the normalized splitting coefficients with the explicit conditional matrices in replies_two.py. In the even tie the second tangent is exactly lost. Verify that the same normalization gives the finite formula in §66.
3. In §§45–49 take special care with the directed kernel, including its adjoint. In §§57–62 trace the same vacuum-subtracted tail through both estimates. In §70 the lost port is processed only for an upper comparison.
4. For a review independent of any coding theorem, the sign result uses the beam splitter argument alone. The claim invoking Goel in §22 is explicitly separate.

The archive includes dated intermediate notes. Earlier notes on the number of paths, on the logarithmic energy estimate and on realizing a thermal branch record useful but less economical arguments. The article provides the consolidated statements.
