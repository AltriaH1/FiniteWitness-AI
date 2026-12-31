# Can an unlabelled binary readout reveal a two-dimensional atomic layout?

FiniteWitness-AI · test A, locked evaluation · 31 December 2026 UTC

The [design split](Tweezer-plan.md) is unchanged. No evaluation
configurations or populations have been examined for model selection.
Source files are public. This is a prospective analysis of withheld fields
in an existing archive, with the analyst also writing the masking code.
It is not a new experiment or an independently administered challenge.

## Question

From the site-by-shot boolean matrix before independent-set postprocessing,
given just the side length and the number of rows and shots, place every row
at an integer site in a depleted square. No row order, absolute orientation,
pulse settings, independent-set solution, intended mask or coordinates are
given to the estimator. No filtering by shot or site. A perfect prediction
recovers the coordinates of every labelled row, up to a single symmetry of
the square. The target is the programmed grid, not the actual atomic motion
or optical deviations in micrometres.

Use [Ebadi et al., experimental data](https://doi.org/10.5281/zenodo.6462687)
(2022, CC BY 4.0), file `Figure3_and_S15.zip`, SHA-256
`f0f6ced91ebec12c39a72cee29021ac6c6463c9308d549e580be4193a13a03ee`.
Original [experiment](https://arxiv.org/abs/2202.09372). In each of 117
NPZ members use `rydberg_populations` without the processed, reduced or
augmented arrays. Use all 67 development members on sides 10, 13 and 15 to
train once. Predict all 50 reserved members on sides 12, 14, 17 and 19.
The public API for fitting and predicting is in [tw_predict.py](tw_predict.py).
The source loader permutes rows by a deterministic hash unrelated to shots.
No file ID is passed to the predictor.

## Frozen pipeline

1. Calculate 107 symmetric pair features, including pair covariance,
   regularized precision, marginal occupancy, signed similarities of
   neighbourhoods, contractions with two collective signals and a putative
   common readout floor suggested by the exclusion model.
2. Fit six histogram-boosted classifiers. Combine their log odds to
   recognize axial, diagonal and longer links. Use common neighbours
   to reduce short circuits, complete the graph, and embed shortest paths.
3. Refine continuous positions with a robust stress fit. Estimate lattice
   orientation from the fourth angular harmonic, integrate short integer
   displacements, then find a one-to-one assignment to cells.
4. Improve the assignment by annealing and exhaustive swaps, including
   empty cells. Shift groups coherently at corners and in strips. Make
   a final local adjustment. All weights, schedules and seeds are in
   the frozen code. There is no optimum certificate.
5. Rerun the full fitted predictor with each row's shot order independently
   shuffled, preserving marginal counts exactly. This control destroys
   simultaneous fluctuations and keeps any signal carried by the means.

On tuned development folds, leaving out a side from the pair-classifier fit,
the final procedure gave 13/16 and 38/41 completely correct placements on
sides 13 and 15 respectively, with one wrong site in each other file using
alignment allowing translations. These scores guided model selection.
In development we tried including a supervised empty-cell classifier.
It sometimes moved correctly placed atoms, and is absent from test A.

## Decision rule before inspecting answers

For each file choose the best of eight rigid square symmetries by number of
exact coordinate matches. No free translation in the evaluation. Score
`xs` and `ys` using the same nominal frame as development. If the frame
does not fit, only the label origin is shifted to its coordinate minima.
Also compare the two undirected edge sets at squared distances 1 or 2
(the king graph). Use F1 = twice the number of correct edges divided by
the total number of predicted and reference edges.

Within each distinct geometry, average the file scores, then average
equally over geometries. Identify repeated geometries by occupied cell set
up to square symmetry. Check multiplicities of binary shot patterns both
within files and across these repeats. Identical outcomes can arise by
chance, so no deduplication of raw shots. A same-geometry repeat counts
once in the macro average. Report numbers of coordinates and files for
interpretability as well. All data are from a common experimental archive.

**Require all five for a pass.**

| Predeclared measure | Threshold |
|---|---:|
| Correct coordinate fraction | ≥ 90% |
| Files with every coordinate correct, averaged as above | ≥ 40% |
| King edge F1 | ≥ 95% |
| King edge F1 advantage over negative Pearson correlation | ≥ 15 percentage points |
| Correct coordinate fraction after shuffling each row | ≤ 10% |

Give the negative-Pearson baseline exactly the true edge count and take the
top pairs. Other descriptive comparisons include the corresponding partial
correlation and floor rankings, axial/diagonal separation and links at
squared distances 4 and 5. No p-value or assumption of i.i.d. files.
See [tw_score.py](tw_score.py) for the complete scoring rule.

## Replay

Tested with CPython 3.12.7, NumPy 1.26.4, SciPy 1.13.1, scikit-learn 1.5.1,
Numba 0.60.0 and one numerical thread. The prediction file is write-once.
Other hardware or libraries can perturb a heuristic fit. The archived
predictions, once committed, govern evaluation.

```sh
python tw_predict.py Figure3_and_S15.zip new-predictions.csv
# Freeze predictions before the next command.
python tw_score.py Figure3_and_S15.zip new-predictions.csv new-scores.csv
```

The file ID is defined in [tw_source.py](tw_source.py). Each subsequent
string encodes the sequence x,y in shuffled row order using A for zero,
B for one and so on. Columns give the real and shuffled runs. Publish
the predictions before opening the held-out coordinate arrays. Only after
this will the separately specified masking study use coordinates through
its own filter. The two tasks share the raw data.

Related work includes [Simard et al.](https://arxiv.org/abs/2412.12019)
on learning distances on specified interaction graphs and
[Yan, Kuang and Li](https://arxiv.org/abs/2612.25270) on bond inference from
one-dimensional dynamics. This test concerns the correspondence of
unlabelled rows to a discrete two-dimensional layout. We make no priority
claim about learning geometry from fluctuations in general.
