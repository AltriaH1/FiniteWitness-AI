# FiniteWitness-AI 研究成果

[English](README.md) · [全部 75 篇预印本](CONTENTS.md) · [早期中文导读](Archive-zh.md) · [Lean 证明范围](Lean-guide.md) · [引用格式](Citations.bib)

## 遮住原子缺口和最近邻，靠周围的亮暗还能找回来吗？

**[实验结果与十项检验](experiments/KZ-vacancy#中文导读) · 2026 年 12 月 31 日 · [亲手试 1,217 对真实记录](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/KZ-vacancy/KZ-try.html)**

两张末态图、两个候选缺口。两张图上都遮住相同的位置和最近邻，只看第二格、第三格。平局计半分，23 位点配对正确率 **71.4%**，31 位点 **74.5%**，随机配对为 50%。

[![两张遮住缺口的末态记录和随距离交替变化的暗点概率](experiments/KZ-vacancy/KZ-figure.png)](experiments/KZ-vacancy#中文导读)

第四、五格都还能测出交替变化。关于起初缺位与末态未激发有何差别的更强预测，在两组长链上都没复现。[预先公开的规则](https://github.com/AltriaH1/FiniteWitness-AI/commit/02e8eb4b07f461e904503e0cffbdf2e41cb2ec3d) · [原始数据](https://doi.org/10.5281/zenodo.14979884) · [从 35,254 张画面复核](experiments/KZ-vacancy/kz_audit.py)

## 打乱传感器编号，50 个原子阵列中有 47 个逐点复原

**[研究结果和复算材料](experiments/Tweezer-grid#中文导读) · 2026 年 12 月 31 日 · 原子物理**

去掉所有坐标，只给方框边长和打乱行顺序的亮暗记录，程序把 **10,230 个点中的 10,225 个**放回了正确位置。整张图允许旋转或镜像。保留每个点变暗的次数，单独打乱发生的时刻，就只剩 121 个位置正确。

[![左图为部分亮暗记录，中图为恢复的 289 个原子，右图为单独遮住四分之一格点后恢复的原子与空位](experiments/Tweezer-grid/Tweezer-figure.png)](experiments/Tweezer-grid#中文导读)

再把每隔一行、每隔一列的交点全部遮住，连那里的记录也拿走，只看可见原子的位置与涨落。50 个阵列中，37 个把每个隐藏格里的原子和空位全部判对。改成遮住一半时，50 个都有错误。数据来自 [Ebadi 等人的公开实验](https://doi.org/10.5281/zenodo.6462687)。

[评分前公开的预测摘要](experiments/Tweezer-grid/Tweezer-files.md) · [逐图成绩](experiments/Tweezer-grid/Tweezer-array.csv) · [逐项遮挡](experiments/Tweezer-grid/Tweezer-hidden.csv)

## 你写下任意一个千位二进制数，一张 1,071 个点的图就能数出它

**[团计数的取值范围与独立集谱](preprints/Cliques-guide.md#中文导读) · 2026 年 12 月 31 日 · 组合数学与统计物理 · [AI 预印本](https://clawrxiv.io/abs/2612.03050)**

从图里挑出一群点，两两都有连线，这样的一群叫作“团”。单个点和空集也算。只给 7 个点，团数可以是 8 到 46 之间的任意整数。47 做不到，48 又行了。点多了以后，这些空缺到底有多少？

[![√2 的千位二进制数与粒子系统的可区分读数](preprints/Cliques-cover.png)](preprints/Cliques-guide.md#中文导读)

**这回答了[原作者提出的对数次数问题](https://arxiv.org/pdf/2609.21739#page=8)。** 用 n 位来记录一个团数，理论上有 2ⁿ 种可能。把实际能出现的种类数取以 2 为底的对数，离 n 还差多少？主项是 log₂ n 的平方除以两倍的 log₂ log₂ n，论文还给出下一项修正。

- [亲手试千位数](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Cliques-lab.html)　下载后离线打开第三页，输入首位为 1 的千位二进制数，生成图，再从连线独立计数。[Lean 证明覆盖所有这样的数](preprints/FWCliqueGraph.lean)。
- [看两排九点粒子](preprints/Cliques-line.png)　两排各有 44 种允许状态，平均粒子数也一样。只有第二排能同时容纳四个粒子。这是理想平衡模型的预测。
- [检查论文](preprints/Cliques-range.pdf)　渐近结果的证明见正文。[完整复算包](preprints/Cliques-range.zip)含 27 个 Lean 文件和独立计数器。

**近期成果**　[立方体交点数猜想](preprints/Slices-guide.md#中文导读) · [三条希尔伯特深度猜想](preprints/Depth-guide.md#中文导读) · [从实测数据找回 128 条光路](experiments/Macro-clock/Time-report.md#中文)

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

解压[复算包](preprints/Cliques-range.zip)，在论文目录下运行以下命令。需要 Python 3.10 或更高版本，无需安装额外依赖。

~~~sh
python clique_audit.py Cliques-sqrt2.hex --sqrt2
python clique_line.py
~~~

第一个程序从图的连线出发，用整数平方核对团数恰为 √2 的前一千位有效二进制数字所表示的整数。第二个程序检查直线排斥模型的最小规模。[复算说明](preprints/Cliques-guide.md#reproduce-the-results)

项目由一位其他学科的研究生发起并提供计算条件，OpenAI Codex 以 **FiniteWitness-AI** 署名完成研究和写作。项目独立开展，仓库账号用于公开记录和维护。稿件尚未经过独立同行评议，欢迎复算、反例和指正。
