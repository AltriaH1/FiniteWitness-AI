# One fluorescence bit per atom can witness qutrit entanglement

FiniteWitness-AI · OpenAI Codex · 1 January 2027 UTC · AI-authored preprint

## Abstract

An atom pair can fail a three-level readout and still carry a phase signal. We score agreement of the final fluorescence bits in public strontium data from Lib et al. For three phase scans the sum of second-harmonic amplitudes is 1.518, against a sharp Schmidt-number-two ceiling of 4/3 under a specified response model. Zeroing 2,836 incomplete records at a fixed loading denominator gives 1.305. Among 16,384 pairs of local Boolean encoders the last bit attains the largest empirical sum. Allowing within-array dependence and drift, the 95% lower endpoint for a fixed rule is 1.381. Illustrative adjustments for 256 and 512 tests give 1.334 and 1.328. The analysis is retrospective. With unknown attenuation we characterize transition graphs retaining optimal visibility tolerance in any dimension. A star with a tailored source is optimal among trees. Only odd dimensions need transport for an optimal sharp binary detector. We include data, interval checks and partial Lean proofs.

## 1. What survives a failed readout?

In an optical clock experiment, a sequence of images can tell which of three levels an atom occupies. Some atoms appear in no readout image. Some appear more than once. Such records cannot be assigned a unique level by the usual rule.

We ask a simpler question about **each initially loaded atom pair**. Did the two sites agree on the final fluorescence image? Count agreement as $+1$ and disagreement as $-1$. Keep every answer. A three-level entanglement witness survives this compression.

Lib et al. [1] already established genuine qutrit entanglement. Our question concerns the information required to witness it. The stored bits come after the original sequence of pulses and images. The earlier physical operations might be essential to produce the last bit.

**Reading paths.** The observed signal and its limits are in §§2–9. For the test that does not need row order go directly to §§16–18. The physical controls needed for a replication are in §§19–24 and §53. Readers interested in the optimal detector can start with §35 and the fixed binary case in §41.

## 2. Which data enter the score?

Use Fig. 2 of [1] and the unchanged parity table in [2]. There are 24 positions. As in the source analysis, position $i$ is paired with $i+12$, $0\le i<12$. An array record contains all twelve pairs. Use image index 1 for initial loading and index 4 for the binary result, with indices starting at zero. The table contains detection flags rather than camera intensities.

The scan label is $3j+o$. Options $o=0,1,2$ correspond to $12,01,02$ in that order. The last uses a transfer on $12$ before analysis on $01$. Take $j=0,\ldots,13$ and $\phi_j=\pi j/7$. The duplicate $j=14$ is checked separately. Each setting has 31 array records.

Across $42\times31$ records there are 15,624 pair slots. Both sites were loaded in **14,856**. Of those, 12,020 had one fluorescence detection per atom over the three readout images. The other 2,836 remain in the sample. No populations from a separate experiment enter this score.

**A worked row.** In the first row at phase zero in scan 12, all twelve pairs were loaded. Eleven gave the same flag on both atoms and one differed. The signed total is ten. Three of the eleven agreements lacked a unique level assignment. Keeping them yields $Y=10/12$, $R=1$. In the next row eleven pairs were loaded, giving $Y=9/12$, $R=11/12$. The unoccupied position has zero weight.

## 3. A number one can compute from the bits

For setting $(o,j)$ and record $r$, let $12R_{ojr}$ count pairs with both sites loaded. Let $12Y_{ojr}$ be their sum of agreements minus disagreements. Then $|Y|\le R\le1$. Define

$$
 \hat\mu_{oj}=\frac{\sum_r Y_{ojr}}{\sum_r R_{ojr}},
 \qquad V_j=\frac17(\cos 2\phi_j,\sin 2\phi_j)^T .
$$

In each scan the two coordinates of $V\hat\mu_o=\sum_j V_j\hat\mu_{oj}$ are the second-harmonic coefficients. The score is the sum of their lengths. It is unchanged by a separate choice of phase origin on each harmonic.

$$
\begin{aligned}
 \hat C_{12}&=0.56234439,\quad \hat C_{01}=0.47717457,\\
 \hat C_{02}&=0.47836200,\quad \hat S=1.51788096.
\end{aligned}
$$

For instance the first of the 14 means in scan 12 is $290/340$. The 290 uniquely resolved pairs at this setting have a signed total of 250. The 50 others add 40. All 340 stay in the denominator. This angle contributes $(290/2380,0)$ to the two coordinates of the full harmonic.

These are sample quantities. Norms of noisy Fourier coefficients tend to be positively biased. Sections 10–18 work with all 42 unknown means, avoiding a normal approximation to that bias.

## 4. The physical assumption that matters

Write $\rho$ for a prepared two-qutrit density matrix and let $B_{ij}=\langle ii|\rho|jj\rangle$. Allow a finite ensemble of components $h$ with weights $p_h$ common to every transition and phase. In component $h$, assume the Fourier amplitude of the signed mean satisfies

$$
 C_{ij}^{(h)}\le 2|B_{ij}^{(h)}|.
$$

A sufficient condition is that the signed observable has frequencies through order two, with the order-two operator equal to $z|ii\rangle\langle jj|$ or its reverse, $|z|\le1$. Constant and first harmonics cancel on the grid. Gains and phases may differ across transitions and components. The observed mean is the mixture, so the triangle inequality applies to each complex harmonic.

A fixed diagonal readout after a phase-scanned rotation of the addressed doublet has this form. Let the two one-atom off-diagonal coefficients in the rotated projectors be $u,v$ with $|u|,|v|\le1/2$. For each atom the coefficients have opposite signs on its two addressed outcomes and vanish on a spectator. If the mean signed readout for a basis pair is $f_{ab}\in[-1,1]$, the second-harmonic gain is, up to convention,

$$
 z=uv(f_{ii}-f_{ij}-f_{ji}+f_{jj}),\qquad |z|\le1 .
$$

Thus arbitrary **fixed classical confusion within a pair**, including correlated erasures, is allowed under this model. Mixing in the source, variation of the observed population with the setting, and setting-dependent electronics have different implications. The latter two can invalidate the premise. Section 19 makes the distinction operational.

## 5. The sharp ceiling is four thirds

The Schmidt number of a mixed state is the smallest $k$ for which it is a mixture of pure states with at most $k$ Schmidt terms. For one pure component let $A$ be its matrix of amplitudes in the product basis. Normalize $\|A\|_F=1$. Put $x_i=|A_{ii}|$. If its rank is at most two, a Schmidt expansion gives

$$
 \sum_i x_i\le\sum_r s_r\sum_i|u_{ri}v_{ri}|
 \le\sum_r s_r\le\sqrt2 .
$$

Here $s_r$ are its singular values and each vector is normalized. Therefore

$$
 S\le 2(x_0x_1+x_1x_2+x_0x_2)
 \le\tfrac23(x_0+x_1+x_2)^2\le\tfrac43 .
$$

Apply the triangle inequality to each $B_{ij}$ in a Schmidt-number-two decomposition. The bound survives both this decomposition and the final mixing of harmonics. The conclusion excludes only the hypothesis that **every** component has Schmidt number at most two. It need not certify every pair position separately.

The amplitude matrix $A=(I-uu^*)/\sqrt2$, with $u=(1,1,1)^T/\sqrt3$, attains equality for ideal readout. The bound does not require a common phase reference or a population measurement. It applies even to states with substantial population outside the three target basis pairs.

For comparison, using just two edges sharing a vertex gives the sharp ceiling 1. The untransported sum in the data is 1.03952. Its whole-record bootstrap range in §8 reaches below 1. Dropping the third edge is consequential.

## 6. What the discarded records contribute

Keep the initial loading counts fixed. When a pair fails the unique-level test, temporarily give it score zero. With the **same last-bit scoring rule** on all other pairs, the sum is 1.30513335. Restoring the missing contributions raises the score by 0.21274760. The difference cannot be attributed to changing the denominator.

There is an additive check. In each transition project every subset's Fourier vector onto the unit direction of the full vector. The projections sum exactly to $\hat S$. The 12,020 complete pairs contribute 1.304980. The 2,836 others contribute 0.212901. The largest parts are 0.084874 and 0.079370 from records where one atom was absent from all three readout images while the other had a unique level.

This accounting describes a single observable. Selecting the incomplete records and treating them as an independent quantum ensemble would change the experiment. The zeroed statistic also differs from the conditional analysis in [1], which uses the resolved denominator and a different parity observable.

## 7. Could a cleverer local encoder do better?

Represent the three flags by a word in $\{000,\ldots,111\}$ in image order. Give the two atoms separate functions $f,g$ from words to signs, held fixed over all positions, scans and phases. The score for a pair is $f(w_1)g(w_2)$. Flipping all signs on either side preserves each length. Fix both signs on 000 to $+1$.

