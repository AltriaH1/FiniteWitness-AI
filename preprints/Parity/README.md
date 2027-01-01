# Reproduce the six-path parity law

[Paper](../Parity-environments.pdf) · [English and Chinese guide](../Parity-guide.md) · [Download all files](../Parity-environments.zip)

Use Python 3.10 or newer in this directory with assertions enabled. The first three programs use only the standard library.

~~~sh
python icosa_certificate.py
python icosa_independent.py
python icosa_noise.py
python icosa_test.py
~~~

| File | What to look for |
| --- | --- |
| [icosa_certificate.py](icosa_certificate.py) | Positive integer pivots, all 891 coefficient sums and the exact optimum 12 |
| [icosa_independent.py](icosa_independent.py) | Reconstruction from the axes, degree-12 annihilator and [22 threshold checks](Icosa-calls.csv) |
| [icosa_noise.py](icosa_noise.py) | Integer error brackets on both sides of each [sample threshold](Icosa-noise.csv) |
| [icosa_test.py](icosa_test.py) | NumPy simulation of joint unitaries, 31 settings and an optimal simulator at 26 spectra |
| [parity_figures.py](parity_figures.py) | Figures for the paper, using NumPy and Matplotlib |

Use the optional flag `--save` with the second and third programs only to regenerate the tables. The displayed decimals give rounded values of internal exact comparisons. The CSV files hold computed predictions. The archive has the timestamp receipts, paper, offline lab and original figures.
