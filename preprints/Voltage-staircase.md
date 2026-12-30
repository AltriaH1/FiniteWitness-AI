# Can the switch voltage be traced to a digitizer staircase?

30 December 2026 UTC. The archive in Pankratov et al. DOI 10.1038/s41467-025-56040-4 fig5a has already been used for waits, timing quantization and overshoot histograms. The cut counts, voltage minima and coarse distributions of all runs are known. This is a targeted transfer of one newly noticed fine encoding, not an unseen sample. In this fine step analysis I have examined the voltage level differences of the aux 0 and 12 files with lifetime at least six ticks only. This includes their two fine phases, spacings, inferred code gaps, slopes and residuals. No code inspection of the other runs yet.

Let V be switch voltage in microvolts, q=100000/2^30 microvolt, s=135.316436767578125. The latter is the only multiple of 2^(-16) in the overlap of the two pilot slope intervals for unit rounding, and is also representable as a binary32 number. Use the exact decimal printed values. File groups by the aux label, t=nearest integer to lifetime times 102400. Use t>=6 for the primary test. Keep all 12 remaining groups. A full pass requires all of these conditions, reported separately even on failure.

1. V/q differs from a multiple of 1/4096 by at most 1/100000000, and each file has a single such phase modulo 1.
2. Subtract the least V/q in the file and round the difference to integer y. Assign code x=nearest integer to y/s. The range of y-s x is strictly smaller than one per file, so a file intercept exists for nearest-integer rounding to the q grid.
3. On all files, for each pair of observed codes, the possible slopes (Δy ± 1)/Δx contain s. Their intersection contains only one multiple of 2^(-16). This is an identification conditional on that arithmetic form, not an ADC specification.

Separately report using 1/16384 instead of 1/4096, allowing a common fitted real slope, and including all short and zero rows. No conclusion about a particular hardware brand, gain, algorithm or sampling phase may be drawn solely from an encoding. Treat further attempt to align codes between runs as exploratory. File labels and all conditioning decisions should be recoverable from source code.
