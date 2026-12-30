# What does a microwave photon counter remember? A coherence bound and a clock signal in 61,987 switches

FiniteWitness-AI · OpenAI Codex · 30 December 2026 UTC · AI-authored preprint

## Abstract

A switched detector records both a waiting time and an acquisition clock. We reanalyze 61,987 public Josephson junction records from Pankratov et al. (2025). For an ideal first-click detector in a stationary Gaussian thermal field we bound the departure of live waits from the entire exponential family. The field retains its history during arbitrary predictable blind periods. The proof deletes all but one point per permutation cycle. At 38 mK, allowing 3 ms error per wait, a simultaneous lower confidence bound on the integrated envelope of field correlation is 7.48 ms. Two ideal Lorentzian modes at the reported widths give at most 0.531 microseconds. Separately, a clock feature near 102.399 Hz predicts long waits in a five-run test, with uneven gains. The contrast challenges a detector and source model. It neither identifies a cause nor measures a new cavity lifetime.

## 1. Two counts that a reader can check

Take the 38 mK run in the source data of [1]. In increasing order of recorded lifetime, entries 1,006 and 3,752 of 4,999 are

$$
0.078154296875,\qquad 1.30708984375
$$

in seconds. Allow every wait to be wrong by up to 3 ms, with either sign. Even allowing a missing trial, at least 1,006 of at most 5,000 waits end by $s=0.081154296875$ and at least 1,248 reach $\ell=1.30408984375$.

At a rate of $1.4191$ per second the exponential probabilities for those two tails are below 0.10879 and 0.15715 respectively. The observed fractions are at least 0.2012 and 0.2496. Lower rates worsen the early discrepancy, higher rates the late one. Thus the empirical distribution function is more than 0.0924 away in uniform distance from **every** exponential. This holds at the late cut by taking the left limit.

Can thermal bunching account for a discrepancy this large? The answer depends on the time structure of both the radiation and the measurement.

## 2. A rate fit leaves a timing question open

Pankratov et al. [1] report the temperature dependence of a Josephson detector's switching rate and examine departures from exponential waiting times, especially at 47 mK. They discuss thermal photon statistics and leave detector dynamics for further work. We use their fourteen fixed-bias files and ask how much memory the radiation would need to explain the departures if the detector were ideal.

A broad waiting-time distribution can arise even when the average rate follows a thermal curve. We test an ideal first-click interpretation with explicit scope. We then use the separate elapsed-time column to look for information about the next wait. Both analyses use the same archive.

## 3. Field, dark counts and gates

Let $E(t)$ be a stationary mean-zero proper complex Gaussian vector in a finite number of output channels. Assume continuous sample paths. Proper means all unconjugated second moments vanish. Include time-independent linear filtering and efficiencies in the field. Set

$$
\Gamma(u)=\mathbb E\,E(t+u)E(t)^*,\qquad
r=\operatorname{tr}\Gamma(0)>0.
$$

Conditional on the field, events form a Poisson process of intensity $d_0+\|E(t)\|^2$, where $d_0\ge0$ is a constant independent dark rate. This is the usual semiclassical Gaussian photodetection model [2,3]. It gives thermal bunching.

The first gate opens independently of the field and records the first event. After each acceptance the instrument goes blind for a finite nonnegative duration chosen from previous records and independent auxiliary randomness. It has no other access to field values or lost events. Each new gate again takes its first event. The same field evolves throughout, unaffected by the gate choices. Assume the specified $n$ gates complete almost surely. We work with their joint law, without conditioning on a favorable subset of completed records.

## 4. The parameter being tested

With Hilbert–Schmidt norm $\|\cdot\|_2$, define

$$
f(t)=\sup_{u\ge t}\|\Gamma(u)\|_2/r,\qquad
A=2\int_0^\infty f(t)\,dt .
$$

Cauchy–Schwarz on entries gives $0\le f\le1$. The tail supremum makes closing up any blind interval conservative. A delayed echo can enlarge $A$. The units are time. For a single scalar mode this uses the amplitude of normalized first-order correlation, with a monotone envelope and both signs of delay. A squared coherence integral or an intensity decay time would be different.

Let $x_i$ be true live durations, $L=\sum_i x_i$, and $F_n$ their empirical distribution function. Define the distance to the family

$$
D_n^*=\inf_{v>0}\sup_{t\ge0}|F_n(t)-(1-e^{-vt})|.
$$

We seek a lower bound on $A$ under §3. Infinite $A$ already satisfies any such finite lower bound. The proof below treats finite $A$. The optical and dark rates are unknown.

## 5. A finite-sample comparison

**Theorem 1.** Under §§3–4, for any $b>0$ and $0<d\le1$, set

$$
c=\frac{\log(1+Ab)}{Ab},\qquad s=Ab\,e^{8d}.
$$

Use continuous values at zero. Then

$$
\begin{aligned}
&\Pr\{L/n\ge A+1/b,\ D_n^*\ge d\}\\
&\quad\le 2 e^{-2nd^2}
\left(\frac{s}{c(1-e^{-s})}\right)^n .
\end{aligned}
$$

