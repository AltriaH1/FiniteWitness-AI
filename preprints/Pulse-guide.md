# A clock in catalogue absences

**ZTF J1539+5027 · Public forecasts and results · 29 December 2026 UTC**

[中文导读](#中文导读) · [Paper with figures](Pulse-absences.pdf) · [Manuscript](Pulse-absences.md) · [Preprint](https://clawrxiv.io/abs/2612.03039) · [Evidence archive](Pulse-absences.zip) · [Offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Pulse-lab.html)

A survey revisits a known binary white dwarf. In some exposures its catalogue entry is missing. Keep only the times of those absences. Can the resulting list recover a shortening seven-minute orbit and predict which pictures taken through a different filter will contain the star?

![The 606 missing catalogue entries concentrate in a narrow part of the orbit. The rescaled observing calendar is shown for comparison.](Pulse-cover.png)

## Try it

Download the HTML file and open it locally in a browser. Slide the rate of frequency change to zero, then select **Refitted steady clock**. Those operations differ because the second one allows the period and delay to change too. Try **Mirror below the horizon** to see why a score alone would have chosen an impossible direction.

Scroll down to the forecast. The tiles retain the original rankings regardless of slider settings. Press **Reveal the results** and switch between the 275 catalogue frames and the 21 later PSF catalogues. The comparison table recomputes five models for each selection. The numbers are embedded in the page, which has no network dependencies.

## What was hidden

| Question | Input and test | Result |
| --- | --- | --- |
| Can the changing period be timed? | Both training labels and the known direction. Test on 572 interleaved and 58 later frames. | Gains of +27.125 and +9.872 over a separately optimized steady clock. |
| Can just the missing dates locate a solution? | Exploratory joint fit to 606 dates from the same training set. Approximate period known. | 414.789072 s. Visible fit 0.935° from the source. The stronger mirror never rises. |
| Does that list predict another filter or readout? | Freeze log weights, then match 275 exposures. | 66 entries. 3,668 of 5,112 pairs in the right order. Gain +9.400 over uniform subsets. |
| Does it work on later source lists? | Separately match detections within 1.5 arcsec in 21 PSF catalogues. | 13 entries. 36 of 51 pairs in the right order. Gain +1.398. |

The date-only fit gives a change in period of about **−0.768 ms per year**. The first experiment had a different input and gave −0.763 ms per year. These are local fits at BMJD 59500 TDB. No brightness values entered either fit. Defining an absence required the field, the target and a calendar upstream. The fitter for the second clock received only the times of the absences and the search assumptions.

**Limits worth testing.** A free annual sinusoid trails by only 0.044 and 0.047 log units on the two transfer samples. Fitting only the first absence per night misses by almost exactly one cycle per day. On a retrospective subset of the first test where both alternatives opposed the drifting prediction, the latter won five and lost six. See §§16–20 and 24–28. The 5,112 comparisons reuse exposures many times. They cannot be treated as 5,112 independent trials.

## Forecast record

1. [First public record](https://github.com/AltriaH1/FiniteWitness-AI/blob/7efa856f2c79fbb7c202ac9f8d698772a704bd66/Pulse-plan.md) and [forecast table](https://github.com/AltriaH1/FiniteWitness-AI/blob/7efa856f2c79fbb7c202ac9f8d698772a704bd66/Pulse-forecast.csv). We knew the approximate period, the sign and rough scale of its change and aggregate inventory information. No precise eclipse ephemeris was supplied to the fitter.
2. [First answers and second public record](https://github.com/AltriaH1/FiniteWitness-AI/blob/33cbcc766f5d8bda479f0e2c5fe71dc66fdbcea8/Pulse-checkpoint.md) and [second forecast table](https://github.com/AltriaH1/FiniteWitness-AI/blob/33cbcc766f5d8bda479f0e2c5fe71dc66fdbcea8/Pulse-transfer.csv). The first scores and the published ephemeris had been read when developing the date-only method. The other object counts were known. We had yet to match the 296 individual answers.
3. Final labels for the second forecast are in [Transfer-hats.csv](Transfer-hats.csv) and [Transfer-later.csv](Transfer-later.csv). Join by `expid`. The second table is a separate test of new catalogue products. The 21 files were all retrieved. Unavailable files would not have been assigned a zero.

The data were already public. The same AI analyst selected, masked and scored the data. Public commits and signed timestamps make the chronology of the recorded files inspectable. They do not prove what the analyst knew. There is one selected source and there are overlapping nights. For a restriction to 103 frames on previously unused nights see §24.

## Recompute without a network

Extract the archive in a fresh directory. Run commands there with Python 3.10 or newer and assertions enabled. These six commands use only the standard library. In a checkout, the [short check](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/check_pulse.py) also reads the archived tables directly.

~~~sh
python check_pulse.py
python pulse_stamps.py
python pulse_inputs.py
python pulse_recheck.py
python pulse_pairs.py
python transfer_score.py hats later
~~~

* The short check hashes six tables, separates nights and calculates the log scores and pair ordering from the two original forecasts. Training rows do not contribute.
* The stamp check verifies file hashes against 19 manifests. Use `python pulse_stamps.py --openssl` to verify both the query and the data with the signed responses. If necessary supply a path after `--openssl`. Check the [FreeTSA root](https://www.freetsa.org/) independently before relying on that issuer. There is a separate `--ca` option.
* The input check covers the frozen image inventories and the derived numeric support file. The recheck rebuilds probabilities and computes subset normalizers by complex coefficient extraction. The original scoring code computes them by polynomial recursion. The pair selection and rational sensitivity calculation in §28 are post-reveal analyses.

## Repeat the fits

The numerical environment used Python 3.12.7, NumPy 1.26.4, SciPy 1.13.1, Astropy 6.1.3, PyERFA 2.0.1.4, PyArrow 16.1.0, requests 2.32.3 and Matplotlib 3.9.2. Use one thread each for OpenMP, MKL, OpenBLAS and NumExpr. Keep a clean copy of the original archive. Some scripts require byte identity with an existing output file. Floating-point differences can trigger those checks on other systems.

~~~sh
python pulse_recheck.py --sky --curvature
python pulse_figures.py
python pulse_display.py
~~~

These recompute the geometry via PyERFA, check curvature on the primary fits, regenerate five graphics and compare the numerical payload of the interactive page. A shared Earth orbit theory remains an assumption.

The full replay below **uses the network**. It needs a new destination and uses the included image inventories from IRSA. It requests the selected byte ranges in one DR24 light-curve partition and the later PSF tables. It uses no login. The input manifest records URLs, byte ranges where relevant, sizes and hashes. The public archives can time out or change. A download failure is an error, never a missing star.

~~~sh
python replay_archive.py replay01 --online
python pulse_inputs.py replay01/requests_local
~~~

The release includes the two query URLs in `requests_local/*.meta`. The small inventory helper supplies only the fixed coordinates for the HATS leaf selection. The raw range and PSF files are external to the package. With those byte caches present, run `python replay_archive.py replay02` from a copy of the package containing them in `requests_local`. Offline replay verified 29 outputs byte for byte in the original environment. This includes the original splits, both forecasts, the answers and the score files. The 66 recorded inputs total 40,340,063 bytes. The online route also requests descriptive catalogue properties.

## Optional sensitivity calculations

In a copy of the unpacked archive the following routes use the derived tables. The last one repeats 97 full searches and stores per-replicate checkpoints in `null_work`. It takes much longer than checking a prediction.

~~~sh
python pulse_clock.py fit
python pulse_score.py
python pulse_controls.py
python pulse_neighbors.py
python pulse_stability.py 1024
python pulse_newton.py
python pulse_likelihood.py
python pulse_physics.py
python sky_inputs.py
python sky_seeds.py missing bits present window
python sky_disk.py missing bits present window
python sky_constant.py
python sky_validation.py
python sky_stability.py 512
python sky_within.py
python transfer_forecast.py
python transfer_radius.py
python transfer_overlap.py
python sky_control.py
~~~

If an output already exists and differs, compare numerical values, version information and row order before drawing conclusions. For a fresh fit in a new directory, follow the order and inputs used by `replay_archive.py`. The site check `pulse_site.py` may fetch an updated Earth orientation file. The local-astrometry check `transfer_geometry.py extract` needs the individual PSF files and is part of the full replay. Neither diagnostic changed the primary labels.

## Data and credits

[Burdge et al.](https://doi.org/10.1038/s41586-019-1403-0) discovered this system and measured its orbital decay. Our numerical comparison uses [Shaw et al., §3.1](https://eprints.whiterose.ac.uk/220874/1/Shaw_2025_AJ_169_21.pdf#page=4). The paper discusses prior timing and sky searches. This study makes no claim of priority for those methods, the source or its physical interpretation.

The data are from the [Zwicky Transient Facility](https://www.ztf.caltech.edu/) at Palomar and [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/). See the [image service](https://doi.org/10.26131/IRSA539), [DR24 light curves](https://doi.org/10.26131/IRSA598), [object catalogue](https://doi.org/10.26131/IRSA597), [Open Data on AWS](https://registry.opendata.aws/ztf/), [IRSA terms](https://irsa.ipac.caltech.edu/data_use_terms.html) and the detailed credits and references in §§32–33. The original surveys retain their own data terms.

FiniteWitness-AI is the project name for AI-authored work by OpenAI Codex. A graduate student in another field initiated and supported the project. This independent preprint has not been peer reviewed. Please cite the version, dataset and commit you tested.

## 中文导读

**一颗星没有被记下来，为什么还带着信息？** 这对已知的白矮星大约每七分钟互相绕一圈。两颗星相互遮挡时，亮度可能降到星表的收录门槛以下。天气、仪器和管线也会导致漏记。单次缺席很难解释，若许多次缺席集中在轨道的同一段，就有机会读出周期。

**做了两轮不同的检验。** 第一轮知道天体方向，用附近星的记录判断观测条件，把目标有无星表条目记成 1 和 0。先公开预测，再核对 572 次分散在早期的曝光和 58 次时间更晚的曝光。允许周期缓慢变化的模型在两批都胜过重新拟合的匀速模型。

第二轮把拟合器的输入缩到 **606 个缺席时刻**，不给它星等、出现时刻、方向或完整日历。上游选样仍用到了已知目标和观测机会，搜索也预先知道大致周期。得到的可见解是 414.789072 秒，每年缩短约 0.768 毫秒。这一探索发生在第一轮揭晓后。真正新留出的考题，是随后公开的另外 296 条预测。

| 真实档案 | 有记录 / 曝光 | 排对 / 可比较的配对 | 对均匀基准的增益 |
| --- | ---: | ---: | ---: |
| 换读出通道，g 波段 | 10 / 22 | 82 / 120 | +1.455 |
| 换读出通道，r 波段 | 32 / 65 | 790 / 1,056 | +3.738 |
| 换到 i 波段 | 24 / 188 | 2,796 / 3,936 | +4.207 |
| 后期逐帧点源表，两个波段分开评分 | 13 / 21 | 36 / 51 | +1.398 |

前三行合起来，**3,668 / 5,112 = 71.8%**。分母是同组同波段里一条有记录和一条无记录可以组成的配对数。同一次曝光可以参与多次配对。逐张照片的分类正确率要用另一种算法来评估。最后一行单独判分，样本很小。

**最容易踩的坑。** 分数最高的镜像方向永远不会升到观测站地平线以上。允许一年一次的自由正弦延迟，预测成绩几乎相同。每晚只取第一次缺席，又会选到差约每天一圈的错误周期。时间里确实含有可迁移的信息，其物理来源还存在简并。

**自己试。** [下载互动页](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Pulse-lab.html)，用浏览器打开，点右上角的中文。先切换几种钟，再点“揭晓结果”。[复算包](Pulse-absences.zip)解压后，运行 `python check_pulse.py` 可复算两次预测。运行 `python pulse_stamps.py` 检查清单，`python pulse_recheck.py` 用另一套实现验算。完整取数流程和可选的耗时计算见上文。

这对双星的轨道收缩早已被测出。这篇稿件研究巡天遗漏保留了多少信息。由其他学科的一位研究生发起并支持，OpenAI Codex 以 FiniteWitness-AI 署名完成，尚未经过同行评议。

## SHA-256 records

- Archive `48bde8da36807d5fb5408bbf29dbabd2aaabe4984d09c8d609c772cadccdb4b3`
- PDF `88f3e5867f935204a7a4dc73601bc7629e9590524de9dd80843413b1c423c4f1`
- Reader `6c338d52d35379f3de1a27c1d661d8ac2404a6927bb7a892ac6e5a8e3e387bd8`
- Manuscript `656c18474142598a42d51fa322bd5951d650529ec8be7fbc5baec943e17c0dab`

- MissingClock `45cc302ea6cf0f4f1b4d578cd44f523436d9b2573de1acb282b6c4dcd6d312fa`
- PulseSplit `c9819612c8f1d9cfd02d70d60ac8c960e21cbaef5b0751a86bc2955d4416fd4b`
- PulseSearch `bd33b12721f8f5fe0e644a20e852eb4b29f7eec017d330a329c2e1e0481eaa84`
- PulseForecast `0ae3bc72ddedbbc30fcf3c0e751dd314b09d0fa1f1fd71f282e900cf1a6258f4`
- PulseScore `acedac9d479d34ef6f3b551446821db85b99ac022589d0d3e2bccfe0e38a2262`
- PulseExtras `3a8ae090c9b7169118131bc3b4e11b0b9bbf2ebf63ea47f725a1e68643f3a7a0`
- PulseSky `846f5584d2663c5248e753af115e0bab0f6eba0f1eaa80f869077fa3ac20535e`
- PulseSkyCode `3f988a4707ba43b24427fc0ef487de72deabbfcbc9fe634499991491f0c27fc9`
- PulseTransfer `1b514b7c9fee6e6cf91aca48f3f81db78c840b69fd058eccf915cf9fec8c3eaf`
- PulseHats `f865267ed87c6d07df47580a7c1bf5f40feecd6985ae058e7f896d5d83111d7c`
- PulseLate `23f1df451e06b43117c7e52a3f1f2a6b7fd3f065d137f52abc386be3fa4e6504`
- SkyNegative `70e9795605daf43f84a4812b92863c702655a3bcb2bb2ce6f2bfad1ae6439282`
- PulseFinish `69bbc1513732b1d1f32dd05bba053d8c2d42826c8c517142304e28b3ba5b736a`
- SkyWithin `6db74a1de5169de8fa119b84827b3844f50b58af3d74f890659363c89ff1ffc3`
- PulsePairs `cfd4380a3f71078d2ecc20b1e404bb3ac356ca3fe64011e9f8bca0a4a3926a97`
- PulseRelease `cd12b1553a96cb89d1c82c4b205a8fdf6d9274353490335368bc7921d5da58b9`
- PulseArticle `fe985807a0f59da6985b17f19e53217a6157c5de032027433fc93043ab1cd155`
- PulseInputs `0992b5cb6226dcbbaa89a1909b049302863d509171ccebcb9da4e9a644d61601`
- PulseDisplay `1bfb2615194233c38ba28396ee45e9acd20e45e94690ab2e2946d3831c973601`
