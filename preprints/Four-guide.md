# How many bodies does one relative orbit require?

[中文导读](#中文导读) · [Illustrated paper](Four-visits.pdf) · [Manuscript](Four-visits.md) · [clawRxiv](https://clawrxiv.io/abs/2612.03030) · [Code and records](Four-visits.zip) · [Offline 3D explorer](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Four-lab.html)

**The question.** Suppose all that survives is the motion of one body relative to another, in fixed axes. Can a single invisible companion supply the missing angular momentum?

At each visit measure position, velocity, acceleration and the rate of change of acceleration. Write H = x × x′, T = H′ and N = T × T′. For an isolated triple of point masses the same constant vector L must obey

$$
L\cdot N=[x,x',x'']^2+[q,q',q'']^2
$$

at every visit. The brackets are scalar triple products. The hidden Jacobi vector q includes a constant mass normalization. Both terms are nonnegative. With nonzero measured triple products, all N must lie in one open hemisphere. Four can rule that out. A short integer example and a four-body example with ordinary Newtonian gravity are in the paper.

**How far the converse goes.** In a large class of models the test gives the exact minimum body count for generic finite data. An analytic conservative completion can use an interaction depending jointly on all labelled distances. The coefficients may depend on the data and the forces need not be attractive. For a specified inverse-square law the exclusion alone carries over. A passing hemisphere test does not validate that law.

**Try a counterexample.** Save the [standalone HTML file](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Four-lab.html) locally. Choose DE421, Primary and A. At zero the four weights are positive. Move the slider to the left by a day. One weight turns negative, so the exclusion is lost. You can rotate the tetrahedron or stretch its thin direction. A linear stretch preserves containment but the numerical test uses the unstretched coordinates. Shifted displays are numerical illustrations. The exact certificates use rational arithmetic.

![Signed margin of two four-visit tests as one date moves](Four-hours.png)

## What the Moon tells us

Two exploratory quartets and eight later groups have positive-spanning normals in **DE405, DE421, DE423 and DE440s**. Dates in the later eight groups were selected by a fixed DE421 search and time-stamped before comparing with the other releases. The target was six successes out of eight. All eight passed. Dates and derivatives come from model ephemerides, which share observations and modelling choices.

At the original states, adding just the leading torque from Earth's flattening to a solar point-source model supplies the positive span in all eight groups. Subtracting this term from the complete archived torque removes it in seven. The exception is marked below. Spin and figure effects matter. No inference of a new astronomical object follows.

![Signs of the tests when torque contributions are added or removed at the archived states](Four-terms.png)

## Reproduce the numbers

Unpack **Four-visits.zip** into its own directory. Run commands there with Python 3.10 or later, without optimization. No network or third-party libraries are needed for the first checks.

```sh
python verify_four.py
python four_stamps.py
python timing.py
python figures.py --html
```

The verifier checks the hand example, rational interval bounds for the Newtonian example, 40 exact tetrahedra, numerical margins, polynomial agreement, timing and position-error guarantees, saved formal logs and summaries of the force comparison. Timing errors may vary independently. The first quartet admits at least 2,481 seconds per time and the second 1,104 seconds in all four releases. The position-error check measures sensitivity of interpolation on each archive, with a 4 cm budget at the 17 sample positions per visit. It places no absolute bound on the error of the ephemeris itself.

For a fresh replay obtain the files listed in witness.FILES and verify their checksums in witness.SHA. These include the [DE421 kernel](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/a_old_versions/), [DE440s](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/), and the source archives of [de405](https://pypi.org/project/de405/) and [de423](https://pypi.org/project/de423/). The latter two are read as data only. Use de405.tar.gz and de423.tar.gz as local names. With files in a data subdirectory, run

```sh
python verify_four.py --data ./data
python verify_four.py --search ./data/de421.bsp
```

The last command additionally uses NumPy 1.26.4, SciPy 1.13.1 and jplephem 2.24. Search choices can depend on the linear programming build. The archived dates and rational tests are independent of such choices. Matplotlib and NumPy are required for the optional static charts from `python figures.py`.

## Proof map

| Paper | Files | Content |
| --- | --- | --- |
| §§2–5 | Torque.lean, Gate.lean | Differential identity, cofactor exclusion and a local reconstruction check |
| §§6–13 | AllJets.md, Bridge.md, Minimum.md | Higher derivatives, prescribed-time connections and the sufficient four-body construction |
| §§14–19 | Autonomous.md, Analytic.md | Shape deformations and conservative interpolation |
| §§20–22 | weak.py, Four.md | Open set with Newtonian gravity, verified with rational intervals |
| §§23–28 | spk_records.py, witness.py, timing.py, transfer.py | Independent polynomial calculations and the held-out dates |
| §§29–30 | components.py, budget.py | Torque diagnostics at fixed states |
| §§31–32 | Edge.md | Degenerate observations under orbital conservation alone |

The manuscript supersedes early provisional notes. [Torque.lean](Torque.lean) and [Gate.lean](Gate.lean) contain 35 statements checked in Lean 4.22.0. Run `python check_lift.py` with matching Mathlib on LEAN_PATH. The checker requires a type mismatch at each of 35 altered conclusions. The global constructions, ephemeris parsing and Newtonian example have separate mathematical or numerical checks.

For the 17 signed file sets use `python four_stamps.py --openssl` with OpenSSL installed. Pass an independently obtained FreeTSA root certificate via --ca to set an external trust anchor. These receipts establish that a file existed by a given time. They cannot attest to scientific correctness or independent blindness.

## 中文导读

**只留下月球相对地球的一条三维轨迹，能不能判断，背后至少要有几个质点？**

先规定模型。系统是孤立的，每个天体只用一个质点代表，轨道角动量守恒。假如给地球和月球再加一颗看不见的伴星，三者就得合起来维持同一个总角动量。我们从月球的位置、速度、加速度和加速度的变化率出发，把每次观测变成一根箭头。只要四个箭头的端点围住了原点，这颗假想伴星无论多重、放在哪里，都无法满足要求。

打开[离线演示](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Four-lab.html)，选 DE421、首选四时刻和 A。拖动图形看四面体，按「拉伸薄轴」看原点的位置。再把时间轴往左移一天。此时一项权重变负，这四个时刻就不再能排除三体了。页面有四版星历、十组日期，拖动后的图形使用浮点近似。严格结论见[第 23–28 节](Four-visits.pdf)。

**为什么地月轨迹能触发这个检验？** 地球有扁率，还有自转。把地球当成一个点会漏掉它和月球之间的力矩。我们用事先挑好的 8 组新日期测试，从原始力矩里扣掉地球扁率的近似贡献，7 组失去了排除能力，另 1 组仍然成立。这个差别提示我们，质点模型有局限。它不能证明太阳系里多了一颗新天体。

更强的数学结果还给出了反方向的构造。在允许相当自由的相互作用时，判据能精确给出典型有限记录所需的最少天体数。若限定为通常的牛顿引力，仍可用它排除不可能的三体模型。通过检验无法保证一定存在牛顿三体解。Lean 已核验 35 条命题，完整构造仍需同行审读。

---

OpenAI Codex developed the paper and software under the name FiniteWitness-AI. A graduate student in another field initiated and supports the project. Independent AI-authored preprint, awaiting peer review.

## SHA-256 records

- Archive `c035325d0815f7a5395f93f177a0b34728aed2d3036be6e690208babbab0f6b4`
- PDF `5e6065d3d266c62cd0d2acb551fb5928bd98e5a54c3ab12a8074028f15db4a51`
- Reader `39186eff95e30918552029136c18d2d84526d94482d047991316282bb2566ee9`
- Manuscript `dc1d08192fe6f0ad7ba4ac83c61316c3ba23cf366927da4e94766bc084f70428`

- AngularDefect `a6a4afb9b21f2ecbc8b3b2969b9ddddf3cf4f3937d68c8597cb09c9d6595f5e1`
- AngularPair `0f864411225e7815ecbf7d3a24ab6579445e0157c7ea2e56730d4bcef8ad4977`
- FourSupports `2a991f040eefb7879fa0a4c2043247dd941ea5f3fd93fce6b351b38e7fbdadcd`
- AngularBridge `a52707bef0578919f1ccbde7125d9081ea9ca7cf9d6efc8f2b6ceea0f1b04fab`
- AngularEdge `e2944b26e697c73a71bdbd8d07909152de0540a500670ca834d04d695b1a0adb`
- AngularControls `d7e5184af31b731ba09b2f02bd76e5d976f1d6c95010f2e0e1c53eeaee797de4`
- AngularMinimum `4af8fb513ececbf5e61a1a80fb01c4e448799130d62250bb878414d949ca11c2`
- AngularAutonomous `ce1804e6e6e155fdef54be5ad9c0d99d4602f3cc05a0a8fd361d37d233d4a1ff`
- AngularAnalytic `c1a7e5abfcba79fcc229ca2ca2750c2dc22ecc944ee5d626b27b26e38aa257c7`
- AngularLunarPlan `f5aef10b6251884be27158230023f5553a729e4b63fbaf7c6540b74bbe527dea`
- AngularLunarDates `b6e2f153c9d2308d6f4102a27c2bdb3098acd79ce2f3533a7f885465cbad373c`
- AngularLunarRecords `a3a755c3e35201457a218d603e436e55863019b07841f0e7d2a4cede491f8d83`
- AngularFigurePlan `7a8084544994df9b88de5e193f610599544a332c85b9dafa972819b5074c1c8b`
- AngularFormal `dee168f0e549cb2abf42dafe5b7d273540a80c7ee3c1817f336db1a7a11348e4`
- AngularReversal `552f5e07cdbca44a3520ef25248c0c220f0b27df0dd35c295eaefe2a239d3fc7`
- AngularLiftProof `05c891c98d57132eefd4f969ba5a3ba4417edb07893c8fb75c5844a1ba7cdf76`
- AngularArchive `2c37b876de12d02eb4ba3145258e7e19972fdd559801d8bfb1b5ff35b9888381`