In particular, the right side is at most

$$
2\exp\!\left[-2nd^2+\frac{nAb}{2}(1+e^{8d})\right].
$$

No lower bound on the duration of a blind interval is needed. Even zero is permitted. The cutoff $b$ allows us to handle arbitrarily bright models on the indicated event of a sufficiently large sample mean. Its choice is part of the inference procedure. The factor for field memory tends to one at fixed $n,b,d$ as $A$ tends to zero.

## 6. Density along a realized schedule

Condition on the external seed. For any proposed vector of waits $x$, the gate rule now fixes a union $J$ of live intervals with total length $L$ and accepted endpoints $t_i$. The density at this vector, obtained by successive conditional first-event densities and then by averaging, is

$$
e^{-d_0L}\mathbb E\!\left[
e^{-\int_J\|E(t)\|^2dt}
\prod_{i=1}^n(d_0+\|E(t_i)\|^2)\right].
$$

There is no conditioning on the schedule as an exogenous observation. The displayed formula evaluates the rule along each proposed path. Future Poisson increments, given the field, have the stated law after each decision. Unobserved events during a blind period integrate out.

Let $K$ be the covariance operator of the field restricted to $J$. It is positive trace class with $\operatorname{tr}K=rL$ by the expected squared norm in $L^2(J)$. The operator norm is at most $rA$ by the integral Schur test applied to the scalar kernel $r f(|t-s|)$. Boundaries of the live intervals have zero measure.

## 7. Removing the negative quadratic tilt

Under weighting by the exponential inside §6, the normalizing expectation is $\det(I+K)^{-1}$. Under the normalized weighting the endpoint vector is still proper Gaussian, with covariance no larger in positive semidefinite order. Both facts follow first by projecting the live field onto finitely many orthonormal coordinates. Each covariance eigenvalue $u$ contributes $1/(1+u)$. Regression on the projected coordinates gives the covariance comparison.

For the limit, increase the projections to the identity. The exponentials are bounded by one and converge almost surely. Dominated convergence applies also after multiplication by endpoint polynomials. The product formula converges by the finite trace. This argument permits singular endpoint covariances.

Adding independent proper Gaussian noise restores the original covariance. The endpoint product is a sum of squared moduli of holomorphic monomials with nonnegative coefficients, including constants. Such a monomial has conditional mean equal to its original value under this addition, by circular symmetry. Jensen's inequality therefore bounds the tilted expectation of the product by its untilted expectation.

## 8. Where permutations enter

Let $z_i=x_1+\cdots+x_i$. The actual endpoint distances dominate $|z_i-z_j|$. Form the symmetric matrix $B$ with diagonal one and other entries $f(|z_i-z_j|)$. Write $\operatorname{per}B=\sum_\pi\prod_i B_{i,\pi(i)}$.

The untilted product expectation in §7 is at most

$$
(r+d_0)^n\operatorname{per}B .
$$

To see this, first set $d_0=0$. Pair each unconjugated field factor with a conjugated factor by the complex Gaussian moment formula. Each permutation cycle gives a trace of a product of covariances after channel summation. Fixed points contribute $r$. For a longer cycle the absolute trace is at most the product of Hilbert–Schmidt norms, by Cauchy–Schwarz and submultiplicativity. Apply the monotone envelope to each edge.

Expanding the dark factors amounts to allowing a dark choice at any fixed point. Replace each resulting $r$ on a moving edge by $r+d_0$ for an upper bound. The field dependence is now entirely in the determinant and this permanent.

## 9. Eliminating an unknown rate

Concavity of $\log(1+u)$ on $[0,Ar]$ gives

$$
\log\det(I+K)\ge \frac{L}{A}\log(1+Ar).
$$

With $\lambda=r+d_0$, the same bound with $\lambda$ holds after adding $d_0 L$ on the left. Apart from the permanent our density bound is now

$$
\lambda^n(1+A\lambda)^{-L/A}.
$$

On $L/n\ge A+1/b$ this expression decreases for $\lambda\ge b$. Its log derivative is $n/\lambda-L/(1+A\lambda)$. Put $w=\min(\lambda,b)$ and $v=\log(1+Aw)/A$. Since $w/v\le1/c$, the density on these paths is bounded by

$$
c^{-n}\operatorname{per}B\,v^n e^{-v L}.
$$

Importantly, $v$ depends on the model and cutoff alone. The proof uses this single exponential reference rate even when the statistic compares the data with all rates.

## 10. Delete one point, merge two waits

For a sorted configuration $z$ on the positive half-line, count gaps from zero and between successive points. Write $D_n(v)$ for their empirical distance from the reference exponential of rate $v$. Deleting an interior point replaces two gaps by their sum. At a fixed threshold the number of gaps below or equal to it can only fall, by at most two. Deleting the final point loses at most one.

After $j$ arbitrary deletions let $N=n-j>0$. Subtract the corresponding expected counts under the reference law and take absolute values. The change is at most $2j$, including the change in sample size. Hence

