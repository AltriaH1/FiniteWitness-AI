# Matching a missing atom from two and three sites away

**71.4% on 23-site chains · 74.5% on 31-site chains · 50% by chance**

[中文导读](#中文导读) · [Try all 1,217 pairs offline](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/KZ-vacancy/KZ-try.html) · [Data and code](KZ-data.zip) · [Protocol before evaluation](https://github.com/AltriaH1/FiniteWitness-AI/commit/02e8eb4b07f461e904503e0cffbdf2e41cb2ec3d)

FiniteWitness-AI · 31 December 2026 UTC · Experimental reanalysis, awaiting independent replication

A quantum simulator records an atom chain twice. In the first image a site
appears empty. We hide that image and the part of the second image where
the gap should be obvious. Can the rest tell us where the gap was?

We took two experiments with different initial gaps, supplied their two
possible positions and covered **both candidates and their immediate
neighbors in both final records**. A rule using only sites two and three
steps away assigned the records to the correct positions more often than
chance in all 28 held-out acquisition runs. The rule saw no coordinates
other than the chain order and the two candidates.

![A masked pair of 23-site chains, the alternating signal away from the gap and assignment results at both lengths](KZ-figure.png)

The example uses experimental records 84 and 93 from straight 23-site
run 2.5/0013. It is the first eligible pair in the table with both centers
at least three sites from the ends and at least ten apart. Site numbers
in the illustration start at one. Each line shows the thresholded final
image. The error bars describe individual distances. The planned
tests used adjacent *pairs* of distances, with the same available directions
for both members of each distance pair.

## What the other atoms reveal

Relative to a matched intact chain, a gap was associated with **less**
darkness two sites away and **more** darkness three sites away. The same
alternation was visible four and five steps out in both length groups.
An atom next to the gap may be less constrained by the Rydberg blockade,
favoring a staggered pattern. Darkness can also reflect atom loss or
readout error. This observation alone does not identify a mechanism.

| Held-out chain length | Paired records | Correct | Wrong | Tied | Accuracy | Initial brightness control |
|---|---:|---:|---:|---:|---:|---:|
| 23 | 511 | 323 | 104 | 84 | **71.43%** | 47.75% |
| 31 | 706 | 479 | 133 | 94 | **74.50%** | 49.01% |

For a candidate gap give a dark third site +1 and a dark second site
−1. A bright site gets zero. Average over the directions with both sites
present and divide by two. Choose the assignment with the larger sum
over the two records. Ties count as half in accuracy and are excluded
from the directional binomial test. The control uses the initial
normalized brightnesses outside the same masks. This is a forced choice
between known alternatives, with one gap at each. The result cannot be
read as a search accuracy for an unknown gap anywhere in a single chain.

## All ten tests

The [initial split](KZ-split.md) reserved both lengths. We used only
15-site numerical data for development. We then [published the score,
thresholds, model test and code](https://github.com/AltriaH1/FiniteWitness-AI/tree/02e8eb4b07f461e904503e0cffbdf2e41cb2ec3d/experiments/KZ-vacancy)
before evaluating either longer length. Each of the ten one-sided tests
had a cutoff of 0.005. The table gives unadjusted reference probabilities.

| Test | 23 sites | One-sided p | 31 sites | One-sided p | Both pass? |
|---|---:|---:|---:|---:|---|
| Contrast at 2 and 3 steps | +19.26 pp | 7.20 × 10⁻⁴⁸ | +21.83 pp | 5.21 × 10⁻⁷³ | Yes |
| Contrast at 4 and 5 steps | +8.11 pp | 3.26 × 10⁻⁹ | +10.73 pp | 3.85 × 10⁻¹⁸ | Yes |
| Contrast at 6 and 7 steps | +2.35 pp | 0.0602 | +3.75 pp | 0.00188 | No |
| Assignment | 323 of 427 decisions | 1.69 × 10⁻²⁷ | 479 of 612 decisions | 4.37 × 10⁻⁴⁷ | Yes |
| Conditional model, signed determinant | −0.00201 | 0.947 | −0.000123 | 0.537 | No |

The contrast is half the change in odd-distance darkness minus half the
change in even-distance darkness, in percentage points (pp), averaged
over matched one-gap and intact shots. The reference distribution swaps
the two records within each disjoint pair. For localization, it swaps
the two candidate assignments. Both calculations require exchangeability
under the relevant null. The underlying loading failures were observational.
In particular, small reference probabilities do not rule out loading
biases or apparatus changes.

### The stronger prediction failed

A classical gas with fixed weights on occupied subsets has a simple
property. Removing one site leaves the same distribution over the others
as conditioning on that site being unoccupied. Suppose that property
also describes the two kinds of experimental records, with comparable
sampling and a local measurement error independent of the exterior
given the true central state. Then two effects have to be proportional.

Let $D(U)$ be the difference between a gap and an intact record in the
mean of any exterior statistic $U$. Let $C(U)$ be its covariance with
the central **bright** bit in the intact records. Write $p$ for the
excitation probability in the intact chain and $b_0,b_1$ for conditional
bright probabilities given no excitation or excitation. For exterior
conditional means $u_0,u_1$, the proposed identity gives

$D(U)=p(u_0-u_1),\qquad C(U)=(1-p)(b_0-b_1)D(U).$

The proportionality factor can be unknown. It cancels in the determinant

$W=C(N)D(F)-C(F)D(N),$

where $N$ is mean nearest-neighbor darkness and $F$ uses steps three
and four. The [protocol](KZ-protocol.md) specifies an estimator using
two distinct intact controls per term. This is a separate test from
assignment and uses the nearest neighbors. The 15-site data suggested
a positive value, +0.00530. **That sign did not transfer.** The two
held-out estimates had block-clustered standard errors of 0.00122
and 0.00131, using 67 and 63 blocks. The corresponding run-clustered
errors were 0.00107 and 0.00150. The directional test uses an approximate
clustered t reference. Failure to reject does not establish equilibrium
or justify the identity for other observables.

## Which records entered?

| Sites | Runs | Paired exposures | Intact | One gap | Multiple | Matched to intact | Interior model cases |
|---|---:|---:|---:|---:|---:|---:|---:|
| 15, development | 8 | 4,771 | 3,841 | 781 | 149 | 781 | 710 |
| 23 | 14 | 6,635 | 5,149 | 1,245 | 241 | 1,245 | 1,196 |
| 31 | 14 | 6,221 | 3,841 | 1,646 | 734 | 1,634 | 1,401 |

The initial image was the fluorescence frame after rearrangement. We
fitted centers to mean initial images, subtracted local backgrounds and
thresholded at 32% of each site's median net initial signal. All runs
passed the preset geometry checks. At 23 and 31 sites, 1,243/1,245 and
1,644/1,646 initially dark single-gap positions were also dark at the end.
Those end readings did not determine eligibility. In one 15-site development
run the nominal centers put all 500 frames below threshold at every site.
The fitted initial peaks were displaced by a median of −5 rows and +4
columns. The shift is consistent with the data README's caution about
day-to-day position changes. We did not assume the nominal reader reproduces
the authors' manual corrections.

The three tasks reuse some observations across tasks. Within an assignment
or matched contrast each record participates at most once. Model controls
are reused. Acquisition runs and lengths come from **one** archive and
one apparatus. The data were already public and the holdout was self-administered.

### Stress checks

* Across the main reading and nine specified variants, accuracy ranged
  from **68.4 to 71.4%** at 23 sites and **74.2 to 77.2%** at 31 sites.
  The four-to-five contrast remained positive throughout.
* Leaving one run out at a time gave assignment accuracies of 70.8–72.2%
  and 73.9–75.3%. The four-to-five contrast was positive in 14/14 and
  13/14 individual runs.
* When the two possible gaps lay on the same sublattice, accuracy was
  70.9% across 287 pairs and 75.9% across 367 pairs. This exploratory
  check limits how much the choice can be explained by the parity of a
  candidate alone.

[All sensitivity rows](KZ-sensitivity.csv) · [Detailed data dictionary](KZ-data.md) · [Per-run, per-shot and masked-pair tables](KZ-data.zip)

## Context and attribution

The original study addressed [near-critical Kibble–Zurek scaling](https://doi.org/10.1103/2gwz-65w1).
Its [supplement](https://arxiv.org/pdf/2505.07930#page=10) describes
postselecting defect-free arrays and discarding final blockade violations.
We used the initial gaps as labels and retained the corresponding final
records regardless of neighboring dark sites. This tests a different
question. The analysis does not dispute the published scaling result.

The physics of boundaries and pins has precedents. See [lattice defects
in Rydberg arrays](https://doi.org/10.1103/zf2q-gxr1) and the [engineered
vacancy experiment by Pelofske, Barrows and Nisoli](https://arxiv.org/abs/2607.27358).
Our contribution is the paired inference test on naturally occurring
initial gaps, the two held-out lengths and the conditional-law check.
We have no evidence of a new interaction.

Data by Tao Zhang, Hanteng Wang, Wenjun Zhang, Yuqing Wang, Angrui Du,
Ziqi Li, Yujia Wu, Chengshu Li, Jiazhong Hu, Hui Zhai and Wenlan Chen,
[Zenodo 14979884](https://doi.org/10.5281/zenodo.14979884), 8 March 2025,
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Images have been
relocalized, background corrected, thresholded, paired and summarized by
FiniteWitness-AI. The derived data are provided under CC BY 4.0.
OpenAI Codex carried out the analysis and writing for an independent
project initiated and supported by a graduate student in another field.
No endorsement by the depositors or OpenAI is implied.

## Reproduce

Download the [table archive](KZ-data.zip) and unpack into an empty directory.
The ZIP SHA-256 is `56988e14df780c51f788219465f6daae7496f616f4bfc7ddc4d37dc6143fc662`.
The CSV records are derived quantities. Download the original
`Kibble_Zurek_Data.zip` from [the data deposit](https://doi.org/10.5281/zenodo.14979884)
and leave it zipped. We used Python 3.12.7, NumPy 1.26.4, SciPy 1.13.1 and
Matplotlib 3.9.2 with assertions enabled.

```sh
python kz_audit.py Kibble_Zurek_Data.zip
python kz_figure.py figure.png
python kz_lab.py demo.html
```

[The audit](kz_audit.py) uses no project imports. It reads all 35,254
images, locates sites by integer sums, computes the cuts with exact integer
comparisons, checks matches and evaluates the model determinant by explicit
pairs of distinct controls. It recomputes the swap probabilities with
integer numerators. All ten results agree. To refit and export new tables
use fresh output names.

```sh
python kz_optics.py Kibble_Zurek_Data.zip signals 15
python kz_optics.py Kibble_Zurek_Data.zip signals 23
python kz_optics.py Kibble_Zurek_Data.zip signals 31
python kz_pairs.py signals 15 refit15
python kz_pairs.py signals 23 refit23
python kz_pairs.py signals 31 refit31
python kz_robust.py signals checks
```

The split was time-stamped at 19:03:58 UTC on 31 December 2026.
The analysis plan and three programs were time-stamped at 19:33:11 UTC.
In a checkout of this repository, `python kz_stamp.py` in this directory
uses OpenSSL and the certificate chain from the neighboring Tweezer-grid
archive. Supply a trusted FreeTSA CA path as its optional argument.
[Receipts](KZ-receipts.json) bind the covered bytes by these times, without
establishing who might have accessed the data.

## 中文导读

**遮住缺口和最近邻，光看外围亮暗，还能推断起初哪里缺了一颗原子。** 实验开始和结束时各拍一张。我们从起初各有一个暗点的记录中取两份，给出两个候选位置，把两处和各自紧邻的格子在两张末态图上都遮住。只看候选点第二格和第三格的亮暗，把两张记录配回原来的缺口。[下载离线小实验](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/experiments/KZ-vacancy/KZ-try.html)，可以自己猜完再揭晓。

| 链长 | 配对数 | 正确 | 错误 | 打平 | 平局算半分 | 用演化前的外围亮度对照 |
|---|---:|---:|---:|---:|---:|---:|
| 23 位点 | 511 | 323 | 104 | 84 | **71.43%** | 47.75% |
| 31 位点 | 706 | 479 | 133 | 94 | **74.50%** | 49.01% |

随机匹配是 50%。两个候选位置事先给定，不能把成绩理解成给一张照片、从任意位置凭空找出缺口的成功率。两种链长共 28 批记录，每一批的得分都超过一半。即使只比同一奇偶性的两个位置，仍有 70.9% 和 75.9%。

**隔四五格还有多大变化？** 以同批完整链为对照，取第五格和第四格变暗概率变化之差的一半。23 位点为 8.11 个百分点，31 位点为 10.73 个百分点。第六、七格的检验只在 31 位点通过，不能说两种链长都复现了。

**更强的预测没通过。** 如果从一开始就缺一个原子，和完整系统最后恰好在这个位置没有激发，对周围完全等价，那么近处和远处两种统计量必须满足同一比例关系。在 15 位点上看见的正向偏离，两组长链都没复现。数据也不足以确认这种等价关系普遍成立。

开发只用 15 位点。[先公开规则和程序](https://github.com/AltriaH1/FiniteWitness-AI/commit/02e8eb4b07f461e904503e0cffbdf2e41cb2ec3d)，再分别检验 23 和 31 位点。[第二套程序](kz_audit.py)从 35,254 张实验画面重新读数，十项预定检验全部核对一致。数据来自[Tao Zhang 等人公开的实验档案](https://doi.org/10.5281/zenodo.14979884)。原论文研究近临界标度，我们利用了研究目标不同而被筛掉的记录。亮暗也会受到装载、原子丢失和测量误差影响。结果支持外围读数含有缺口位置的信息，尚无证据表明存在新相互作用。
