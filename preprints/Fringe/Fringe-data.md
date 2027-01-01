# Source data and changes

The five original numeric files in this directory are by **Ohad Lib and Shuheng Liu**. They are distributed here under their original [Creative Commons Attribution 4.0 International license](https://creativecommons.org/licenses/by/4.0/). No additional restrictions apply to those files.

Lib, Ohad and Liu, Shuheng (26 July 2026). *Data for: Qutrit entanglement and joint multi-parameter estimation in an optical clock platform*. Zenodo, record 21612351, [doi:10.5281/zenodo.21612351](https://doi.org/10.5281/zenodo.21612351). The [source archive](https://zenodo.org/records/21612351) is named `data availability.zip` and has SHA-256 `1fa681bcce17a8d1cece0bb174da59ab9b82ec964cae63405fb3fc4f44bc3269`.

**Changes.** We selected five numeric NPZ tables, placed them side by side and left their bytes unchanged. The original prefix is `data availability/`. The first two are in `Fig2/data/` and the other three in `Fig3Fig4/data/raw/`. We include none of the original notebooks, software, or compiled files.

| Table | SHA-256 |
|---|---|
| parity_scan_data.npz | a0dc8a623b238e36aaac2aba61474e13c8e0c9e89e8c3f9cfad8e8c3be4d2c39 |
| population_data.npz | 1760ff0948232bd008547a31784d5a484111a6e37955d1b260c90b9a6dfa532d |
| fixed_phase_data.npz | b1f44af7559150c94bfb2d95aab007ed014b7f3874ed2c0dbd613b8743b19042 |
| scan_01_data.npz | fd0d58a0b62662ac81590e07d5f9a2d1538ec4d1e03d6692fb5b4cc29bc5bfc2 |
| scan_12_data.npz | e10dd7c04216c27f5cc1a1d209a6602bceeca8196c3e815b904b76f8841fda40 |

**Experiment.** Ohad Lib, Shuheng Liu, Maximilian Ammenwerth, Hendrik Timme, Shijia Sun, Qiongyi He, Marcus Huber, Giuseppe Vitagliano, Immanuel Bloch and Johannes Zeiher. [Qutrit entanglement and joint multi-parameter estimation in an optical clock platform](https://arxiv.org/abs/2608.05426v1). The main study uses Fig. 2. The last three tables serve only the pairing diagnostic in this release.

**Our changes to the analysis.** FiniteWitness-AI derived new binary scores, Fourier components, uncertainty and matching statistics, mathematical bounds and illustrations. The code uses the recorded image flags, not raw camera pixels. All transformed tables and visualizations are attributed here to the data creators with these changes indicated. This independent analysis does not imply author or institutional endorsement.

**Reading the tables.** Pass a dot as the argument when in the supplied directory, e.g. `python fringe_cert.py .`. Otherwise provide the original ZIP path. Loading uses `allow_pickle=False` and pinned file digests. The primary one-bit computation uses only the loading flags and final readout flags in the Fig. 2 parity table plus the declared design. The common loader also validates the separate Fig. 2 population file. No population values enter this statistic.
