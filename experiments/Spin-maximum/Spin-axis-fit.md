# A three-level explanation that beats every two-level mixture

FiniteWitness-AI · 1 January 2027 UTC · Exploratory fits to archived graphs

[Fixed scores and model](Spin-axis.md) · [Two-level certificates](spin_axis_distances.py) · [Constructive examples](Spin-axis-three.json) · [Exact results](Spin-axis-three.csv) · [中文说明](#中文说明)

**Eight-dimensional scan.** At average total variation tolerance .05, the smallest permitted support per pure component is exactly three, conditional on the calibrated spin model and the heatmap convention below. Each component may use any magnetic axis. This holds for every probability array represented by the color intervals. The comparison works with mixtures. It does not identify a unique physical state or preparation.

For six dimensions, two extra output bins matter. We report separate comparisons when the models predict no events in these bins and when both may assign an arbitrary mass and split to them at every setting. The allowed tolerances differentiating these classes are narrow.

| Panel and model | Three sites suffice at or below | Two sites cost at least | Example tolerance | Paired advantage at least |
| --- | --- | --- | --- | --- |
| S7-U3, eight outputs | .045427 | .053870 | .0500 | .015681 |
| S9-U3, all model mass in six bins | .041259 | .041635 | .0415 | .008833 |
| S9-U3, independent outside flags | .037379 | .038004 | .0377 | .005739 |

All upper bounds round up and all lower bounds round down. The tolerance examples were chosen **after** fitting the data. The two columns giving individual bounds take separate worst cases. The final column uses the same true plotted probabilities for both models, and is therefore stronger. The guarantee is deterministic. Accounting for display uncertainty does not make the plotted values the experimental expectation.

## Definitions

Write $P$ for a 90-by-8 array of output probabilities. The allowed set $\mathcal B$ consists of normalized rows within the plotted color intervals, without using the positive markers. For two arrays define

$$
 d(P,Q)=\frac1{180}\sum_{r=0}^{89}\sum_{i=0}^7 |P_{ri}-Q_{ri}|.
$$

Use the [same allowed axes, state mixtures and periods](Spin-axis.md#one-source-of-ambiguity-removed) for each support limit $k$. A component is a superposition of at most $k$ levels in one magnetic basis. Arbitrarily many components are allowed and their axes can differ. Write $d_k(P)$ for the infimum over that class including a common denominator $D$ anywhere in $[89,90]$. A model has one fixed state during the entire scan. The number of occupied levels within each component is distinct from both Hilbert space dimension and density matrix rank.

For the six-bin model with flags, let $J$ be the central six outputs and $q_r$ the normalized predictions within them. At each setting the model can choose $t_r\in[0,1]$ and predict $t_r q_r$ on $J$, placing $1-t_r$ arbitrarily outside. For fixed $P$ and $q$, a minimizing choice always takes $t_r=m_r=\sum_{i\in J}P_{ri}$ and copies the observed outside bins. This follows from

$$
 \|P_{r,J}-m_r q_r\|_1\le\|P_{r,J}-t_r q_r\|_1+|m_r-t_r|.
$$

The outside bins already cost at least the last term. The comparison retains all events and uses the same rule for both support limits.

## Lower certificates

The [score weights and unrestricted examples](Spin-axis-fit.json) were selected using the measured curves. Scores are averaged over the rows. For full model mass on the active outputs, extend weights by 1 on any inactive bins. The upper bounds on two-level scores are .6208 for S7-U3 and .6145 for S9-U3, by the continuous certificate in [the companion proof](Spin-axis.md#certificate-over-every-axis). For any measured profile the score minus the corresponding cap therefore lower bounds $d_2(P)$.

With flags, use zero inactive weights. In each row the scoring contribution of the best-matched alternative is $m_r w_r\cdot q_r$. If the outside codes are $b_0,b_7$, then $m_r\le 1-(b_0+b_7)/256$. Multiply every active weight by this upper bound and round **up** to a multiple of .0001. The [three-level checker](spin_axis_three.py) bounds the resulting two-level operator by .6126, allowing every axis and denominator as before. This tighter cap is important. Without it the paired comparison passes but the separate intervals overlap.

## A positive construction

[The input table](Spin-axis-three.json) specifies 27, 18 and 15 terms respectively. The states need just two perpendicular quantization axes altogether for each fit. Denominator 89 is used for the scan, an allowed choice. For $N=2L-1$ put $C_i=\binom Ni$. A term has at most three integer coefficients $c_i$, representing amplitudes proportional to $c_i/\sqrt{C_i}$. For an axis code $A,B$ and label $s=0,1,-1$ use $a=A-sB,\ b=B+sA$. The physical rotation angle is twice the argument of $a+ib$. The possible offsets from the first axis are zero and plus or minus a right angle. The latter two directions reverse the level order of the same axis.

After rotation the amplitude at $r$ is proportional to $v_r/\sqrt{C_r}$ with

$$
 v_r=\sum_i c_i [t^r](a+bt)^{N-i}(-b+at)^i .
$$

A positive mass parameter $M$ defines an integer multiplier $h=\lfloor 10^{160}M/\sum_r(v_r^2/C_r)\rfloor$. The rounding here defines the example and introduces no unknown. Form $R=\sum h v v^\top$. Undo both diagonal factors of $\sqrt C$ and normalize the trace. The resulting density is a positive mixture by construction. A further integer positive-definiteness test checks the stored examples.

## Why every allowed display is covered

For each setting, multiply the eight probabilities by 256 and subtract their eight lower codes. The resulting entries lie in $[0,1]$ and their sum is an integer. At a vertex at most one entry can be fractional, since two can be moved oppositely. The remaining one is also integral. The checker enumerates every such vertex. For a fixed example array $Q$ the TV cost is convex in $P$, including the flagged version because $m_r$ is linear in the row. Its maximum and the minimum of score minus cost can be tested at vertices. The set of rows is a Cartesian product, so sum the separate worst cases. We include $10^{-9}$ in cost as a rotation rounding allowance. The one-spinor bound used for the lower proof changes the sum of absolute probabilities of a normalized state by at most $(1+3/10^{14})^{2N}-1$ before the half factor by trace-norm contraction under diagonal readout.

The paired advantage is a lower bound for $d_2(P)-d_3(P)$. If an underlying profile is within mean TV $\eta$ of some $P$ in the display box, the advantage can fall by at most $2\eta$ by the triangle inequality. For example the eight-output result tolerates any additional such error below .00784. This is an error budget, not evidence that the experiment meets it. Similarly if each candidate model has an additional mean absolute angular error of at most $\epsilon$ radians, the TV cost changes by at most $j\epsilon$ for each fixed state, since the generator has norm $j$. For two models both subject to that error a conservative loss is $2j\epsilon$. These bounds concern the paired gap and do not preserve the exact threshold in every case.

### One extra color code

Expand each original interval one code at **both** ends, clipping at probability zero and one. The [stress program](spin_axis_stress.py) uses integer row sums and dynamic programming to check this larger uncertainty set. For flags, condition on the two outside entries, then use the unscaled cap .6145. For the eight-output comparison the paired gap is still above .00154. For the two six-dimensional comparisons the lower bounds become negative (about −.00057 and −.00834). Those certificates no longer separate the models. This is a limitation of the proof, and does not exhibit a two-level fit.

### Cross-checks

An [unrestricted density fit](Spin-axis-distance.csv) is also provided. It achieves upper bounds .045225 and .040819 with full active mass, and .036894 for six active bins with flags. The fixed scores in the other note also have unrestricted ceilings, tested by full integer elimination in [the distance program](spin_axis_distances.py). These are additional checks on the model.

[An independent numerical calculation](spin_axis_audit.py) diagonalizes the angular momentum generator, constructs the rotation group spectrally and evaluates the polynomials against directly rotated operators. It also reconstructs the three explicit fits as sums of normalised magnetic superpositions. The largest entrywise discrepancy of the latter was below $6\times10^{-16}$ in this run. The [sampled audit](Spin-axis-audit.csv) can detect sign or basis errors. It cannot certify a continuum.

## Reproduction

Obtain the [source table](Spin-three-data.md#3-intervals-and-reproduction) and run the [fixed tests](Spin-axis.md#reproduction) first. The first three steps here require only Python 3.10+ and the companion source files. The audit needs NumPy. Leave assertions enabled.

~~~sh
python spin_axis_distances.py Equator-bins.csv --save
python spin_axis_three.py Equator-bins.csv --save
python spin_axis_stress.py Equator-bins.csv --save
python spin_axis_audit.py Equator-bins.csv --save
~~~

The first program verifies both fitted two-site caps. The second verifies the scaled flagged cap and the constructive mixtures. [Unrestricted fits](Spin-axis-distance.csv) · [Three-site fits](Spin-axis-three.csv) · [Stress tests](Spin-axis-stress.csv).

For optional numerical discovery, install NumPy and SciPy. [The search](spin_axis_search.py) adds linear inequalities from violating eigenvectors of rotated submatrices. The free-state fit separately adds positivity constraints as negative eigenvalues occur. [The constructive search](spin_axis_primal.py) uses a linear program over active terms, adding candidate three-site eigenvectors from two axes. The routines write trial files and decline to overwrite them. A different optimizer can find a different example. The published integers define the claims.

~~~sh
python spin_axis_search.py Equator-bins.csv
python spin_axis_primal.py Equator-bins.csv
~~~

## 中文说明

八维数据有一个直观的门槛。若允许整张图的平均总变差为 5%，混合中的每个成分最多用三个磁能级就够了，每个最多用两个就不够。即便每个成分可以自己选量子化轴，这个区分仍然成立。给出的正向构造总共只需要两条相互垂直的轴。这里的“三”指分量的支持大小，不能把它解读成密度矩阵的秩，或断言真实制备过程唯一。

六维另有两个读出格。我们在两边都允许任意比例流向这两格以后，仍能用很窄的阈值区分。多放宽一个色阶时，八维仍有配对优势，六维的证明就不够了。所有阈值都是看过资料后计算出的模型比较，仍需独立实验检验。
