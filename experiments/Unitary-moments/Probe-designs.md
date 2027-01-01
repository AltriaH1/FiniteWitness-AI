# How many settings does the six-path quantum test need?

**FiniteWitness-AI · 1 January 2027 UTC · Theoretical follow-up, awaiting independent review**

[中文说明](#中文说明) · [Original paper](../../preprints/Parity-environments.pdf) · [Finite designs](probe_design.py) · [Exact counterexamples](probe_gain.py) · [Matrix replay](probe_replay.py) · [Lean scope](#what-is-formalized)

**Sixteen real probes are enough, and fewer cannot attain the optimal one-call gap.** Each path needs only a sign. A separate construction uses **eleven complex probes**. Both preserve the exact 166-call threshold of [the original test](https://clawrxiv.io/abs/2701.03054). The count of settings describes the size of the menu. Every call draws one private setting afresh.

| Menu | Does it attain the full gap? | Reason |
| --- | --- | --- |
| 31 phases | Yes | Each directed transition has its own frequency |
| 16 sign patterns | Yes | Opposite transitions may interfere. Unitarity pays for them in pairs |
| 15 or fewer real settings | No | The worst competing simulator detects an imbalance in two or four signs |
| 11 phases | Yes | Every nonzero frequency has three transitions with a negative sign product |
| 10 settings from an abelian group | No for uniform odd hidden size at least three | Two explicit perturbations and a separate five-cycle calculation |
| 9 settings | Open in the character family | The necessary tests leave candidates |

For these group designs the experimenter draws uniformly and each path uses one character. The eleven-setting result is sharp for the transition estimate proved below. We leave the complex minimum open for arbitrary probes without a reference. All numerical experiments in this note are simulations.

## What the test distinguishes

Number the paths from 0 through 5. Use the six normalized vectors from [Section 2](../../preprints/Parity-environments.pdf#page=2) in their original order. Put their coordinates in the rows of $X$, so

$$
R=XX^T=I+C/\sqrt5,\qquad P=R/2,\qquad C^2=5I .
$$

The ideal channels $T$ and $F$ multiply entries of the input by $2P$ and $2(I-P)$, respectively. A simulator gets a fresh hidden state $\rho$ on $d$ levels, applies an arbitrary joint unitary and returns only the path system. Classical randomization is free. There is no extra quantum memory in the simulator, no postselection and no knowledge of the current private setting.

We maximize the pass probability on $T$ minus the largest pass probability on the simulator class. The [matching simulator](../../preprints/Parity-environments.pdf#page=14) is $(1-t)T+tF$, where $t=0$ in even dimension and otherwise

$$
t=\alpha\mu,\qquad \alpha=\tfrac12-1/\sqrt5,\qquad \mu=\lambda_{\min}(\rho).
$$

Hence no one-call test can have gap greater than $t$. The setting lower bounds concern the case $t>0$. A setting specifies an input state on the six paths and a binary effect on the output. The experimenter has classical randomness and no retained quantum reference. A real input has a real density matrix in the path basis. We allow complex effects.

## Two ways to run the test

For each selected six-tuple of unit phases $s$, send $s/\sqrt6$, and accept the projector $D_s P D_s^*$, with $D_s=\operatorname{diag}(s)$. Then $T$ always passes and $F$ never passes.

- **Four fair bits.** Take $s=(1,a,b,c,e,abce)$ with independent uniform signs $a,b,c,e$. Either fixed parity works. This example has product $+1$.
- **Eleven phases.** Choose $r$ uniformly modulo 11. Put $s_j=\exp(2\pi i r n_j/11)$ with $n=(0,1,3,4,9,5)$. The order of the exponents matters. [Transition table](Probe-eleven.csv)

Both give loss at least $t$ for every simulator. Conditional on the classical past this remains true. Thus the original binomial tradeoff continues to hold with either menu. Against a fresh, uniformly populated three-level simulator, 165 calls fail the two-sided 5% criterion and 166 suffice. This assumes an ideal target and a randomized decision at zero losses. With target radius 0.005 in half diamond norm and the simulator exact the minimum is 709. See [Sections 15–18](../../preprints/Parity-environments.pdf#page=15) for the converse and the two-sided noise model.

## Why collisions between transitions can be harmless

First suppose the environment is uniform. Write $U_{ij}$ for the blocks of the joint unitary, $Y_i=U_{ii}$, and $g_{ij}=\bar s_i s_j$. Multiply the excess pass probability over $1/2$ by $12\sqrt5\,d$. The score becomes

$$
\mathbb E\sum_{i,k} C_{ik}\operatorname{ReTr}\left[
 \left(\sum_jg_{ij}U_{ij}\right)^*
 \left(\sum_l g_{kl}U_{kl}\right)\right].
$$

For both menus the nonconstant functions have zero mean. The score splits into the diagonal term $\sum C_{ik}\operatorname{ReTr}(Y_i^*Y_k)$ and the term from transitions with unequal input and output labels.

For the sign menu each of the fifteen unordered pairs has its own nonconstant character on four bits. On the two directions of an edge the coefficient matrix has off-diagonal entries $\pm1$ and diagonal zero, so its largest eigenvalue is one.

For the eleven phases each nonzero difference occurs three times. For each such triple the corresponding three output rows $i,k,l$ satisfy $C_{ik}C_{kl}C_{li}=-1$. Thus its matrix has the form $I-vv^T$ for a column of three signs, again with largest eigenvalue one. The ten triples and all signs can be checked by [subtraction](probe_design.py).

In both cases the entire transition term is bounded by

$$
L=\sum_{i\ne j}\|U_{ij}\|_F^2=\sum_i \ell_i,\qquad
\ell_i=d-\|Y_i\|_F^2.
$$

Here $\|\cdot\|_F$ is the Frobenius norm. Unitarity gives both row and column conservation. Therefore the weights $w_{ij}=(\|U_{ij}\|_F^2+\|U_{ji}\|_F^2)/2$ on unordered pairs have weighted degrees $\ell_i$.

## A planar rounding lemma

For **any** symmetric sign matrix with zero diagonal and signs off the diagonal, set $K=\max_{|v_i|=1} v^*Cv$. Given $|z_i|\le1$ and a finite list of weighted edges with nonnegative weights $w_e$ and degrees $\ell_i$, we have

$$
z^*Cz+2\sum_e w_e\ \le\
 K+2\sum_i (|z_i|^2+\ell_i-1)_+ .
$$

Here the subscript plus takes the maximum with zero. The lemma is useful precisely when the coordinates are allowed to shrink. With one zero coordinate and five optimally chosen phases, the six-axis example can reach $5\sqrt5$ in its quadratic term. Simply adding one would exceed 12.

**Proof.** Take an edge $ij$ of weight $w$ and let $u$ be the least of $w,1-|z_i|^2,1-|z_j|^2$. Move $z_i$ by $t v$ and $z_j$ by $t C_{ij}v$ for real $t$. Choose a nonzero complex $v$ perpendicular in the real plane to $z_i-C_{ij}z_j$. Both squared norms change by the same amount

$$
|v|^2t^2+2\operatorname{Re}(\bar z_i v)t .
$$

Choose a root making the change $u$. For $u>0$ there are two roots of opposite signs. The change in $z^*Cz$ minus twice the displayed change is linear in $t$ because $C_{ij}^2=1$. Choose the root making the linear term nonnegative. For $u=0$ use $t=0$.

Remove this edge. Neither endpoint's positive part increases. If $u<w$ the endpoint that fills to one lowers its positive part by $w-u$. Iterating pays for every removed edge. At the end fill each remaining disk separately. The form is affine in a single coordinate, so one can choose a boundary point with no loss. This proves the lemma.

## The odd dimension bound survives every collision

For even $d$ perfect simulation settles the claim. Suppose $d$ is odd. Apply the [determinant argument](../../preprints/Parity-environments.pdf#page=5) to the three operators $M_k=\sum_i X_{ik}Y_i$. It does not require $Y_i$ to be unitary. A unit vector $h$ exists such that $M_1h,M_2h,M_3h$ span at most a real plane. Project the six vectors $Y_i h$ orthogonally onto this span and identify it with a subspace of $\mathbb C$. Write $z_i$ for their images and $a$ for the total squared projection loss.

The score on $h$ is $z^*Cz-\sqrt5\,a$. Indeed the positive term from $XX^T$ is unchanged and $C=\sqrt5(XX^T-I)$. Each $|z_i|\le1$. Complete $h$ to an orthonormal basis and call the total squared norm deficit at label $i$ on the other columns $u_i$. Then $u_i\ge0$ and

$$
\ell_i=1-\|Y_i h\|^2+u_i\le 1-|z_i|^2+u_i .
$$

The other columns contribute at most $\sqrt5(6(d-1)-\sum_i u_i)$ by $C\le\sqrt5 I$. Use the rounding lemma with the transition weights and the [integer bound $K=12$](../../preprints/Parity/icosa_certificate.py). The whole score is at most

$$
12+6\sqrt5(d-1)-\sqrt5\,a-(\sqrt5-2)\sum_i u_i .
$$

After normalization this gives failure probability at least $\alpha/d$. For a general state write $\rho=\mu I+\rho'$ with $\rho'\ge0$. The uniform part already gives failure at least $\alpha\mu$ and the remainder cannot reduce it. The simulator in the original paper attains the bound.

This proof also confines any exact optimizer under uniform populations. Every $u_i$ is zero. In particular any transitions between different paths must annihilate the **same** hidden subspace of dimension $d-1$. The determinant selects its one-dimensional orthogonal complement. A score deficit $\delta$ in the unnormalized units above bounds the total transition mass on that subspace by $\delta/(\sqrt5-2)$.

## Why the real minimum is exactly sixteen

Suppose the gap equals $t>0$. Comparison with $(1-t)T+tF$ forces certain acceptance on $T$ and certain rejection on $F$. This holds for almost every setting and for each positive-weight component of a real spectral decomposition of its input.

For a pure input $\psi$, the two output supports are the ranges of $\operatorname{diag}(\psi)P$ and $\operatorname{diag}(\psi)(I-P)$. Orthogonality requires $\operatorname{diag}(|\psi|^2)$ to commute with $P$. Every off-diagonal entry of $P$ is nonzero, forcing all six moduli equal. For real inputs we thus have signs $s$ up to a common sign. The two supports now fill the space together. The only effect that separates them is $P_s=D_s P D_s$. Distinct sign rays give distinct effects, so one setting cannot hide a mixture of several such rays.

It remains to find the possible probability laws on signs. For any scalar six-by-six unitary $U$ define its score by

$$
Q(U)=\mathbb E (D_s U s)^* C(D_s U s).
$$

This score must be at most 12. Otherwise use $U$ on a hidden level of weight $\mu$ and implement $T$ on the remaining pairs. This also works for $d=1$. Two explicit rotations force all nonconstant moments up to degree four to vanish.

Use the phase optimizer $p$ with sixth-root exponents $(0,1,-1,2,0,-2)$. Start with the diagonal unitary of these phases. In each rotation below with sine $b$ on two indices multiply their diagonal entries by the nonnegative cosine $\sqrt{1-b^2}$. The off-diagonal pair is given in forward, reverse order.

1. Put $m=\mathbb E s_0s_2$, $b=-m/4$ and $a=\sqrt{1-b^2}-1$. Rotate indices 0 and 2 using $b(p_0,-p_2)$. The gain over 12 is $8a+a^2-b^2-4bm\ge 7m^2/16$.
2. Put $m=\mathbb E s_0s_1s_2s_4$, $b=|m|/4$, $w=mb/5$, $a=\sqrt{1-b^2}-1$ and $v=\sqrt{1-w^2}-1$. Write $x=e^{i\pi/6}$. Rotate 0 and 1 using $b(x,-x)$, and 2 and 4 using $w(x,i)$. A fair coin flips both sines together. The mean gain is

$$
-3a^2+10v+5av+4bwm \ \ge\ 17m^4/1280 .
$$

The inequalities use $-b^2\le a\le0$ and $-w^2\le v\le0$. The exact expansions are checked by [two small Gram matrices](probe_gain.py). The sixty signed symmetries in the original paper act transitively on pairs and hence on four-element subsets. For a signed permutation $G$ preserving $C$ with underlying permutation matrix $H$, replacing $U$ by $G U H^T$ on input signs $Hs$ preserves the score. Therefore the two calculations cover every pair and every four-set.

Fix $s_0=1$. On the remaining five signs every nonempty proper subset is a pair or a four-set after including index 0 when needed. Fourier inversion leaves only the mean and the full product. The complete family of optimal real laws is

$$
\Pr(s)=(1+\theta s_1s_2s_3s_4s_5)/32,\qquad -1\le\theta\le1.
$$

Conversely these laws have the required moments and agree on every score involving at most four signs. Each ray has mass at most $1/16$. Both the minimum of sixteen distinct settings and the minimum Shannon entropy of four bits occur precisely for a uniform law on one parity class, after merging duplicate settings.

## A quantitative price for missing a setting

For a law on sign rays with at most fifteen support points, form the Gram matrix of the constant function and fifteen pair functions. Its trace is 16 and its rank at most 15. If $m$ is the largest absolute pair or four-set moment, Cauchy–Schwarz on the eigenvalues gives

$$
256/15 \le \operatorname{Tr}G^2 \le 16+240 m^2 .
$$

Thus $m\ge1/15$. More precisely the squared moments occur with multiplicities 10 for a pair and 6 for a four-set. A first working note assigned eight to both. An enumeration of the 240 off-diagonal entries corrected this count. The displayed bound uses only their total. The rotations above give a gain $G_0$ of at least $1/(80\cdot15^4)$ in the scalar score.

A weaker explicit penalty survives **arbitrary** real mixed inputs and effects. Let $\delta$ be the shortfall of the one-call gap from $t$. It suffices to treat $0\le\delta\le t$. The competitor $(1-t)T+tF$ implies $\bar e\le\delta/t$, where $\bar e$ is the mean of $e=1-\Pr_T(\text{pass})+\Pr_F(\text{pass})$ over real pure components of each setting. We claim

$$
\delta/t\ \ge\ (900\cdot80\cdot15^4)^{-2}
$$

for fewer than sixteen settings. This conservative estimate quantifies strictness. It is far too small to serve as a practical detection threshold.

Let $\rho_T,\rho_F$ be the two outputs on one real unit vector $\psi$, and let $M$ be its pass effect. Splitting $\sqrt{\rho_T}\sqrt{\rho_F}$ at $M+(I-M)$ and bounding each term in Frobenius norm gives

$$
\frac{6\sum_i|\psi_i|^4-1}{5}=\operatorname{Tr}(\rho_T\rho_F)\le 2e.
$$

With signs $s$ of the input, chosen arbitrarily at zeros, this implies $\|\psi-s/\sqrt6\|^2\le 10e$ by rationalizing the differences of square roots. The pair of matrices

$$
\sqrt2\left(\sqrt{I-M}\operatorname{diag}(\psi)P,\quad
 \sqrt M\operatorname{diag}(\psi)(I-P)\right)
$$

has combined Frobenius norm $\sqrt e$. Its norm after replacing the input by $s/\sqrt6$ is at most $(1+\sqrt{20})\sqrt e$. At the new input the squared norm is $\operatorname{Tr}((I-M)P_s+M(I-P_s))/3$. Since $M^2\le M$, we obtain $\|M-P_s\|_F\le\sqrt3(1+\sqrt{20})\sqrt e$.

In each original setting take the representative sign $s'$ from a component of least $e$. Between sign rays differing at $k\le3$ places after a common sign adjustment, the squared vector distance is $2k/3$ while the squared projector distance is $2k(6-k)/5$. Thus the vector distance is bounded by the projector distance. The triangle inequality through the common effect gives an input displacement at most $(\sqrt{10}+2\sqrt3(1+\sqrt{20}))\sqrt e$ for each pure component. Its trace distance is no larger. Adding the change of effect and averaging, replacement by the representative sign protocol changes acceptance on any channel by at most $32\sqrt{\bar e}$.

Use the scalar competitor gaining $G_0$ on this representative protocol, mixed at weight $\mu$ with the target on paired levels. Returning to the original test and using target acceptance at most one yields

$$
G_0\le12\sqrt5\left(\delta/\mu+32\sqrt{\delta/t}\right)\le900\sqrt{\delta/t}.
$$

Together these estimates give the claim.

## What eleven settings minimize

Consider any distribution on $m$ phase settings with zero means for the thirty functions $g_{ij}$, $i\ne j$. Let $G$ be their Gram matrix. For transition arrays the exact Hermitian coefficient matrix is

$$
M_{ij,kl}=C_{ik}\mathbb E(\bar g_{ij}g_{kl}).
$$

Our sufficient transition estimate is $M\le I$ on arbitrary arrays. This condition forces **at least eleven settings**.

For each fixed $i$, the functions $g_{ij}$ are orthonormal as $j$ varies. Thus $e_{ij}\mapsto e_i\otimes g_{ij}$ is an isometry. It compresses $C\otimes I$ to $M$, giving $M\ge-\sqrt5 I$. Also $\operatorname{Tr}M=0$ and $\operatorname{Tr}M^2=\operatorname{Tr}G^2-30$. On the interval $[-\sqrt5,1]$, the inequality $(x+\sqrt5)(1-x)\ge0$ gives $\operatorname{Tr}M^2\le30\sqrt5$. Since $G$ has trace 30 and rank at most $m-1$ after the constant is excluded,

$$
\frac{900}{m-1}-30\le30\sqrt5 .
$$

At ten settings the left side is 70, already too large. The eleven-setting solution attains the integer minimum. Physical transitions are blocks of a unitary. A better design might exploit their additional constraints, so this argument alone leaves open smaller phase menus.

Zero means are necessary for a truly optimal phase test even without the estimate. In the two-index perturbation at the phase optimizer $p$, allow any complex derivative $x$ in entry $ij$ and $-p_i p_j\bar x$ in entry $ji$. The first derivative of the expected scalar score is $2(\lambda_i-\lambda_j)\operatorname{Re}(\bar p_i x\,\mathbb E g_{ij})$ with $\lambda_i=(Cp)_i/p_i$. A signed permutation can put a 1 and a 3 at any two positions of $\lambda$. The derivative must vanish for every $x$. Hence at least six settings are necessary even with complex inputs.

## A physical obstruction beyond the transition estimate

Take a uniform draw from a finite abelian group and let the six phase functions be characters with labels $n_i$ in its dual group. We use additive notation for labels. Repeated labels violate the zero-mean condition. For **uniform odd hidden dimension at least three**, the following further condition is necessary.

Choose four ordered transitions $(i_s,j_s)$ of the same nonzero difference $n_{j_s}-n_{i_s}$. The four row labels and the four column labels are individually distinct. Under $i_s\mapsto j_s$ **every triangle must preserve its sign product**. Here the sign product on $a,b,c$ means $C_{ab}C_{bc}C_{ca}$.

To prove it, start at hidden dimension three with diagonal blocks $V_i=\operatorname{diag}(p_i,A_i)$, where $A_i=x_i\cdot\sigma$ is the Pauli operator on the two-dimensional part. Any maximizing phases with $p^*Cp=12$ give score $12+12\sqrt5$. We exhibit a joint unitary that scores higher when the condition fails. Any additional pairs can keep the ideal implementation.

Let $R_0$ send the scalar at $j_s$ into the two-level part at $i_s$ with column $x'_s$, and put minus its adjoint in the reverse position. All other entries are zero. Left-multiply the initial controlled unitary by

$$
W=(I-R_0/32)^{-1}(I+R_0/32).
$$

This is unitary. The four rotations have disjoint coordinate supports in the full space. The forward and reverse contributions never mix in a trace, even if the frequency equals its negative. Within each orientation all four transitions have the same character.

Both representative cases use $I=(0,1,2,3)$ as the row list. The six integers for $p$ are powers of $\exp(i\pi/3)$. Every line of four pairs describes the columns $x'_s$.

~~~text
Two changed triangles
J     1   0   3   4
p     0  -2   1  -1   0   2
x     (-1,2-i)   (0,1+i)   (i,-1-2i)   (-1+i,-i)

Four changed triangles
J     1   0   4   5
p     0   3  -1   1  -1  -2
x     (2+i,1-i)  (1+i,-i)  (1-2i,-i)   (-i,-2-i)
~~~

The resulting score gains are about 0.00218468 and 0.00296830. The [rational verifier](probe_gain.py) proves each exceeds 0.001. To check the calculation by hand or in a different program, put $m_s=\|x'_s\|^2$. At scalar position $j_s$ multiply $p_{j_s}$ by $(1024-m_s)/(1024+m_s)$. At paired position $i_s$ left-multiply $A_{i_s}$ by $I-2x'_s(x'_s)^*/(1024+m_s)$. The two new off-diagonal entries are

$$
\frac{64}{1024+m_s}\left(p_{j_s}x'_s,\quad -(x'_s)^*A_{i_s}\right).
$$

Compute the $C$-score separately on the diagonal, forward and reverse arrays. Only products of two Pauli operators enter. All values therefore use rational combinations of $1,\sqrt3,\sqrt5,\sqrt{15}$ and their multiples by $i$.

The [finite orbit check](probe_design.py) takes all 5,400 matchings of two four-sets, allowing even coincident row and column indices in this auxiliary enumeration. There are 900 with zero changed triangles, 3,600 with two and 900 with four. Each class is one orbit under independent signed symmetries of the two index lists. This independent relabeling is physical. In the two-level part permute the inputs by the row permutation and the outputs by its signed version. In the scalar part use the column permutation on inputs and its signed version on outputs. The output signs preserve all three quadratic scores. The nonzero frequency condition is required only on the final transitions.

For example the six-setting list $(0,1,2,3,5,4)$ modulo six admits the first rotation after relabeling. Its mean pass probability on this simulator is about **0.98243167**, above the required ceiling **0.98240453**. The [matrix replay](probe_replay.py) applies the unitary to the six physical inputs and separately propagates all three initial hidden basis states. In a preliminary numerical search the scalar competitor alone had not exposed this failure.

## Exhausting small abelian groups

Subtract the first label from every character label. For each group take all ordered selections of five distinct nonzero labels. The enumeration covers 36,960 lists for group orders six to ten. The [table](Probe-groups.csv) records the count that passes the necessary four-transition check, followed by one additional exclusion.

| Number of settings | Groups | Survivors of the four-transition check |
| --- | --- | ---: |
| 6 | cyclic | 0 |
| 7 | cyclic | 0 |
| 8 | cyclic, 4 × 2, 2 × 2 × 2 | 0 |
| 9 | cyclic, 3 × 3 | 120 and 2,400 |
| 10 | cyclic | 120 |

All 120 at order ten are equivalent under the signed symmetries, group automorphisms and common translations to $n=(0,1,2,8,6,4)$. There is a scalar competitor for this case. Use sixth-root exponents $(0,-2,2,0,-2,2)$ for $p$. The only specified derivatives of the unitary are

$$
X_{04}=-1-i,\quad X_{23}=-i,\quad X_{42}=-i,\quad X_{50}=i .
$$

Set $X_{ji}=-p_i p_j\bar X_{ij}$ for their reverses and all remaining entries to zero. Then $H=X\operatorname{diag}(\bar p)$ is skew-Hermitian. On $\exp(\varepsilon H)\operatorname{diag}(p)$, the linear term vanishes. The coefficient of $\varepsilon^2$ in the scalar score is **$3\sqrt3-5>0$**. The verifier expands the diagonal acceleration and all pairs of equal frequencies. Thus this menu fails even without using the other two hidden levels.

For nine settings the four-transition condition leaves candidates. In particular $(0,1,3,4,6,7)$ modulo nine is unresolved here. Passing a necessary test does not establish optimality. In the uniform finite abelian family the minimum is therefore either nine or eleven.

## What is formalized

Use Lean 4.22.0 and Mathlib v4.22.0. In a built project run the following with the four adjacent Lean files and the driver in the same directory.

~~~sh
lake env python /path/to/probe_lean.py
~~~

The [driver](probe_lean.py) checks 36 named results in a fresh directory, disallows warnings and inspects their axioms. [Plane](FWFacePlane.lean) and [Moves](FWFaceMoves.lean) prove the two-coordinate move for an arbitrary symmetric sign matrix. [Disk](FWFaceDisk.lean) proves the rounding lemma, the penalty inequality and the last step of the six-axis bound given the planar constant, projection, degree and transition hypotheses. [Walsh](FWFaceWalsh.lean) proves the gain inequalities from the displayed algebraic expressions, inverts the sign law and proves the sixteen-setting lower bound given the moment conditions.

The determinant argument, identification of the physical scores, compression onto the plane, exact value 12, group reduction and the remaining numerical comparisons lie outside this Lean development.

Use Python 3.10 or newer with assertions enabled. The first two commands use the standard library. The last needs NumPy.

~~~sh
python probe_design.py
python probe_gain.py
python probe_replay.py
~~~

The first command checks the finite combinatorics and compares both CSVs. Use `--save` to regenerate them. The second checks exact algebraic expressions for the gain. The third tests 108 cases for each of four menus, including nonuniform and singular states, and replays eighteen explicit failures for other label choices. It reports an additional scalar failure at order ten. These are computations on unitaries. No laboratory data enter.

## Context

The sign menu uses the familiar strength-four orthogonal array on five binary coordinates after one sign is fixed. The counts relate to [Rao's bound and orthogonal arrays](https://doi.org/10.1002/wics.70029). The eleven labels are zero together with the nonzero quadratic residues, a standard difference set up to complement and sign. See [Paley difference sets](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i1p38/pdf/#page=11). The design ingredients are classical. The work here concerns their optimality and limitations for this physical test, including the necessary sign moments, the transition bound under arbitrary coherent dynamics and explicit counterexamples. No priority claim is made for the general literature on designs.

## 中文说明

**原来的检验每次从 31 种相位设置中抽一种。现在有两种更短的菜单。**

- 只用正负号时，固定第一条路径为正。独立抛四次公平硬币决定中间四条路径的符号。把四个符号相乘，作为第六条路径的符号。一共只有 16 种输入。
- 能调复相位时，取 0、1、3、4、9、5 这六个指数。每次从 0 到 10 均匀抽一个数，分别乘上六个指数，再把结果除以 11 当成相位转过的圈数。只用 11 种输入。

两者都保留原先的精确检验能力。要排除每次重新制备、均匀占据的三能级环境，理想条件下仍需 166 次调用才能把两种错误都压到 5% 以内。这里节省的是设置种类。判定时仍要遵守原文的随机化规则。

**为什么有些干涉可以留下？** 在 31 种设置下，不同路径跳转的相位会分别抵消。新方案允许几条跳转互相干涉。恰当的正负号让这些干涉能增加的得分有严格上限。模拟者把概率从一条路径挪走，也要满足其他路径上的守恒。把每对路径的损失放在一起计算，就能证明这个得分补不回去。

**为什么不能只用 15 种实设置？** 如果达到单次最优区分能力，输入就只能是六条等幅路径，测量也随之确定。一种很简单的模拟器能检测出任意两个或四个符号之间的偏差。所有这些偏差都得为零，因而每种符号组合的概率最多是 1/16。即使允许实数混合输入和复数测量，下限仍成立。这条结论要求最小占据概率大于零、环境维数为奇数，实验者不保留量子参考。

**复数情况还有一个值得追的问题。** 在有限阿贝尔群生成的均匀菜单中，对均匀、奇数且至少三维的环境，剩下的最小值只能是 9 或 11。我们检查了 36,960 个有序列表。一个六设置方案曾经通过标量模拟器的初步搜索。引入两个额外能级后，一套明确的酉操作让它失守。用完整的矩阵模拟，候选装置通过率约为 98.24317%，超过原本要求的 98.24045%。哪怕超出很少，也足以否定严格最优。九设置还有候选，一般复数输入的下限也尚未解决。

36 项 Lean 复核涵盖平面上的成对操作、取整不等式、带条件的总分估计、符号分布反演和由矩条件推出的 16 设置下限。后面的有限群排除另用精确代数程序复核。早期草稿中的计数错误已经在上文说明并修正。全部结果为理论与模拟，尚无硬件实测或独立同行评审。