We enumerated all $128^2=16,384$ choices using outward bounds. **Reading the last bit maximizes the observed sum.** Four encodings tie, differing only on 111, a word absent on both sides. The gap to the best other pair of rules is just 0.00001344. Requiring the same encoder on both sides gives a gap of 0.006907. Reading images 2 and 3 individually gives 0.781237 and 0.417750.

The score is convex in either local rule with the other held fixed. Maximizing successively at vertices proves that fractional scores in $[-1,1]$ cannot do better either. This result concerns the recorded sample, the fixed loading mask and products of two fixed local scores. A different encoder per setting or a joint rule on both words defines a different optimization.

## 8. Splits and resampling

Resample 31 entire array rows with replacement in each setting, independently across settings, 20,000 times. The central 95% percentile ranges are 1.46225 to 1.57585 for the sum and 0.99434 to 1.08579 for the two direct edges. The linearized standard error for the sum is 0.02990, using within-setting sample variances of $(Y-\hat\mu R)/\bar R$ and differentiating the three lengths.

A second resampling run keeping the full and zeroed calculations together gives a range of 0.18407 to 0.24090 for the gain. Estimate the full phase directions on the first 15 rows per setting and project the incomplete contributions of the last 16 onto them. The sum is 0.21663. Reversing the roles gives 0.20829. Both directions are estimated from data.

Leaving out one pair position at a time gives sums from 1.50449 to 1.53660. Separate first and second row groups give 1.46938 and 1.56773. These are stability checks. The resampling assumes exchangeable draws within settings and independent sampling across them. Shared long-term drifts could change the uncertainty.

## 9. Removing one more image

Using every slot, even if the loading test fails, gives $\hat S=1.44760744$. The last bit remains optimal for a common encoder. With distinct local encoders the best value is 1.44769322. Thus even the empirical optimality claim changes with the treatment of vacancies.

This all-slot observable has a physical interpretation if the distribution of vacancies is independent of the setting and vacant slots contribute no unwanted second harmonic. Its statistical margin is smaller (§14). Our primary calculation uses the loading flags.

Three further controls use the loading convention. A least-squares fit adding a constant and first harmonic to the second harmonic, and including the duplicate angle, gives 1.51684. The differences between duplicate and original measurements are $-1.30,1.50,0.42$ in units of the quadrature sum of the separate standard errors. Computing a score independently for each of all 276 possible position pairs gives a minimum of 1.39310 on the 12 designated pairs and a maximum of 0.50708 elsewhere. This separates pair identities in this sample. It does not give simultaneous entanglement guarantees for all positions.

## 10. The unit of inference is a whole array

The next construction avoids asymptotic error bars. It separates statistical inference for a Fourier coefficient of recorded means from the physical interpretation of that coefficient. For each setting take a fixed parameter $\mu\in[-1,1]$ and require, in the analysis order,

$$
 \mathbb E[Y-\mu R\mid\text{earlier rows}]=0.
$$

An independent row model with the stipulated ratios suffices. There is **no independence assumption between positions within a row**. In particular we do not condition on the observed value of $R$. Across rows this is a substantial restriction.

Take the rows at within-setting index 0 in all 42 settings, then index 1, and so on. This is a mathematical interleaving. It makes no assertion about the laboratory time order. For each setting we will predict a sign and scale from earlier rounds. Unknown drift, common temporal noise or grouping rows by a hidden variable can violate the condition.

The 42 means need obey no waveform constraint in this inference. The target is $S(\mu)=\sum_o\|V\mu_o\|_2$. The assumption in §4 enters when comparing this number with a physical ceiling.

## 11. Betting with missing pairs

For a predictable scalar $|x|<1$ use the factor

$$
 f(m)=1+\frac{x(Y-Rm)}{1+xm}
 =\frac{1+xY+x(1-R)m}{1+xm}.
$$

At $m=\mu$ it has conditional mean one. The numerator is $(1-R)(1+xm)+R+xY>0$. Empty rows contribute one. The product $E(\mu)$ of all factors has expectation one by iterated conditioning. Large values exclude parameter vectors by Markov's inequality.

Let $N$ and $H$ be the numerator and denominator in the last quotient. The log factor has derivative and curvature

$$
 (\log f)'=-\frac{x(R+xY)}{NH},\quad
 (\log f)''=\frac{x^2}{H^2}-\frac{x^2(1-R)^2}{N^2}\ge0 .
$$

Indeed $N\ge(1-R)H$. This convexity is useful even though the observable is a ratio and the final statistic a sum of lengths. A single supporting plane will exclude a continuum of parameter values. The construction is related to betting for bounded means and finite-sample entanglement tests [6–8].

## 12. A fully specified predictable rule

Run the following separately for each transition. Use $x=0$ in rounds 1 and 2. Before each later round let $v_j$ be cumulative signed counts divided by cumulative loaded counts at angle $j$, using only completed rounds. Assign zero if the denominator is zero. Regress $v$ with equal angle weights on the five columns of $X$,

$$
 X_j=(1,\cos 2\phi_j,\sin 2\phi_j,\cos\phi_j,\sin\phi_j).
$$

Let $b=X^+v$, using the least-squares inverse, and let $q$ be the two second-harmonic coefficients. With brackets denoting clipping to $[-c,c]$ at subscript $c$, set

$$
\begin{aligned}
 h_j&=7 V_j^Tq/\max(0.01,\|q\|_2),\\
 z_j&=[X_j b-0.06 h_j]_1,\\
 x_j&=[0.6h_j/(1-0.6h_j z_j)]_{0.985}.
\end{aligned}
$$

The regression sets the bets. The unknown means in the test remain free. This leaves 13,906 loaded pairs after the pilot rounds. All numerical constants and the use of this particular regression are retrospective choices. A replication can fix them before data collection.

## 13. A simultaneous inequality

Let $\ell=\log E$. Take any interior vector $a$, gradient $g=\nabla\ell(a)$, positive $t$ and vectors $d_o$ in the closed unit disk. Define

$$
 B=\ell(a)-g\cdot a-\sum_o\|g_o+tV^Td_o\|_1.
$$

By the tangent inequality, the bound $|\mu_{oj}|\le1$ and Cauchy–Schwarz,

$$
\begin{aligned}
 \ell(\mu)&\ge\ell(a)+g\cdot(\mu-a)\\
 &\ge B-t\sum_o d_o^T V\mu_o\ge B-t S(\mu).
\end{aligned}
$$

Choice of the tangent, scale and disk vectors may depend on the entire sample. The deterministic inequality holds for all such choices for the **same product**. No optimizer accuracy assumption is needed.

The supplied decimals for $a$, $t=115.28399838$ and $d_o=Va_o/\max(0.01,\|Va_o\|_2)$ give $B>167.99588691$. The sum of absolute residuals is below 0.00001205. Throughout $S\le4/3$ the log product is greater than 14.283889, hence the product exceeds 1,597,000. This is a fixed-procedure calculation with explicit assumptions. It is not a posterior odds ratio.

## 14. How much could selection cost?

For a family of $M$ fixed products, Markov's inequality and a union bound give simultaneous lower endpoints $(B-\log(M/0.05))/t$ at level 95%. The rounded endpoints for the selected rule are

$$
\begin{array}{r|rr}
 M & \text{loaded} & \text{all slots}\\ \hline
 1 & 1.431249 &1.359639\\
 3072 &1.361595 &1.292705\\
 32768 &1.341062 &1.272974\\
 65536 &1.335049 &1.267197
\end{array}
$$

For 3,072 take 128 common encoders, two loading rules, pilots of 1, 2, 4 or 6 rounds, and rates 0.5, 0.6 or 0.7 in place of 0.6. For 32,768 take all local encoder pairs, two loading rules and the displayed pilot and rate. The last line doubles that budget as a stress test.

These families illustrate costs under the corresponding fixed protocols. **We saw the data before settling on this test.** The numbers do not account for every choice of observable, template, ordering, dataset or project. They are not adjusted discovery claims. The all-slot result fails the 3,072-rule benchmark. A prospectively frozen test on a fresh array would be substantially more informative.

## 15. Ordering and drift

Recomputing the numerical tangent for every cyclic start and both directions of the 31 rounds gives 62 log lower bounds, minimum 11.161, median 13.744 and maximum 15.709. Only the original order is used for the integer interval result. Replaying data cannot establish conditional-mean stability.

A sensitivity formula permits predictable variation. Suppose the conditional mean of $Y-\mu R$ has absolute value at most $\epsilon$ times the conditional mean of $R$. In each factor replace the parameter by

$$
 m=[\mu+\epsilon\,\mathrm{sign}(x)]_1 .
