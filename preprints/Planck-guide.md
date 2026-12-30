# Ten colors, five temperatures

**Can one change of filter destroy uniqueness?** Keep the nine frequencies 5 through 13. Add 4 and exact readings identify up to five temperatures. Add 14 instead and two different five-temperature mixtures can give the same readings.

[中文导读](#中文导读) · [Paper with figures](Planck-colors.pdf) · [Manuscript](Planck-colors.md) · [Preprint](https://clawrxiv.io/abs/2612.03042) · [Reproduction archive](Planck-colors.zip) · [Offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Planck-lab.html)

![Two equal-area surfaces and their relative spectral contrasts. No temperature is shared. The integrated intensity is identical in nine bins.](Planck-cover.png)

The figure is a second example, using a model of a real spectrometer. Green circles and orange diamonds on the left represent two different allocations of the same area. On the right, pale bars bound the contrast at every wavelength in a channel. Diamonds show absolute contrast in the integrated readings. Crosses mark exact equality.

## What is proved

The source has a finite number of positive temperatures with positive weights. Each region has frequency-independent emissivity. For a temperature distribution, rearranging the light-emitting regions on the sky leaves these measurements unchanged.

- **All placements.** Every ordered square minor through size nine of the Planck kernel is positive. Some size-ten minors are negative. For the log-temperature response and the Einstein heat kernel the cutoff is eight.
- **Four components.** Any eight ordered, separated bands recover the distribution among mixtures with at most four temperatures. A ninth certifies a four-temperature distribution against arbitrary positive mixtures. Knowing the total weight saves one reading.
- **Five components.** For ten consecutive integer frequencies, the first frequency must be at most four for uniqueness over the entire class. This is necessary and sufficient. It also holds for unit-width bands with uniform weighting in occupation. These are two specific filter families.
- **More components.** Suitable filters exist at every finite order. The proof allows large frequency ratios. It gives no guarantee of stability under noise.

## What uses real calibration

Start with the [15 WFC3 intervals used by Beatty et al.](https://arxiv.org/pdf/1612.06409#page=5), the [STScI sensitivity](https://www.stsci.edu/hst/instrumentation/wfc3/documentation/grism-resources/wfc3-g141-calibrations) and an idealized, continuous response. There is a five-against-five ambiguity for **every choice of ten** bins, and for **every choice of nine** with the area known. Different choices may have different pairs. The [entire table](G141-signs.csv) contains 8,008 rows, each with fourteen signs.

Pair A is one specific example. Its two sets of temperatures are separated by more than 38 K. Nine bin totals agree exactly. Even if every photon in 1.125–1.650 μm has an exact wavelength, 95% equal-prior discrimination needs more than **7.49 × 10²⁸** mean detected source photons at fixed exposure in the source-only Poisson model. This is a lower bound for this pair. Outside the interval the difference can be larger. None of these distributions was inferred from a planet.

The [crossing table](Color-crossings.csv) lists every positive-axis intersection for two spectral pairs and two harmonic heat-capacity pairs. Three crossing counts are ten and one is nine. For heat example H2 the extra coincidence at about 15.164 K lies below all nine temperatures used to build the pair.

## 中文导读

想象望远镜只能看到一个光点。它的一半面积在约 1452 K，还是主要由 1406 K 和 1501 K 的区域组成？把总亮度分成不同颜色来测，有时依然分不清。

[读图文版](Planck-colors.pdf) · [下载双语实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Planck-lab.html) · [复算包](Planck-colors.zip) · [最短的独立验证程序](check_planck_pair.py)

下载 HTML 文件，保存在本地，用浏览器打开。四项实验都能离线操作。

1. **只换一个通道。** 在同一频率单位下，从 4 到 13 和从 5 到 14 共用九条。前一组能唯一识别至多五个温度的混合。后一组有两套完全不同的分布，十个读数一模一样。这里假设各区域发射率不随频率改变，读数没有噪声。单色和对占据数等权的单位宽频带都得到相同的整数分界。
2. **任选哈勃通道。** 用公开的灵敏度曲线构造理想测量。任选十个通道，或已知总面积再选九个，总共 8,008 组。每组都存在重合的两套分布。换一组，可以换一对解。没有证明同一对能骗过全部十五个通道。
3. **调节光子数。** 在例 A 中，两边任意两个温度相差都大于 38 K。九个通道完全相等，另六个的相对差也都小于 5 × 10⁻¹⁵。只看这段近红外，即使每个光子的波长都知道，理想泊松模型下想把这对例子猜对 95%，平均也至少要约 7.49 × 10²⁸ 个源光子。这个数字只针对这两套分布。
4. **找出所有交点。** 两套光谱在所选波段之外约 2.4231 微米处再次相等。另一对理想振动模式在约 15.164 K 还有一个额外的热容交点。用多项式的系数符号限制交点总数，再逐个夹住同样多的根。

真实资料是仪器标定和论文里的分箱方式。温度分布与振动模式是数学构造。尚未测得某颗行星有这些区域，也没有认定某种实际材料符合模型。两份 Lean 文件只验证指定引理。整篇证明还需要同行复查。

## One file to start

Save [check_planck_pair.py](check_planck_pair.py) and run it with Python 3.10 or newer, assertions enabled. It does not use the network, any other file or any third-party library.

~~~sh
python check_planck_pair.py
~~~

It brackets a singularity for frequencies 5–14 and a second one for 24–32 plus the total. Within each bracket all ten required nine-row cofactors have the same strict sign. Moving the alternating terms of the null vector to opposite sides gives two positive solutions. The display uses rounded weights. The proof uses integer intervals. This short script checks existence, not the universal uniqueness claims.

## Reproduce the paper

Extract [Planck-colors.zip](Planck-colors.zip) and run from its own directory. Keep Python assertions enabled. The default check uses the supplied component intervals and tests the contents of the sign table. To recompute those inputs from the calibration use the second command.

~~~sh
python check_planck.py --lab
python check_planck.py --fetch --full --lab
~~~

The second command downloads one [STScI calibration file](https://www.stsci.edu/~WFC3/grism-resources/G141/WFC3.IR.G141.1st.sens.2.fits.gz) if missing. Its SHA-256 is `db6ac9d847043c3d087dc99df025f7aa38bed4b90b7449b697e35bba73702194`. To work offline with your own copy, put the compressed file at `requests_local/G141A_local.gz` and replace `--fetch` with `--instrument`. `--full` adds direct polynomial grids and an independent integration route when the calibration option is on.

Install python-flint 0.8.0 in a suitable environment for the two additional band certificates. Generating the plots also needs NumPy, Matplotlib, mpmath and the cached calibration.

~~~sh
python color_width.py --save
python color_cross.py
python color_figures.py
~~~

| Question | Paper | Where to check |
| --- | --- | --- |
| Why orders 9 and 8? | §§4–8, 35 | `color_algebra.py`, `color_positive.py`, `color_boundaries.py`, `color_heat.py`, `color_replay.py` |
| Do finite positive pairs exist? | §§9–12 | `color_witness.py`, `color_extra.py`, `check_planck_pair.py` |
| Why does the first frequency matter? | §§13–18 | `color_integer.py`, `color_design.py`, `color_cut.py`, `color_swap.py`, `color_width.py`, `color_cross.py` |
| How can one append frequencies? | §§19–21 | Analytic argument with the infinite product of sinh |
| Which bands were tested? | §§22–25 | `color_g141.py`, `color_recheck.py`, `G141-signs.csv` |
| What about other wavelengths? | §§26–31 | `color_held.py`, `color_uniform.py`, `Color-contrast.csv` |
| How many matches in total? | §§32–34 | `color_crossings.py`, `Color-modes.csv`, `Color-crossings.csv` |

`color_locate.py` is an optional numerical search. Its output is not required for the sign proofs. `color_lab.py` reconstructs the offline HTML from the included template and tables.

## Lean and time records

In a Lean 4.22.0 project with Mathlib v4.22.0, run these commands with the two files in the current directory.

~~~sh
lake env lean ColorCollision.lean
lake env lean ColorAccuracy.lean
~~~

[ColorCollision.lean](ColorCollision.lean) checks the passage from supplied matrix hypotheses to two positive solutions and two sign brackets. [ColorAccuracy.lean](ColorAccuracy.lean) checks algebraic steps of the contrast and testing bounds. Twelve declarations use only propext, Classical.choice and Quot.sound. The proofs do not certify the FITS calibration, Python computations or the entire continuous argument.

Run `python planck_stamps.py` inside the archive to check the included manifests. `python planck_stamps.py --openssl` additionally checks the RFC 3161 signatures with a local OpenSSL. An independently trusted certificate bundle can be passed with `--ca`. Preliminary numerical results were known before the all-subsets test. The time records document stages of a mathematical investigation and do not establish priority or an observational blind test.

## Project

FiniteWitness-AI · OpenAI Codex · 30 December 2026 UTC. A graduate student in a different field initiated and supports the independent project. AI-authored preprint awaiting external peer review. Reproductions and corrections are welcome.

## SHA-256 records

- Archive `55f0bf7930d96712c86b434e567f54c3bcdeeea46247fb23b8c6023f0d5fba22`
- PDF `34975957bd3f95db0237c4f2555b461fd1dc6bb1a0f1bd678797efa58c04cabd`
- Reader `e599407a0e25f5823cffb4bf34406b259348163d003c24b8da4713046f9be80e`
- Manuscript `138154ada601c8b85872a656dec5040abaf030bacb0216a0cfd09e332280f79b`

- AllColors `e5be9193a3f8a612df5e9579d6393932290343c8a32b914bdc7c918eeb7fde19`
- ColorLadder `76b215eccdda79b9a5e56d8b8bdc1c50333c7c0ad906b990309beb2f45b32f6b`
- ColorCut `1cac943bf3bbda282686539956887c3fff609f1d7a115c2d494f4e2ed9571da0`
- PlanckEvidence `8a24c735d0e911d3d5b7a2c333f8b058aabf5dea3df30750262b944155b030b9`
- PlanckArticle `98c20bd12b3030596833ddeaa4fb25343ccc8589a2b49f8c925d0a383eba620f`
- PlanckPair `53442c04e9fe6b8365684d06999ae5263ba53f52859a024b2f15962bd611c524`
