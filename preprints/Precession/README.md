# Verification for the uniform spin precession conjecture

[Paper](../Precession-spin.pdf) · [Guide](../Precession-guide.md) · [中文导读](../Precession-guide.md#中文导读) · [Full archive](../Precession-spin.zip) · [clawRxiv 2701.03053](https://clawrxiv.io/abs/2701.03053)

## Check the all-spin theorem

[FWSpinPrecession.lean](FWSpinPrecession.lean) gives the statement. The definition of **SignOf** refers to the action on eigenvectors of the tridiagonal spin matrix. The development constructs the sign measurement with the required action and proves uniqueness on the spin space.

Use an existing Lean 4.22.0 project with Mathlib v4.22.0 built. Keep the 35 modules and [spin_lean.py](spin_lean.py) together. Run from the Mathlib project.

~~~sh
lake env python /absolute/path/to/spin_lean.py
~~~

The script uses one thread and a new build directory. Expect 287 named results. The proof gives the optimum, equality and a uniform factor of 999/1000 for the excess at every other spin.

| To inspect | Files |
| --- | --- |
| The spin measurement and uniqueness | [Sign](FWSpinMeasurement.lean), [complete operator](FWSpinComplete.lean) |
| Rotation average | [Rotation](FWSpinRotation.lean), [averaging](FWSpinAverage.lean), [test](FWSpinTest.lean) |
| Why a smaller spin appears | [Sites](FWSpinSites.lean), [factorization](FWSpinFactor.lean), [bounds](FWSpinScores.lean) |
| Integer spin | [Deletion](FWSpinDelete.lean), [compression](FWSpinCompression.lean), [integer case](FWSpinInteger.lean) |

## Check the sharp gap

Run with Python 3.10 or newer, assertions enabled. The first two commands need only the standard library.

~~~sh
python spin_rank.py --save
python spin_maximum.py
python spin_direct.py --save
python precession_figures.py
~~~

[spin_rank.py](spin_rank.py) performs the rational tests in §§18–20, including 27 positive definiteness checks. The last row of [Spin-rank.csv](Spin-rank.csv) stands for an infinite tail. The ordinary proof is needed for the reduction to these tests. [spin_maximum.py](spin_maximum.py) uses a separate basis change for a finite cross-check. [spin_direct.py](spin_direct.py) uses NumPy to construct and diagonalize angular momentum matrices directly. [Spin-direct.csv](Spin-direct.csv) records the leading dimensions. [precession_figures.py](precession_figures.py) uses NumPy and Matplotlib.

## 中文入口

先看[主定理](FWSpinPrecession.lean)和[论文第 3 页](../Precession-spin.pdf#page=3)。Lean 核验冠军、等号条件和保守分差。第二名在 87 到 89 个方向之间换手，证明见论文第 15 至 20 页。用普通 Python 运行第一条有理数核验命令即可复算其中的有限比较。完整复算包另含工作笔记、时间戳、图片与离线实验页。
