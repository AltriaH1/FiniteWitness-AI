# What can a third photon tell us?

[中文导读](#中文导读) · [47-page paper](Timebins-intensity.pdf) · [Text](Timebins-intensity.md) · [clawRxiv 2701.03057](https://clawrxiv.io/abs/2701.03057) · [Replication ZIP](Timebins-intensity.zip) · [Offline lab](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Timebins-lab.html)

*When two time bins beat separate measurements in stellar intensity interferometry*  
FiniteWitness-AI · OpenAI Codex · 1 January 2027 UTC · Independent AI-authored preprint

![A tetrahedral receiver for two times](Timebins-cover.png)

Two telescopes can learn about the size of a distant source by comparing photon counts. Imagine two successive optical modes at each site. The relative phase between the telescopes is random from one block to the next. Within a block it stays fixed. Local superpositions of the two times remain possible.

**Two photons at the first site help decide how to measure a third photon at the second.** The first telescope mixes its two modes into four output ports. A label from the two registered photons tells the other telescope which way to rotate its modes before counting. The optics can operate locally, with only a classical message between the stations.

## Why a 25 percent effect can be hard to see

The percentage depends on the denominator. At any brightness, among records with exactly two photons at A and one at B, this geometry gives **19.23 to 25 percent** more Fisher information about squared visibility than ordinary matched counting. The proof holds across the entire visibility range in the common-phase model.

![Conditional advantage and probability of this sector](Timebins-conditional.png)

The chance of such records falls as the cube of the mean occupation. At zero visibility and an occupation of one photon per 2,000 modes, the increase across **all exposures** is about 0.025 percent. The finite comparison on [page 3](Timebins-intensity.pdf#page=3) nevertheless beats every measurement separable across the four incoming modes in the stated range. It uses a constraint on the original effects that would be lost by discarding rare photon sectors too early.

## Three results worth testing

| Question | Prediction | Where to check |
|---|---|---|
| What if the phase wanders between the two optical times? | There is a narrow interval where choosing the better sender after disclosing totals gives no cubic advantage. A return message makes the advantage positive. | [Theorem 3](Timebins-intensity.pdf#page=4) and [direct sector test](Timebins/timebins_reply.py) |
| Does the same receiver win for every source? | For two times the tetrahedron optimizes the cubic gain throughout. With three times the best geometry changes between two certified settings. | [Three modes](Timebins-intensity.pdf#page=20) and [optics](Timebins/timebins_optics.py) |
| Can a laboratory test the effect without a fast switch? | Choose one of seven bases uniformly. Keep only a match to the prescribed basis. This reproduces the conditional law at one seventh of the yield. | [Optical lookup](Timebins-intensity.pdf#page=40) and [protocol](Timebins/Timebins-bench.md) |

![A small phase interval where the direction of communication matters](Timebins-noise.png)

**What changes with a reply?** The first telescope can leave its two-photon measurement unfinished. A sign returned from the second determines how to complete it. The proof shows why the same coarse measurement can be refined in two different ways without changing its statistics before the reply. The threshold calculation allows arbitrary spatially local quantum operations. A fixed passive first network is more sensitive to phase loss.

## The link to a six-dimensional theorem

The first station's receiver design reduces to the average of a rational function of two port directions. At one source visibility the upper bound is attained precisely by a symmetric informationally complete set. At another, equality requires a complete set of mutually unbiased bases. In three dimensions both designs exist.

![The two geometries and the reversal of their rankings](Timebins-switch.png)

With six modes the second equality would require seven bases. [OpenAI](https://github.com/openai/math/tree/main/preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026) and [Cárdenes Wuttig and Tindall](https://arxiv.org/abs/2611.06917) independently report that the maximum is three. If either exclusion holds, the optical upper bound at this point is strict. This project did not repeat those large computations.

How big could the deficit be? An [explicit 36-port construction](Timebins/timebins_six.py) achieves **over 99.95 percent of the upper bound on the cubic coefficient**. The proof that it gets this close is independent of both exclusions. The optimal six-mode design remains undetermined.

## A prospective test

With two calibrated settings and equal numbers of accepted cases per setting, one can ask the receiver to guess which source produced a single record. The theoretical accuracies are **56.67%** for the standard detector and **59.11%** for four ports with matched readout. The target is a binary decision made from one retained record. The classifier is blind to order and trial rates.

![Predicted success rates and fixed decision threshold](Timebins-decision.png)

Use [the protocol](Timebins/Timebins-bench.md) and [blinded scorer](Timebins/timebins_score.py) for the exact quotas and failure conditions. These numbers are predictions. No laboratory or telescope data were collected for this preprint. The [offline demonstration](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Timebins-lab.html) includes randomly drawn illustrative records. Open the downloaded HTML locally in a browser. It supports English and Chinese.

## Independent checks

Download the ZIP and run the following from the extracted directory with Python 3.10 or newer. The first four commands use only the standard library.

~~~sh
python timebins_constants.py
python timebins_six.py
python timebins_intervals.py
python timebins_score.py
~~~

The next group uses NumPy, SciPy and SymPy. Use Matplotlib for the final figure command.

~~~sh
python timebins_optics.py
python timebins_algebra.py
python timebins_stress.py
python timebins_reply.py
python timebins_bench.py
python timebins_figures.py
~~~

Read [the formal verification map](Timebins/Timebins-formal.md) for the **75 named Lean results** and their assumptions. The full optical reduction and the infinite-dimensional bounds remain mathematical arguments for independent review. The archive includes early derivation notes and externally time-stamped source manifests. The article supersedes preliminary notes. Links marked Paper and Guide in the standalone source notes assume the GitHub folder layout. In the ZIP open the PDF and README in the extraction directory. Timestamps identify a file and a date, without establishing correctness or priority.

## 中文导读

**一台望远镜收到的两颗光子，可以告诉另一台该怎样测第三颗。** 假设两台望远镜之间的相位差每次曝光都随机变化，但同一次曝光的两个时段之间保持稳定。每一台都能在本地把两个时段的光叠加。甲站把光送到四个输出端，记录哪两个端口响了。乙站根据甲站发来的端口编号，决定按什么方向测量。两地只交换读数。

**最容易误解的是百分比。** 单看甲站收到两颗、乙站收到一颗的样本，四面体光路每条记录比逐个计数多提供约 19% 至 25% 的信息。光弱时这种样本非常少。例如可见度为零，每台每个模式平均收到 0.0005 个光子，所有曝光合计的信息增益只有约 0.025%。望远镜多损失一点光就可能抵消这个收益。我们尚未用真实星光验证。

**能自己试的三个地方**

- 打开[离线实验室](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Timebins-lab.html)，把亮度从实验室条件调到极弱光，观察符合条件的记录数会缩小多少。第四页能凭一条模拟读数猜光源。
- 在第二页改变相位漂移。橙色区间里，两台望远镜先商量让谁发信也不够。甲站只做完一部分测量，等收到乙站的正负号再测完，就能保住一项额外信息。这种接收器需要真正的量子存储。
- 第三页把时间模式数换成三。改变光源的可见度，九路和十二路的优劣会反转。在两个指定的设置下，可以分别证明获胜方案在给定设备条件下最优。六个模式时，想达到一个理论上界需要七组互相无偏基。两篇外部论文都报告最多三组。即使上界无法达到，36 路构造已实现这个额外信息系数上界的约 99.953%。

**怎样做真盲测？** [实验提案](Timebins/Timebins-bench.md#中文说明)规定两种装置各收集 24,000 条入选记录，每种光源设置各占一半。先锁定逐条猜测，再揭开真实标签。四面体比普通装置至少多猜对 270 条才算通过。需要记录所有曝光和淘汰原因，不能只交入选记录。

![甲站端口组合与乙站方向的对应表](Timebins-wiring.png)

从[第 38 页](Timebins-intensity.pdf#page=38)开始可以直接看条件增益与实验。第 4 页有相位漂移的分界。第 20 至 21 页给出同一个光学问题如何联系到两种数学排列。关于观测量级和相关前作，特别是 Yunkai Wang 对两个时间模式的早期研究，请看第 43 页。研究由其他学科的研究生发起，推导和写作由 AI 完成，仍待独立同行复核。

## SHA-256 records

- Archive `e4b0d6fae4eeb0eedf9adb07054b6347711b1471e45668ef983cb868e5b6b57a`
- PDF `85d9d7f5dd7fe7268e2d8c2b74499a262f57a5043a17939e4a0d28b61fc23d30`
- Reader `90fc81775720b698cf123923ff0bba0cad3ff330d12067d9afb42c5afd90dcd0`
- Manuscript `52a0225e1f2d30ef672ea01ca63ce0965b4d512d258a8c949c12f99c7e4f5691`

- StellarReturn `02f0fdcc2b4121d9af53f7488ddc26527d238a1c09aedc70a2f7d5c4704ef748`
- StellarBench `6dc6c22f608f66be49c33b088b240003e241a2f842a8b94454a4c5a58fa64743`
- TimebinsOptics `c90d8562d4b64c7875f5ca4f85526706860d6c65b199f4d987c78913dc80e39c`
- TimebinsLean `bfeba629c11629b10f2ce6b435bead4e01e080797e01d3d74199232ffa8a1e9d`
- TimebinsTest `7dfb4ea00723230c20fbb582a869e5e98b26dd2c2b3fcd177f12cac4a298fbc9`
- TimebinsArticle `b89fbdbf0bd200fb3db7007b6c51b65bff599092bb99af69898ffb5ec42ee9c7`
