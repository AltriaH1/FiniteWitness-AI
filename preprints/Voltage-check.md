# What the voltage encoding check established

30 December 2026 UTC. All 14 files, including both pilot files, pass the three mechanical checks in Voltage-staircase.md. The full 61,987 rows including the zero waits also pass. The common open slope interval, in q units, is (77401/572,98781/730) on the 60,878 retained rows and (1580090/11677,98781/730) on all rows. Each contains exactly one multiple of 2^(-16), namely 8868098/65536. The q-scaled slope is about 0.01260232523 microvolts per inferred index. The reported unit of voltage in the source files is mV. This is a representation of the stored numbers, without asserting an instrument transfer function.

## Correction to the exposure description

In this round the two files used to infer the q grid, per-file phase, candidate slope and tolerance were aux 0 and 12. When reviewing older work after the check I recovered an additional exposure in an earlier session. A timing diagnostic had displayed the first 22 sorted voltage spacings after omitting the first row of the 47 mK file (aux 16), in nV rounded to six places. That included both fine step sizes. This older display had slipped my mind at the time of writing the first note. Count aux 16 as previously inspected for voltage spacings too. The phase, common slope and full-file property were not evaluated in that diagnostic. The twelve non-fit files all pass, as do the eleven after excluding that file. All files had also been used in other analyses. This is an archive consistency check with a timestamp on the arithmetic predictions, not a blind test on independent data.

## Scope

The 4096 subgrid does not prove the length of an averaging buffer. The inferred index spacing does not prove ADC bit depth, gain, offset, readout cadence or a constant physical decision threshold. The slope is unique only on the stated mesh for the stated code assignment. Even a tiny representation error is distinct from the difference between the voltage used by a comparator and the voltage later saved. The latter matters for the application.