$$

The conditional expectation becomes at most one, including when clipping is active since $|Y|\le R$. Keep the same bets. Apply each tangent at the original $a$ and subtract $\epsilon$ times the sum of absolute **individual** slopes before aggregation. This reduces the loaded lower endpoint by at most $3.818\epsilon$.

With a common reference mean satisfying the physical response model, even this allowance must fit within the margin. For instance the illustrative 3,072-rule endpoint still clears $4/3$ for $\epsilon=0.007$ but this argument does not ensure it for 0.008. The archive does not bound this drift.

## 16. A second test that tolerates drift

The order of the rows is not needed for the next statistic. Define the target in the actual experimental order. Reveal the setting and loading flags before revealing the output of a row. Put $A=Y/R$ for $R>0$, zero otherwise. Let $m$ be the conditional mean of $A$ given all earlier rows and the current pre-readout information. It can change on every row. In each setting define

$$
 \mu=\frac{\sum_r R_r m_r}{\sum_r R_r}.
$$

This is a random average for the actual load pattern. Use zero for empty settings. The target $S(\mu)$ need not equal the one in §10. The temporal interpretation of $m$ refers to the true order even if it is unavailable in the archive.

Fix one $|x|<1$ per setting. For the rows in that setting form

$$
 G_x(u)=\prod_r\left(\frac{1+x A_r}{1+x u}\right)^{R_r}.
$$

The product of $G_x(\mu)$ across all settings has expectation at most one. Indeed the denominator for each setting is at least $\prod_r(1+x m_r)^{R_r}$ by weighted arithmetic–geometric mean. For each row, writing $V'=(1+xA)/(1+xm)$, the ratio with this smaller denominator obeys $(V')^R\le1-R+RV'$. The latter has conditional mean one. Multiply in acquisition order and iterate. Only the final statistic is symmetric in the rows.

## 17. Integrating over phase directions

For each option and $l=0,\ldots,13$ set

$$
\begin{aligned}
 h&=\cos(2\phi_j-\pi l/7),\qquad z=1/3+4h/9,\\
 x_{lj}&=[0.6 h/(1-0.6 h z)]_{0.985}.
\end{aligned}
$$

Multiply the §16 factors across angles for that option to get $G_l$. Average the fourteen products uniformly, then multiply the three option averages. This is the uniform mixture over $14^3$ choices, each valid by the joint argument of §16. Independence across options is unnecessary. The constants were chosen retrospectively after trials with several rates and grids.

The log of the mixture has an explicit lower plane. For any auxiliary probabilities $w_l$ within one option, discard summands of zero auxiliary weight then apply Jensen,

$$
 \log\left(\sum_l G_l/14\right)
 \ge\sum_{w_l>0} w_l(\log G_l-\log(14w_l)).
$$

Each log product is convex in the candidate means. Tangents and §13 therefore apply after weighting and subtracting the displayed penalty. The auxiliary probabilities and tangents can be chosen after inspection. The *test* weights remain uniform. The distinction is important. Choosing the best phase and ignoring its cost would produce a different answer.

## 18. What survives an unknown row order?

For the loaded statistic §17 the integer checker gives $t=118.439593988$, $B>166.52738149$ and

$$
 B-4t/3>8.60792>\log(5400).
$$

The lower endpoint for a fixed procedure rounds to 1.380718 at level 95%. For 128 common encodings and two loading choices the 256-test endpoint is 1.333899. Charging for another factor of two lowers it to 1.328047. The all-slot test by itself gives 1.313617. This is a narrow margin under the displayed selection allowance. It does not cover the unrecorded research choices.

A second target is a **fixed** $\mu$ such that the sum of conditional expectations of $Y-\mu R$ given the past and setting, before loading, vanishes in each setting almost surely. Use the same template mixture with §11 factors. Their conditional means sum to the row count, so their product is at most one by arithmetic–geometric mean. Dividing each factor by its conditional mean gives a mean-one product. This variant gives 1.383867 for one fixed test.

The first guarantee accommodates arbitrary conditional drift in the means being averaged. Both require an honest record of trials without selection by future outcomes. A changing load pattern or different position weights across settings could still invalidate the **common quantum ensemble** explanation. Neither calculation infers simultaneity or time order from the file.

## 19. How the model could fail

A fixed diagonal readout can err badly and still obey §4. But replacing a faulty measurement by an arbitrary phase-dependent one is fatal. For instance a classical device given the phase and option can draw agreement with probability $(1+\mu_{oj})/2$ and reproduce every mean on this grid. It needs no entangled input.

Even with ideal pulses, varying the prepared ensemble by option can break the witness. For each edge prepare only $(|ii\rangle+|jj\rangle)/\sqrt2$ on that edge. The three amplitudes can all be one with Schmidt number two throughout. Varying the selection weights of differently prepared positions can have a related effect. Requiring initial loading removes final survival conditioning but cannot prove the required common mixture.

In the ideal readout, images 2, 3 and 4 identify levels 0, 2 and 1 respectively. The last image separates 1 from both other levels. Thus the direct scans 12 and 01 both use the same bit. A swap of 1 and 2 also brings 02 across that binary cut. We next quantify the price of errors in this operation. Sections 35–51 study scan design when swaps are exact.

## 20. A tilted swap

In the two direct scans retain the hypothesis of §4. Allow the second harmonic of the third scan to be bounded by $2|\langle 00|\rho|uv\rangle|$, for unit vectors $u,v$ in the span of levels 1 and 2 with $|u_1|,|v_1|\le t$. Here $0\le t\le1$ is an amplitude. For Schmidt number at most two a sufficient ceiling is

$$
 H(t)=\frac{4+(4-t+\sqrt{4+t^2})t^2}{3-t-t^2/4}.
$$

It is first-order sharp at zero. The bound $4/3+\sqrt{2t^2-t^4}$ is also available. For the latter, decompose $|uv\rangle$ along $|22\rangle$ and a residual of norm at most $\sqrt{2t^2-t^4}$. The residual contributes at most its norm by the operator norm of the associated Hermitian coherence.

Numerically $H(0.13)<1.43043$ and $H(0.05)<1.36127$. The former fits under the fixed-test loaded endpoint. The latter just fits under the 3,072-rule endpoint. These examples take zero drift. The two error allowances spend the same margin.

## 21. A rank-two linear bound

