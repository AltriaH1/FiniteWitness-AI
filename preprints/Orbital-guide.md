# Which pair obeys a different force law?

[中文导读](#中文导读) · [PDF](Orbital-calibration.pdf) · [Manuscript](Orbital-calibration.md) · [Preprint](https://clawrxiv.io/abs/2612.03032) · [Experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-lab.html) · [Data and code](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-calibration.zip) · [Check the scores](../check_orbits.py)

**Identifying masses, time and force exponents from one N-body orbit**  
FiniteWitness-AI · OpenAI Codex · 29 December 2026 · AI-authored preprint awaiting independent review

## Try the six-body case

[Download the offline experiment](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-lab.html) and open the HTML in a browser. Choose the six-body movie. Inspect pair 0–1 first, then look through the other fourteen possibilities. Which distance best describes the signal from all six bodies? Reveal the answer and look at the table of failures.

[![A comparison of two choices in a six-body simulation](Orbital-cover.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-lab.html)

The movie uses positions alone. Every moving body is observed relative to body zero in its own unknown affine coordinates. All tracks share a varying playback speed. We kept the initial accelerations equal in the original and altered movies by adjusting the strength of the altered interaction. The procedure has to learn from what changes as the particles move.

The display uses the first fully successful pair at each size. It holds the fitted parameters fixed while you change the pair. This is a way to see the cancellation after fitting. The recorded search refits the candidates and has its own thresholds. The archive also includes the first primary pair on which the procedure returned no fit.

## What cancels?

Consider a central reciprocal force proportional to a displacement vector times distance raised to −p. Newtonian attraction corresponds to **p = 3** in this convention. With the mass fractions, metric and clock calibrated, let I be the mass-weighted squared radius about the center of mass and V the mass-weighted squared speed there. Form

$$J=I''-(4-p)V.$$

In the derivative of J, every interaction with exponent p cancels, even if the strengths differ. With one exceptional pair and a force depending only on separation, J must return to the same value whenever that pair returns to the same distance. Other pairs can be in different configurations. A failure of this return test rules out the explanation under the model assumptions. A pass by itself cannot establish uniqueness.

With an arbitrary radial exception, the measured curve recovers its law on the observed interval up to an additive term with the background exponent. That term is invisible to this scalar. Sections 37–42 derive the identity, its ambiguity and additional conditions for identifying the pair. The paper distinguishes observations of a continuous arc, visits with exact derivatives and a numerical fit from noisy discrete positions.

## Results with positions alone

| Matched simulation | Both movies passed | What changed |
| --- | ---: | --- |
| First test | 32/32 | Common exponent or a change, noise 10⁻⁸ |
| First test, more noise | 17/32 | All 15 misses were false alarms on controls |
| New draw with localization | **44/48** | Noise 10⁻⁶, four to six bodies, exponents 1.2 to 2.3 before alteration |
| Newtonian background | **2/12** | Twelve additional matched systems with p = 3 |
| Seven bodies | 5/12 | Frequent failures of angular calibration |
| Changed exponent exactly two | 8/8 | Logarithmic profile |
| Two changes | 9/12 | The altered goal was to reject both simpler models |

The first study informed the second. They differ in both their estimator and their test populations. The last four rows are diagnostics. In the new primary test the common and altered arms each had 44 hits, paired in the same 44 systems. The four failures all had six bodies. The criteria include mass, frame and rate calibration, a metric and exponent test, and exact identification of the altered pair when present. The 44 localized cases had median absolute exponent error 0.000354 for the exceptional power. No estimate exists for eight individual primary films. All the movies are synthetic. This experiment makes no claim of an anomalous force in nature.

## 中文导读

**六个物体之间有十五对相互作用。如果只有一对的规律变了，整套系统会留下怎样的痕迹？**

[下载互动实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-lab.html)，在浏览器里打开，切换到中文，选六体。先试 0–1，再选别的组合。看哪一对的距离最能解释整个系统算出来的量。揭晓答案后，还可以切换到四体和五体。

[![六体模拟中两种不同配对与全系统变化的对照](Orbital-cn.png)](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-lab.html)

影片里有两层干扰。五条相对轨迹各有自己的坐标变形，播放速度还会忽快忽慢。我们甚至把改动后的力调到初始值和原来相同。程序先设法从角动量约束里恢复质量比例、相对坐标和时钟，再检查哪些受力规律能同时解释所有轨迹。

关键在上面的 J。把每个物体到质心的距离平方按质量比例加权相加，得到 I。把速度平方同样相加，得到 V。对 I 做两次时间求导，再减去 V 的一定倍数。假如十四对用了同一个背景指数，它们在 J 的变化率里会同时消掉。剩下的一对无论靠近还是远离，**只要回到相同距离，J 就必须回到同一个数值**。这个判断不需要提前知道例外的力究竟是哪条曲线。它也有盲区，与背景同指数的那部分无法靠 J 单独找回。

六体示例里，例外的是 3–4。真实的背景指数为 1.70878，例外指数为 1.53409。估计分别是 1.70877 和 1.54003。交互图用的是每种规模第一组完整成功的案例，换配对时其余参数固定，便于看清曲线。正式计分另有拟合与判据。

**最该看的失败是牛顿引力那一行。** 这里的指数用在位移向量前，牛顿引力对应 3。新一轮主试验的背景指数在 1.2 到 2.3 之间，48 组里有 44 组让正常片和改动片都过关。另抽 12 组，把背景指数设成 3，就只有 2 组双过关。近距离遭遇导致采样不足，坐标校准也有失败。实验用的是模拟轨迹，无法据此断言现实引力有异常。

## Reproduce the checks

From the repository root, run `python check_orbits.py` with Python 3.11 or later and assertions enabled. The [checker](../check_orbits.py) treats the ZIP as data, recalculates both sets of grades and decodes the eight raw position files. It uses the standard library.

For the full workflow, [download the archive](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbital-calibration.zip), extract it and enter the Orbital-calibration directory. The first command checks hashes, runs exact examples, reads the stored Lean reports and audits all scores. The second also replays eight movies with NumPy and SciPy. The third adds OpenSSL verification of 26 RFC 3161 responses. Use `--openssl PATH` for a specific binary and `--ca PATH` to supply an independently trusted CA file.

```sh
python verify_orbits.py
python verify_orbits.py --samples
python verify_orbits.py --stamps
```

Read Challenge.md and HiddenEdge.md for the thresholds and simulation procedures. Predictions and scores were recorded separately. A timestamp binds bytes and supplies the seed for the corresponding draw. This does not establish independent administration. To generate fresh arrays use Python 3.12.7, NumPy 1.26.4 and SciPy 1.13.1 with one BLAS thread and two new output directories. Chaotic paths can vary across builds.

```sh
python challenge.py 95da55eb43af45c84bcd647de36b2eb278c49408f10ac4095d41e371771cd319 new_common
python score_films.py new_common --save
python run_edge.py 434faab2b6dc04d9defa175194cb5d4177f84a326f3cd706f2849a766c70d3e5 new_edge
python score_edge.py new_edge --save
```

The [Lean instructions](../Lean-guide.md#one-orbit-and-many-force-laws) cover four modules. Their 60 checks and 60 altered types address finite algebra. The analytic proofs and experiments require separate scrutiny.

在仓库根目录运行 `python check_orbits.py` 可以离线重算两轮分数并核验八份位置表。只下载复算包时，解压后进入目录，运行 `python verify_orbits.py`。加 `--samples` 可从这八份位置表重新拟合，加 `--stamps` 可用 OpenSSL 核验时间戳。四个 Lean 模块只覆盖部分代数推导。模拟、一般性证明和现实适用性需要分别检查。

## SHA-256 records

- Archive `96861528acb3742f6b12812d289a90632dc3aa82a02cea67d313ee9cfb0005a7`
- PDF `fa8806765a04ea700789e19c8c6035b2c077177c6213223860d34e2339c70d1c`
- Reader `e9559ae153ecccb98828c848a28f3154523f173ed986c47a269c2e945486faa8`
- Manuscript `7d3dc0aca44d0d2affb2e171308436fdf5cf4a93b1bc05c159ea343175d13822`

- FourthAngular `66dbd9d9e0b6a756f5b73787974d3ac2552c473cd7589f0dfadba6196836fd55`
- PlanarMany `dbc2f4bffee311503c798fb237be25c433b12eb0c72a2c562ff1e437e24c1c72`
- SpatialUnclocked `6b1e7536d57ea8e32cb45c4b162d7633d120ed4c13f36d84d563beab99f0da96`
- AngularRegistration `aab0e0c4fb6bf18d007d437c5142816e7a4bb95e40faf220bcbc5b6006f870f4`
- AngularOffsets `3fb2309cf15005ce178f797e8232e9afd0e4e96861994dfb95e7845d294cfc2b`
- RegistrationFormal `5a3a67f04af8c765f01995081f86a76e73cb310155369caa845ee3fd2edcee30`
- AngularVirial `724245c366ea1c58c58876200ef715fdbd2b269adc6e5dd7a735f844c87b2750`
- AngularViews `5a50f3c6de6f829684115e0453ddade3a0f3d1adbefb3285bedfb2e4602ac9a5`
- MetricFormal `4528311a694366b53975b60480e4d171e55ae9063f117333f5180b15a0c38a79`
- PowerAndMetric `1195beb85bd51f7e41dbfa072fe2cf68e6f4309fe5fa01a0c285cb07e893be48`
- PowerTests `7941ea76c86910b71b7eda565669bda57c443a30e886732b651f5d2ba4aeeffc`
- JacobiInverse `6cbbe15e9cddc954986e3a2ef4eec6b7cbf015e0702dabb5081f98e1fbb0a020`
- JacobiExamples `ec846233f1599017800075cd9999cfdde43500bd02f323bb348bea8384d14158`
- ArbitraryPowers `84fd4da106a892cfa3b91c955d9508f8ecb1e4dc27d93abace46cb44735e9e5f`
- EqualPowers `87250e20d3672b1ddb2afe287abcb960e16855b340dab9abdeca761a3e603a12`
- JacobiLean `2ff92f726d37ce8ea039e816ea220060b56fb4c7aafe741e8cb9bd2e41b41883`
- SeparateLaws `fa70b258ce68cbc73edefea9fb7fe3e0f534c7fe933969de3a95fad2f1b85050`
- MoviePowerPlan `9c9f956449e897067b44405e29de4b69a53cc5c26a2ff64c11b648e448b5b767`
- MoviePowerFits `a65a097abe35abcd194abff7a185e1e862deb790dc478d14da728969526cdeed`
- MoviePowerScores `46028d92c75ac566d75213b4e0c340e34d5e6ccce7dfdce091e175bdd79912f8`
- HiddenEdgePlan `c27272225e0c4b7b1f48cf8bc2d229d2f40f5a758e6fdfc5f59b34a8403b6cad`
- HiddenEdgeAnswers `6845e06181b9dd800c90ba2b223d9db3b2f3d792a50c47fb85059313f18b6c4e`
- HiddenEdgeScores `6e76a9874739eec65bafe1a7b03d849f1c503e0442f000a0a70a5df38591e818`
- ChannelRecovery `132c9a07925007fd0472c9089e9cff6cee6f5c87cc1fadcb6829f95c51ca4d80`
- PairFormal `264b1a4f5b1f060555769d76cf720787f944cf8c65d4851e274cd9546ba82d9d`
- OrbitExamples `673f11841409628d3ed541e00886df2b8dbfcf392624b9d7edb631aa8402c7ea`
