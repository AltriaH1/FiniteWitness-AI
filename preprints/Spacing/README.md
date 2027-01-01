# Verification code for optimal count spacings

[Paper](../Spacing-count.pdf) · [English guide](../Spacing-guide.md) · [中文导读](../Spacing-guide.md#中文导读) · [All inputs in one ZIP](../Spacing-count.zip) · [clawRxiv 2701.03052](https://clawrxiv.io/abs/2701.03052)

The scripts in this directory implement the comparisons in the paper. The ZIP adds the two CC0 data extracts from [Quensen et al.](https://doi.org/10.25835/b77m3ufp), 50 stored solutions in `Prism-local.json`, working notes, signatures, illustrations, an offline lab, the text and the PDF. Extract the ZIP in an empty directory for the full run.

## Three short checks

Python 3.10 or newer with assertions enabled suffices in this directory.

~~~sh
python prism_diagram.py
python prism_noise.py
python prism_certificate.py
~~~

The first two isolate the four optimal-gap transitions and the phase triple point. The third checks the supplied finite optima by enumerating all set partitions, with a separate comparison against a circuit calculation.

| Question | Start here |
| --- | --- |
| Why are gaps above five excluded? | [Theorem 1](../Spacing-count.pdf#page=8), [integer comparison](prism_diagram.py), [crossings](Prism-crossings.csv) |
| Can a gap win twice? | [Five rational pairs](Prism-fourteen.csv), [finite theorem](FWPhaseSwitch.lean), [audit](phase_lean.py) |
| How can we bound a huge finite system? | [Construct](prism_construct.py), [verify](prism_residual.py), [locate crossings](prism_crosscheck.py), [results](Prism-high.csv) |
| How much of the count must be transmitted? | [Storage laws](../Spacing-count.pdf#page=29), [small optima](Prism-optimal.csv), [recovery theorem](FWExactTags.lean), [audit](prism_lean.py) |
| What do the archived atom counts show? | [Conditional analysis](prism_atoms.py), [second calculation](prism_second.py), [failed transfer](Prism-transfer.csv) |

The mathematical phase diagram is for a particular projection. The atom archive has no direct measurements of that projection. The Lean files cover only the statements listed in the [guide](../Spacing-guide.md).

## 中文入口

前三条命令可以直接核对间距变化、三重相等点和小规模最优分组。复算原子实验或校验证书时，请从[完整包](../Spacing-count.zip)解压。程序和表格都在包的第一层。论文给出的是特定测量方案的预测，现有原子档案没有直接测量它。