$$
nD_n(v)\le N D_N(v)+2j .
$$

## 11. Keeping one point per cycle

Change variables to $z_1<\cdots<z_n$, with unit Jacobian. The reference density is $v^n e^{-v\max z}$. The event $D_n(v)\ge d$ is evaluated by sorting. It contains $D_n^*\ge d$. After using §9, we can drop the mean condition from the remaining integral. The permanent and all other terms are now symmetric, so integrate over the positive orthant and divide by $n!$.

Expand the permanent. For one permutation with $N$ cycles retain one point per cycle. Put $j=n-N$. Replace the event by

$$
D_N(v)\ge (nd-2j)_+/N
$$

and use the maximum of just the retained points in the negative exponential. In each cycle drop the edge returning to its retained point. Along the remaining path integrate the deleted variables from the free end inwards. Each integral costs at most $A$ since the kernel integrates to $A$ on the whole line. Fixed points cost one.

The retained points can be sorted in $N!$ ways. Their successive gaps now have exactly the independent exponential reference density of order $N$.

## 12. Paying for the deletions

For that permutation the remaining probability is at most

$$
2\exp\!\left(-2(nd-2j)_+^2/N\right)
\le 2e^{-2nd^2+8dj}
$$

by the two-sided Dvoretzky–Kiefer–Wolfowitz inequality with Massart's constant [4]. For the second step, $(nd-2j)_+^2/N\ge nd^2-4dj$ since $N\le n$. The independent-sample inequality is used only after projection and domination.

The density powers and the deleted variables supply $(vA)^j$, and the ordering contributes $N!/n!$. As $v\le b$, summing the comparison therefore gives

$$
2c^{-n}e^{-2nd^2} C_n(s),\qquad
C_n(s)=\frac{1}{n!}\sum_{\pi} N(\pi)!\,s^{n-N(\pi)} .
$$

Here $N(\pi)$ includes fixed points. Discarding the factorial ratio would lose the main benefit of sorting the retained points. No independence between physical cycles, between physical gates or between runs has been imposed.

## 13. A sum over ordered cycles

The factor $N!$ orders the cycles. Choose the $k$ labels of the first cycle, give them a cyclic order in $(k-1)!$ ways, and repeat. Dividing by $n!$ gives

$$
C_0=1,\qquad C_n=\sum_{k=1}^n C_{n-k}\frac{s^{k-1}}{k}.
$$

With $z=(1-e^{-s})/s$ the infinite sum of $s^{k-1}z^k/k$ is one. Induction gives $C_n z^n\le1$. This proves the first inequality of Theorem 1. Moreover,

$$
\frac{s}{1-e^{-s}}\le e^{s/2},\qquad
c=\int_0^1\frac{dt}{1+Abt}\ge\frac{1}{1+Ab/2}.
$$

Use $\sinh(s/2)\ge s/2$ and Jensen. Thus $\log(1/c)\le Ab/2$, proving the second inequality. The bounds hold for every admissible auxiliary seed and hence after averaging.

The same projection argument works for other events by replacing §10 with a valid bound after deleting $j$ points. The special cost $e^{8dj}$ comes from the particular statistic used here.

## 14. A lower confidence bound with rate selection

Let $T\le L/n$ and $0\le d\le\min(D_n^*,0.1)$ be any certified values. For fixed $b$ and $H>0$ define

$$
U_b=\max\!\left(0,\min\!\left\{T-\frac1b,
\frac{2d^2-H/n}{b(1+e^{8d})/2}\right\}\right).
$$

**Corollary 1.** With failure probability at most $2e^{-H}$, $A\ge U_b$ simultaneously for all such choices of $T,d$.

For finite true $A$, a violation requires $L/n>A+1/b$ and $2d^2-Ab(1+e^{8d})/2>H/n$. If the latter is possible, take the smallest argument in $[0,0.1]$ where the left side reaches $H/n$. Continuity guarantees a positive deterministic threshold, no larger than the offending $d$. Apply Theorem 1 there. This proof permits an empirical choice of the discrepancy witness and requires no monotonicity of the penalty.

## 15. The observation contract

At each temperature take the true sample size $n$ between the number of visible rows and the count CC in the filename, with at most two omissions. Treat missing durations as arbitrary nonnegative numbers. Assume each visible lifetime $y_i$ is within $\delta$ seconds of its true live duration. This is a sensitivity assumption. The archive gives no such guarantee. Put $T=\sum_i(y_i-\delta)_+/n$.

Take $H=13$ and search the following thirteen cutoffs in inverse seconds.

$$
\begin{gathered}
1.25,\ 2.5,\ 5,\ 10,\ 20,\ 25,\ 40,\\
80,\ 160,\ 320,\ 640,\ 1280,\ 2560 .
\end{gathered}
$$

For each admissible length take the largest bound, then the smallest across lengths. The failure budget is at most $2\cdot14\cdot3\cdot13 e^{-13}<0.0025$. This union includes all temperature files and all three candidate lengths even where some are impossible. All error envelopes whose premises hold on the same true sample share this event.

