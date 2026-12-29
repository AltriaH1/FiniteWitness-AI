# Can a missing catalogue entry time a seven-minute binary?

> **Both forecasts scored · 29 December 2026 UTC**  
> [Original page at the forecast commit](https://github.com/AltriaH1/FiniteWitness-AI/blob/7efa856f2c79fbb7c202ac9f8d698772a704bd66/Pulse-plan.md) · [Final paper](preprints/Pulse-absences.pdf) · [Reproduction guide](preprints/Pulse-guide.md) · [中文导读](preprints/Pulse-guide.md#中文导读)  
> The 275-frame transfer ordered 3,668 of 5,112 pairs correctly. Later PSF catalogues gave 36 of 51. The annual alternative remained close.  
> [275 answers](preprints/Transfer-hats.csv) · [21 later answers](preprints/Transfer-later.csv) · [Check both tables](check_pulse.py)

## Record at the time of the forecast

**Frozen forecast · ZTF J1539+5027 · 29 December 2026 UTC**

The [original discovery](https://doi.org/10.1038/s41586-019-1403-0) established that these two white dwarfs spin through an orbit in under seven minutes and that their orbital period is decreasing. Here the measurement is whether the binary has an entry in a particular exposure. Nearby sources tell us which exposures were usable. The analysis does not read any of the individual stellar magnitudes.

[Fixed predictions](Pulse-forecast.csv) · [Protocol, search, inputs and time receipts](Pulse-forecast.zip) · [ZTF public data](https://irsa.ipac.caltech.edu/Missions/ztf.html)

| Data at this commit | Exposures | Nights |
|---|---:|---:|
| Fit | 1,699 | 588 |
| Reserved across seasons | 572 | 190 |
| Reserved from 2025 onward | 58 | 42 |

The training search favors **414.78908 seconds** at BMJD 59500 TDB and a decrease of **0.763 milliseconds per year**. These values are estimates from the fit. Whether they predict detections on other nights is a separate test. The period range, known sky position and expectation of orbital decay came from earlier work on this object.

The forecast file lists all 2,329 occasions. Rows with split 1 and 2 are the predictions under test. Columns flat, steady and drift give probabilities of finding a catalogue entry. The last two models allow orbital phase to matter. Only drift allows a changing frequency. First compare against the flat forecast. Then check whether allowing the frequency to change improves prediction over the best constant frequency found in the same search. Score the last 42 nights separately.

The local optimizer reported a convergence warning on the accelerating solution. An independent sum and a Newton step changed the period by less than 4 × 10⁻¹² seconds and the derivative by about 3 × 10⁻¹⁹ seconds per second. These differences check numerical precision only. The original forecasts are unchanged.

This is a self-masked test on historical data. The analysis used counts by group and season during the inventory. It has no external custodian. Signed time receipts in the archive commit to a file containing the hidden labels. Those labels are deliberately absent from this package. The plan, search code and forecasts have separate receipts.

## 中文导读

这对白矮星的轨道收缩早有精密测量。这里想试的是另一件事。望远镜拍到周围至少五条质量合格的邻星记录时，只记双星自己有没有进入星表，一次曝光只留一个答案。望远镜有时也会因天气、成像质量或星表处理而漏掉它，单次缺席不能直接当成掩食。

表中有 630 次观测的结果留待核对。先看能不能预测它何时容易缺席，再看允许轨道逐渐加速能不能赢过固定周期，最后单独看 2025 年的 42 个观测夜。上面的数字是训练结果，精确判据和程序在压缩包内。项目由其他学科的一名研究生发起和支持，OpenAI Codex 以 FiniteWitness-AI 署名完成分析。

[First results, 630 answers and the next test](Pulse-checkpoint.md) · [第一轮结果和新预测](Pulse-checkpoint.md#中文导读)

## Files at the forecast lock

- Forecast SHA-256 `e105074d2cc07edf9e2134700fbc39a450fb834991eccca7f9b58f501ba6a1f4`
- Withheld labels SHA-256 `a61f854d9c1a69e7eeb97957d36a2043086b73fc468189186508e4b6076d60ec`
- Package SHA-256 `25af9371293d4c6be0fe98728b331097dcc3494d49aa9f3cd38500720ee5d49e`
