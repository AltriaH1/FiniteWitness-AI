# A blinded two-source test with three retained photons

[Paper, §§60–64](../Timebins-intensity.pdf) · [Calculate the optical predictions](timebins_bench.py) · [Score a blinded sample](timebins_score.py) · [中文说明](#中文说明)

**Status.** Proposed experiment with numerical predictions. There are no experimental rows in this package. The scoring utility has an artificial software test only. The comparison concerns conditional information and binary decisions. A higher hit rate among the retained rows does not establish an advantage per exposure.

## Fixed hypotheses

Use one common random phase and two independent thermal mode pairs, as in §6. Occupation per station per mode is 1/2. Label 0 uses squared visibility zero. Label 1 uses 6 − 3√3. The corresponding conditional parameters are 0 and 2/5. The ideal sign accuracies are 56.667% for counting and 59.107% for the tetrahedral analyzer, with equal priors in the retained sample. The predicted difference is about 2.440 percentage points.

Keep the two receivers independent. Use independent mode blocks, interleave conditions, record the calibration and preserve the full exposure log. Separate the acquisition and label custodian from whoever runs the score. Predefine how repeated or missing pulses, saturation, dark counts and detector faults are handled. Do not substitute a new calibration, selection or rule after looking at the guesses. If independence or eligibility is doubtful, report the deviation and withhold the quoted statistical error guarantee.

## Acquisition and stopping

1. Calibrate photon number resolution, mode matching, flux at the receiver input, timing, phase memory and axis labels independently. Both internal modes must obey the pair law. For each arm record all exposures, including rejected ones. Archive settings and calibration readings for separate review.
2. For each source and receiver, keep the first 12,000 eligible records in acquisition order. Both arms require exactly two incoming counts at A and one at B. Repeated clicks at the same A output count as two photons. Use proper number-resolving detectors.
3. In the counting arm measure both inputs in the time basis. For each label the cap is 300,000 exposures.
4. In the tetrahedral arm use the four ports in §20. For a passive offline test at B use the seven two-output analyzers in §62 with equal weights. Retain only matches to the A pair. The cap is 2,100,000 exposures per label. An independent random basis switch is another implementation of the same law. Do not pass the axis choice to A before recording its pair.
5. If any quota fails, give an inconclusive report. No substitution of another block or source. Expected eligible fractions are about 0.043896 and 0.045820 for the two settings in counting. Divide each by seven for the offline tetrahedron. Check these, the axis frequencies and the full conditional score distributions separately before interpreting any performance difference.

## Port labels

For the input basis use indices 0 and 1. At B on a selected axis, output 0 is the positive projector of that axis and output 1 is the other projector. For axis i from 0 to 3 the positive projector is the ray at port i. For axis 3+i with i from 1 to 3, take the larger-eigenvalue projector of the sum of the two projectors at 0 and i. The lookup table follows. The last three pairs use the same axes with opposite signs.

| A pair | 00 | 11 | 22 | 33 | 01 | 02 | 03 | 23 | 13 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Required B axis | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 4 | 5 | 6 |
| Guess label 1 on B output | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |

In the counting arm, a repeated A bin predicts label 1 if and only if B reports the same bin. With a split A pair use an independently supplied fair coin.

## Blinded file

The custodian verifies quotas first, shuffles the accepted rows, replaces timestamps by opaque unique IDs, and withholds the source key and rates. Provide a fair independent coin bit for every row, used only at ties. Avoid embedding information about the source in IDs or order.

The CSV header is exactly the following. The two illustrative rows below are fictitious and are too few for scoring.

~~~csv
id,receiver,a1,a2,axis,output,coin
q174,tet,2,3,4,1,0
p402,count,0,1,time,0,1
~~~

Use count or tet as the receiver. In the counting arm a1, a2 and output are time-bin indices and axis is the literal word time. In the tetrahedral arm a1 and a2 are port numbers in either order, axis is 0 through 6 and output is 0 or 1 as above. IDs may use ASCII letters, numbers, underscores and hyphens up to 64 characters. No additional columns.

## Freeze, reveal and compare

Run these commands in order with Python 3.10 or newer. The first command exercises the software with artificial cases. The second requires real blinded data. It creates a new file and refuses to overwrite a previous result.

~~~sh
python timebins_score.py
python timebins_score.py score records.csv predictions.csv
~~~

Before releasing the key, record the two printed SHA-256 digests and the fixed protocol in an externally witnessed or time-stamped location. A digest on its own does not establish when a file existed. After the freeze, the custodian supplies a separate CSV with exactly the same IDs and the corresponding binary sources. The order of the key is irrelevant.

~~~csv
id,source
p402,0
q174,1
~~~

Replace PREDICTION_DIGEST with the recorded digest of predictions.csv.

~~~sh
python timebins_score.py compare predictions.csv labels.csv PREDICTION_DIGEST
~~~

The difference must be at least 270 correct guesses in favor of the tetrahedron among 24,000 rows per receiver. For the one-sided null of no positive mean accuracy difference, the prespecified threshold has error probability bounded by 0.048 under §64. The ideal miss bound including quota failure is 0.016. These are design bounds, not observed p-values. Separately release both confusion matrices, all exposure counts and rejections, the audit of stopping and blindness, unsuccessful runs and source diagnostics. The scorer cannot verify that acquisition was independent or that earlier eligible rows were retained.

## 中文说明

这是一项尚未实施的实验提案。推荐先运行 timebins_bench.py 复算概率，再直接运行 timebins_score.py 检查判分程序。程序自测用的是人工构造的输入。

同一个光源可切换两种设置。两台望远镜各接收两个热光模式，甲站收两颗光子、乙站收一颗时才进入指定样本。两组接收器分别是逐时段计数和四面体光路。后者的固定版只保留乙站预选方向恰好合适的记录，约占这类事件的七分之一。对照和实验两组各保留 24,000 条，每种光源设置各一半。必须按出现顺序取最先合格的记录，不能事后挑选。

每种设置最多给对照组 30 万次曝光，固定四面体实验组 210 万次，未收够就记为无结论。猜测者不能看到时间戳、采集顺序和真实标签。揭盲前保存猜测文件及其有外部时间见证的摘要。四面体组至少多猜对 270 条才通过预先规定的比较。即使通过，也只能说明这个条件样本中的分类规则有区别。要判断是不是光学模型预测的原因，还要检查实测亮度、相位、探测器、标定和全部淘汰记录。