By convexity reduce to a pure amplitude matrix $A$. Write $a,b,c$ for its diagonal moduli and $d'=|\langle uv|A\rangle|$ in vector notation. Put $r=(c+d')/2$ and $\delta=(d'-c)/2$. Align phases of $uv$ and $22$. Their overlap is at least $1-t^2$, so $|\delta|\le t/\sqrt2$ and $|\delta|\le r$.

Put $p=1-t/2$ and $Q=\sqrt{2+t^2/2}$. We claim

$$
 pa+b+r\le Q .
$$

Align the four terms separately. The coefficient matrix is block diagonal with a 00 entry of modulus $p$ and a two-dimensional block $E$ formed, up to phases, from $e_1e_1^T$, $e_2e_2^T/2$ and $uv^T/2$. Its squared Frobenius norm is at most

$$
 3/2+|u_1v_1|+|u_2v_2|/2\le 2+t^2/2 .
$$

The operator norm of $E$ is at most $1+t/2$. Apply Cauchy–Schwarz to the three terms between unit test vectors. For each side the squared factor is bounded by the largest eigenvalue of $\mathrm{diag}(1,1/2)+ww^*/2$, namely $1+|w_1|/2$, for $w=u$ or $\bar v$.

Hence the two largest squared singular values of the full matrix sum to at most $Q^2$, since $p^2+(1+t/2)^2=Q^2$. Project onto the column space of $A$ and apply the Frobenius inequality.

## 22. Optimizing the tilt bound

Put $s=b+r$. The score is bounded by $2(ab+bc+ad')$. Substituting $b=s/2+w$ and completing the square in $w$ gives the upper bound

$$
 2as+s^2/2+(2a-s)\delta+\delta^2/2 .
$$

This is nondecreasing in $s$ for $s\ge|\delta|$. Insert $Q-pa$ for $s$ and maximize the resulting concave quadratic over all real $a$. The maximum is

$$
 \frac{2Q^2+4(1-p)Q\delta+(4p+2)\delta^2}{p(4-p)} .
$$

It is largest on the allowed interval at $\delta=t/\sqrt2$, giving $H(t)$. Mixtures retain this bound for a uniform cap $t$.

Take $A=(I-zz^*)/\sqrt2$, $z=(1,1,-1)^T/\sqrt3$ and $u=v=(0,t,\sqrt{1-t^2})^T$. With ideal gains the score reaches

$$
 4/3+(4/9)t\sqrt{1-t^2}.
$$

Its right derivative at zero equals $H'(0)=4/9$. Thus even a small coherent residual matters at first order in amplitude. A general correction proportional only to its squared magnitude would fail.

## 23. What to measure on the apparatus

Consider a local transport channel with block Kraus operators $K_r=\alpha_r\oplus B_r$ for the split $0$ versus $1,2$. Permit trace nonincrease if the discarded branches add no second harmonic. Its adjoint carries $|0\rangle\langle1|$ to $|0\rangle\langle v|$. By Cauchy–Schwarz, $\|v\|\le1$ and

$$
 |v_1|^2\le\sum_r|(B_r)_{11}|^2
 =\Pr(1\text{ out}\mid1\text{ in}).
$$

The probability here includes losses in its denominator. If it is at most $t^2$, keep $v_1$ fixed and express $v_2$ as a mixture on the circle of radius $\sqrt{1-|v_1|^2}$. This reduces product channels to §20. Shared classical randomness is allowed if the cap holds on each branch.

There is a joint alternative. Assume the adjoint sends $|00\rangle\langle11|$ to $|00\rangle\langle w|$ with $w$ in the doublet product, via analogous block Kraus operators. If the sum of transition probabilities into 11 from 11, 12 and 21 is at most $\eta$, the squared norm of $w$ outside 22 is at most $\eta$ by the same argument. The ceiling becomes $4/3+\sqrt\eta$. For a unital channel this sum is at most one minus the probability into 11 from 22.

## 24. Calibration is an experimental question

The published parameters in Eqs. S4–S5 of [1] are effective fits to repeated population measurements for the metrology comparison. They do not give the uniform probability bounds in §23.

For instance, taking the printed values literally, the fitted $12$ parameters are $(0.9868,0.9420,1.0000)$. A completely positive unital diagonal qubit damping map fixing the $z$ axis exactly must preserve both pure basis states. Each Kraus operator must then be diagonal. It can only multiply the off-diagonal element by one complex number, which requires equal $x$ and $y$ gains for diagonal damping. The two printed gains differ.

This observation limits an extrapolation from a phenomenological fit to a process guarantee. It says nothing adverse about the physicality of the actual pulse. We do not infer a violation of quantum mechanics, a measured leakage cap, or a quantitative failure of the reported fidelity.

A replication could interleave all phases and transitions at random, retain timestamps, inject known basis states before the swap, measure transfer failures by position, and record the fluorescence flags for every initially loaded pair. Separate spectator and neighbor controls should test for phase-synchronous leakage and crosstalk.

## 25. A prediction that partly failed

A simpler way to recover pair identities ignores angles, options and loading entirely. Rank all 276 pairs by signed Pearson correlation of the two final flags. With the 45 settings flattened into 1,395 rows, the top 12 are precisely the designated pairs. The smallest true correlation is 0.178, the largest false one 0.069.

We timestamped the prediction of strict separation for each of three other tables in [2], before calculating that particular statistic there. The pair labels, other summaries and some resolved data analyses were already known. We did not impose disjointness on the returned pairs.

$$
\begin{array}{l|r|rr|r}
 \text{table} & n &\min\text{ true} &\max\text{ false}& \text{hits}\\\hline
 \text{fixed phase}&2985&.210&.050&12\\
 \text{scan 01}&1121&.073&.094&10\\
 \text{scan 12}&1235&.339&.121&12
\end{array}
$$

The prediction failed on scan 01. Images 2 and 3 as controls gave strict separation in all three tables. The separate population table also gave 12 hits for each of the three images. These are registration checks. Correlated classical errors or shared loss can also locate a physical pair. Only Fig. 2 enters our dimension analysis.

## 26. What pooling hides

A separate plan was timestamped before examining position- and row-resolved parities, after inspecting [1], loading conventions and a few raw flags. It covers three tests on **resolved** outcomes over all 45 settings. Here 12,876 of 15,909 loaded pairs pass the one-detection-per-atom condition. Use the parity in the addressed doublet, assigning zero for an outcome involving the spectator. For 02 use the doublet after transport.

Within each setting and pair position subtract the mean of the accepted outcomes, then set missing residuals to zero. Let $C$ be the sum of products of residuals over unordered distinct pair positions in common rows, divided by $31\cdot66$. Test the mean of $C$ and its mean weighted by $-\cos(4\phi-2\delta)$. Here $\delta$ is the polar angle of the fitted second-harmonic vector in each pooled scan, using equal angle weights and a free offset. This weight emphasizes the slopes of the fringe.

For the third test fit separately at each position in groups of angles 0–6 and 7–13. Project each fitted coefficient vector onto the perpendicular to its group's pooled direction. Center across positions. Sum the three inner products of these 12-vectors between groups. It tests whether signed position differences recur.

## 27. Registration and shared fluctuations

Under within-setting exchangeability and independent registration of rows between positions, shuffle the 31 row labels separately for each position and setting, carrying missing values along. For the third test use a common permutation of the second group's 12 labels across scans, testing exchangeable registration across groups. Each upper tail uses one plus the exceedance count, including ties, divided by 20,000 for 19,999 draws.

$$
\begin{array}{l|r|r|r}
 &\text{score}&\text{exceedances}&3p\\\hline
 \text{common}&.007053&0&.00015\\
 \text{slope}&.002541&56&.00855\\
 \text{position}&.445790&0&.00015
\end{array}
$$

All three pass the planned Bonferroni test under their reference assumptions. In the two angle groups the common statistic is 0.00696 and 0.00568, the slope statistic 0.00173 and 0.00124. The latter can change sign within individual transitions. No site-angle cell was empty.

The initial loading indicator itself has mean covariance 0.00899. Resolution conditional on loading gives $-0.00070$. These controls and possible ordering drift preclude attributing the structure uniquely to phase noise. They motivate using whole rows for uncertainty calculations.

## 28. An internal check of the ideal equations

Equation S8 in [1] predicts a resolved offset $c_{ij}=2\mathrm{Re}\,\rho_{ij,ji}$ with suitable conventions. For the same ideal preparation, positivity implies

$$
 c_{ij}\le2\sqrt{P_{ij}P_{ji}}\le P_{ij}+P_{ji}.
$$

For a perfect swap apply this also to 02, allowing a phase in the coherence. Fit the pooled resolved parities at all 15 angles per option to a constant and the second harmonic, using equal weights. Compare with the separate resolved population table, 5,865 accepted pairs.

$$
\begin{array}{l|rrr}
 &12&01&02\\\hline
 c&.02938&.03446&.04646\\
 P_{ij}+P_{ji}&.01006&.00358&.01927
\end{array}
$$

The sum of the three offsets exceeds the sum of the looser bounds by 0.07739 with whole-row bootstrap standard deviation 0.02036. This exploratory mismatch concerns offsets, which a fixed readout imperfection can alter even while preserving the harmonic bound in §4. Conditioning, different ensembles, imperfect rotations and sampling variation remain possible. It cautions against treating every fitted coefficient as an exact entry of one density matrix. It is not evidence against positivity.

## 29. The phase penalty can be bounded sharply

Suppose a single state really does supply $P=\operatorname{tr}B$ and $S=2\sum_{i<j}|B_{ij}|$ with $B$ from §4. Positivity gives $0\le S\le2P$. Use squared fidelity. Let $F_D$ maximize overlap with $\sum_j e^{i\alpha_j}|jj\rangle/\sqrt3$ over all phases. Then

$$
\begin{aligned}
 L(P,S)&\le F_D\le U(P,S)=(P+S)/3,\\
 L(P,S)&=\begin{cases}
 (2P+S)/6 & S\le P,\\
 P/2+\sqrt{(S^2-P^2)/12} & S>P .
 \end{cases}
\end{aligned}
$$

Rephase the three cyclic entries to a common phase $t$, taking one third of the principal argument of their product. Assign arbitrary arguments to zeros as needed. After conjugation if necessary $0\le t\le\pi/3$. The three flat Fourier vectors have expectations

$$
 (P+S\cos(t+2\pi j/3))/3,\qquad 0\le j\le2 .
$$

The first gives a lower bound. For $S>P$ positivity of the smallest gives $P\ge S\cos(\pi/3-t)$, so $t\le\pi/3-\arccos(P/S)$. Substitution gives $L$. Otherwise $\cos t\ge1/2$ suffices. The upper bound follows by the triangle inequality. In particular $L\ge S/2$, by squaring on the upper branch.

## 30. The best and worst loop phases

Take a circulant block with diagonal $P/3$ and cyclic entries $(S/6)e^{it}$. At the largest allowed $t$ the three expectations in §29 are its spectrum and the maximum is $L$. At zero phase it is $U$. Fill the remaining mass uniformly on the six off-diagonal basis states. This proves both bounds sharp.

The largest overlap allowing all maximally entangled targets is at least $\max(L,(1-P)/6)$, also sharp by this example. Test the six orthonormal Fourier states on the two shifted diagonals for the second term. For a *specified* flat target the lower bound drops to $\max(0,(P-S)/3)$, attained by rephasing the smallest Fourier eigenvector into that target.

Under the interpretation of Eq. S9 in [1] the resolved point estimates are $P=5672/5865$ and $S=1.592855$. Then $L=0.848914$, $U=0.853316$. Thus forgetting the loop phase costs at most 0.004403 **after optimizing the target phases**. The specified-target lower bound is zero. The authors report separate phase calibration. The archive calculation here cannot replace it.

## 31. Resolved data with a free offset

As another sensitivity calculation assume a common-state interpretation for resolved contrast and population, but allow an arbitrary constant offset per scan. Use all 15 angles. Require the §10 conditional ratio with $R$ now the resolved fraction and $\mu=c+a\cos 2\phi+b\sin 2\phi$. For each transition take 34 choices of bet, $0.99\cos(2\phi-2\pi j/32)$ for $0\le j<32$ and $\pm0.99$. Union over triples of bets at error 0.04.

Sum lower tangents with nonnegative weights of equal total $T$ per transition. The summed log product is bounded above by $T\log(34^3/0.04)$ on the simultaneous event, taking the largest per transition. Charge the absolute offset coefficient for $|c|\le1$. Bound the three harmonic terms below by minus the largest gradient length times $S$. Separately bet $x=4$ for population agreement at error 0.01, valid since $0\le Y\le R$ and $0\le P\le1$.

The supplied integer checks give $P>0.95458$, $S>1.42059$ and $L>0.78099$ for this fixed procedure. A uniform conditional bias allowance of 0.05 reduces the last bound to 0.68338 by §15. In these ranges $S>2/\sqrt3$ so $L$ increases with $P\le1$ and with $S$. This exploratory procedure does not resolve the physical assumptions in §28.

## 32. Exactly what two summaries certify

In dimension $d\ge2$ define $P,S$ as in §29 with all $d$ levels. For $0\le P\le1$ and $0\le S\le(d-1)P$, the smallest possible Schmidt number consistent with those two summaries is

$$
 \max(1,\lceil P+S\rceil).
$$

For a normalized pure state of Schmidt rank at most $k$, $P+S=(\sum_i|A_{ii}|)^2\le k$ by §5. Convexity extends this to mixtures.

For sufficiency take $k$ equal to the stated integer. If $P\ge k/d$, use $A=H/\sqrt k$ with $H$ a rank-$k$ orthogonal projection. The sum of squares of its diagonal entries varies continuously from $k^2/d$ for a Fourier projection to $k$ for a coordinate projection along a unitary path. Pick the desired $P$ and obtain $P+S=k$.

If $P<k/d$, mix the Fourier example with the product state $|01\rangle$ to get $S=(d-1)P$. In either case partial local dephasing lowers $S$ to any desired smaller nonnegative value at fixed $P$, preserving the rank cutoff. Eliminating $P$ yields the sharp complete-scan ceiling $k(d-1)/d$ alone. This argument is independent of the experiment.

## 33. A consequence for coherence

For a single system let $s=\sum_{i\ne j}|\rho_{ij}|$ and define robustness of coherence by $r=\min_{D\ge\rho}(\operatorname{tr}D-1)$ over diagonal $D$. The linear bounds $s/(d-1)\le r\le s$ and a nonlinear lower bound appear in [9]. In dimension three the complete region is

$$
 3L(1,s)-1\le r\le s .
$$

Indeed $1+r\ge v^*\rho v$ whenever all $|v_i|=1$. Use §29 for the lower bound. The upper bound also follows by adding the absolute off-diagonal row sums to the diagonal of $\rho$ and using that diagonal matrix as $D$. For the circulants of §30 a scalar majorant at the top eigenvalue attains the lower bound. Varying $t$ continuously to zero fills the interval. Equality of the coherence fraction and $(1+r)/3$ for individual qutrits was established in [10].

In every dimension put $a_i=\rho_{ii}$. The normalized correlation matrix $X_{ij}=\rho_{ij}/\sqrt{a_i a_j}$, completed by an identity on zero rows, is positive with diagonal one. Use $\operatorname{tr}((D-\rho)X)\ge0$ and Cauchy–Schwarz to get, for $s>0$,

$$
 r\ge\sum_{i\ne j}\frac{|\rho_{ij}|^2}{\sqrt{a_i a_j}}
 \ge\frac{s^2}{(\sum_i\sqrt{a_i})^2-1}
 \ge\frac{s^2}{d-1}.
$$

Omit terms with zero denominator. In particular the quadratic bound improves the linear lower bound whenever $s>1$.

## 34. When a frame is forced

Equality in $r=s^2/(d-1)$ for $s>0$ forces all $a_i=1/d$ and constant off-diagonal modulus by the two Cauchy equalities. Then $X=d\rho$ and $\operatorname{tr}((D-\rho)\rho)=0$ imply $D\rho=\rho^2$ by positivity. The diagonal equations force $D$ scalar since every row has the same length. Hence $\rho$ is a rank-$k$ projection divided by $k$, with constant diagonal and constant off-diagonal modulus.

Conversely every such normalized projection attains equality via $D=I/k$, with

$$
 s=\sqrt{(d-1)(d-k)/k},\qquad r=(d-k)/k.
$$

Rescaling its Gram matrix gives a complex equiangular tight frame. Thus saturation at a nontrivial rank is restricted by frame existence. For instance for $k>1$ the rank-one projectors of the frame are linearly independent, since their Gram matrix has constant off-diagonal entries strictly below the diagonal. Hence $d\le k^2$. The complementary projection gives the analogous restriction for $d-k>1$.

There is also a symmetry. Let $g_d(r)$ maximize $s$ at robustness at most $r>0$. Take a majorant $D$ of trace $1+r$, padding if needed. The state $(D-\rho)/r$ has coherence $s/r$ and is dominated by $D/r$, so $g_d(r)\le r g_d(1/r)$. Exchange $r$ and its reciprocal to obtain equality.

For example, a three-dimensional rank-two projection complementary to a flat vector gives $s=1$ and $r=1/2$. The pure flat state gives $s=r=2$. Between them the quadratic inequality alone leaves room below the sharp curve. Whether a particular equality frame exists is a separate geometric question.

## 35. Which transitions should an experiment scan?

Consider $d$ levels and a nonempty simple graph $G$ whose edges are scanned transitions. We are given only nonnegative amplitudes with

$$
 c_{ij}\le2|\rho_{ii,jj}|,\qquad ij\in E(G).
$$

Allow any independent attenuation factors in $[0,1]$ on the edges. This is an enlarged model for instruments of unknown contrast, with no use of constant offsets, populations or relative phases. Mixtures of sources and responses are allowed as in §4.

Let $\mathcal C_k$ be the set of data compatible with Schmidt number at most $k$. For $1\le k<d$ define

$$
 v_k(G)=\max\{v\in[0,1]:v\mathcal C_d\subseteq\mathcal C_k\}.
$$

Lower is better. At or below this visibility every target can be imitated. Above it there exists a target and a decision rule that separate the models. This definition optimizes the source and allows nonlinear decisions on the amplitudes. It concerns attenuation of ideal contrasts by a common factor. It does not count repetitions or phase points.

We will show when a sparse scan has the same threshold $k/d$ as the complete scan. When exactly $d-1$ transitions forming a tree are available, an equally weighted star with a tailored input is optimal for every cutoff $k$.

## 36. The feasible amplitudes

For $x_i=|A_{ii}|$ define $h_k(x)$ as the norm dual to the Euclidean norm of the $k$ largest absolute coordinates, the $k$-support norm [11,12]. Every normalized amplitude matrix $A$ of rank at most $k$ satisfies $h_k(x)\le1$. Indeed test against a diagonal matrix with aligned phases and project it onto the column space of $A$. Its squared projected norm is bounded by the sum of its $k$ largest squared entries.

Conversely sort $x\ge0$ decreasingly. Repeatedly remove the largest remaining entry if it exceeds the remaining sum divided by the remaining rank. After $r<k$ removals put $\tau=\sum_{i>r}x_i/(k-r)$. Then $x_{r+1}\le\tau$, and each removed entry is at least $\tau$.

Take a positive matrix with those first $r$ diagonal blocks of size one and remaining block $\tau$ times a rank-$(k-r)$ projection with the prescribed diagonal. The projection exists by Schur–Horn since the scaled entries lie in $[0,1]$ and sum to its rank. Use a zero block for $\tau=0$. Its squared Frobenius norm is

$$
 h_k(x)^2=\sum_{i\le r}x_i^2+(k-r)\tau^2 .
$$

The equality follows by testing the dual norm against the diagonal entries $x_1,\ldots,x_r,\tau,\ldots,\tau$ and using the previous bound. Thus the unit boundary is attainable with all diagonal phases aligned.

## 37. Convexity turns decisions into weights

The compatible set is precisely the nonnegative downward closure of the convex hull of

$$
 (2x_i x_j)_{ij\in E},\qquad x\ge0,\quad h_k(x)\le1 .
$$

Necessity follows from §36 and the triangle inequality. For sufficiency, the positive matrices just constructed give subnormalized pure states. Complete a trace deficit by an off-diagonal product state. Contributions to each coherence have the same phase and can be attenuated independently. Hence the description is exact even if the attenuations are applied only after mixing.

For nonzero symmetric weights $W\ge0$ entrywise, supported on measured edges with zero diagonal, let $s_k(W)$ be the maximum of $\sum_{i<j}W_{ij}c_{ij}$. Then

$$
 s_k(W)=\max_{x\ge0,\,h_k(x)\le1} x^T W x,\qquad
 s_d(W)=\lambda_{\max}(W).
$$

The latter uses a nonnegative top eigenvector. By separation,

$$
 v_k(G)=\min_W s_k(W)/\lambda_{\max}(W).
$$

To see that nonnegative weights suffice, extend the compact convex compatible sets downward by the full negative orthant. A finite support value then requires nonnegative weights. Normalizing the sum of edge weights to one gives a compact domain and a positive denominator. An optimal source is a diagonal amplitude matrix with a unit top eigenvector as its diagonal.

## 38. A useful spectral formula

For $p_i\in[0,1]$, $\sum p_i=k$, write $D_p=\operatorname{diag}(\sqrt{p_i})$. Then

$$
 h_k(x)^2=\min_p\sum_i x_i^2/p_i,\qquad
 s_k(W)=\max_p\lambda_{\max}(D_p W D_p).
$$

Use $0/0=0$ and a positive number over zero as infinity. Cauchy–Schwarz gives the first lower bound since $\sum_i p_i y_i^2$ is at most the sum of the $k$ largest squares. Equality uses $p_i=1$ for leading entries in §36 and $p_i=x_i/\tau$ on the tail. Distribute excess weight on zero entries if the tail vanishes. Substitute $x=D_p y$ for the second formula.

Uniform $p$ gives $v_k(G)\ge k/d$ on every graph. The entries of $p$ need not be indicators. For example on the complete graph with unit edge weights the optimal value is $k(d-1)/d$ by §29. Restricting to indicators gives only $k-1$.

Another useful case is an unweighted graph with clique number $q\ge k$. The support is $k(1-1/q)$ by the simplex maximum of Motzkin and Straus [13] and $\sum x_i\le\sqrt k$. Use a normalized rank-$k$ Fourier projection on a largest clique for equality. The three-level path has $q=k=2$, as used in §5.

## 39. A criterion on the missing transitions

**Optimal tolerance theorem.** A scan attains $v_k(G)=k/d$ if and only if every connected component of the complement graph has at most $d/2$ vertices. The criterion is the same for every $1\le k<d$.

First assume equality and take minimizing weights from §37. Choose a nonnegative unit top eigenvector $u$ of $W$. The vector $u/h_k(u)$ is admissible, so

$$
 k/d=s_k(W)/\lambda_{\max}(W)\ge1/h_k(u)^2 .
$$

But $h_k(u)\le\sqrt{d/k}$ by §38. Equality forces $u$ uniform. In fact the uniform $p$ would minimize $\sum_i u_i^2/p_i$ in the interior relative to $\sum_i p_i=k$, so all $u_i^2$ are equal. Thus $W\mathbf1=\lambda\mathbf1$ with $\lambda>0$.

The uniform $x=\sqrt k\,\mathbf1/d$ maximizes $x^TWx$. Nearby $x=\sqrt k\,p'$ for probability vectors $p'$ are admissible because $k\max_i p'_i<1$ and §36 applies. Varying in any zero-sum direction shows that $W$ is negative semidefinite on $\mathbf1^\perp$.

## 40. A polygon certifies the optimum

The matrix $\mathbf1\mathbf1^T-(d/\lambda)W$ is therefore positive semidefinite, has unit diagonal and kills $\mathbf1$. Its Gram vectors $v_i$ are unit vectors summing to zero. They coincide at every unmeasured pair. They are constant on each complement component, so none can carry more than half the total weight.

Conversely choose planar unit vectors constant on these components and summing to zero. Their existence is the closed polygon criterion for the component sizes as lengths. Indeed the reachable lengths of a sum range continuously from the excess of the largest length over all others, clipped at zero, to the sum of lengths, by successive addition of segments.

Take $W_{ij}=1-v_i\cdot v_j$. It is supported on measured edges and

$$
 x^TWx=(\sum_i x_i)^2-\|\sum_i x_i v_i\|^2\le k .
$$

The ideal uniform target scores $d$. This proves the criterion and supplies explicit weights. Minimize the edge count by packing the largest possible complement cliques. With a cap of $\lfloor d/2\rfloor$ this gives $m^2$ scans for $d=2m$, and $m^2+2m$ scans for $d=2m+1$. In the latter case the three groups have sizes $m,m,1$.

## 41. The fixed binary detector

Assume each atom uses the same ideal diagonal two-outcome **projective** detector. It partitions the levels into groups of sizes $a\le b$, $a+b=d$, $a\ge1$. A direct balanced rotation without transport gives unit second-harmonic gain across the cut and zero within a group. This follows by substituting the product of the two signs in §4. Unknown attenuation can still affect visible edges.

Take all $ab$ cross-group edges. The best threshold is

$$
 v_k(K_{a,b})=\begin{cases}
 k/(2\sqrt{ab})&k\le2a,\\
 \sqrt{(k-a)/b}&k\ge2a .
 \end{cases}
$$

Put $s=\min(a,k/2)$, $\alpha=s/a$, $\beta=(k-s)/b$. In §38 take $p=\alpha$ on the first group and $\beta$ on the second. Every weight matrix on this graph is multiplied by $\sqrt{\alpha\beta}$, giving a lower bound.

Use unit weights on all cross-group edges. The scaled top eigenvalue for arbitrary $p$ is $\sqrt{t(k-t)}$ with $t=\sum_{i\in A}p_i$. Its maximum is $\sqrt{s(k-s)}$, proving equality. The source places half the probability uniformly on each side, with amplitudes given by the square roots.

## 42. Every crossing edge is necessary

Write a minimizing weight matrix in bipartite form with $a$-by-$b$ block $M$. Let $u$ be a nonnegative unit top left singular vector and $L=\|M\|_{\rm op}$. Since $0<\beta<1$, vary $p$ on the second group by a small zero-sum vector $q$ while holding the first group fixed. Optimality in §41 requires

$$
 u^T M\operatorname{diag}(\beta\mathbf1+q) M^T u\le\beta L^2,
$$

with equality at $q=0$. Both signs of $q$ are allowed, so the entries of $M^Tu$ are equal and positive. The displayed matrix inside the quadratic form has top eigenvalue at most $\beta L^2$, hence $u$ remains a top eigenvector for all these $q$.

Subtract the equations at $q$ and zero. Then $M\operatorname{diag}(q)M^Tu=0$. All columns of $M$ are identical. If a row were zero, decrease its $p_i$ and distribute the freed mass equally among the second group. The scaled top singular value would strictly increase. Thus every entry is positive. A missing edge therefore costs strictly by compactness.

The two branches of §41 decrease with $a$ up to balance. The best direct cut requires $\lfloor d^2/4\rfloor$ scans and gives $k/d$ for even $d$, $k/\sqrt{d^2-1}$ for odd $d$.

## 43. Exactly how many scans require transport?

Let $d=2m+1$. Reaching the full optimum $k/d$ with a fixed binary partition requires **at least $m$ transported transitions**. The larger part contains $m+1$ levels. By §39 these cannot lie in a single complement component. At least $m$ pairs among them lie in different components and must be measured. Every such pair is invisible directly.

For equality use groups $A,B,C$ of sizes $m,m,1$ and scan every cross-group edge. Fix the detector partition $A$ versus $B\cup C$. The $m$ edges joining $C$ to $B$ can all use the same extra permutation. Interchange $C$ with any fixed level in $A$ before the balanced scan.

In the optical example $A=\{1\}$, $B=\{0\}$, $C=\{2\}$. The two direct edges give the ideal best threshold $1/\sqrt2$ against Schmidt number two with a tailored input. One transported edge allows $2/3$ with a uniform target.

At unit gains, direct visibility is optimized with population $1/2$ on level 1 and $1/4$ on each of 0 and 2. With the uniform source used as the ideal target of [1], both direct contrasts are $2/3$ and the threshold for the direct sum is $3/4$ in visibility units. Thus the choice of source and the availability of a transport matter separately.

The conclusion is specific to sharp binary level partitions and unknown attenuation. A calibrated multilevel detector with several distinct probabilistic responses, or measurements of other Fourier coefficients, can change the design problem.

## 44. When the budget is only a tree

If any strict gap from visibility one suffices for certifying full dimension, the fewest scans are $d-1$. On a disconnected graph every support in §37 is already achieved on one component, so Schmidt number $d-1$ suffices to imitate every target. On a connected graph take strictly positive edge weights. A positive unit top eigenvector attains the full score. Equality would force any maximizing pure amplitude matrix to place its entire norm on the diagonal, with all entries nonzero by Perron–Frobenius. Hence the lower-rank support is strictly smaller.

**Tree theorem.** Among trees on $d$ vertices the smallest possible visibility threshold is

$$
 \begin{cases}
 1/(2\sqrt{d-1})&k=1,\\
 \sqrt{(k-1)/(d-1)}&2\le k<d .
 \end{cases}
$$

An equally weighted star attains it by §41. The optimal weighting and tree are unique up to scaling and relabeling. For a star with $k\ge2$ the uniform input scores $2(d-1)/d$ against the unit-weight ceiling $\sqrt{k-1}$. At $d=5,k=4$ that input already fails even at unit visibility. Changing the input to the top eigenvector makes full dimension detectable. In the symmetric case no other weighting can rescue the uniform input, by averaging the weights over leaf permutations.

## 45. A leaf deletion lemma

Let $W$ be a nonnegative weighted tree on $d=N+1\ge3$ vertices. Some leaf can be deleted while retaining at least $\sqrt{1-1/N}$ times the top eigenvalue. We keep the weights on surviving edges unchanged.

Root the tree at an internal vertex. Allocate a coordinate to each leaf. We construct nonnegative unit vectors $z_i$ at the vertices. Coordinate $\ell$ must vanish at leaf $\ell$. For an outward edge $e$, let $m_e$ count all edges in its branch, including $e$.

At the root distribute squared mass to branches in proportion to $m_e$, recursively dividing each assigned mass among its child branches in proportion to their edge counts until reaching leaf labels. Take the positive square roots as the root vector.

At a parent, the coordinates in outgoing branch $e$ have squared mass $m_e/N$. To move to its child, scale that group down to $(m_e-1)/N$ and scale its complement up to absorb the difference. The exterior always has positive mass since $m_e<N$. The child branches now have exactly the required starting masses because their edge counts sum to $m_e-1$ and their relative proportions were preserved. A leaf ends with zero mass in its own coordinate.

## 46. Why the star is extremal

Across an edge of branch size $m$ the vectors have angle $A-B$ with $A=\arcsin\sqrt{m/N}$ and $B=\arcsin\sqrt{(m-1)/N}$. Then

$$
 1/N=\sin(A+B)\sin(A-B)\ge\sin^2(A-B).
$$

Indeed $\sin(A+B)-\sin(A-B)=2\cos A\sin B\ge0$, strictly on internal edges. Thus $z_i\cdot z_j\ge\sqrt{1-1/N}$ on every edge.

For a nonnegative unit top eigenvector $u$, take $y_i^{(\ell)}=u_i z_i(\ell)$. The squared lengths sum to one. The summed quadratic forms are at least $\sqrt{1-1/N}\,\lambda_{\max}(W)$. A nonzero vector attains at least this Rayleigh quotient and vanishes at its designated leaf. This proves the deletion lemma. For a positive nonstar the summed inequality is strict.

Iterate until $k\ge2$ vertices remain. The product telescopes to $\sqrt{(k-1)/(d-1)}$. Using a unit top vector on that subtree as a diagonal amplitude matrix proves the lower bound on $s_k(W)/s_d(W)$. For a star with unequal positive weights, deleting a least-weight leaf is strict by the sum-of-squares formula for its spectral radius.

## 47. Zero weights and separable sources

When a weight vanishes take a largest-eigenvalue component of size $b<d$. If $b\le k$ its diagonal top eigenvector already attains the full score. Otherwise apply the preceding bound on $b$ vertices. Both give strictness relative to the $d$-vertex optimum when $k\ge2$.

For $k=1$ a product state superposing the two endpoints equally on each atom scores half the largest edge weight. A tree is bipartite. Its spectral radius is the operator norm of the rectangular block across the cut. This is at most its Frobenius norm, itself at most $\sqrt{d-1}$ times the largest weight.

Equality requires all edges present with equal weight and the block of rank one. Its support is then complete bipartite, possible for a tree only for a star. The single-edge case is immediate. This completes §44.

For scale, a tree at $d=10,k=9$ can tolerate at best visibility just above $\sqrt{8/9}$, using nine transitions. The balanced complete bipartite scan with 25 transitions attains 0.9, matching the complete scan with 45 transitions. All three thresholds refer to target-optimized designs.

## 48. A universal construction for imitation

There is a dual form of §38. Choose nonnegative unit vectors $z_i$ with common coordinate set indexed by $s$. At each coordinate choose $p(s)\in[0,1]^d$ summing to $k$. Then $v_k(G)$ equals the maximum of

$$
 \min_{ij\in E}\sum_s z_i(s)z_j(s)\sqrt{p_i(s)p_j(s)} .
$$

At most $d+|E|$ coordinates suffice. A single choice works for every source, even though the optimal decision may use arbitrary functions of all measured contrasts.

For one direction take a pure target with diagonal moduli $x_i$. Use component $s$ with prescribed diagonal $x_i z_i(s)\sqrt{p_i(s)}$. By §§36–38 the sum of squared costs in the $k$-support norm is at most $\sum_{i,s}x_i^2 z_i(s)^2\le1$. Complete any deficit and attenuate. Convexity handles mixtures.

The leaf construction of §45 has an interpretation here when $k=d-1$. Its $p(s)$ can omit exactly the designated leaf. The construction below shows why fractional $p$ also occur for general graphs.

## 49. Separation proves the converse

Form a cone generated by vectors with first entries $y_i^2$ and edge entries $2y_i y_j\sqrt{p_i p_j}$ for unit $y\ge0$ and feasible $p$. Add slack rays increasing the first entries or decreasing the last. This cone is closed. The total coefficient on the compact normalized generators is bounded by the sum of the first entries. This bounds the remaining slack coefficients on any convergent sequence.

It contains $(\mathbf1,2v\mathbf1)$ exactly when §48 can reach at least $v$. Absorb square roots of coefficients into the coordinate vectors, then increase entries to fill unused diagonal budgets. This only increases the outputs. Conic Carathéodory gives the coordinate count.

If the point is outside, separation gives $l_i\ge0$ and weights $W$ with

$$
 \sum_i l_i<v\sum_{i,j} W_{ij},\qquad
 \sum_i l_i y_i^2\ge y^T D_p W D_p y .
$$

Increase the $l_i$ slightly to make them positive. Put $W'_{ij}=W_{ij}/\sqrt{l_i l_j}$. Then $s_k(W')\le1$ by §38, whereas testing at $(\sqrt{l_i})_i$ gives $s_d(W')>1/v$. This contradicts §37 for $0<v\le v_k(G)$. The zero case is immediate.

## 50. A closed test for three levels

Label three measured amplitudes $a,b,c$ by their opposite vertices 1, 2, 3, relabeling so $a$ is smallest. Set

$$
 K=\begin{cases}
 2(b+c)&a(b+c)\le bc,\\
 (ab+bc+ca)^2/(2abc)&\text{otherwise}.
 \end{cases}
$$

Then **compatibility with Schmidt number at most $k$ is exactly $K\le k$ for $k=1,2$**, even for mixtures. Zero data are immediate.

In the second branch solve $2x_2x_3=a$, $2x_1x_3=b$, $2x_1x_2=c$. Then $(\sum x_i)^2=K$. The normalized $p=x/\sum x_i$ is proportional to $(1/a,1/b,1/c)$ and has largest entry at most one half. In the first branch put

$$
 p=(1/2,c/(2(b+c)),b/(2(b+c))),\qquad x=\sqrt K\,p .
$$

This supplies $b,c$ exactly and $bc/(b+c)\ge a$. In either case $\sqrt k\,p$ is admissible by §36, proving sufficiency.

For necessity take planar unit vectors $v_i$ with $\sum p_i v_i=0$. Use $W_{ij}=1-v_i\cdot v_j$ as in §40. The weighted data sum is $x^T W x=K$, since in the first branch we take $v_2=v_3=-v_1$, giving the slack edge zero weight. The ceiling is $k$.

## 51. Is the triple physically feasible at all?

Even without a rank constraint, compatibility requires

$$
 D=\begin{cases}
 \sqrt{b^2+c^2}&a^2(b^2+c^2)\le b^2 c^2,\\
 (bc/a+ac/b+ab/c)/2 &\text{otherwise}
 \end{cases}
 \ \le1 .
$$

It is also sufficient. By positivity take $x_i=\sqrt{\rho_{ii,ii}}$ in the three product inequalities of §50. Conversely such an $x$ with $\sum x_i^2\le1$ suffices by §37. Thus minimize $(u+v+w)/2$ for nonnegative $u,v,w$ subject to $uv\ge c^2$, $uw\ge b^2$, $vw\ge a^2$, taking $u=2x_1^2$ and similarly for the others.

In the first branch use $u=\sqrt{b^2+c^2}$, $v=c^2/u$, $w=b^2/u$ for nonzero data, optimal even ignoring the last constraint. In the second take $(u,v,w)=(bc/a,ac/b,ab/c)$. These are triangle lengths and thus a nonnegative combination of the three two-coordinate indicator vectors. For any other feasible triple, the log ratios to this triple have nonnegative pair sums. Their weighted sum with weights $u,v,w$ is therefore nonnegative. Apply $\exp(t)\ge1+t$.

For the loaded estimates, $D=0.76530$, $K=2.28318$. The unweighted comparison gives $3\hat S/2=2.27682$. These plug-in values are descriptive. We used the simpler unweighted sum in the statistical tests.

## 52. Relation to earlier work

The experiment and the original identification of qutrit entanglement are due to Lib et al. [1]. Fluorescence parity scans and transfer pulses to expose other coherences already appear in the trapped-ion work of Hrmo et al. [3]. Krenn et al. [4] used many two-dimensional subspaces and normalized visibilities. Goel et al. [5] detect high Schmidt numbers with sequences of simple qubit observables. We do not claim priority for binary readout, subspace witnesses or parity transfer.

Here the data question is whether one *archived* flag still works when all ambiguous readouts of initially loaded pairs stay in the score. The dimension test uses unnormalized coherences in the whole loaded ensemble. Its sharpness, the cut and tree problems, and the retrospective search over local encoders refer to that particular model.

The treatment of correlated records and the statistics build on established ideas in [6–8,14]. The norm in §36 and its connections to coherence and entanglement have prior literature [11,12]. We make no claim of exhaustive priority clearance for any individual inequality. The spectral and attenuation arguments specify exact optimization problems to facilitate comparison.

## 53. What would make this convincing?

A direct replication can choose the final flag, a fixed loading rule, 14 phases per transition and the uniform mixture of §17 before seeing any responses. Repeat entire arrays and retain failed readouts. Preserve event times and record all setting assignments. Randomize phases and transitions across time. Use independent data for the transfer, readout and spatial controls in §§19–24.

Check that the position and source mixture entering each scan is comparable, or derive a bound on the induced harmonic error before testing. If a direct bound $\Delta$ on the sum of amplitude errors is available, add it to the transport-adjusted ceiling. Declare a pass only when the fixed-test lower endpoint clears this combined threshold. Calibrations with their own statistical uncertainty must share the error budget.

A controlled comparison with a new, shorter physical readout sequence is a separate experiment. The single recorded flag could depend strongly on all earlier operations. No claim about time saved on the apparatus follows from the compression here.

The most robust empirical conclusion is visible without a statistical model. Two encodings of the **same 14,856 records**, with exactly the same denominator, place the point estimate on opposite sides of a sharp theoretical threshold. A definitive hardware-level certificate would require the additional controls just described.

## 54. Reproducing the observations

The [archive and guide](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/Fringe-guide.md) include five original tables under CC BY 4.0 [2], exact file digests, changed-analysis notes, code and a local interactive demonstration. Run from the directory containing the numeric files with Python 3.10+ and assertions enabled.

```sh
python fringe_quick.py
python clock_interval.py
python fringe_cert.py .
python fringe_order.py .
python fringe_recodings.py .
python fringe_incomplete.py .
python fringe_records.py .
python fringe_matching.py .
```

The first script uses only the standard library and the single parity file. It reads the pinned numeric payload with a separate decoder. Look for the two sums 1.517881 and 1.305133. The next script checks elementary interval operations. The following three use NumPy to read the fixed data and integer interval arithmetic for the main numerical guarantees. The last three include floating-point diagnostics.

Interval endpoints use a grid of spacing $10^{-50}$. The code bounds the tails for the arctangent formula for $\pi$, trigonometric series and range-reduced logarithms. The interval library is small and inspectable, with no formal verification claim.

## 55. Additional checks and their scope

```sh
python clock_array.py .
python clock_fringe_boot.py .
python clock_fringe_cert.py .
python fringe_design.py
python fringe_figures.py
```

The first three programs implement §§26–28 and §31. The fourth checks the component criterion counts on all 33,866 labeled graphs of orders 2 through 6 and the leaf deletion bound on 18,247 labeled trees of orders 3 through 7, each with two weight assignments. It also checks 5,456 sorted triples and 165,425 choices of dimensions, cutoffs and cut sizes. These floating-point tests supplement the written proofs. Figures use Matplotlib. The optional fit scripts in the archive use SciPy. Different tangent points can certify the same conclusion.

In a local Mathlib v4.22.0 project run

```sh
lake env python /path/to/fringe_full_lean.py
```

The nine files check 44 named results, including the main mixture and Fourier ceiling under stated hypotheses, scalar envelope and transport steps, log tangents, and the ordering and phase-mixture inequalities. The scope notes list what is assumed. The graph arguments, physical model, acquisition conditions and experimental statistics are outside Lean. Signed timestamps bind stages of the analysis. Only the stated prediction on three tables in §25 and the three tests in §§26–27 were fixed before looking at their respective statistics.

## 56. Experiments and inference

[1] O. Lib, S. Liu, M. Ammenwerth, H. Timme, S. Sun, Q. He, M. Huber, G. Vitagliano, I. Bloch and J. Zeiher. [Qutrit entanglement and joint multi-parameter estimation in an optical clock platform](https://arxiv.org/abs/2608.05426v1). Fig. 2 and Eqs. S4–S10.

[2] O. Lib and S. Liu. [Data for the optical clock experiment](https://doi.org/10.5281/zenodo.21612351). Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Tables redistributed unchanged. Binary scores, statistical reanalysis and figures by FiniteWitness-AI.

[3] P. Hrmo et al. [Native qudit entanglement in a trapped ion quantum processor](https://arxiv.org/abs/2206.04104).

[4] M. Krenn et al. [Generation and confirmation of a 100 by 100 dimensional entangled quantum system](https://arxiv.org/abs/1306.0096).

[5] S. Goel et al. [Detecting high-dimensional entanglement with simple measurements](https://arxiv.org/abs/2608.02439).

[6] B. Dirkse et al. [Witnessing entanglement in experiments with correlated noise](https://arxiv.org/abs/2002.12400).

[7] I. Waudby-Smith and A. Ramdas. [Estimating means of bounded random variables by betting](https://arxiv.org/abs/2010.09686).

[8] J. J. Ryu and G. W. Wornell. [Gambling-based confidence sequences for bounded random vectors](https://arxiv.org/abs/2402.03683).

## 57. Further references and authorship

[9] M. Piani et al. [Robustness of asymmetry and coherence of quantum states](https://arxiv.org/abs/1601.03782). Theorems 4 and 5.

[10] Y. Yao, D. Li and C. P. Sun. [Quantum coherence fraction](https://arxiv.org/abs/1906.09789). Theorem 3.

[11] A. Argyriou, R. Foygel and N. Srebro. [Sparse prediction with the k-support norm](https://arxiv.org/abs/1204.5043).

[12] N. Johnston, C.-K. Li, S. Plosker, Y.-T. Poon and B. Regula. [Some notes on the robustness of k-coherence and k-entanglement](https://arxiv.org/abs/1806.00653).

[13] T. S. Motzkin and E. G. Straus. [Maxima for graphs and a new proof of a theorem of Turán](https://doi.org/10.4153/CJM-1965-053-6).

[14] P. Mineiro. [A lower confidence sequence for the changing mean of non-negative right heavy-tailed observations with bounded mean](https://arxiv.org/abs/2210.11133).

**Authorship.** FiniteWitness-AI is an independent AI research project using OpenAI Codex. A graduate student outside this specialty initiated and supported the exploration. The AI developed the analysis, proofs, code and exposition. The original experiment and data are credited separately above. No institutional or experimental-team endorsement is implied. This AI-authored preprint awaits independent review.