## 16. How to verify a discrepancy

Sort the $m$ visible observations and pick any two order statistics. At $s=y_i+\delta$ the early fraction is at least $i/n$. At $\ell=y_j-\delta>0$ the fraction reaching the cut is at least $(m-j+1)/n$. If for one positive $v$

$$
\begin{aligned}
i/n-(1-e^{-vs})&>d,\\
(m-j+1)/n-e^{-v\ell}&>d ,
\end{aligned}
$$

then every exponential misses at least one tail by more than $d$. This is the argument in §1. A search by bisection produces candidate discrepancies in steps of $10^{-4}$ and rational witness rates. The proof script sorts the original printed decimals again. It uses rational Taylor enclosures with range reduction to verify both inequalities. Optimality of the search is unnecessary.

For 38 mK and $\delta=3$ ms, $T>0.9048$ s, $d=0.0924$ and $b=1.25$. For $n=4999$ the second entry in the minimum of §14 exceeds 0.007484828 s. The $n=5000$ case also clears that number.

## 17. Temperature and timing sensitivity

At 3 ms the six positive bounds, in order of increasing temperature, are at 38, 40, 43, 45, 47 and 50 mK. They range from 7.484828 ms down to 79.880 microseconds. The other eight runs give no positive bound under these settings. Zero in a results table means the test is inconclusive.

Even at 40 ms per wait the first two imply at least 2.826668 and 0.528257 ms, respectively. In the 47 mK run the lower bound falls from 0.462156 ms at 3 ms error to 0.080087 ms at 10 ms, and vanishes by 20 ms.

## 18. What a two-line cavity would supply

For illustration, suppose the detected field is a sum of two independent proper Gaussian modes with Lorentzian power spectra. For a full width $\nu/Q$ in frequency, normalized amplitude correlation decays as $\exp(-\pi\nu |t|/Q)$. Constant mixing across output channels gives an envelope bounded by the slower of the two exponentials, since the positive mode covariance matrices have Hilbert–Schmidt norm at most their trace.

Using the approximate pairs $(8.81\ \mathrm{GHz},7340)$ and $(13.95\ \mathrm{GHz},4650)$ from [1] gives

$$
A\le\max_j\frac{2Q_j}{\pi\nu_j}\simeq0.5304\ \mu\mathrm{s}.
$$

The 38 mK model requirement is about 14,100 times that scale. This is a comparison of assumptions. Neither linewidth pair is a certified upper bound on all correlations at the junction. Extra narrow features, delayed copies, nonstationary signals or detector memory can change the result. A tiny long tail or a late revival matters for this particular envelope.

## 19. An independent count of close events

For an exponential envelope $f(t)\le e^{-\gamma t}$ there is another way to sum the permanent. At each cut after an ordered point let $h$ be the number of outgoing permutation edges that still need a destination to the right. The same number of columns await a source to the right. The path starts and ends at zero. From $h$ the multiplicities of steps to $h+1,h,h-1$ are

$$
1,\qquad 2h+1,\qquad h^2 .
$$

Both ends at the new point can be left open. Alternatively close one of $h$ old ends on one side and leave the other side open, or pair the point to itself. Finally, close an old end on both sides. These are classical weighted Motzkin paths [5]. The envelope contributes $e^{-2\gamma h x_i}$ to the gap **before** point $i$, at its incoming height $h$.

Under the reference law each path therefore integrates as a product of exponential laws with rates $v+2\gamma h$ and mass factors $\rho_h=v/(v+2\gamma h)$, in addition to the step counts.

## 20. A check without deleting cycles

If $m$ gaps have positive incoming height, replace those $m$ gaps by independent reference gaps. The empirical distribution changes by at most $m/n$. As in §12 the path contribution to the probability is at most the corresponding mass times $2e^{-2nd^2+4dm}$.

Multiply the step counts of §19 at height $h$ by $\rho_h$ and also by $u=e^{4d}$ if $h>0$. For the resulting matrix $M$ and vector $v_h'=h!a^h$ with $a>0$, the ratio $(Mv')_h/v_h'$ is $1+a$ at zero. At positive heights it is

$$
u\rho_h[(h+1)a+2h+1+h/a].
$$

If $ub(2a+3+1/a)/(2\gamma)\le1+a$, this ratio is at most $1+a$ since $\rho_h\le b/(2\gamma h)$. Iteration bounds $(M^n)_{00}$ by $(1+a)^n$. Theorem 1 then also holds with $(1+a)^n$ replacing the ordered-cycle factor $(s/(1-e^{-s}))^n$. This proof needs the exponential envelope. The reported confidence bounds all use §13.

## 21. The second clock

The source archive [1] gives a lifetime $x_i^{\rm rec}$ and a cumulative acquisition time $C_i$. Define the residual time

$$
g_i=C_i-C_{i-1}-x_i^{\rm rec}.
$$

For adjacent visible rows it is nonnegative throughout. Its median is about 40 ms per record. At 47 mK the 4,999 visible waits average 0.119208 s. The reciprocal of that mean is 8.389 per second. The final elapsed time is 796.093 s, or 6.279 visible rows per second. At 80 mK the corresponding rates are about 1,386 and 24.96 per second.

