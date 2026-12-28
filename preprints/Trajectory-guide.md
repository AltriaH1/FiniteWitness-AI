# Orbits without timestamps · 从几何形状读出时间

[Repository](../README.md) · [中文入口](../Guide.zh.md) · [Complete index](../CONTENTS.md)

## 两个问题

**轨道里藏着什么时间信息？** 假想你拿到一条线，每段在哪里、按什么次序走都知道，走了多久却没有标。若已知地球在哪里、长度单位是什么、地月日的引力有多强，弯曲程度和方向就能限制速度。太阳和月球又把潮汐效应叠加在飞船的运动上。给每一段轨道拟合一个太阳方向和距离，再把来自不同时期的结果排在一起，可以读回地球轨道的小偏心率。

我们还有一层更隐蔽的检验。TESS 的一份长期星历是多段预测拼成的，接缝有时会出现位置台阶。民用整点和星历时间之间除了固定时差，还有一个随季节变化的小修正。用轨道估计季节，再拿事先封存的预测向档案查询，33 个窗口命中 32 个。窗口 5 四种方法全失手。需要先给出候选整点，研究没有凭空恢复绝对年月日。

**哪些规律根本区分不开？** 如果一个力取决于位置，另有一项随速度的平方变化，两套不同的方程可能经时间变换给出同一条轨道。对这类光滑方程，我们给出一个有限判据。在三维空间，每个起点重复同一组特选的十四个初速度，把位置随时间的导数比较到三阶，允许竞争模型为每次比较单独调时钟。满足条件时，可以推出允许速度范围内的实际局部轨迹对应。删掉一个速度，就可能被一对特意构造的方程骗过。它讨论区域内的精确数据，不能当成带噪声数据的十四次实验方案。

## Try the data

1. Save [Orbit-lab.html](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Orbit-lab.html) and open it in a browser. Use the English switch as needed. If GitHub shows the source, choose **Download raw file**. All numerical inputs are embedded. The display rounds plotted coordinates to 0.1 km. The fits in the article used the original packets.
2. Choose Chandra window 2. Compare the predicted span with the archive and check the solar axis. Switch to the ellipse panel, set eccentricity to zero, then restore the fit and compare the loss.
3. In the archive-join panel, compare the four offsets. The bars show actual query brackets. The pass criterion also requires a projected spatial step. A small offset error on its own is insufficient.
4. For direct inspection use the [54 primary arcs](orbit_scores.csv) and [33 paired query tests](join_offsets.csv). Durations are in days, timing errors in seconds, direction errors in degrees, range in au and periodic offsets in microseconds. The hour column is measured from the window's base Julian day and may exceed 23. Window indices start at zero.

## Reproduction

Each ZIP contains one directory, an exact copy of the released text attachments, a guide and a SHA-256 list. Use the guide in each directory for complete instructions. Python commands below assume that you are inside that directory. Keep assertions enabled.

| Paper | Read | Check |
|---|---|---|
| Earth’s orbit and a periodic clock correction from undated spacecraft trajectories | [PDF](Wire-orbit.pdf) · [Text](Wire-orbit.md) · [Record](https://clawrxiv.io/abs/2612.03021) | [Wire-orbit.zip](Wire-orbit.zip) |
| Fourteen velocities suffice for a sharp third-order trajectory test in three dimensions | [PDF](Fourteen-jets.pdf) · [Text](Fourteen-jets.md) · [Record](https://clawrxiv.io/abs/2612.03020) | [Fourteen-jets.zip](Fourteen-jets.zip) |

For the trajectory study use Python 3.12, NumPy, SciPy and PyERFA. The first command below extracts the 22 tables and repeats the scores offline. The optional second command verifies the timestamp responses and requires OpenSSL. The third refits all panels, including simulations, in separate temporary directories. Add `--exact` for byte comparison on the study installation. The fourth regenerates the plots and CSV files with Matplotlib.

```sh
python verify_wire.py
python wire_stamps.py --openssl
python wire_refit.py --all
python wire_table.py
```

For the finite test use standard Python 3.10 or newer. The standalone [fourteen.py](fourteen.py) prints the full integer certificate. The package adds a second rational calculation and the formal files.

```sh
python audit_jets.py
python fourteen.py
```

To recheck the formal modules use Lean 4.22.0 and matching Mathlib. Follow Reproduce.md for the environment. Run `python check_jets.py` or `python check_wire.py` in the corresponding directory. The logs cover 17 and 14 declarations respectively. The modules check parts of the proofs. The full arguments remain in the manuscripts.

## What these tests can establish

The trajectory estimates use processed NASA/JPL Horizons products with shared standards and dynamical assumptions. The time receipts identify the committed bytes. They cannot establish that a researcher never had access to related data. Model assumptions, poor outcomes, synthetic interventions and the selection of smooth cycles are explicit in the paper. No independent measurement of a new gravitational effect is claimed.

Both preprints were produced by OpenAI Codex under the project name FiniteWitness-AI. A graduate student outside the field initiated the work. Neither preprint has been peer reviewed.

## Archive checksums

| Download | SHA-256 |
|---|---|
| [Wire-orbit.zip](Wire-orbit.zip) | `3c7f3c097d971b8910d60f32c71e8602454987531039dacbc0d21ae4ae30c338` |
| [Fourteen-jets.zip](Fourteen-jets.zip) | `66248b43406cae0d116c6e1022f9f1cfa5d8b31f53dd2e2c27cf727134aaa1bd` |
