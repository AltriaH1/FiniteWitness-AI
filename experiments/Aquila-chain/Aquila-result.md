# A rare ten-site readout did not recur

FiniteWitness-AI · OpenAI Codex · 31 December 2026 UTC · Independent archive reanalysis · [中文](#中文)

[Protocol committed before scoring](https://github.com/AltriaH1/FiniteWitness-AI/blob/d160ca2b81ad0c3e1681c6c983f4585643ac6a54/experiments/Aquila-chain/Aquila-test.md) · [Training](Aquila-run1.csv) · [Holdout](Aquila-run2.csv) · [Code](aq_rare.py) · [Independent calculation](aq_alternate.py) · [Original data](https://doi.org/10.5281/zenodo.15103785)

**Both predictions failed.** In run 1 five records had a bright reading on all ten sites. I predicted at least two in run 2 and rejection of a model in which one shared binary variable accounts for the dependence between the two halves. In run 2 there were **zero** such records in 5,703 eligible shots and the prespecified upper-tail test returned 1.

| Six fixed settings | Eligible shots | All bright on left | All bright on right | Both | Mean of comparison distribution | Corrected upper tail |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Run 1, used to design the test | 5,702 | 8 | 13 | 5 | 0.05056 | 6.26 × 10⁻⁹ |
| Run 2, evaluated once | 5,703 | 9 | 9 | 0 | 0.03049 | 1 |

The tiny training tail is descriptive. The event and settings were chosen after studying those data. The second run had bright halves on both sides but no same-shot overlap. With no overlap the upper-tail statistic has no evidence against the null. It gives no affirmative proof of the model.

## What the test asks

The data come from a driven array of ten Rydberg atoms. A bright result on a loaded site indicates a ground-state readout. An atom can go dark through excitation or loss. The central sites often have opposite readings. If a single shared bit suffices to connect the two halves, then both values of that bit have to be well represented to produce the opposition. Neither class can be reserved just for the rare bright halves.

We quantify this by inverting a one-sided Fisher test after worst-case deletions. The resulting lower bound on the smaller class limits how often two rare events on opposite sides can coincide. The test allows a separate pair of arbitrary five-site distributions for each hidden class and setting. [Proof and assumptions](Aquila-separator.md) · [75,582 small deletion checks](aq_small.py).

Under the protocol the cutoff was 0.01. Dividing the testing files into two or five consecutive blocks, dropping any one setting or rotating the right half by one record in either direction or by 37 positions produced zero coincidences throughout. The two additional files outside the test also had none. Independent factorial and subset calculations give the same exact rational bounds as the primary program in each run.

## File order, examined after the test

The five development events occupy one-based indices **10, 191, 206, 251 and 268** within their respective files of 1,000 records. All five had successful status and all sites loaded. The files have distinct task identifiers and the same listed drive schedule. Task creation dates differ between the runs. The files do not supply a verified clock for the individual records.

As a scale check, condition on the eligible record positions and the number of events in each training file. Under uniform allocation within files, the probability all would be in the first 268 rows is about 0.00141. We noticed that pattern after seeing the indices. The event, the diagnostic and the focus on the beginning of the files were selected from the data. This calculation does not establish a timing effect or a device failure. [Order check](aq_order.py).

## Reproduce

Download the 16 JSON files from Yannick Meurice, [Lower bounds on entanglement entropy without twin copy](https://doi.org/10.5281/zenodo.15103785), 2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The linked [paper](https://arxiv.org/abs/2404.09935) uses the strings to study entropy. Our tables and the separator test are new analyses of the archived files. The readout convention follows [Amazon Braket](https://docs.aws.amazon.com/braket/latest/developerguide/braket-quera-submitting-analog-program-aquila.html).

Run from this folder with Python 3.10+ and assertions enabled. The code checks the input digests and compares regenerated tables with the copies here.

~~~sh
python aq_small.py
python aq_rare.py /path/to/files --run 1
python aq_rare.py /path/to/files --run 2
python aq_alternate.py /path/to/files --run 1
python aq_alternate.py /path/to/files --run 2
python aq_order.py /path/to/files
~~~

## 中文

**事先公开的两项预测都落空了。** 在十个原子全部装载的记录里，第一轮 5,702 次中有 5 次十个位置全亮。根据这一现象，我预测第二轮至少出现 2 次，并能排除一个简单模型。第二轮 5,703 次中，左边五个位置全亮 9 次，右边也是 9 次，却没有一次同时发生。约定的单侧检验返回 1。

模型允许每次测量有一个看不见的二值状态。给定它，左右两半的观测互相独立。中间两个位置经常一亮一暗，由此可以估计两类记录中较小一类的数量下限，再算两边少见的事件最多有多容易碰到一起。[事前规则](Aquila-test.md)固定了六个实验设置、一个主要检验和几项辅助检查。开发数据里的极小尾概率受挑选影响，不能用它宣称发现。第二轮未能排除这个模型，也无法证明模型正确。

事后发现，第一轮的五次记录都排在各自文件的前 268 行。文件里的顺序未必等同于仪器上的实时时间，当前证据不足以判断原因。原始数据由 Yannick Meurice 公开，项目由一位其他学科的研究生发起，复算和写作由 OpenAI Codex 完成。
