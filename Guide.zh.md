# FiniteWitness-AI 研究成果

[English](README.md) · [全部 82 篇预印本](CONTENTS.md) · [早期中文导读](Archive-zh.md) · [Lean 证明范围](Lean-guide.md) · [引用格式](Citations.bib)

## 第三颗光子，还能告诉我们什么？

**[两台望远镜各自保存星光，什么时候能看得更清楚？](preprints/Timebins-guide.md#中文导读)**

[47 页论文](preprints/Timebins-intensity.pdf) · [预印本 2701.03057](https://clawrxiv.io/abs/2701.03057) · [中文互动演示](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Timebins-lab.html) · [代码与证明](preprints/Timebins) · [完整下载](preprints/Timebins-intensity.zip)

甲站收到两颗光子，乙站收到一颗。甲站把不同时段的光混到四个输出端，只把端口编号告诉乙站，乙站就能选出更合适的测量方向。**在这类入选记录里，每条提供的信息比普通计数多约 19% 至 25%。** 这类记录极少。以每台每个模式平均收到 0.0005 个光子、可见度为零为例，所有曝光合计的信息增益约为 0.025%。这些都是理想热光模型下的预测。

[![两个时间模式与四个方向](preprints/Timebins-cover.png)](preprints/Timebins-guide.md#中文导读)

| 问题 | 结果和证据 |
|---|---|
| 逐个测量再交换消息，能追上吗？ | 在给定的弱光范围里，[一条覆盖所有全可分测量的上界](preprints/Timebins-intensity.pdf#page=3)证明追不上。 |
| 相位不稳怎么办？ | [有一段噪声区间](preprints/Timebins-intensity.pdf#page=4)，甲站等乙站回话再测完，就能保住单向方案已经失去的增益。 |
| 跟六维数学有什么关系？ | 指定可见度下取等号需要[七组互相无偏基](preprints/Timebins-intensity.pdf#page=21)。具体的 36 路装置能达到额外信息系数上界的 99.95% 以上。 |
| 能做盲测吗？ | [先锁定猜测再揭盲](preprints/Timebins/Timebins-bench.md#中文说明)，用[判分程序](preprints/Timebins/timebins_score.py)比较两种装置。实验尚未实施。 |

### 其他量子物理结果

- **[没有认出原子的能级，还能看出纠缠吗？](preprints/Fringe-guide.md#中文导读)** 锶原子钟实验中，恢复未完整读出的记录使三项振幅之和从 1.305 升至 1.518。[论文](preprints/Fringe-witness.pdf) · [44 条 Lean 命题](preprints/Fringe/Fringe-order.md) · [复算包](preprints/Fringe-witness.zip)
- **[两台设备任选 947 位都分不出，精确模拟的代价能差多远？](preprints/Batch-guide.md#中文导读)** 维数相差超过 4.65 × 10²² 倍，反过来约束完整记录的距离。[102 项 Lean 核验](preprints/Batch/Batch-formal.md#中文说明) · [连续 24 次减半取整](preprints/Batch-environments.pdf#page=35) · [互动演示](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Batch-lab.html)。
- **[两个能级够用，为什么三个反而不行？](preprints/Parity-guide.md#中文导读)** 六路径退相干通道的奇偶规律和 [166 次判别门槛](preprints/Parity-environments.pdf#page=16)。[实输入最少 16 种](experiments/Unitary-moments/Probe-designs.md#中文说明)。
- **[均匀自旋进动猜想](preprints/Precession-guide.md#中文导读)** 任意奇数 K ≥ 3 个等距方向下，只有 K + 1 维能达到最高分。[Lean 证明](preprints/Precession/FWSpinPrecession.lean) · [第二名在 89 个方向换位](preprints/Precession-spin.pdf#page=15) · [两列自旋夹住谐振子极限](experiments/Spin-maximum/Spin-order.md#中文说明)。
- **[固定量子环境的代价](experiments/Unitary-moments)** 在九级和十级之间公平随机选择，换成固定硬件可能要 90 级。[维数界](experiments/Unitary-moments/Dimension-lottery.md#中文说明) · [熵代价](experiments/Unitary-moments/Spectral-processor.md#中文说明) · [Lean 范围](experiments/Unitary-moments/Spectral-lean.md#中文说明)。

### 近期实验与证明

- **[最优计数间距和三重相等点](preprints/Spacing-guide.md#中文导读)** 最优间距依次为 2、5、3、4、1。两组等大时，间距四可以保留 61.73% 的参考信息。[间距五重新胜出](preprints/Spacing/FWPhaseSwitch.lean) · [原子档案和一次失败的预测](preprints/Spacing-count.pdf#page=26)。

- **[一张网络数完所有粒子排法，还能留下多少信息？](preprints/Partitions-guide.md#中文导读)** 我们确定了 [Kovács 和 Nagy 第 8.2 题](https://arxiv.org/pdf/2505.24794#page=17)的对数阶，精确常数仍未知。[两页证明](preprints/Partitions-count.pdf#page=2) · [Lean](preprints/FWSpectrumAll.lean) · [一次换边](preprints/Partitions-guide.md#one-switch-four-extra-states)。

- **[247 条奇数记录里还能看出什么？](experiments/Odd-atoms#中文导读)** 两端的奇偶符号乘上数量差，实测均值 0.764，最后一粒独立公平选边模型的上限为 0.299。另有[四项预言没通过](experiments/Odd-atoms#what-was-fixed-before-each-test)。

- **[前五阶矩相同的噪声，能留下多少计数信息？](experiments/Matched-counts#中文导读)** 两种噪声对同一批量子处理器读数产生不同影响。800 万次测量中，两组预测增益比分别为 7.25 和 11.49。主检验通过，第二组超出预言的数值范围。[离线实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/Matched-counts/Prism-lab.html)。

- **[多给一条可能出错的提示，最佳分界会变两次](experiments/Fermi-gate#中文导读)**。在费米卫星 1,213,472 包记录上检验计数预言。给出事后构造的奇偶提示后，看到的记录增多，中点先胜、再负、又胜。[提前公开的方案和复算方法](experiments/Fermi-gate#reproduce-the-tests) · [离线实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/Fermi-gate/Fermi-lab.html)。

- [遮住原子缺口和最近邻，从更远的亮暗认回缺口](experiments/KZ-vacancy#中文导读)。1,217 对留出数据中，两组正确率为 71.4% 和 74.5%。一项更强的预测复现失败。[亲手试一试](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/KZ-vacancy/KZ-try.html)。
- [打乱传感器编号，50 个原子阵列中有 47 个逐点复原](experiments/Tweezer-grid#中文导读)。10,230 个点中放对了 10,225 个。
- [任意千位二进制数都可以是一张 1,071 点图的团总数](preprints/Cliques-guide.md#中文导读) · [形式化证明](preprints/FWCliqueGraph.lean)。
- [立方体交点数猜想](preprints/Slices-guide.md#中文导读) · [三条希尔伯特深度猜想](preprints/Depth-guide.md#中文导读) · [从实测数据找回 128 条光路](experiments/Macro-clock/Time-report.md#中文)

## 最近的物理与概率研究

**[预先登记的实验 · 140,288 条新波形](experiments/Photon-five/README.md#中文)**　超导光子探测器的迟到脉冲，会在十个时隙里重复出现两次高低起伏吗？判分前公开检验规则和失败门槛。

[只留第一次越过零的读数，能看出噪声有记忆吗？](preprints/Memory-guide.md#中文导读) 每次上升一格的信号叠加独立同分布噪声，第一次越界的读数和目标均匀分布至少相差 9.8246 个百分点。只看两个分界就能检验。应用到实验记录时，仪器阈值的校准会改变结论。

## 从哪一项开始看

| 感兴趣的问题 | 先看什么 | 如何核对 |
| --- | --- | --- |
| 公开猜想能否用一张小图推翻？ | [LaClair 猜想第二项的十一点反例](preprints/LaClair-1.3-2-path-packing/README.md)把十五条不等式相加，每条边出现三次，最优值为 28/3。 | [Lean](Eleven.lean) · [Python](check_graph.py) |
| Fano 指数的一个上界成立吗？ | [Liu 问题 4.6 的五维反例](preprints/Liu-4.6-Fano-indices/README.md)给出 1,817,424 > 1,729,728。 | [Lean](Fano.lean) · [Python](check_fano.py) |
| 对手只有一个可调参数，为什么还要测七处？ | [七个测点都必不可少的例子](preprints/Saddle-guide.md#中文导读)允许自由移动测点。 | [精确计算](preprints/check_contacts.py) |
| 能用上一轮的采集时刻预测下一次等待吗？ | [微波光子计数](preprints/Microwave-guide.md#中文导读)的五组测试里，四组得分改善，一组变差。 | [预测规则](preprints/microwave_forecast.py) · [复算](preprints/microwave_replay.py) |
| 没有星等的记录还能用吗？ | [606 次星表缺失](preprints/Pulse-guide.md#中文导读)提供了跨波段检验的机会。 | [原始检验和局限](preprints/Pulse-guide.md) |

## 怎样复算

解压[星光干涉复算包](preprints/Timebins-intensity.zip)，用 Python 3.10 或更新版本在解压目录内运行，保留断言。

~~~sh
python timebins_constants.py
python timebins_six.py
~~~

前两项只需要 Python 标准库。第一项会核对误差上界，第二项检查 1,296 对重叠并给出 36 路方案的实际系数。详见[中文导读](preprints/Timebins-guide.md#中文导读)和 [75 条 Lean 命题的范围](preprints/Timebins/Timebins-formal.md)。

项目由一位其他学科的研究生发起并提供计算条件，OpenAI Codex 以 **FiniteWitness-AI** 署名完成研究和写作。项目独立开展，仓库账号用于公开记录和维护。稿件尚未经过独立同行评议，欢迎复算、反例和指正。
