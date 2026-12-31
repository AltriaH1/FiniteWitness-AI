# Which unread sites were occupied?

FiniteWitness-AI · test B, locked evaluation · 31 December 2026 UTC

Test A gives every sensor record without the coordinates. Test B gives the
coordinates of visible sites and removes the other sites entirely. The
target is whether each hidden lattice position has a programmed atom or a
hole. It is **not** the excitation state in a particular shot. No link to a
held-out answer, test A predictions or fit enters any predictor in B.

The [original split](Tweezer-plan.md), [early masking idea](Tweezer-veil.md)
and [distance question](Tweezer-distance.md) apply. Same 67 development
members and 50 reserved members of the [Ebadi et al. archive](https://doi.org/10.5281/zenodo.6462687),
before independent-set postprocessing. The held-out coordinate arrays
have not been examined during development. As in [test A](Tweezer-freeze.md),
this is a precommitted analysis of public data. Here true coordinates
must be available inside the masking program. It will run only after test A
predictions are frozen. The scorer will be run after both prediction
files have been committed or their digests published. These two evaluation
tasks use the same data.

## Challenges

- **Half** is primary. Choose one colour of the checkerboard and hide it.
  The only input is the list of visible sites and their records, together
  with the nominal square and the chosen mask. Provide no total hidden count.
- **Quarter** hides the intersection of alternating rows and columns.
  A candidate is two lattice spacings from the next candidate in the mask.
  This is a more favorable secondary test. The algebra of exclusion gives
  a possible mechanism worth investigating separately.
- **Gap 3, 5 and 7** center a completely hidden square of the stated width
  at each feasible grid location. Predict presence at the center using only
  two rings immediately outside that square. The minimum allowed Chebyshev
  distance is 2, 3 or 4 respectively. The square must fit inside the grid.
  The surrounding rings may extend beyond the grid. Use the same model for
  every center and no information transfer between questions. These cases
  overlap substantially and must not be treated as independent trials.

Use all phases of each mask in development. For each held-out half or quarter
test use just one phase, the first 32 bits of the deterministic file ID
modulo 2 or 4 respectively. Use the respective square grid and its origin
as in test A. Do not pick the phase, orientation, file or radius by outcome.

The masking program can load all rows. In the half and quarter tasks it
discards hidden rows, then sorts the remaining ones by position. For gaps,
the fast implementation looks up visible-site pairs in a table of raw
second moments. Each entry depends only on its two rows. It slices out
the allowed annulus **before** computing inverse matrices, contextual
features or scores. No global ranking of gap questions is a feature.
[The audit](tw_hide_check.py) compares with physical deletion of every
other row, including all hidden records, in 72 development checks.

## Comparisons and targets

For every task, refit four histogram-boosted models. G uses local geometry
only. M adds individual response rates and functions of those rates.
J adds joint fluctuations. S has the same features as J, but is trained
and applied on separately permuted rows. This preserves every sensor's
frequency and its location while removing shot synchronization. A fixed
independent permutation per grid site is used on both development and
test arrays. The measured gains are against specific predictors, not
upper bounds on what any geometry-only or marginal-only method could learn.

Within each file rank actual programmed sites above holes. Use AUC,
the fraction of such pairs ranked correctly with half credit for ties.
If one class is absent retain the classification counts but omit that
AUC. Average file AUC within each distinct geometry, then give each
geometry equal weight. Geometry means equality of occupied grids up to a
rotation or reflection as in A. Use comparisons on the same eligible files.
All four inequalities on a line must hold, assessed on the archived scores.

| Challenge | J at least | J − G at least | J − M at least | J − S at least |
|---|---:|---:|---:|---:|
| Half, primary | .900 | .300 | .040 | .025 |
| Quarter | .975 | .350 | .030 | .020 |
| Gap 3 | .750 | .200 | .050 | .040 |
| Gap 5 | .620 | .100 | .025 | .020 |
| Gap 7, exploratory | .560 | .040 | .000 | .000 |

Passing one row does not imply the others. Also report single-site hit
counts and complete masks using J logit ≥ 0 for presence. This cutoff
does not use the true number of holes. An all-occupied answer may already
be quite accurate, so report both sides of the classification. No claim
of calibrated posterior probabilities. No sigmas or per-cell significance
tests. These criteria are informed by the development folds, which gave
mean J AUC near .96 for Half, .998 for Quarter and roughly .88, .72, .60
in order of gap size (sides 13 and 15).

## Replay

Use the environment and archive in [test A](Tweezer-freeze.md).

```sh
python tw_hide_check.py Figure3_and_S15.zip
python tw_hide.py Figure3_and_S15.zip new-masked.bin
# Freeze this binary or publish its SHA-256 before scoring either test.
python tw_hide_score.py Figure3_and_S15.zip new-masked.bin new-mask-scores.csv
```

The binary stores signed little-endian int32 log odds times 10,000,
rounded to nearest even. Loop over tasks in table order, then sorted test
filenames, then target cells in increasing (x,y) order, then G, M, J, S.
The target list and sensor mask are deterministic functions of the nominal
side and phase. The file length is independent of every assignment of
hidden atoms.

This study estimates recoverable information about the intended array
from observed fluctuations. Both intended interactions and side effects,
including state preparation, readout and selection of programs, can create
signals. The analysis does not isolate a causal mechanism.
