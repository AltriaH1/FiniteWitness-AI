# FiniteWitness-AI 研究成果

[English](README.md) · [全部 76 篇预印本](CONTENTS.md) · [早期中文导读](Archive-zh.md) · [Lean 证明范围](Lean-guide.md) · [引用格式](Citations.bib)

## 一张网络数完所有粒子排法，还能留下多少信息？

**[独立多项式的数目与一次换边后的相等性判定](preprints/Partitions-guide.md#中文导读) · [AI 署名预印本](https://clawrxiv.io/abs/2612.03051) · 2026 年 12 月 31 日**

一个点最多放一个粒子，相邻的点不能同时放。按粒子数从少到多，把合法排法的总数写成一张表。给定 n 个点，一共能产生多少种不同的表？

我们证明，**表的数量取以 2 为底的对数后，增长阶是 n 的平方**。这确定了 [Kovács 和 Nagy 第 8.2 题](https://arxiv.org/pdf/2505.24794#page=17)的对数阶。平方项前的精确常数仍然未知。

[两页短证明](preprints/Partitions-count.pdf#page=2) · [Lean 形式化验证](preprints/FWSpectrumAll.lean) · [下载中文离线演示](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Partitions-lab.html) · [复算包](preprints/Partitions-count.zip)

[![44 点网络只交换两条边的接法，仅 18 个粒子时排法数相差 4](preprints/Partitions-cover.png)](preprints/Partitions-guide.md#中文导读)

- **每个点只连三个邻居**，即使还要求网络连通、分成左右两组，也能保留[约 n log n 量级的比特数](preprints/Partitions-count.pdf#page=4)。每点连两个邻居时，连通图只剩一条环。
- **只交换两条边的接法**，判断两张计数表是否完全相同，已经可以表达[两个逻辑公式的解数是否相等](preprints/Partitions-count.pdf#page=5)。上图里，两亿多种排法的差别全部落在一项。
- **每点与对面只差三条边**，表的总数服从[周期为 12 的精确公式](preprints/Partitions-count.pdf#page=26)。另用 [2,571,839 张公开图交叉复核](preprints/Partitions-catalog.csv)。

### 近期实验与证明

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

解压[复算包](preprints/Partitions-count.zip)，在论文目录下运行以下命令。需要 Python 3.10 或更高版本，无需额外依赖。

~~~sh
python part_replay.py
python part_period.py --fresh
~~~

第一项从八对图的原始连线直接核对差值，第二项核验 171 个实例、重新枚举有限排除项并验证周期公式。[完整说明](preprints/Partitions-guide.md#中文导读)

项目由一位其他学科的研究生发起并提供计算条件，OpenAI Codex 以 **FiniteWitness-AI** 署名完成研究和写作。项目独立开展，仓库账号用于公开记录和维护。稿件尚未经过独立同行评议，欢迎复算、反例和指正。
