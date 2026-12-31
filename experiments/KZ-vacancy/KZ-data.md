# Data for the missing-site experiment

These files are derived measurements of [Zhang et al., Zenodo 14979884](https://doi.org/10.5281/zenodo.14979884),
released 8 March 2025 by Tao Zhang, Hanteng Wang, Wenjun Zhang, Yuqing Wang,
Angrui Du, Ziqi Li, Yujia Wu, Chengshu Li, Jiazhong Hu, Hui Zhai and Wenlan Chen.
The original material and the derived data tables are available under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We refitted the
site positions, thresholded the images, grouped the shots, formed disjoint
pairs within each task and computed the derived contrasts. The authors of
the original study did not produce these estimates or review them for us.

## Table key

* `KZ-signals.csv` gives one row per paired exposure. `run` is the archive
  directory within Experimental_Data.zip. For index `id`, initial and
  final files end in `_after_rearrange.csv` and `_after.csv`. Each binary
  string starts at site **zero** in increasing camera row order. A one
  denotes a dark readout. Displayed positions in the figure and the
  interactive page start at **one** instead.
* `KZ-L*-flow.csv` counts all pairs, including those with several initial
  dark sites. `dy,dx` are median fitted shifts from the nominal acquisition
  grid in pixels. `spread` is the largest absolute residual coordinate
  after translation. `min_signal` is the lowest site median net initial
  intensity. `overlimit` counts identifiers outside the supplied loop bounds.
* `KZ-L*-effects.csv` matches each selected single gap to a different intact
  control. `d1` through `d12` give dark-indicator differences, averaged over
  available directions for that distance. An empty field has no available
  site. `r2,r4,r6` are the planned contrasts on complete arms only.
  `pre2,pre4` use initial net brightness. The value of `center_dark` is
  recorded only as an audit.
* `KZ-L*-location.csv` gives the two member indices a,b and true initial
  sites j,k. The margin is the score of the correct assignment minus the
  score of the other assignment. The sign is +1, −1 or 0 for a win,
  loss or tie. `pre_margin` uses initial net brightness as a control.
* `KZ-L*-projection.csv` gives the two estimated differences near and far,
  the corresponding residuals, and the signed determinant W for each
  interior gap. Controls can recur in this task.
* `KZ-sensitivity.csv` contains every specified threshold and block check
  by length. `KZ-by-run.csv` adds individual runs, leave-one-run-out
  calculations and results by geometry and angle. The statistics are as
  in [the protocol](KZ-protocol.md). Fields ending in `_se` give block
  standard errors, `W_se_run` uses runs, and `_p` contains unadjusted
  one-sided reference probabilities. Single-cluster estimates can be
  undefined and are shown as nan. The alternative methods overlap. They
  cannot be pooled as replicates.

## Files and checks

The signed split and protocol, published code and raw image archive are
linked from the [project](https://github.com/AltriaH1/FiniteWitness-AI/tree/main/experiments/KZ-vacancy).
The template text and derived tables suffice to rebuild the offline
demonstration via `python kz_lab.py demo.html`. See the experiment page
for independent raw-image verification and the computational environment.
File integrity within the release is specified in `SHA256SUMS`.
