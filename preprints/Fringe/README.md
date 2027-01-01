# Recounting a three-level witness from binary flags

[Paper](../Fringe-witness.pdf) · [English and Chinese guide](../Fringe-guide.md) · [ZIP including signatures](../Fringe-witness.zip) · [Offline lab](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Fringe-lab.html) · [Preprint](https://clawrxiv.io/abs/2701.03056)

**Start with [fringe_quick.py](fringe_quick.py) and [parity_scan_data.npz](parity_scan_data.npz).** In a directory with those two files, use Python 3.10 or later with assertions enabled. This check reads the numeric table with the standard library.

~~~sh
python fringe_quick.py
~~~

It should count 14,856 initially loaded pairs, of which 12,020 give two unique level assignments. The sum of three second harmonics is 1.517881. Zeroing contributions from the other 2,836 while holding the denominator and observable on complete pairs fixed gives 1.305133.

The data are by [Ohad Lib and Shuheng Liu](https://doi.org/10.5281/zenodo.21612351), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Provenance, licenses and digests](Fringe-data.md) · [Experimental paper](https://arxiv.org/abs/2608.05426v1). The five numeric tables are unchanged. Our scripts, plots and interactive views use a separate analysis of those data.

## Which result do you want to check?

Download the whole directory or unpack the ZIP. Keep the files together. The dot after a script denotes the input directory. Use NumPy for the array scripts, SciPy for supplementary fits and order diagnostics, and Matplotlib to redraw the figures.

~~~sh
python clock_interval.py
python fringe_cert.py .
python fringe_order.py .
python fringe_recodings.py .
python fringe_incomplete.py .
python fringe_matching.py .
python fringe_design.py
~~~

| Question | Code or argument |
| --- | --- |
| How are the arrays indexed? | [Loader and resolved analysis](clock_array.py), [separate decoder](fringe_quick.py) and [original plan](Clock-array-plan.md) |
| Where does the change come from? | [Category totals](fringe_incomplete.py) and [whole-array resampling](clock_fringe_boot.py) |
| Could a different fixed local rule give more? | [All 16,384 pairs of rules](fringe_recodings.py) with [integer intervals](clock_interval.py) |
| Which statistical model? | [Stable conditional means](fringe_cert.py), [varying means](fringe_order.py) and [distinction between targets](Fringe-order.md) |
| What if the pairing or order is wrong? | [Other files](fringe_matching.py), [record structure](fringe_records.py) and [the prediction](Fringe-matching.md) |
| What if the pulse is tilted? | [Calibration bound](Clock-transport.md) and pages 11–14 of the paper |
| Which measurements are worth keeping? | [Scan graphs](Fringe-graphs.md), [binary readout](Fringe-cut.md), [trees](Fringe-iteration.md), [three amplitudes](Fringe-triangle.md) and [small tests](fringe_design.py) |
| Is the lab faithful to the archive? | [Population of the lab](fringe_lab_data.py) and [independent comparison](fringe_lab_check.py) |

## Formal coverage

Read the [original 39 checks](Fringe-formal.md) and [five additional results](Fringe-order.md). To build all nine Lean files use [fringe_full_lean.py](fringe_full_lean.py) from a Lean and Mathlib v4.22.0 project. The three-edge theorem [FWF.qutrit_grid](FWFFourier.lean) depends on explicit response and grid hypotheses. Machine verification does not extend to calibration, acquisition history, the experimental inference or the general graph arguments.

**中文**　[中文导读](../Fringe-guide.md#中文导读) · [表格和改动](Fringe-data.md) · [检验前提](Fringe-order.md#中文说明)。先下载前两个文件，用第一条命令检查两个分数。要检查有歧义的数据、规则排名和统计下界，请把[完整复算包](../Fringe-witness.zip)解压到同一目录后执行第二组命令。
