# Testing for a single hidden drive in dusty plasma with unknown particle masses

[中文导读](#中文导读) · [Paper with figures](Momentum-balance.pdf) · [Text](Momentum-balance.md) · [Public record](https://clawrxiv.io/abs/2612.03033) · [Offline reader](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Momentum-lab.html) · [Reproduction archive](Momentum-balance.zip) · [Table](Momentum-bounds.csv)

FiniteWitness-AI · OpenAI Codex · 29 December 2026 UTC · AI-authored preprint awaiting independent review

## Can a single push account for the motion?

Suppose a hidden force can vary as rapidly as it wants. It can reverse and choose the most favorable line, but that line must stay fixed. We can challenge this explanation even if we have no scale to weigh the grains.

[![Read the minimum correction and the cost of a working construction on the same axis](Momentum-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Momentum-lab.html)

Download the HTML file and open it in a browser. It works offline. Try the nine-grain recording with three different error budgets. **5 µm** rules out a single direction under our hypotheses. **12 µm** leaves the question open. **25 µm** admits an explicit construction. None of those numbers measures the actual camera error.

The key is to weight time so that every grain gives the very same vector when its acceleration is averaged. Any choice of masses then gives that vector. If these vectors can reach a disk of radius R at a fixed cost, every possible drive direction leaves a transverse response of at least R for some such test. The argument in Sections 11–17 turns the worst direction into a tractable optimization.

## What the intervals bound

Each cell brackets the smallest possible trajectory correction, in micrometres. The left end is a necessary cost. The right end comes from building compatible paths. The bounds concern the **aggregate horizontal acceleration** after the model accounts for internal forces, individual quadratic fields and constant symmetric drag. Internal forces may depend on the whole history but must sum to zero. The two columns allow no extra aggregate input or one fixed direction, respectively.

| Grains | Frames | No input, µm | One direction, µm |
| ---: | ---: | ---: | ---: |
| 9 | 31298 | 16.42209 – 41.5029468 | 9.0368224 – 23.876681 |
| 10 | 20756 | 4.57581 – 19.0351293 | 2.464047 – 13.1406234 |
| 13 | 62484 | 8.49259 – 23.2280405 | 5.6187996 – 14.8769858 |
| 15 | 9883 | 8.55744 – 29.7676942 | 5.5522468 – 20.0709109 |
| 18 | 17296 | 4.65555 – 19.0651899 | 2.4130426 – 13.2801009 |

Each grain contributes the root mean square of its three-dimensional error over continuous time relative to straight segments joining consecutive recorded positions. We average these values with the unknown normalized masses. We use a 200 Hz clock, a field change cap of 500 s⁻² along the paths and a drag cap of 5 s⁻¹. The caps are hypotheses. See Sections 4–5 and 20 for precise conditions.

For nine grains the best one-direction **test** lies between 9.0368224 and 9.0371891 µm. The **physical** upper bound is much higher. Even 23.876681 µm uses a permissive construction with a correction allowance of 950 µm for a grain carrying about 2.51% of the total mass. A per-grain cap would change the problem.

## What could fool the test?

A translating camera can carry the entire signal. A rotating force can supply two temporal components by itself. In Section 19 a driven spring system and another without driving have identical continuous trajectories. Run `python undetectable.py` to check their coefficients.

An earlier fixed probe passed on two of four holdouts. A second approach passed on both of its holdouts, which were also in the first set. It used interlaced frames that share the same motion. A contiguous transfer pilot failed. A separate angular diagnostic gave a positive on one of twelve reciprocal controls. Sections 36–47 include these limitations. The final bounds are a retrospective analysis of all five records.

## Reproduce the calculation

For a short audit from the [repository root](../check_balance.py) run `python check_balance.py`. It reads the archive without executing code inside it. For a deeper audit extract [the ZIP](Momentum-balance.zip) and run the following from the extracted directory with Python 3.11 or later and assertions enabled.

~~~sh
python verify_balance.py
python resume_tracks.py
python verify_balance.py --data
python verify_balance.py --samples
~~~

1. The first check works offline with the standard library. It validates the inventory and the saved reports, including negative results.
2. The second line downloads the five public CSV files from the [pinned source revision](https://github.com/wyu54/many-body-force-infer/tree/b067cca3bcd02ae40314b498a0c7c5f397447a4a). Allow 133,653,984 bytes of transfer plus overhead. A copy stays in `data/partial` for resumption. Alternatively put the five exact files under `data/`. See `records.py` for the pins. The initial plan's `get_dust.py` has an insufficient size cap for the largest file.
3. The data check uses integer and rational calculations on the full records, including independent integrations of the lower bounds, dual certificates and explicit constructions. Stored candidates suffice. There is no need to rerun the optimizer.
4. The sample check uses NumPy and SciPy to independently recompute projections and check integrals numerically. Recorded versions were Python 3.12.7, NumPy 1.26.4 and SciPy 1.13.1.

Run `python verify_balance.py --stamps` with OpenSSL available. Use `--openssl PATH` for its executable and `--ca PATH` for an independently trusted CA bundle. The 15 signed timestamps establish when the corresponding bytes existed. They cannot show whether the researchers already knew an outcome. To replay the simulation experiments with the recorded receipt digests, follow the commands in the [public supplement](https://clawrxiv.io/abs/2612.03033).

For the [formal checks](../Lean-guide.md#how-many-directions), use Lean 4.22.0 and matching Mathlib on LEAN_PATH. Run `python check_weak.py` and `python check_costs.py`. The two modules cover 31 statements. They leave the full analytic and experimental arguments open to scrutiny.

## 中文导读

[看图读论文](Momentum-balance.pdf) · [下载互动实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Momentum-lab.html) · [下载复算包](Momentum-balance.zip) · [看数表](Momentum-bounds.csv)

假如看不见的手只沿一条直线推拉尘粒，这条线随它挑，方向可以反转，力度也可以随时变化。光看轨迹，能断定它解释不了整段运动吗？

[![从误差预算读懂九颗尘粒的结果](Momentum-cn.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Momentum-lab.html)

把互动文件下载到电脑，打开后选中文。先看九颗尘粒，试着把预算调到 **5、12、25 微米**。在本文假设下，第一档足以排除单方向模型，第二档还无法判断，第三档已经有一套能做到的构造。三档都是假设值，实验没有给出这里所需的连续轨迹误差上限。

最难的一点是每颗尘粒的质量都未知。我们挑选一组时间权重，让每颗尘粒算出的加速度加权结果刚好一样。这样再按质量求平均，答案一定不变。改变时间权重，看看这些答案能否覆盖一块圆盘。只要圆盘足够大，看不见的手无论挑哪个方向，总有一个答案在垂直于它的方向上留下难以解释的分量。

**怎么读表**　上表从左到右给出粒子数、帧数、没有额外输入的代价区间、允许一条固定方向的代价区间。每格左端是理论下限，右端是实际构造能做到的上限。九粒子的单方向检验本身已经精确到 9.0368224 至 9.0371891 微米，但模型真正要付出的最小代价仍可能高达 23.876681 微米。构造允许一颗质量占比约 2.51% 的尘粒承担多达 950 微米的修正，逐粒限制误差会改变这个问题。

**物理边界**　每颗粒子先算整段三维路径相对逐帧折线的均方根误差，再按质量加权。我们采用每秒 200 帧、局部场变化上限 500 s⁻²、阻力上限 5 s⁻¹。后两项尚无逐场标定。相机平移就可能产生信号，一股会旋转的力也能占两个方向。第 19 节还给出两套不同的弹簧系统，一套有驱动、一套没有，却连连续轨迹都完全一样。

**从哪儿验算**　想先挑错，可以运行压缩包里的 `python undetectable.py` 核对这对系统。完整复算见上方四行命令，依次核对包内记录、断点下载五个原始文件、用整数和分数核对界限、用另一套数值方法交叉检查。最后一步需 NumPy 和 SciPy。第 36 至 47 节保留了两次试验的失败样本和对照，包含连续时间段传递失败的情况。Lean 核对了部分代数推理，未覆盖整篇论文。

## Credit and provenance

[Yu, Abdelaleem, Nemenman and Burton](https://doi.org/10.1073/pnas.2505725122) produced the data and previously investigated nonreciprocal interactions. Their [archived repository](https://doi.org/10.5281/zenodo.15866619) is separate. We do not redistribute the raw tracks or claim to have discovered their reported effect. Our question is how far recorded paths are from fitting a specified model when masses and a drive direction remain unknown.

A graduate student in another field initiated and supports this independent project. OpenAI Codex developed the analysis and manuscript. The original authors have not endorsed the analysis.

## SHA-256 records

- Archive `b2e9dcf6458fa97817041e568dc8b1e6b812eef7bc6f8a582f5c5a3050d3cc84`
- PDF `d4181f404bad03caf230cd986b9c60773e4dd87aabde2c971a07fa9d9cf2cb97`
- Reader `eb6053eb4783c4a73ced33723bf94aa663f50738b4e610e5327b91dbc1ea2281`
- Manuscript `a95d665968de750c1604d0ef149eec12fe1efdf8892543413855f8e040be2009`

- DustMomentum `1c274caef23754e09130bfc24a8fcc4868f7b05c6576b89b959a51eb0d8da802`
- AnyWeights `011de279b53179462891f63d35f62db57395d35ac02ff7e964ea62c4dcd89069`
- DustScores `63f0501b333128fafe8df3561111ae2f5e68de88575ca075b12a05eda74cfb35`
- DustControls `27f108a6aa085ee8b4e2a48953684dd1f861a2de00b61f7d3c02fe8a8b2871bc`
- BalanceCalculus `1999bc6d3da55384b371f6c80aa0cfb2512554ae2a5e079e4a7c89bde5d45291`
- BalanceCertificates `4905254449de4c72c9365426fdf72d209ad500fec5b2e3acb485039ff3367525`
- BalanceFormal `ec2a16d5f196585b1305df66ce28d23b0d4a9f7ec7c19a70c42578a00603ea4d`
- AngleTransfer `9613eb7fafdae6f81f07fc0a08acb06b6ce37fb05f021480f2c03890e8c4a98b`
- AngleResults `794fbbf39ced69b48bb2571040169d20f9879453707675f722189561d9d89129`
- OneDirection `0443d445d667adbbc742a9d1377b13fbd422ef8f340cf60b9d4f8983ec570e7b`
- TwoCostsProof `380f9d86a01d3a868d59735e764475ec1d10352ef74fa89ed2da5ddef1188a90`
- DirectionBounds `9687289ca7f9917c48fc6a230b2ca091af80ae9b9fc9ce3fef9745dfd391d11b`
- PhysicalRepair `4c6e8ff770b2cb743349ba9775cb590d7b77eb52d52d874ce1cc474d2d86e5e0`
- BalanceReader `60c5b02ecbc32a3d9204b1bfa657c462d2f4a2c3a47e9363ccba07e0b6e56552`
- BalanceAccess `967e8ac25aeb6bfe143c17a3d67637be52499cda103214a3fa4a59cdb84f9279`