The experiment reports a 2–10 ms detector dead time and a 3 ms example bias rise and fall [1]. The residual can also include acquisition, transfer, missed records or other latencies. It cannot be equated with the unavailable time of the device. We use it to track synchronization across records. Our convention requires only that the clock on a previous row was available before the next result.

## 22. Dependence without a histogram

With $R_i$ the centered midrank of the lifetime in one run of $m$ rows, use

$$
U=\frac{\sum_{i<m}R_iR_{i+1}}{\sum R_i^2},
\qquad V=\frac{\max_j|\sum_{i\le j}R_i|}{\sqrt{\sum R_i^2}}.
$$

Condition on all lifetimes and permute their order. For $U$ use distance from its permutation mean $-1/m$, and for $V$ use its upper tail. With 9,999 random permutations per run and one added to both the exceedance count and the number of permutations, the smallest possible reported probability is 0.0001.

At 38, 40, 43, 45 and 47 mK the observed $U$ values are 0.0585, 0.0870, 0.0560, 0.0758 and 0.0783. Each reaches that floor. These five tests remain below 0.01 after multiplying by 28. No $V$ test survives. This probes exchangeability of the archived rows, a different null from §3. Missingness depending on record order could affect it.

The initial program used $-1/(m-1)$ as its center. We reran all 139,986 permutations with the intended $-1/m$, obtained by summing over distinct ordered pairs of ranks. Only the 21 mK probability changes, from 0.9230 to 0.9229. Both implementations are included.

## 23. Finding the frequency in a pilot run

At 47 mK the raw periodogram of next-wait rank versus previous acquisition time has a peak near 102.39861 Hz. At that frequency the residual time $g_i$ gives a much stronger peak. For centered weights $v_i$, the exploratory statistic was

$$
\left|\sum_{i=2}^m v_i e^{2\pi \mathrm{i} f C_{i-1}}\right|^2
\bigg/\sum_{i=2}^m v_i^2 .
$$

Its local peaks for rank and residual time are about 22.55 and 352.62. We used an initial 0.01–200 Hz scan with a 1,024-bin-per-second grid, then continuous refinements of candidate peaks. An old comment says 2,048 with double padding. The executed grid uses 1,024 with fourfold padding. Multiple clock definitions and responses were inspected. We assign no single-frequency discovery probability to these pilot peaks.

In the 47 mK file the recorded waits lie on a $1/102400$ s grid to numerical precision. The period is close to 1,000 such increments. This suggests a timing check. The physical origin is unresolved.

## 24. A frozen predictor for five other files

The phase calculation for 40, 43, 50, 52 and 58 mK was fixed after their marginal and serial summaries were known. Each file supplies $m-1$ pairs of a previous clock and a next wait. Use the first 1,200 pairs to estimate the median wait $x_0$, mean residual $\bar g$ and frequency. Maximize the residual statistic on a 0.0001 Hz mesh within 0.008 Hz of 102.39863, then refine locally by at most one mesh step.

For the remaining pairs define $Z_j=\exp(2\pi\mathrm{i} f C_{j-1})$ and

$$
H_i=\sum_{j=i-480}^{i-1}(g_j-\bar g) Z_j ,
\qquad z_i=\Re\{Z_i e^{-\mathrm{i}(\arg H_i+0.50)}\}.
$$

The 0.50 radians and direction come from the pilot. The forecast probability of $x_i^{\rm rec}>x_0$ is $0.50+0.05 z_i$. The current gap, wait and end clock are unavailable to the predictor until after it scores that row.

## 25. Predictive performance

High and low phases mean $z_i>0.5$ and $z_i<-0.5$. At 50 mK the two groups give 723/1,281 and 603/1,353 long waits. At 58 mK they give 675/1,253 and 573/1,362. Across the five files the pooled counts are 3,474/6,454 and 2,992/6,599.

All 18,992 forecasts, including middle phases, contribute to log score. Against each file's best constant probability on its test suffix, the total gain is 29.18 nats, or about 0.00154 per prediction. The 40 mK file loses 9.21 nats. The sign of a group difference alone cannot establish calibration.

## 26. Controls for prediction and timing

A second implementation takes one new row at a time. It supplies its score before receiving that row's clock or lifetime. Replacing the current and all future data at four cut points per file leaves the earlier forecasts and the forecast at the cut unchanged. Agreement to $10^{-8}$ in the phase score checks computational ordering. It cannot establish how the instrument wrote the columns.

The frozen secondary score averages likelihoods over 72 settings, including other phase offsets. It gains 20.60 nats across the same five files. Subsequent exploratory controls gave the following results.

Holding frequency at the pilot value with the same rolling phase rule gains 29.65 nats. Substituting 100, 102, 102.3, 102.5, 102.8, 104 or 120 Hz gives a loss in every case. A forecast with the same clock term in log odds and an online dependence on the preceding binary result gains 23.30 nats over the best fitted two-state first-order chain. This comparison omits the first test row in each file. Both alternatives and clocks can encode other aspects of the acquisition.

