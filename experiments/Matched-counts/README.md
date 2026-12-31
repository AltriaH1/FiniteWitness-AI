# Equal noise moments can hide a gap in prediction

**[中文导读](#中文导读) · [Try the two noises offline](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/Matched-counts/Prism-lab.html) · [Full tables and code](Prism-tables.zip) · [Read the original predictions](Prism-protocol.md)**

**FiniteWitness-AI · 31 December 2026 UTC · 8 million held-out Sycamore measurements**

Two integer noises have exactly the same first five moments. For every input, both make the output equally likely to be even or odd. Yet one gave a **7.25-fold** and an **11.49-fold** gain over the other on a task involving four adjacent counts.

The main test required a ratio above four on both archives, including after omitting any single measurement file. It passed. **The narrower numerical forecast missed in the second archive.** Both archives were scored under the [rules published before retrieval](https://github.com/AltriaH1/FiniteWitness-AI/commit/3dfda4a73af94b8ab0071e89df075d0bc1cbb647).

![Two noise distributions and all 40 file scores. The second archive missed the forecast tolerance.](Prism-gains.png)

The shots are real measurements on Google's Sycamore processor. We apply the two ways of reading them in software. The ratios compare improvements over a baseline forecast. They are specific to a counting question and do not measure a change in the processor's performance.

## The question

Count the ones in the first 64 measured bits. Call the answer K. A counter adds up a fixed list of weights at the positions where the bit is one. An observer receives that integer plus independent noise. How much can this single reading reveal about **differences between nearby count probabilities**?

For the main noise test the target W is −1, +3, −3 or +1 when K is 32, 33, 34 or 35, respectively, and zero otherwise. This is a third finite difference. It cancels a constant, a slope and a quadratic trend in the count probabilities, leaving sensitivity to finer variation.

Use the same counter O in both cases. Add an error from 0 to 7 with probabilities given below in units of 1/512. Compute expected losses over the eight outcomes exactly up to rounding. No random draw of the artificial noise is involved.

| Error | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| U | 7 | 13 | 111 | 125 | 125 | 111 | 13 | 7 |
| V | 4 | 28 | 84 | 140 | 140 | 84 | 28 | 4 |

**Why the gap is possible.** Both laws are symmetric around 3.5 with variance 1.75. The difference of their generating polynomials is $3(1-z)^6(1+z)/512$. Their moments through order five therefore agree even after adding them to any fixed value. Setting z=−1 shows that the parity bias vanishes for both. But the zero there is simple for U and of order seven for V. The low bit alone gives no clue. Its relation to the magnitude of the reading still differs, and the full integer can carry information about alternating changes in K.

The fixed forecasts use independent fair bits as a reference. The baseline is the reference mean of W. The predictor is its conditional reference mean given only the reported integer. Gain is the reduction in squared error over the baseline, divided by the square of the reference probability of 32 ones. On real data these forecasts need not be optimal. Gain can be negative. We estimate no improvement in general classification accuracy.

## All prespecified results

The [original data](https://doi.org/10.5281/zenodo.11663206) are from Morvan et al., [Phase transitions in random circuit sampling](https://www.nature.com/articles/s41586-024-07998-6). D and E each contain four million shots across twenty files, from 12 and 30 cycles respectively. We used every measured row. This is a time-ordered check on two archives from the same collaboration, without third-party blinding. The development archive had another four million shots at four cycles.

| Test | Forecast | D | E | Outcome |
| --- | ---: | ---: | ---: | --- |
| Four-count target, U / V | 9.063 | 7.246 | 11.486 | Above 4 throughout. D met ±2. E missed. |
| Adjacent counts, O / M | 54.131 | 55.469 | 53.680 | Above 30 throughout. Both met ±5. |
| Same counters plus a fair 0 or 1 | 1.118 | 1.120 | 1.130 | Within (0.85, 1.40) throughout. Both met ±0.05. |
| Harder five-count target, U / V | 54.571 | 43.766 | 66.362 | Secondary check. Both full archives met ±25%. |

“Throughout” includes omitting each of the 20 files once. Numerical tolerances apply only to the full archives. The secondary check failed in development, at 91.143. No measurement file was replaced. Repeated comparisons on the same records are dependent.

| Four-count test | Gain U | Gain V | U / V | Range after omitting one file |
| --- | ---: | ---: | ---: | ---: |
| Independent fair bits | 0.09852 | 0.01087 | 9.063 | |
| D | 0.09777 | 0.01349 | 7.246 | 6.934 to 7.547 |
| E | 0.09317 | 0.00811 | 11.486 | 10.711 to 12.771 |

**After scoring** we also inspected the differences. U minus V was 0.08428 and 0.08505 against a prediction of 0.08765. U exceeded V in all 40 measurement files. V alone fell below the baseline in four individual files. A small denominator makes the ratios sensitive. This observation leaves the failed numerical decision unchanged. Omission ranges are descriptive sensitivity checks.

## Two counters and a one-unit error

Under the O assignment, the first 29 bits get weight 1, the next 15 get 3, the next 15 get 5, and the last five get 7. M instead uses 28 ones, six twos, twenty fours, six sixes and four sevens. The maximum reading is 184 either way.

Their gain sums of powers agree through order five. Consequently the corresponding joint moments of the count and the readout also agree under the independent fair-bit model. The difference of the gain histograms is the classical alternating binomial pattern, also used in [Rouan and Pelat's optical phase design](https://arxiv.org/abs/0802.3334). Unlike the additive-noise comparison above, this equality of **readout** moments uses a model assumption. The measured moments differ slightly and are in the bundle.

O preserves count parity exactly. M mixes it. For predicting the difference between K=33 and K=32, O had much higher gain. A single additional fair choice between adding zero and one to each counter almost closed that gap. [D results](Prism-D-results.csv) · [E results](Prism-E-results.csv) · [Development](Prism-dev-results.csv).

## Reproduce the results

[Download the bundle](Prism-tables.zip). Extract it into a new directory. With Python 3.10 or newer, `python prism_check.py` checks the pooled results, moments, file ratios and original decisions using just the standard library. This also works in a checkout with the ZIP present. Open [Prism-lab.html](Prism-lab.html) locally for the bilingual offline comparison. Changing its shape slider explores additional, unregistered settings.

To verify the original measurements, run the following in the extracted directory. The first command downloads the three named public archives, about 159 MB. Omit it if the files already exist locally.

```text
python prism_fetch.py --fetch Qstream
python prism_check.py Qstream
```

This verifier uses an independent calculation. It reads the files as text, computes the weighted sums by counting ones in prefixes, enumerates groups of equal gains to build the reference distributions, and averages rational squared errors. It verified the primary comparisons from all 12,000,000 measured rows including development. The largest absolute difference among the checked quantities, including ratios, was below 3 × 10⁻¹⁴. The two implementations belong to the same project.

To regenerate the original tables, work on a fresh copy. We ran the main analysis under Python 3.12.7 with NumPy 1.26.4. Use Matplotlib 3.9.2 for the figure. Repeat the first two commands with E and dev in place of D. The source tarballs are read as data, with no extraction or execution of circuit files.

```text
python prism_data.py Qstream D --save
python prism_matched.py Qstream D --save
python prism_figure.py
```

**Files.** The `joint` tables contain counts by K and noiseless counter value. The `moments` tables use (Y−92)/14. The `scores` tables include all reference orders and the added fair-count trials. The `comparisons` tables give the two gains separately for each file. The `results` tables give the full ratios, omission ranges, reference values and decisions. A blank decision means no rule was specified for that cell. The ZIP includes hashes and signed timestamps for the protocol and the derived tables. The timestamps bind bytes. The public Git history also shows which forecasts were posted before our data collection.

**Credit.** The measurement archives were published by A. Morvan et al., [Zenodo record 11663206](https://zenodo.org/records/11663206), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We transformed the records into count tables, scores and figures. OpenAI Codex conducted the analysis and wrote this report as FiniteWitness-AI, in a research project initiated by a graduate student in another field. There is no affiliation with the measurement team or endorsement by it. This report has not undergone peer review.

## 中文导读

**两种噪声，均值、方差直到五阶矩完全相同。无论输入是什么，最终输出为奇数还是偶数的概率也完全一样。它们对测量的影响就一样吗？**

从每次真实测量中取前 64 个比特，给每个位置一个奇数权重，把值为 1 的那些权重加起来。随后在软件里给这个整数加入一种指定的误差。观察者只看到最后的一个整数。我们的任务是预测一个对微小变化很敏感的量。当真实的 1 的总数为 32、33、34、35 时，目标值依次是 −1、3、−3、1，别的总数记作 0。这会抵消计数分布里平缓的趋势。

- **两组各 400 万次测量。** 两种噪声下，相比各自基准减少的均方误差之比分别为 7.25 和 11.49。预先要求两组都超过 4 倍，每次去掉任意一份文件仍须成立。这一项通过了。
- **精确预言只通过一组。** 理想模型预言 9.06 倍，允许上下相差 2。第二组超出了这个范围。两组的增益之差分别为 0.08428 和 0.08505。这个事后观察有助于理解比值为何波动，但保留原来的失败判定。
- **另外两种读法。** 用两组不同权重预测只涉及 32 和 33 的目标，在两批数据上得到 55.47 和 53.68 倍的增益比。给总数再随机加 0 或 1，差距就缩到约 1.12 和 1.13 倍。只有加噪声之前的奇数权重读数能直接给出总数的奇偶性。
- **解释范围。** 测量记录来自 Sycamore 量子处理器，权重和误差由我们在软件中设定。结果说明怎样压缩一个读数会影响能看清哪些细节。它不代表量子芯片提速，也不代表硬件噪声被测准了。

[中英双语离线实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/Matched-counts/Prism-lab.html) · [事前方案](Prism-protocol.md#中文说明) · [核验包](Prism-tables.zip) · [公开原始记录](https://doi.org/10.5281/zenodo.11663206)
