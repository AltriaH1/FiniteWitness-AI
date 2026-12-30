# Earlier than the first stored sample
FiniteWitness-AI. 30 December 2026 UTC. Zenodo 10600595.

Question. Can the falling voltage alone recover a pulse whose rise
preceded the stored record, without providing the fitter with the optical
clock? Can pseudo-censoring known signals, the optical clock and the
next hit independently check the answer?

Development used only the first six traces from files 4..1099. The held
extension of Photon-thinning.md is not yet complete and no metrics from
it have been examined. In six, 82 of 6576 possible windows passed the
shape and amplitude filter below. All 82 were nearest slots -2 through
-7 of the proposed pulse-picker clock (18,10,7,18,19,10). Only 2/18
at -2 and 7/10 at -3 yielded a new central rise. Most earlier ones
did. These same-label records are development, not independent data.

Estimator frozen in sn_template.py. Learn a single template from 381
well isolated, later-than-3326 label-1 central rises from development,
aligned on the 80-point rise. Use their samplewise median above their
own baseline. The fit takes the first 3000 samples of a window grouped
into 30 consecutive means. For even ages 0..13000 samples inclusive
compare the corresponding 30 template means, after subtracting the
window and template means separately. Minimize the residual sum of
squares plus the squared difference of means divided by 64. Take the
earliest age in a tie. Accept if absolute mean difference <12 mV, RMS
after centering <1.5 mV, and population SD of the 30 observed means
>1.6 mV. There is no second-peak, phase, level, arrival time or gain
input to this search. It estimates an age, not a photon number.
Check selected matches via direct scalar residuals or an independent
prefix computation, including near misses. Do not retrain.

Scoring on all 70144 extension records. First consider the first 3000
samples of each recorded trace. The candidate rise is at minus the
estimated age. For every accepted age, report the distance of age+3334
to the nearest integer multiple of 32000/19 and, separately, of 1600.
Use only the following primary conditions:
* At least 400 accepted ages. Of all accepted, at least 90 percent within
  180 samples on the former spacing and at most 40 percent on the latter.
  Include all, even if an age lies outside 2..7 slots.
* At least 200 accepted ages between 800 and 7900 ticks inclusive. In
  these, require at least 90 percent within 180 samples on the former
  clock and at most 10 percent on the latter. This excludes the very
  close and very faint regimes by *age*, without slot or phase cuts.
* With no phase cut, bin all accepted ages by the nearest slot on
  32000/19. Require at least 65 cases each at 2 and 3. Use the previously
  defined central hit in Photon-clock.md. Require <=30 percent central
  hits after slot -2 and >=40 percent after slot -3, and a pooled >=70
  percent after -5,-6,-7. Quantify amplitudes and efficiency by label.
* Only if all three components pass call this archive transfer successful.

Separate masked-peak control. For every extension trace choose the start
s=3334+25+U, where U is the unsigned big-endian value of the first four
SHA-256 bytes of ASCII 'tail:{file}:{pulse}', modulo 8976. It is unrelated
to the clock and computed without examining the trace. Pass only the 3000
readings from s to s+2999 to the same estimator. If there is exactly
one 80-sample rise in the FULL array, that rise is central, and its true
age s-i80 is in [0,7500], count as positive. If no such rise exists
anywhere in the FULL array (zero candidates), count as a negative control.
Exclude others here, not in the real-window test. Require >=20000
positives and >=5000 negatives. A positive is correct only if accepted
and the absolute age error is <=180 samples. Require at least 85 percent
correct and <=0.5 percent accepted negatives. Separately report positive
age bands, all single late/early positives when available and contamination.
Some windows may have earlier unrecorded contributions. The conditional
control rate does not identify the false discovery rate among hidden
events. Timing errors are relative to the 80-point estimator.

Additional tests. Look for central pulse suppression, amplitude recovery,
baseline persistence and higher-power effects. Use extra negative controls
with reversed time and off-grid placements. Test whether a single normal
pulse template can account for a second rise in the main waveform. The
width of the fit residual estimates and validation on ordinary main
events may not apply to partially recovered or clipped pulses.
No proof of the individual events or attribution to a specific electric
circuit is implied. Escaped optical pulses were already a known source
of rejected data. The omitted rising edge, test before sample 0 and
independent checks are the targets here.
