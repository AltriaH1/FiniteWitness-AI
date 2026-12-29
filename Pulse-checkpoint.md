# Timing a shrinking orbit from 606 missing catalogue entries

> **Both forecasts scored · 29 December 2026 UTC**  
> [Original page at the forecast commit](https://github.com/AltriaH1/FiniteWitness-AI/blob/33cbcc766f5d8bda479f0e2c5fe71dc66fdbcea8/Pulse-checkpoint.md) · [Final paper](preprints/Pulse-absences.pdf) · [Reproduction guide](preprints/Pulse-guide.md) · [中文导读](preprints/Pulse-guide.md#中文导读)  
> The 275-frame transfer ordered 3,668 of 5,112 pairs correctly. Later PSF catalogues gave 36 of 51. The annual alternative remained close.  
> [275 answers](preprints/Transfer-hats.csv) · [21 later answers](preprints/Transfer-later.csv) · [Check both tables](check_pulse.py)

## Record at the time of the forecast

**ZTF J1539+5027 · First forecast scored, second forecast locked · 29 December 2026 UTC**

What if a telescope left only a list of times when one star was missing? In a test on a known eclipsing binary, those dates alone give a period of **414.78907 seconds** and a period decrease of about **0.77 milliseconds per year**. A fit to the annual light-travel delay also places the visible solution **0.93° from the star**. The slightly higher peak is a mirror solution **below the Palomar horizon even at culmination**.

[First forecast at its original commit](https://github.com/AltriaH1/FiniteWitness-AI/blob/7efa856f2c79fbb7c202ac9f8d698772a704bd66/Pulse-plan.md) · [630 answers](Pulse-reveal.csv) · [Two protocols, time receipts, data and code](Pulse-evidence.zip) · [Next 296 predictions](Pulse-transfer.csv)

## What was tested first

In a Zwicky Transient Facility exposure, did the target appear in the light-curve catalogue? Its measured brightness was left out. Nearby sources provided a measure of the observing conditions. The original search used the known direction and 1,699 outcomes, then froze three probability forecasts on 630 other occasions. The no-phase model used observing conditions, the steady model also used a constant orbital frequency, and the drift model allowed a frequency change.

| Reserved sample | Nights | Frames | Log gain over no phase | Log gain over steady | Brier scores, no phase / steady / drift |
|---|---:|---:|---:|---:|---|
| Across 2018–2024 | 190 | 572 | +46.66 | +27.12 | 0.167 / 0.154 / 0.134 |
| Chronological tail in 2025 | 42 | 58 | +7.56 | +9.87 | 0.202 / 0.217 / 0.152 |

Larger log scores and smaller Brier scores are better. None of 9,999 within-night shared phase rotations reached the fixed model's first score. The lower 2.5th percentile of the night-resampled gain over steady was +12.18. These diagnostics assume the chosen experiment. They give no survey-wide false-alarm probability.

At BMJD 59500 TDB the fitted period differs by −22 microseconds from the [precision ephemeris in Shaw et al., §3.1](https://eprints.whiterose.ac.uk/220874/1/Shaw_2025_AJ_169_21.pdf#page=4). The estimated derivative was −2.418 × 10⁻¹¹ s/s against −2.368 × 10⁻¹¹ s/s. All three tests passed their recorded criteria. The nearest modeled trough was 0.58 seconds late at the reference eclipse but about 16 seconds early by the end of the data. The smaller number is not a measure of absolute accuracy.

The trial used existing public observations with an author-controlled mask. Aggregate counts were seen before fitting. The [discovery](https://doi.org/10.1038/s41586-019-1403-0), approximate period, expected decay and sky position were known. This tests what catalogue membership retains. It does not establish the cause of the decay.

## Can the dates also locate the source?

After that test, the fitter lost the source coordinates, band, exposure identity, and observing-condition information. Given selected UTC midpoints, it could compute the Earth's position on each date and try different directions. The Earth's orbit is nearly planar. A clock near one ecliptic pole can mimic another near the opposite pole.

| Input to the exploratory fit | Entries | Period in seconds, northern solution | Outcome |
|---|---:|---:|---|
| UTC and a presence bit | 1,699 | 414.78908 | 0.67° from source |
| Missing times alone | 606 | 414.78907 | 0.93° from source |
| Detection times alone | 1,093 | 412.79667 | Miss |
| Exposure calendar alone | 1,699 | 407.03379 | Miss |

The orbit of Earth and the approximate period range were supplied. Source selection and exposure assignment still used the known object. A fitted annual sinusoid with no sky model achieves nearly the same training score. The test concerns how much information survives the deletion of columns. The answers were known during this exploration.

## The next test

The second forecast tries to rank presence within each filter using only the 606 missing dates for its main clock and phase template. Three sets are reserved. They contain 87 frames from another detector readout, 188 in the i band, and 21 later occasions for which we will separately seek individual PSF catalogues. Whole-object counts and image metadata are known. Outcomes for this test have not been scored at this commit. The columns in [the new table](Pulse-transfer.csv) are log weights, not probabilities. The exact rules are in Test2-plan.md in the [archive](Pulse-evidence.zip).

## 中文导读

这对白矮星在约七分钟内绕行一周，轨道收缩早已被精密观测证实。我们先拿掉所有恒星的亮度数值，只保留每次曝光时星表里有没有这颗星。第一次预测的 630 条答案已经公开。模型允许周期变化时，在分开留出的两批夜晚都赢过固定周期。

再往下删，只交给程序 606 个缺席的时刻。地球公转改变了星光到达的时间，程序可以试着反推光来的方向。它给出两个近乎并列的解，略占优势的那个从帕洛马山永远看不到。另一个离真位置约 0.93°。这是知道答案后做的拆解实验。仅有出现时刻或仅有拍摄日历的两次搜索都失败了。新一轮的 296 条预测将在别的读出通道、滤光片和更晚的照片上接受检验。

A graduate student in a different discipline initiated and supports this independent project. Analysis and writing by OpenAI Codex as FiniteWitness-AI. No external peer review.

## Archive and timing references

The Zwicky Transient Facility (ZTF) data used here were accessed on 2026-12-29 UTC through the [IRSA image service](https://doi.org/10.26131/IRSA539) and [Registry of Open Data on AWS](https://registry.opendata.aws/ztf/). See the [DR24 light curves](https://doi.org/10.26131/IRSA598), [objects](https://doi.org/10.26131/IRSA597), [HATS access](https://caltech-ipac.github.io/irsa-tutorials/ztf-lightcurves/), [time convention](https://irsa.ipac.caltech.edu/data/ZTF/docs/ztf_extended_cautionary_notes.pdf), [release notes](https://irsa.ipac.caltech.edu/data/ZTF/docs/releases/dr24/ztf_release_notes_dr24.pdf) and [IRSA data terms](https://irsa.ipac.caltech.edu/data_use_terms.html). See [Masci et al. (2019)](https://doi.org/10.1088/1538-3873/aae8ac) for data processing and [Bellm et al. (2019)](https://doi.org/10.1088/1538-3873/aaecbe) for the observing system.

The data come from the ZTF program at Palomar Observatory with the 48-inch Samuel Oschin and 60-inch telescopes. This analysis uses the 48-inch survey observations. NSF grants AST-1440341 and AST-2034437 and the ZTF collaboration support the program. The partners credited in DR24 include Caltech, IPAC, the Oskar Klein Center at Stockholm University, Maryland, UC Berkeley, Wisconsin–Milwaukee, Warwick, Ruhr University, Cornell, Northwestern and Drexel. COO, IPAC and UW conduct operations. NASA funds the [NASA/IPAC Infrared Science Archive](https://irsa.ipac.caltech.edu/ack.html), operated at Caltech. The project thanks the survey and archive teams.

[Burdge et al. (2019)](https://doi.org/10.1038/s41586-019-1403-0) established the shrinking orbit. The precision comparison uses the ground-based ephemeris published by [Shaw et al. (2025), §3.1](https://eprints.whiterose.ac.uk/220874/1/Shaw_2025_AJ_169_21.pdf#page=4). Times use [Astropy](https://www.astropy.org/) with its built-in Solar System ephemeris.