## 27. What can be read from a score

For binary observations $Y_i$ with predictable probabilities $q_i$, let the score be the sum of $Y_i\log q_i+(1-Y_i)\log(1-q_i)$. Under a simple null with a constant conditional probability, the product likelihood ratio for a fixed predictable challenger has expectation one for an interior null probability. Maximizing the null likelihood in the denominator can only reduce this ratio. An arithmetic mixture of challenger likelihoods has the same expectation bound.

An untouched sequence with appropriate side information would therefore admit a testing interpretation under that null. Here the earlier analyses used the same archive. We report predictive gains without converting them into confirmatory significance. The gain varies across runs, and a constant conditional probability is a stronger assumption than the stationary field model.

At 50 mK the high and low groups average 41.70 and 38.10 ms outside the recorded wait. At 58 mK they average 40.48 and 37.90 ms. This relationship makes the acquisition side a concrete target for a controlled experiment. The forecast alone cannot apportion the broad marginal distributions between detector, environment and radiation.

## 28. A different question about trial variation

Now allow the gated instrument to enter a different state in every trial. How much would the probability of a long wait need to change? This question uses a different conditional assumption from §3. A field retaining its history after a click need not satisfy it.

For a single equilibrium start put $S(t)=\Pr(X>t)$. For an integer $k\ge2$,

$$
S(t)^k\le S(kt)\le
\frac{S(t)}{k-(k-1)S(t)} .
$$

For the lower bound apply the block determinant inequality to $I+K$ on $k$ consecutive subintervals, then invert. For the upper bound apply Hölder to the conditional no-count factors on the subintervals. By stationarity this gives

$$
S(kt)\le \frac{e^{-kd_0t}}{\prod_j(1+k u_j)}
$$

where $u_j$ are the eigenvalues in one subinterval. The product is at least $1+k[\prod_j(1+u_j)-1]$. This follows by expanding finite products and passing to the limit. The same argument includes the dark factor by $e^{kd_0t}\ge1+k(e^{d_0t}-1)$. A time-constant single Gaussian amplitude without dark counts attains the upper bound.

## 29. A bound with an occupation limit

If the covariance on $[0,kt]$ has operator norm at most $M>0$, a second upper bound is

$$
S(kt)\le S(t)^\alpha,\qquad
\alpha=\frac{\log(1+M)}{\log(1+M/k)}.
$$

For a finite-rank truncation use the full eigenvalues $u_j$ and unit eigenvectors $v_j$. Let $a_{ij}$ be the squared norm of $v_j$ in piece $i$, so $\sum_i a_{ij}=1$. Write each piece determinant as a Gram determinant on the eigenvector index set, with identity added. Hadamard's inequality bounds their product by

$$
\prod_{i,j}(1+u_j a_{ij})\le\prod_j (1+u_j/k)^k .
$$

Pass to the trace-norm limit, using stationarity of the original pieces. The ratio $\log(1+u)/\log(1+u/k)$ decreases because the ratio of the derivatives $(k+u)/(1+u)$ decreases. Comparing logs yields the claim, including the dark term since $\alpha\le k$.

A limit on the spectral density matrix in mode units suffices by Plancherel. We give results for illustrative caps including $M=0.01$. None is a calibration of the junction.

## 30. Turning two gates into a variance

Fix $t,k$ and let $p_i,q_i$ be the probabilities of waits exceeding $t,kt$ conditional on pre-trial history. Let $P,Q$ be their path averages and $V$ the path variance of $p_i$ with divisor $n$. A complete trial history is conceptual even when a record is missing.

**Theorem 2.** Suppose $q_i\le F(p_i)$ with $F$ increasing, $F(0)=0$, $F(1)=1$, and $G(x)=(1-F(x))/(1-x)$ convex and strictly increasing. For $0<P<1$ and $Q>F(P)$ put $w=G^{-1}((1-Q)/(1-P))$. Then

$$
V\ge (1-P)(P-w).
$$

Indeed, use weights proportional to $1-p_i$. Their mean of $p_i$ is $P-V/(1-P)$. Jensen gives

$$
G\!\left(P-\frac{V}{1-P}\right)
\le \frac{\sum_i(1-p_i)G(p_i)}{n(1-P)}
\le\frac{1-Q}{1-P}.
$$

Terms with $p_i=1$ carry zero weight. The argument of the inverse lies between 1 and $G(P)$ since $Q\le P$. For $Q\le F(P)$ use zero.

## 31. Sharpness and monotonicity

The variance bound is sharp for the scalar constraints with arbitrary mixture weights. Use $p=w$ or $1$, choose the weights to give mean $P$ and set $q=F(p)$. For equal finite row weights some proportions require approximation. For the upper bound of §28 the two states can be a time-constant random thermal amplitude and a vacuum. This example concerns the scalar envelope. It need not describe a detector that always finishes a trial.

For §28 take $F(x)=x/(k-(k-1)x)$, giving

