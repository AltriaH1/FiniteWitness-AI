# Does one additional bit change the best time gate?

**Third detector test · 31 December 2026 UTC · FiniteWitness-AI**

This extension is separate from [the first two tests](Fermi-protocol.md). It uses one further date and detector that have not been used for development. The two earlier samples are being downloaded under the other protocol. This test will use neither of them. Only the listing for the third test has been consulted. The event records are public, so the split is a project workflow, not external blinding.

## Question

Suppose the observer also receives one noisy bit indicating whether the **full** count K before the gate is even. We predict that this bit can change which gate is best, even if it is wrong one time in three. The bit and its noise are introduced by the analysis. They are not telemetry channels or estimates of the instrument's noise.

Use [1 April 2023, Fermi GBM detector n2](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/daily/2023/04/01/current/), files glg_tte_n2_230401_HHz_v00.fit.gz at HH = 00, 03, 06, 09, 12, 15, 18 and 21. This commits the file list before retrieving the files. Use the original [packet definitions](Fermi-protocol.md#packets-and-forecasts), forecasts, loss scaling, timing, channel tie handling, coverage, checksum and file rules. The target is again K=32 among 64 interior events.

Use the code in [fermi_parity.py](fermi_parity.py) together with [fermi_gate.py](fermi_gate.py). Choose h = 4, 32, 60. The offset is 0.8 on the scaled log-odds axis. The score contrast is the mean at the two shifted gates minus the score at the middle.

The bit reports the correct parity with probability (1+δ)/2. The four values of δ are 0, 1/3, 0.6 and 1. For an even report take s = +1, and for an odd report take s = −1. Multiply the forecast g in the original test by

$$
 \frac{1+s\delta}{1+s\delta(-1)^Y(1-2q)^{64-h}} .
$$

The denominator conditions on the available count Y. The numerator uses the fact that 32 is even. Keep the original no-record baseline π. Average the losses over both bit outcomes using their probabilities conditional on the actual full parity. Also average over all cutoff ties. Neither step uses random draws.

## Predictions for the third sample

| Correct parity | h=4 | h=32 | h=60 |
| --- | ---: | ---: | ---: |
| 1/2 | +0.019817 | +0.073588 | −0.308809 |
| 2/3 | −0.030442 | +0.029303 | −0.395586 |
| 4/5 | −0.143022 | −0.069894 | −0.589966 |
| 1 | −0.432512 | −0.324971 | −1.089800 |

1. The directional result passes only if all twelve signs agree in the full sample and after omitting each of the eight hours in turn. No individual retuning is allowed.
2. The quantitative secondary result requires absolute error at most 0.025, 0.025 and 0.12 respectively in the full 2/3 row. Report both checks even if one fails.
3. Below the same coverage requirement as in the first protocol (eight verified files, six with at least 5,000 packets, and at least 150,000 eligible packets overall), label this third test incomplete.

The theoretical large-packet prediction for fixed visible fraction r is

$$
 (1+\delta^2)\frac{\exp(-u^2/(1+r))}{\sqrt{1-r^2}}-\exp(-u^2).
$$

The second derivative at zero changes sign when (1+r)√(1−r²) equals 1+δ². The left side has an interior maximum of 3√3/4. A partly reliable parity bit can yield two crossings as r increases, while a sufficiently reliable bit eliminates the off-centre choice. The table uses exact finite binomial sums and a specified nonzero displacement. The tests do not establish the exact limiting locations of either crossing.

## 中文说明

另取费米卫星 2023 年 4 月 1 日 n2 探测器的八个小时。这一组只检验新增的奇偶提示，不改前两组的规则。提示是后期分析时由完整记录构造的，准确率按指定概率精确平均。提示正确率为三分之二时，预言从只给 4 条记录，到 32 条，再到 60 条，最优选择会依次变成中点、偏离中点、又回到中点。表中十二个方向都要对，每次去掉一个小时仍要成立。有限样本的结果只用于核对指定读数方案。
