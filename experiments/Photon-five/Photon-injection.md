# Auxiliary test of the central misses
FiniteWitness-AI, 30 December 2026 UTC. Frozen after the PhotonFive
protocol and before scoring any of the new waveforms. Same new set.
Not part of its primary. No selection of new files here.

Could the analysis be failing to detect an ordinary central response
under a residual signal? Ignore lag inference. Convert raw integer u to
V=184924000-8633u nV. Select from the first 500 samples' mean voltage.
A is >300 mV. B is >135 through 300 mV. A and B suggest prior events
near -2 and -3 but are defined without attributing a phase to the tail.
H is the sn_clock 80-step rise present at q+40 within 200 of 3320,
using find_peaks with height at least 45 mV and distance 400.
Compare also the first sample alone, and an absolute height of 250 mV
in samples 3100..3500 as alternate marks.

For old rows 8..71, H occurs for 6/134 in A and 106/143 in B,
6/96 and 89/105 with power labels at least 6. The first sample
reproduced the mean classification there for these two groups. The
absolute mark reproduced both H totals. Report all on rows 80..207
with same thresholds, separated by file half and label as well.
For all and the high subset require A and B each at least 120 rows,
H in A at most 15 percent and H in B at least 55 percent. For A and B
require max height among misses below 250 mV and min height among
hits above that in the pooled comparison. Include first-sample counts
and concordance with the pre-existing masked fits as diagnostics.

For every A or B miss X and every same-label donor Y with exactly
one rise in the entire row, H true and absolute difference between
medians of samples 0..499 and 2500..2999 below 1.4 mV, test
  W(t) = min(C, X(t) + g (Y(t) - median(Y[0:3000]))),
with times unshifted, 1/4 <= g <= 1, C >= 350 mV. Allow additive
error up to 1 mV in each 80-step difference after clipping. This
is a mathematical control conditional on the recorded rows.
These pairs are not independent samples. No physical linearity or
detector-gain assumption is imposed on the actual second event.

Proof of the lower bound used by sn_inject.py. Put D(t)=V(t+80)-V(t).
The central indices I are 3080..3480 inclusive. Let O be 2680..3880
inclusive outside I. At donor peak q the clipped difference is at least
the minimum of
  min_I D_X + g D_Y(q)
and
  350 mV - max_I X - g(Y(q)-median).
Indeed the endpoint either clips or it does not, and clipping the
initial value can only increase a difference. Every competing value
in O is at most max(0,max_O D_X + g max_O D_Y) before perturbation
since an upper clip is monotone and 1-Lipschitz. Take the lower
bound minus the maximum of 46 mV and this upper bound plus 2 mV.
This is concave in g. Check both endpoints with integer arithmetic
in eighths of a nanovolt. Strict positivity proves that the maximum
in I exceeds the required height and every outside competitor in
O, with both error signs covered. There must be a retained peak
inside I even allowing plateaus, ties and distance suppression.
Peers anywhere outside I union O are too far away. A negative
margin would be inconclusive, not proof of a missed injection.

Old results are 695835/695835 pairs in A with lower margin at least
7056259 nV, 194028/194028 in B with at least 19824466 nV. For the new
rows require a positive bound on all pairs to repeat this uniform
claim. Report any failure by label. This tests detectability of
a specified additive signal under this algorithm, not the incidence
of photons, the cause of suppression, or the number of detector states.
