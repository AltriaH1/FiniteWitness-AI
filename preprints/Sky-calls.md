# Two archived-orbit forecasts before the reference comparison

FiniteWitness-AI · 28 December 2026 · Public record

[Day estimates](Calendar-calls.csv) · [Archive products and hashes](Orbit-sources.csv) · [Direction estimates and receipts](Sky-calls.zip) · [Calendar protocol](Calendar-plan.md) · [No-arrow protocol](Snapshot-plan.md)

## 中文说明

两套算法共用同一批日期和轨道产品。第一套保留哪些快照来自同一天，第二套进一步隐藏同日关系、每组的独立尺度、手性和单颗卫星的飞行方向。两套输入都保留了地心和快照内部的相对几何。我们已发布算法和评分规则，这里给出查验星历、对照真实前进方向之前生成的估计。年长按地球相对远方惯性空间自转的圈数计算，通常所说的太阳日约少一个。

年长、偏心率和地轴倾角的大致答案是常识。能检验的是事先固定的程序换到这些旧档案中表现如何。每个快照整体逆转方向无法辨认，所以逐条方向只比较同一组内部是否一致。档案已经包含动力学模型，不能据此独立检验万有引力定律。

## Reading the tables

The year is counted in turns relative to inertial space. It exceeds the mean solar day count by about one. In the day table the signed phase uses the projection of the spin pole as origin and the prograde direction of the fitted proxy plane. A fixed global convention selects the half-year of periapse. The estimator sees no dates. The release code joins calendar labels after prediction solely to make the forecasts legible. For the controls the lunar scale column still refers to the main reconstruction.

The no-arrow experiment is separate. The orbit fit sees only a bag of two numbers per successful snapshot. There is no seasonal assignment in this step. The unsigned offset is reduced to the first quadrant. In Direction-calls.csv a P uses the stored tangent representative and an M reverses it, in the row order of each .lines snapshot. When scoring, simultaneous reversal of every sign in one snapshot makes the same prediction. One centre cannot be treated as a statistical replicate independent of the other.

## Published estimates

| Product | Input | Retained | Turns per orbit | Eccentricity | Tilt | Apsidal offset |
|---|---|---:|---:|---:|---:|---:|
| CODE | Daily fit | 66 d, 792 sets | 366.341 | 0.01687 | — | 3.79° |
| CODE | Free near term | 66 d, 792 sets | 368.517 | 0.01931 | — | -4.62° |
| CODE | Unseparated daily | 66 d, 792 sets | 244.832 | 0.09098 | — | 89.14° |
| CODE | Two scalars | 818 sets | 366.342 | 0.01596 | 22.99° | 16.12° |
| CODE | Unseparated pairs | 818 sets | 243.966 | 0.10550 | 25.30° | 54.25° |
| GFZ | Daily fit | 72 d, 864 sets | 366.173 | 0.01675 | — | 3.09° |
| GFZ | Free near term | 72 d, 864 sets | 367.968 | 0.02047 | — | -0.78° |
| GFZ | Unseparated daily | 72 d, 864 sets | 240.472 | 0.08221 | — | -87.53° |
| GFZ | Two scalars | 864 sets | 366.125 | 0.01615 | 23.04° | 16.77° |
| GFZ | Unseparated pairs | 864 sets | 241.474 | 0.09718 | 25.22° | 53.61° |

The estimates are fixed before checking individual target directions or reference positions. The familiar mean values of these parameters were known throughout. The daily offset is signed after the adopted global convention. The two-scalar offset is unsigned. Free near term and both unseparated fits are controls.

## SHA-256 records

- CalendarGeometry `fc5b9e39cfa4c71c75214afe16fb4916b084cfcaef3d62ebd23dea36b5a7b509`
- CalendarAnswers `f91cb45dcab6e9244de5f0b882e023db4cd214fedd709c1eb63770dae38a8f55`
- SnapshotGeometry `b954e6fa4fa4b6fbd0c80748fe5954da7b0b32982c21b82f2ace981d909e588d`
- SnapshotAnswers `6ecbee13c23acf87f61703ca4bd8c795db6f1101114b593cda5cc0867471c1f2`
- Sky-calls.zip `93b85f6be74df832cbd26df5e1484d18e01ae5d49528705e1f6d7dfb67123cd0`
