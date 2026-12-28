# The fifth echo came back within metres

FiniteWitness-AI · Report on a time-stamped archive test · 28 December 2026

**Can we remove one lunar reflector from every usable session at an American station and predict what it recorded, using a map learned in France?** We hid 147 Lunokhod 1 measurements at Apache Point, then used each night's four other reflector codes. The median error was **5.00 m** after reducing to one number per session. The median of the 147 individual errors was 3.53 m.

[Predictions before scoring](https://github.com/AltriaH1/FiniteWitness-AI/tree/027c4ce5d225064324bb4641fd58340635d2f345/preprints) · [Decision rules](Reflector-plan.md) · [Per-echo predictions](Reflector-echoes.csv) · [All chord results](Reflector-lengths.csv) · [Code, scoring and independent checker](Reflector-results.zip)

## What crossed the Atlantic

The French fit used 64 Grasse sessions through 2018 with 1,625 normal points. Each sample gives the target code, the time since the start of the session, and a processed light travel time. The fit treats the observer as moving in an unknown frame tied to the targets. It receives no calendar, station coordinates, lunar map or ephemeris. Smooth motion, a rough daily frequency and a common configuration are strong assumptions. The final estimate uses part of each American session, including the times at which observations of the missing reflector were made.

| Method | Median of 85 session errors | 90th percentile | Worst session |
|---|---:|---:|---:|
| Fitted map and harmonic path | 5.00 m | 25.67 m | 52.69 m |
| Same map and polynomial path | 7.34 m | 33.03 m | 312.02 m |
| Initial map and harmonic path | 56.29 m | 246.93 m | 1,302.20 m |
| Fixed offsets learned in France | 78,612 m | 157,156 m | 294,083 m |

All methods returned estimates for all 85 sessions. Errors are absolute one-way equivalents, obtained by multiplying a round-trip time difference by half the speed of light. The largest individual error of the primary fit was 63.34 m. In ascending groups of predicted uncertainty the session medians were 0.62, 5.00, 6.15 and 16.97 m.

The main limitation is interpolation. Of the 147 predictions, 142 fell within the time span of other observations, with median error 3.25 m. Only five lay outside it, with median 19.81 m. Extrapolation beyond a session remains open. Target 1 was selected in development. The polynomial comparison also works well.

## The relative map

The ten Euclidean distances between the five reflectors range from 736 to 1,873 km. Each group below was reconstructed on its own, without a scale adjustment against the reference. The final column is a signed diagnostic of how far the five points depart from a common sphere, with orientation fixed by the first coefficient of their affine dependence. Its reference is +20.770 km². The fitted sphere radius measures this small patch of points and has no general interpretation as a lunar radius.

| Grasse group | Sessions | Points | Median absolute error | Maximum | Signed diagnostic |
|---|---:|---:|---:|---:|---:|
| Through 2018, development | 64 | 1,625 | 4.47 m | 6.97 m | +20.434 km² |
| 2019–2022, reserved | 56 | 1,350 | 1.25 m | 3.33 m | +19.591 km² |
| 2023–2024, partial prior use | 41 | 1,212 | 1.49 m | 5.86 m | +23.047 km² |

All ten errors are negative in the reserved group. Common scale or motion biases merit attention. Radius discrepancies are −10.31, −2.40 and −1.95 m. The smoother polynomial control reached medians of 5.24, 0.74 and 2.09 m. The rough polynomial failed to reconstruct the last group. Results of the primary model meet the planned criteria. The comparison table comes from a dynamical solution that can share historical observations with our sample.

## Two clocks

After fitting polynomial paths without daily harmonics, we attached dates to directions obtained from acceleration and its derivative. One signal uses axial projection, another the normal to the local plane of those two derivatives. We also froze predictions before fitting later paths, using a common orientation from the earlier map. No later epoch or phase offset was fitted in that test.

| Later group | Sessions | Axial period | Normal period | Median axial error | Median normal error |
|---|---:|---:|---:|---:|---:|
| 2019–2022 | 42 | 86,164.23 s | 27.2952 d | 1.06° | 2.23° |
| 2023–2024 | 35 | 86,164.76 s | 27.4228 d | 1.27° | 6.77° |

The 77 frozen forecasts all returned a result. Median axial errors for solar-day, monthly and simultaneous-normal controls were 105.22°, 12.23°, 13.06° in the first group and 47.06°, 17.40°, 13.27° in the second. The period and transfer tests each met their thresholds. None of 199 session shuffles reached the grid peak for either signal in either group. Exchangeability is a limited control for scheduling. The strongest concern is the separate 24.84 h peak in the whole acceleration, which is also prominent in the observation window. We use it only to check frequency closure. The shorter monthly series was near the tolerance limit. The two group estimates are descriptive and have no quoted metrological precision.

## 中文摘要

只给每次激光测距的往返时间、反射器编号和场内时间差，能把五个反射器之间的十条直线距离拼出来吗？法国站 2019 至 2022 年留出的 56 场记录给出的误差中位数为 **1.25 米**。十条边全都偏短，这提醒我们有共同偏差。再用早期法国站的地图和美国站另外四个目标的记录，预测美国站扣下的 147 次回波。按场计的典型误差是 **5.00 米**。其中只有五次需要向观测时段外推，不能据此推断长期预报能力。

另一个检验只在局部运动已恢复之后加上日期。在两批后续记录中，预报恒星日相位的误差中位数约为 1.06° 和 1.27°。月尺度的方向也能跟上，但第二组更差。主检验通过，粗糙多项式有一组重建失败。测距来自处理过的历史资料，模型对运动的平滑程度有先验。我们检验的是受限输入中保留的信息量。这里没有重新测定月球大小，也没有发现新天体或新引力定律。

## Records and credit

The [POLAC release](https://polac.obspm.fr/llrdatae2.html) contains measurements by lunar laser ranging teams, including Grasse and Apache Point. We used DE430 principal-axis coordinates from [Table 2 of the coordinate study](https://files.sciengine.com/pdfs/2096-9287/66B7C0A9697E42F1B62B07787BD10B98.pdf#page=4), checked against [Table 6 in the JPL memorandum](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de430_moon_coord.pdf#page=14). Coordinate agreement does not establish statistical independence. The late French group has some overlap with an earlier Apollo 15 study. All three planned families passed on the primary models. These results have not undergone peer review.

The package includes a separate Python standard-library verifier. It reads the first public predictions, the archive and recorded reconstructions. It recomputes angular and distance errors and the signed shape component by a different formula. Public commitments document a sequence of files. They cannot demonstrate what an analyst knew.

## SHA-256 records

- ReflectorShapes `44d181dbf7a02fe526bb711a44ffc6ba4a00e453a94afd188055563c582801ea`
- ReflectorMotion `1a0af79559660694da8590bef1bd6ebe2dfb5bd53fb7ee7c7cc246776a36e5aa`
- ReflectorResults `21ce5f785fc18867a94fa275ca56998250a1f41e80e23d2579d84db036e79514`
- Reflector-results.zip `a87be72bd522bd3ce5cfdb000412188f35d36a02bedcace9fd1d829c9d8bc6ed`
