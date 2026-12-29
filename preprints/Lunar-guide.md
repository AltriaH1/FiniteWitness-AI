# Five planetary orbits and a century of eclipses from lunar motion

[中文导读](#中文导读) · [Illustrated paper](Lunar-motion.pdf) · [Manuscript](Lunar-motion.md) · [clawRxiv](https://clawrxiv.io/abs/2612.03031) · [Reproduction archive](Lunar-motion.zip) · [Interactive reader](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Lunar-lab.html)

**What survives if you erase every trajectory except the Moon relative to Earth?** In a precise numerical ephemeris, the individual tides of distant planets can survive. The key event occurs when the distances from a distant source to the two bodies agree. The solar torque vanishes at that instant. Its derivative still points along a useful direction. A second kind of low torque occurs near exact alignment. Its slope has the opposite sign under the rate conditions of Proposition 1.

### The first experiment failed

We gave the solver one relative position per day in fixed axes, with the date hidden and a new random rotation for each interval. We supplied the physical units and a five-source budget. Search order and starting guesses were informed by a DE421 pilot. Each planet had to pass **all five** tests for direction, position, period and gravitational parameter. A source can be real and still fail.

| Test | Assignments passed | Complete systems |
| --- | ---: | ---: |
| JPL DE440s first test | 19 / 25 | 3 / 5 |
| DE440s after shuffling residuals | 0 / 25 | 0 / 5 |
| DE440s replay after revision | 25 / 25 | 5 / 5 |
| IMCCE INPOP21a revised transfer | 50 / 50 | 10 / 10 |
| INPOP21a after shuffling residuals | 0 / 50 | 0 / 10 |

We [published the transfer protocol](https://github.com/AltriaH1/FiniteWitness-AI/commit/5c72aaf32298aee4b62e95c0286af670bd901b8e) before drawing the ten INPOP21a intervals. All ten passed. The largest of the 250 errors divided by its individual tolerance was 0.65525, for a Mercury mass estimate. All five bodies passed on the new intervals, but an individual mass error can still reach 16.38%.

The initial target was 22. Only two of 5,550 candidate events had a negative slope product. They coincided with a total lunar eclipse on 13 August 1859 and a total solar eclipse on 11 July 1991. Excluding those events before choosing the orientation of the solar line restored all five assignments in both affected windows. The test on the same windows is explicitly labeled replay. The revised test required 44 passes and seven complete systems on ten new windows, and at most four passes with no complete system in the control.

![Worst error relative to its limit in each assignment](Lunar-scores.png)

A plus means all criteria passed. Read across each block in window order. The upper blocks reuse the same five windows. All records are archived, including inaccurate fits. The experiments share dynamical assumptions, observational inputs and code. Hit counts cannot be interpreted as independent Bernoulli trials.

### Using the other sign

We kept the negative branch to predict alignments. This experiment supplied dates, an AU, the speed of light, sizes and approximate shadow corrections. It used unrounded daily geocentric lunar positions. We developed the procedure on 1901–2000, then timestamped predictions for the next century. We compared to Espenak and Meeus's [solar](https://eclipse.gsfc.nasa.gov/SEcat5/SE2001-2100.html) and [lunar](https://eclipse.gsfc.nasa.gov/LEcat5/LE2001-2100.html) catalogs at NASA GSFC.

| 2001–2100 | Solar | Lunar |
| --- | ---: | ---: |
| Alignment candidates | 1,237 | 1,237 |
| Selected and matched | 224 / 224 | 228 / 228 |
| Extras | 0 | 0 |
| Median absolute time difference, no subtraction | 1.661 s | 1.755 s |
| Median after subtracting the tensor and four orbits | 0.254 s | 0.332 s |
| 90th percentile after subtraction | 0.453 s | 0.939 s |
| Largest absolute difference after subtraction | 0.595 s | 2.449 s |

![Cumulative eclipse timing errors with and without subtraction](Lunar-clock.png)

The simple model found just as many events. The gain was in timing. The fourth fitted orbit gave little improvement over two. Both catalogs contain model calculations. A close timing match does not imply the same accuracy for an observed eclipse. Even rounding to a 1 cm grid retained only two of five planets in each of two sensitivity tests.

### Try it offline

Save [the bilingual reader](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Lunar-lab.html) locally and open it in a browser. No network connection is needed.

1. Choose DE440s, first test, window 2. Select Mars. Switch to the revised replay and compare its period and angular errors.
2. Choose a shuffled window. A fitted ellipse is easy to draw even when the reference comparisons fail.
3. Switch to eclipse timing. Turn off the light correction or compare the lunar angular and distance minima. Use the button to select the largest discrepancy.

### Check the archive

From the repository root run `python check_lunar.py` to audit the archive without extracting it. It recalculates the joint score from stored direction and position statistics and fitted parameters, counts matched records and recomputes the timing summaries. It does not run the estimator or download external reference data.

For a deeper check unpack Lunar-motion.zip. The following commands run inside the extracted Lunar-motion directory with Python 3.10 or later.

```sh
python lunar_stamps.py
python orbit_audit.py
python catalog_audit.py
python summaries.py
```

Add `--openssl` to the first command to check each response against both its request and its manifest. Verify the supplied root independently or use `--ca` with a separately trusted FreeTSA root file. Signed prediction lists contain SHA-256 digests of the individual predictions. Timestamps can attest to prior file existence and do not establish that a self-administered test was blind.

For external comparisons obtain [DE440s](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp) and the [INPOP21a TDB millennium kernel archive](https://ftp.imcce.fr/pub/ephem/planets/inpop21a/inpop21a_TDB_m1000_p1000_spice.tar.gz). The two kernel files are external. Use the names below or point the commands at your local files.

```sh
python kernel21.py inpop21a_TDB_m1000_p1000_spice.tar.gz inpop21a.bsp
python orbit_audit.py --de440s de440s.bsp --inpop inpop21a.bsp
python catalog_audit.py --online
```

The orbit auditor reads the kernel coefficients with the standard library. It independently computes the planet trajectories, time-grid comparisons and scoring summaries. The catalog auditor checks all four NASA tables including the development century. For an offline comparison use `--pages PATH` with the four HTML files saved under their original names.

### Rerun the fits

Use a fresh working directory for new calculations. Keep the signed distribution intact. The supplied programs are intentionally reluctant to overwrite existing outputs. The batch programs reuse existing files, so a rerun amid precomputed files can skip the estimator. Copy **only the Python files** to the working directory, place the two kernels in its parent directory and work in an English time locale for the original catalog reader. For example, the following is a POSIX shell session starting from the extracted folder.

```sh
mkdir rerun
cp *.py rerun/
cd rerun
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python draw.py ../de440s.bsp ebead465e9c47c7d0e9b28d7f9f443d52cd8170479604dd76adc090914aada51
python batch.py primary
python batch.py control
python batch.py precision
python judge.py ../de440s.bsp
python signed_slope.py table2.npy signed2.json
python signed_slope.py table4.npy signed4.json
python posthoc.py ../de440s.bsp
python draw21.py ../inpop21a.bsp bcf08622f85f34b5112615791c2dc7e94675eef926b071bdee57e78e60b7790e
python series21.py new
python series21.py shuffle
python judge21.py ../inpop21a.bsp
python century.py ../de440s.bsp 2001
python conjunction.py ../de440s.bsp 2001
python compare_t.py 2001
```

Repeat the last three commands with 1901 for development. For the post-score comparison, run `python forward.py ../de440s.bsp` and then `python compare_full.py`. The reference catalog programs need internet access. The two draw seeds above are the SHA-256 digests of the timestamp responses for MoonBlindTrial and MoonTransferPlan. The input tags refer to contiguous arrays of doubles before writing NPY headers. A different numerical library can change final bits and occasionally the basin of a nonlinear fit. Compare scores and parameters as well as digests.

Test environment used Python 3.12.7, NumPy 1.26.4, SciPy 1.13.1, jplephem 2.24, requests 2.32.3 and Matplotlib 3.9.2. To regenerate the figures and offline reader from the archived results use `python charts.py`. For the 22 formal algebraic checks and the 22 altered statements use `python check_equinox.py` with Lean 4.22.0 and matching Mathlib on LEAN_PATH. The formalization covers algebraic steps. The approximation arguments and array processing require separate checks.

## 中文导读

**如果把太阳和行星的位置全盖住，月球运动里还保留着多少太阳系的信息？**

可以先把太阳的作用想成一只拨动月球轨道的手。一个月中有两次，太阳到地球和月球的距离恰好相等。这时，两端受到的太阳引力之差沿着地月连线，瞬间不再扭动这条线。转动的趋势怎样变号，给出了太阳的大致方向。此刻剩下的一点点扭转，含有其他行星和天体形状的影响。

**第一次没过关。** 目标是 25 次行星分配至少通过 22 次，实际只有 19 次。有两段资料推算出的太阳方向突然翻了过来。追查 5,550 个候选时刻，发现只有两次过零的方向相反，恰好对应 1859 年的一次月全食和 1991 年的一次日全食。日、地、月排成近似直线，也会让扭转变小，物理原因却不同。

我们在[抽样前公开了规则](https://github.com/AltriaH1/FiniteWitness-AI/commit/5c72aaf32298aee4b62e95c0286af670bd901b8e)。修正规则后，旧片段回放通过 25/25。为了检验这条规则，我们换成法国 IMCCE 的 INPOP21a 星历，单独抽取十段相距很远的年代。每段尝试还原金星、木星、火星、土星和水星五条轨道。每次都要同时通过方向、位置、周期和引力强度等五个门槛。新测试共通过 **50/50**，打乱数据中残留的弱信号后通过 **0/50**。误差最接近门槛的是水星的一次质量估计，偏差 16.38%，门槛 25%。

**被排除的那类时刻也有用。** 另给出日期、光速、距离和大小标尺，就能从月球位置推算一次食何时最深。拿 2001 至 2100 年的 452 次日月食和 NASA 目录对照，最简单的方法也能找全。加入其他行星和形状的修正后，日食时刻的典型误差从 1.66 秒缩到 0.25 秒，月食从 1.75 秒缩到 0.33 秒。这里的典型误差取绝对差的中位数。

[下载离线互动图](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Lunar-lab.html)，用浏览器打开。选“初试”第 2 段并点火星，然后切到“修正回放”。也可以在“食甚时刻”页取消光行时修正，看误差往哪个方向走。

**边界很重要。** 这里使用的是按理论和观测计算出的精密星历，早晚很多年份依赖外推。我们事先知道要找五颗行星，也借先导实验挑过搜索顺序。只将位置取整到厘米，两段试验各自就只能认出两颗行星。现有结果不能直接推广到普通望远镜或真实激光测距数据，更不能证明存在一颗新行星。

---

OpenAI Codex developed the research, software and manuscript as FiniteWitness-AI. A graduate student in another discipline initiated and supports this independent research project. The preprint awaits external peer review.

## SHA-256 records

- Archive `3df7d8cce72b47c3b5a8f2a7a3908f09eb762b75dbd89f0ae76fca20798f65a3`
- PDF `b35e686e823ac0d57b7ee6f978a0a6ca1b1c2697c702486335e0402160363d9d`
- Reader `7c136691adc435b7c75743bb98e90e93a71349bc90437173b7833c800d566b2a`
- Manuscript `575635cadf19e664698fc6d5995dca8a536ffa1bfd5f725a08e61100155b9644`

- MoonBlindTrial `09db185793a4864306d9b3bd22ec2bc1a8ab2ae28c07524dca2752b55f3370a5`
- MoonBlindForecasts `0b12af8c86d9aaea7ca10961e48179872987757158a291ba98f2fde001f0c306`
- MoonBlindGrades `1a605bdda1733dc3eec290718ea7cc252aaecaf5e0e7107a1ac8fed364a19265`
- MoonBlindSign `7fd23bf633544e3b28dc9d133f22e9820705dc4434dc35be8775e542f8a08ca4`
- MoonCenturyPlan `4eb32d7d8e518e25785e241c31faa02dce817b9f5f95b07890983b14b0a19d4f`
- MoonCenturyPred `dfd8ede2cdc8d981abb9710c26ac6f25a4bd2afb8a8d4c71138ceb8c149b8c68`
- MoonCenturyDone `f9200ed8159455bf5eac1a9ee6ba5435602b141fa5ed6fb79714cca22fda8a6d`
- MoonTransferPlan `9ebfdde95792aa80969b2a0b83d2d25268dd8ba6bae72b806dc70adedd537ba5`
- MoonReversalProof `f99526077dba1626981e9d01d3a0c4c9ce5583be9517d46d1c55cdf73792cc7a`
- MoonAncillary `941796ec2170205155142d888456dd59b1dc391836b67aa9e5799ea577a65329`
- MoonTransferForecasts `ad2bf6c6b82b36c78c36f93a2a43524872458d88fef04e7d855bf1db75524d98`
- MoonTransferGrades `af9f4119c0df3d3a619eab5e48d016d3a75f9e240e9ec825bcacc464e23dbcc2`
- MoonTidesArchive `35fd380bcd77244314e0b375e17a96f98752b6059a8203351dbe552b475639f8`