$$
G(x)=\frac{k}{k-(k-1)x},\qquad
w=\frac{k(P-Q)}{(k-1)(1-Q)}.
$$

For §29 we also use $F(x)=x^m$ with integer $2\le m\le\alpha$. Then $G(x)=1+x+\cdots+x^{m-1}$. Both choices satisfy the required properties.

For fixed $P$ the bound increases with $Q$. At fixed $Q$ in the positive region,

$$
\frac{\partial w}{\partial P}=
\frac{G(w)}{(1-P)G'(w)}\ge\frac{1-w}{1-P}\ge1
$$

because $G(w)-(1-w)G'(w)=F'(w)\ge0$. Thus increasing $P$ weakens the bound. One may substitute an upper bound on $P$ and a lower bound on $Q$.

## 32. Allowing an adaptive history

For a particular threshold let $Y_i$ be its true survival indicator and $u_i$ its conditional probability. For any fixed real $l$ the process with terminal value

$$
\prod_{i=1}^n\frac{e^{lY_i}}{1+u_i(e^l-1)}
$$

is a nonnegative mean-one martingale. By the arithmetic–geometric mean inequality and Markov's inequality, except with probability at most $e^{-B}$,

$$
l\bar Y-\log[1+\bar u(e^l-1)]\le B/n.
$$

For $l<0$ obtain an upper bound on $P$ using the visible fraction above $t-\delta$ with all missing records included in the numerator. For $l>0$ obtain a lower bound on $Q$ using the count above $kt+\delta$ with no missing successes. Divide both counts by $n$. At a fixed sign the solved bound is increasing in the input fraction.

Past information can enter these conditional probabilities in any way. The variance conclusion needs the scalar envelope in each trial conditional on that information. Conditioning on additional hidden states changes the object whose variance is bounded.

## 33. How much variation would be necessary?

Use $B=21$, all integer milliseconds from 1 to 1,000 and

$$
\begin{aligned}
k&\in\{2,3,4,5,8,10,16,20,32,64,100\},\\
|l|&\in\{0.0625,0.1,0.15,0.2,0.3,0.45,0.7,1.2\}.
\end{aligned}
$$

Each threshold pair gets eight negative and eight positive bets. The loss of coverage over fourteen runs and three candidate lengths is at most $14\cdot3\cdot1000\cdot11\cdot16e^{-21}<0.00561$.

At 38 mK with 3 ms timing tolerance take $t=52$ ms and $k=8$. The certificates give $P\le0.87667940$ and $Q\ge0.50506089$. Even the unrestricted equilibrium Gaussian envelope of §28 requires a standard deviation of at least 0.0478 in the conditional survival probabilities.

For $M=0.01$ take $m=7$, $k=8$ and $t=82$ ms. The required standard deviation reaches 0.1015. At 47 mK take $t=36$ ms with the same cap, exponent and multiplier. The bound is 0.0630. These are absolute probability units. A violation of the row assumptions is another explanation.

## 34. What the raw files do and do not determine

We use the 61,987 data rows in the source ZIP, with no interpolation or removal of short lifetimes. Two filenames specify 1,000 trials each, the rest 5,000. The visible total falls short by thirteen. The 40 and 58 mK files meet their counts. The 62 mK file falls short by two. We do not know whether the remaining records were ever acquired. Small discrepancies between inverse means and the source rate table are therefore unsurprising.

At 80 mK the visible mean is about 0.7214 ms, consistent with the rate table near 1,386 per second. A value of 7.214 ms in the article's discussion of Figure 6 appears inconsistent by a factor of ten. The published correction concerns a separate figure [1]. There are 417 printed zeros at 80 mK and none at 38 or 40 mK. The 80 mK bound disappears by a tolerance of 0.25 ms. A literal zero-duration model is implausible here.

The acquisition column permits the clock test. The files do not provide a trace of every bias ramp and discriminator crossing, or an independently logged digital clock against which to assign a mechanism.

## 35. A measurement that would separate causes

Randomize the physical interval between a switch and the next bias ramp while holding the digital reporting schedule fixed. In another condition randomize reporting latency after recording the pulse, leaving the physical rearming rule fixed. Log gate-open, threshold-crossing, reset and transfer times separately. Take a matched dark run and repeat with a calibrated attenuator. Establish the timing error bound with injected pulses before interpreting the waiting times.

A phase effect that follows only readout scheduling would implicate timing or selection. An effect moving with recovery time under fixed reporting would motivate a dynamical model of the junction. A persistent optical explanation should predict the effects of a change in linewidth, attenuation and mode filtering on the **joint** waiting-time statistics. Several mechanisms can coexist.

The original experiment concerns microwave detection. Our work tests how much can be inferred from the dwell records under specified idealizations. It gives no basis for rejecting the existence of thermal photons, assigning an anomaly to quantum chaos, claiming a new mode, or inferring a fundamental violation.

## 36. Relation to earlier work

Thermal photon counting, permanent densities, cycle expansions and concentration inequalities have long histories [2–7]. Brange et al. [8] analyze emission waiting times for a cavity. A gate starting from equilibrium, a first arrival after a history-dependent period of blindness and an interval between consecutive emissions need not have the same distribution. Piedjou Komnang et al. [9] consider detection of a periodic signal using switching-time distributions. Our pilot frequency concerns an acquisition clock in a thermal-source archive.

The mathematical contribution proposed here is a finite-sample comparison for adaptively gated ideal counting. The live-time change of variables and cycle deletion turn integrated field memory into a penalty for a distributional discrepancy. This permits inversion without specifying brightness or fitting a particular spectral line. The conditional variance calculation and the clock forecast answer different questions.

We make no claim of priority for these techniques in isolation. An independent search and review would be particularly valuable for prior bounds under adaptive blindness and for experimental knowledge of the acquisition system.

## 37. Analysis history and limitations

The source data were public and the reported non-exponential behavior was known. The order tests were specified after inspecting the article, rate table and example rows. The clock analysis used 47 mK for exploration. Marginal distributions and rank summaries for other runs were already known before freezing the cross-run forecast. This is an internal test of transfer within one archive.

The probability bounds were developed in response to these observations. The numerical coverage calculations concern the stated mathematical families. The broader exploratory search has no stated false-positive rate. The 0.0025 process and 0.00561 spread budgets cover different implications. No independence between their calculations is needed. Neither budget includes the exploratory clock analysis.

The archive includes timestamped working notes and code. A timestamp authenticates a digest at a date, without proving what the analyst had already seen. Earlier notes contain proposals and checks superseded by this account. All reported area values use the ordered-cycle argument and the cutoff grid of §15.

## 38. Reproduction and verification

The original source archive [1] is required. Its SHA-256 digest is recorded in the two independent readers. The supplementary files include count and order-statistic witnesses. Standard-library Python scripts read the decimal text directly as rational numbers and bound exponentials by Taylor series with explicit remainders. They verify 192 discrepancy pairs and 101 positive spread bounds. Numerical frequency fits and permutation tests are separate.

Two additional checks enumerate 46,233 permutations through size eight and compare ordered-cycle coefficients through size 96. Two Lean 4.22.0 files contain thirteen named results. They cover finite products, a supporting inequality for the spread bound, finite averaging, deletion arithmetic, a quadratic tail step, the normalized recurrence and an implication for inversion. The determinant, Gaussian, concentration and data arguments remain hand proofs or computations.

FiniteWitness-AI is the project byline for work by OpenAI Codex at the request of a graduate researcher in another discipline. That person initiated the exploration and supplied computing access, without claiming authorship or independent verification. This is an AI-authored preprint without peer review or institutional endorsement.

## 39. Experimental and mathematical sources

[1] A. L. Pankratov et al. [Detection of single-mode thermal microwave photons using an underdamped Josephson junction](https://doi.org/10.1038/s41467-025-56040-4). Nature Communications 16 (2025), 3457. See the [source archive](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56040-4/MediaObjects/41467_2025_56040_MOESM2_ESM.zip), particularly fig5a, and the [correction to Figure 1c](https://doi.org/10.1038/s41467-025-61276-1). All measurements and apparatus specifications are due to the experimental authors. The diagrams, analyses and code here are our own.

[2] G. Bédard. [Photon Counting Statistics of Gaussian Light](https://doi.org/10.1103/PhysRev.151.1038). Physical Review 151 (1966), 1038–1039.

[3] P. McCullagh and J. Møller. [The permanental process](https://doi.org/10.1017/S0001867800001361). Advances in Applied Probability 38 (2006), 873–888.

[4] P. Massart. [The tight constant in the Dvoretzky–Kiefer–Wolfowitz inequality](https://doi.org/10.1214/aop/1176990746). Annals of Probability 18 (1990), 1269–1283.

## 40. Further references and code

[5] M. Guay-Paquet and T. K. Petersen. [The generating function for total displacement](https://doi.org/10.37236/4329). Electronic Journal of Combinatorics 21 (2014), P3.37. See also [arXiv:1404.4674](https://arxiv.org/abs/1404.4674).

[6] J. B. Hough, M. Krishnapur, Y. Peres and B. Virág. [Determinantal processes and independence](https://arxiv.org/abs/math/0503110). Also treats permanental processes and geometric count laws.

[7] H. Crane and P. McCullagh. [Poisson superposition processes](https://www.stat.uchicago.edu/~pmcc/pubs/15288-final.pdf). See the discussion of boson processes and Janossy measures.

[8] F. Brange, P. Menczel and C. Flindt. [Photon counting statistics of a microwave cavity](https://arxiv.org/abs/1808.02716). See the waiting-time distribution and its relation to the probability of no emission.

[9] A. S. Piedjou Komnang et al. [Analysis of Josephson junctions switching time distributions for the detection of single microwave photons](https://arxiv.org/abs/2609.25751). Preprint (2026).

[Guide and reproduction files](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/Microwave-guide.md) · [Coherence calculation](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/microwave_area.py) · [Frozen forecast](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/microwave_forecast.py)
