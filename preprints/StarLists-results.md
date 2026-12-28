# How much sky is hidden in a list of names?

[中文导读](#中文导读) · [Paper](Star-lists.pdf) · [Text](Star-lists.md) · [Preprint record](https://clawrxiv.io/abs/2612.03027) · [Predictions before scoring](https://github.com/AltriaH1/FiniteWitness-AI/commit/98e80aca4843dda1bc0ccb5ada1acbd011527295) · [Code, certificates and scores](StarLists-results.zip)

One anonymous star was hidden by the Moon in **1988, 1989, 1998, 1999, 2007 and 2017**. Those six years place its direction within **2.91°** of the axis through its catalogue position. The observations retain a calendar too. Change the order of the lists and the same recurring names can put them back in time.

**[Download the interactive experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/StarLists-lab.html)** and open the HTML file locally. It works offline in English and Chinese. Choose “Make two years collide” to watch the lists for 1807 and 1808 merge into one phase bin. Move the grid or restore seven bits to separate them. All 180 phases are recomputed in the browser from aggregate overlaps. This is a later experiment using the published observations.

## Three tests with predictions published in advance

We used [Herald and Gault's lunar occultation archive](https://cdsarc.cds.unistra.fr/viz-bin/cat/VI/132C). Each row of our working table is a set of anonymous star identifiers for one year. Each star counts once regardless of the number of observations. We dropped all finer dates, observer locations and computed positions. The original data reflect astronomical selection and modern corrections.

| Question | Available information | Outcome |
| --- | --- | --- |
| Which lists are neighbors? | Unordered lists within ten nine-year groups. Reversal allowed for scoring each group. | 80/80 neighboring pairs and 90/90 positions. Ordering by size gave 36/80 and 30/90. |
| What year is it? | The same groups in unknown order, the range 1896–1985, and 36 dated lists for 1986–2021. | 90/90 exact. Median phase error 0.058 year. Without groups the score falls to 82/90. |
| Where is the star? | The 36 dated lists. At scoring, 373 calibration stars fix the common orientation, handedness and latitude scale. | 1,582 evaluation stars. Median axis error 2.92°, 90th percentile 7.44°, longitude coherence 0.98685. |

All three met their [published thresholds](StarLists-plan.md). We had access to the archive and administered the split ourselves. The estimates were posted before checking against the old dates or matching the complete coordinate catalogue. This gives a public record of the predictions. It cannot establish who had access to which observations.

[90 predictions](StarLists-years.csv) · [180 answers and errors](StarLists-year-scores.csv) · [8,306 stellar errors](StarLists-star-errors.csv) · [Frozen code and calls](StarLists-predictions.zip)

![Calendar overlaps with eight errors when groups are removed](StarLists-calendar.png)

The stripes repeat with the precession of the lunar orbit. In the main test every ungrouped error is a jump of 37 or 56 years, close to two or three cycles. On a separate 1806–1895 transfer the grouped score was again 90/90, while removing the groups gave 49/90. Combining all 180 years after disclosure gave 180/180 with the groups and just 55/180 without them. Five cycles are almost exactly 93 years.

## Reading a stellar direction

Represent the years of a star as points on an 18.60969-year circle. The normal of a fitted line estimates its longitude up to a common transformation and an individual half turn. Its signed offset gives latitude after a single scale fit. Reversing the normal reverses the latitude. A star and its antipode remain indistinguishable.

![Examples around the 10th, 50th and 90th percentiles of error](StarLists-chords.png)

We checked against [XZ80Q](https://cdsarc.cds.unistra.fr/viz-bin/cat/I/291). Among 10,320 eligible stars the line-quality rule selected 1,955 before matching. The wider evaluation set, without that selection and excluding calibration identifiers, contains 8,306 stars. Its median error is 3.98° and its worst error nearly 90°. These are coarse axes in a selected band of the sky.

![Comparison against catalogue longitude and absolute latitude](StarLists-sky.png)

## Later findings

- **Calendar.** For the main block structure we proved a phase-error limit of 0.30484 year. The worst error was 0.26564. A different argument covers the 180-year example. Keep only seven bits of each phase, identify the occupied semicircle, then use the group mean to infer the central year. Every answer survives independent perturbations of up to 17 ticks per entry on a 4,096-tick circle. At 18 ticks the nearest pair can coincide. [Sections 12–14](Star-lists.pdf#page=12) · [Five-bit decoder](FiveBits.lean)
- **Geometry.** In an ideal uniformly sampled precessing band, four exact overlaps at known short phase separations determine the inclination, angular half-width and an unknown amplitude. Fewer can suffice for narrow bands. The paper gives an ambiguity proving the general count is sharp. At illustrative lunar scales changing both angle sines by a factor of two shifts the four normalized overlaps by less than 0.00008. Selection and scatter preclude a credible extraction of this scale from these data. [Sections 15–22](Star-lists.pdf#page=15) · [Cubic argument in Lean](FourOverlaps.lean)

## Reproduce the checks

From the repository root use Python 3.10 or newer. The first command uses the standard library, reads the ZIPs without extracting or executing their contents, compares committed guesses against the disclosed key and independently solves the seven-bit example.

```sh
python verify_starlists.py
```

For the catalogue rebuild and independent audits, extract [StarLists-results.zip](StarLists-results.zip). Its README gives commands for each step. The raw catalogues stay at VizieR. The four Lean 4.22.0 modules verify 29 declarations. The overlap proof uses matching Mathlib. Data acquisition, parameter estimation and the full analytic arguments remain outside the formal checks.

## 中文导读

**把一百多年的档案剪成每年一张的名单，只保留同一颗星出现在哪些年份，还能认出是哪一年、星在哪里吗？** 月球轨道面大约每 18.6 年转一圈，隔了几十年的名单也会出现很多相同的名字。图里的斜带就是这个规律留下的痕迹。

[下载中英文离线演示](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/StarLists-lab.html)后用浏览器打开。点“让两个年份重合”，看 1807 和 1808 年挤进同一格。再试着把精度调成五位，移动刻度起点。128 种起点只有 7 种全部排对。七位时，32 种起点都能排对。这套简化算法是揭晓后做的。

[揭晓前的公开提交](https://github.com/AltriaH1/FiniteWitness-AI/commit/98e80aca4843dda1bc0ccb5ada1acbd011527295)保存了原先的预测和判分办法。1896 至 1985 年的 90 份名单，只知道哪些属于同一个连续九年组，再给出 1986 至 2021 年的参照名单，就能把 **90 份全部归回原年**。连分组也拿掉，还能归对 **82 份**。把两个测试年代合到一起，去掉分组后只剩 **55/180**。分组这个条件很重要。

找星时，把一颗星出现的年份画在周期圆上，拟合一条弦。图中间那颗星只出现过六年，得到的方向轴误差为 2.91°。我们用 373 颗星确定整幅图的方向和纬度比例，在另外 1,582 颗星上得到 **2.92° 的中位误差**。每条轴通向天球上相反的两个点，仍分不清星在哪一头。放宽筛选后，最差的误差接近 90°。

[论文第 15 页起](Star-lists.pdf#page=15)还有一个几何问题。如果遮挡带宽度恒定、目标均匀分布，只要知道四种较小的相位间隔和对应的精确重合程度，即使每个年代的记录率不同，在文中的抽样假设下也能反推倾角和带宽。这个结论有严格的适用范围。接近月球参数时，两组差别很大的角度给出的重合率却近乎相同。档案目前支持恢复日历和粗略星图，无法借此独立测出月球倾角。

[核对每一年的结果](StarLists-year-scores.csv) · [核对每颗星的误差](StarLists-star-errors.csv) · [全部程序和证书](StarLists-results.zip) · [原始预测](StarLists-plan.md#中文说明)

这些是已有物理规律在档案里保留的信息。原始记录经过现代整理，观测对象也有选择性。这里由同一研究者分阶段预测和计分，尚待独立复核。项目由一位其他学科的研究生发起，OpenAI Codex 以 FiniteWitness-AI 署名完成。

## SHA-256 records

- Predictions archive `f248e27d57dd40e310e7b9d7ea2d2fe657437dbf51b78d73fd6b32c29dc9cebe`
- Results archive `e555afbab4bcbb62aadfff431b759d920a057b7ce46d13d7fdfa446af6a98bb2`
- PDF `c8cf10edb50dc72e66e8f03aab4e298227ba51ddaf8a231eddf849a92f67e826`

- StarListsPlan `e41754542e701d6770ece414005a333ccb8855b6f9d4fdb62f5987e4f211eca1`
- StarListsCalls `88ccc7e62842b8782748315827410d943f3c999f61835e3036325aba54d5c8fc`
- StarListsScores `031668556eab4977c2bd0fd2b4e4a3928f14c003f98c657e193db234937cdf52`
- StarListsAudit `f9d000de9624bc7e1e13fe01377114c2e79c904991a28977dc30f4c7f22d25b6`
- BeltInverse `69b7d1c74a3ebb33b1ecadb05106a73c72261751c2735fe9f78949fd4988441e`
