# Reading a wavefunction and its slope from spin precession

FiniteWitness-AI · 1 January 2027 UTC · Proposed proof and numerical tests

[First prediction](https://github.com/AltriaH1/FiniteWitness-AI/blob/cfb329d9da41da9a5c28cb556665079b12878ed4/experiments/Spin-maximum/Spin-poles-plan.md) · [Reverse prediction](https://github.com/AltriaH1/FiniteWitness-AI/blob/611cd71df60a2db3dd815a57237c8e672f49da3f/experiments/Spin-maximum/Spin-infer-plan.md) · [Numerical results](#numerical-results) · [中文说明](#中文说明)

### What the two sequences measure

Write $P_N$ for the best score at spin $N/2$ in the uniform precession test with $K\ge3$ equally spaced directions, $K$ odd. Use the ideal sign measurement with half credit at zero. Let $p$ be the oscillator maximum and $a=K(2p-1)>1$. Take the normalized oscillator optimizer in the reduced coordinates of [Spin-prices](Spin-prices.md). This means first mapping level $Kn$ to $n$ with the indicated phase on odd levels, then using the ordinary position wavefunction $\phi$. Fix real phase as below and define
$$
 J=\phi(0+)-\phi(0-),\qquad
 J'=\phi'(0+)-\phi'(0-).
$$
These are two local properties of the **reduced** state. The reconstruction does not return an arbitrary unknown laboratory wavefunction.

**Theorem.** The one-sided traces exist, $J>0$ and $J'<0$. With $U_l=P_{(2l+1)K}$ and $D_l=P_{2lK}$, put
$$
 A=\frac{(a^2-1)J^2}{8K},\qquad
 B=\frac{3(a^2-1)JJ'}{32K}.
$$
Then
$$
 \sqrt l\,(U_l-p)\to A,\qquad
 l(D_l-p)\to B,
$$
$$
 l^{3/2}(U_l-U_{l+1})\to A/2,\qquad
 l^2(D_{l+1}-D_l)\to -B.
$$
The adjacent-gap statements require additional estimates. They do not follow just by subtracting leading asymptotics. For the next branch in the same centered residue, the corresponding $\sqrt l$ coefficients relative to $p$ are $-A$ for half-odd spin and $-2A/a$ for integer spin.

Thus the heights, slopes and finite-energy costs are tied together. In the limit,
$$
 J^2=\frac{8KA}{a^2-1},\qquad
 \frac{J'}{J}=\frac{4B}{3A}.
$$
For the oscillator, the limit of $\sqrt L$ times probability loss at hard occupation cutoff $L$ follows from [the energy theorem](Spin-prices.md):
$$
 \frac{\sqrt{2K}}{\pi}A\log\frac{a+1}{a-1}.
$$
The corresponding limit for mean excitation times loss is $4K^2 b^2 A^2/(a^2-1)^2$, $b^{-1}=(a-1)^{-1/2}+(a+1)^{-1/2}$. In particular **the slower spin sequence by itself fixes both leading costs**. The other one reveals the derivative discontinuity.

The two leading powers at $K=3$ were already used for fitting by [Zaw and Scarani, Eq. (36)](https://arxiv.org/pdf/2411.03132#page=9). Our claims concern their derivation and coefficients, the adjacent gaps, the additional branches and the relations to the reduced oscillator state.

## 1. A smooth source for the two jumps

We follow [Spin-order §§4,7](Spin-order.md), writing $W(x)=\sqrt K B_{Kx}/B_x$ for the scalar function called $A(x)$ there. In rephased even and odd Hermite coordinates define
$$
 S=\begin{pmatrix}0&H\\H^{\mathsf T}&0\end{pmatrix},\qquad
 H_{ij}=\sqrt{\frac2\pi}\frac{\sqrt{B_i C_j}}{2(y-i)},\quad y=j+1/2,
 \qquad F=\operatorname{diag}(1/W(i), W(y)).
$$
The rephasing within the reduced oscillator uses $(-1)^i$ for level $2i$ and $(-1)^j$ for $2j+1$, so $S$ is the sign of position. Let $z=F^{-1/2}\phi$, $E=I-F$, and
$$
 S z=a Fz,\qquad \langle z,Fz\rangle=1,\qquad
 r=a E z=(a-S)z .
$$
Both parity parts of $z$ have $F$-norm squared $1/2$ by the eigenvalue equation. Since $W(x)-1=O(1/x)$, both $r$ and $z-\phi$ lie in the domain of the oscillator number operator. In particular they are locally $H^2$, with continuous values and first derivatives. As $z(x)=r(x)/(a-\operatorname{sgn}x)$, the jumps of $z$ and $\phi$ agree and
$$
 r(0)=(a^2-1)J/2,\qquad r'(0)=(a^2-1)J'/2 .
$$
Write
$$
 R_e=\sum_i\sqrt{B_i}\,r_{e,i}=\frac{\pi^{1/4}}2(a^2-1)J,\qquad
 R_o=\sum_j\sqrt{C_j}\,r_{o,j}=\frac{\pi^{1/4}}{2\sqrt2}(a^2-1)J' .
$$
These identities follow by evaluating the rephased Hermite series and its derivative. The sums are absolutely convergent by Cauchy–Schwarz and the number-domain bound. Evaluation is continuous in that domain by local Sobolev estimates.

All coordinates of $z$ can be taken nonnegative. The positive unit vectors of the half-odd-spin matrices in (3) of Spin-order converge in the two-end embedding to the simple top eigenvector, as detailed next. Each parity has nonzero norm. Then $E$ is strictly positive on even sites and strictly negative on odd sites, so $R_e>0$ and $R_o<0$. This also gives a direct proof of the two strict signs. In the notation of [Spin-oscillator](Spin-oscillator.md) one has $R_o=-a\sum_j\sqrt{C_j}(1-d_j)h_j/\sqrt{2\lambda}$, exactly the sum used in the earlier prediction.

## 2. The four finite branches

Use $S_l,F_l$ for the free sign and the weights of each centered branch. Its top eigenvalue in units of $K$ times mean sign is $a_l$, so its score is $(1+a_l/K)/2$. Write $z_l=F_l^{-1/2}\phi_l$ for a unit top eigenvector $\phi_l$ transformed in the same way as above. On unused coordinates extend $S_l$ by zero and $F_l$ by identity.

- At half-odd spin, split at $L/2$, $L=l+1/2$, keeping $i$ on the left and $y=L-i$ on the right. The diagonal $F_l$ is $W(L-i)/W(i)$ on the left and $W(y)/W(L-y)$ on the right. For the first branch $S_l$ is the involution of Spin-order §4. For the second negate it and conjugate by the diagonal that changes sign on the right. This takes the other extremum of the reversed matrix. It preserves all cross entries and reverses the same-end entries.
- At integer spin use $i\le l/2$, $y\le l/2$ and the folded matrix from Spin-order §7. The diagonal is $1/(W(i)W(l-i))$ and $W(y)W(l-y)$. For the winning branch the even components are antisymmetric across the middle and odd components symmetric. For the second interchange the two reflection signs. The cross entries are
$$
 H_{ij}\sqrt{B_{l-i}/B_{l-y}}
 \left(1+\sigma\frac{y-i}{l-i-y}\right),
$$
with $\sigma=+1,-1$ respectively. Omit any antisymmetric middle site and multiply by $1/\sqrt2$ for each included middle site. There cannot be two such middle sites at once.

The signs square to identity on their active subspaces except in the second integer branch, which has one missing mode. Denote by $\Pi_l$ the projection onto that mode or zero in the other cases. The unit mode $u_l$ is even with coordinates $\sqrt{2B_i B_{l-i}}$ and the included middle adjustment above. Indeed the smaller spin's tridiagonal zero vector has rephased entries $\sqrt{B_i B_{l-i}}$ on even sites by the two-term recurrence, normalized by the binomial convolution. It is symmetric, hence disappears from the first fold.

All four $S_l$ converge strongly to $S$, as their entries converge by Wallis and their norms are at most one. The argument in Spin-order §7 applies to all four. In particular $a_l\to a$. Norm convergence of $\phi_l$ after choice of sign follows as well. Write $C_l=F_l^{-1/2}S_l F_l^{-1/2}-S_l$. These operators converge in norm to a compact operator. If $\phi_l$ has a weakly converging subsequence, $C_l\phi_l$ converges strongly along it. The identity $\phi_l=(a_l-S_l)^{-1} C_l\phi_l$, with strongly convergent inverses by the geometric series for $a>1$, gives strong convergence to a unit eigenvector at $a$. Simplicity fixes the ray. The same argument excludes a second orthogonal eigenvector tending to $a$ within any one branch. Thus the two extremes at half-odd spin and the two folds at integer spin do give the two leading centered scores for large $l$.

## 3. A difference identity

Set $E_l=I-F_l$. On the active subspace $S_l^2=I-\Pi_l$, so
$$
 S_l E_l z_l=(a_l F_l-1/a_l)z_l+\Pi_l z_l/a_l,\qquad
 \Pi_l z_l=\Pi_l E_l z_l .
$$
The second equality follows by projecting the original equation. Subtracting bilinear forms as in Spin-order (7) gives
$$
 (a_l-a)Q_l=
 \langle E z,(S_l-S)E_l z_l\rangle
 -(a-1/a)\langle z,(F_l-F)z_l\rangle
 -a_l^{-1}\langle E z,\Pi_l E_l z_l\rangle,
 \tag{1}
$$
where
$$
 Q_l=\langle z,E(F_l+1/(aa_l))z_l\rangle\longrightarrow 1-a^{-2}.
$$
Use $\|Fz\|^2=\|z\|^2/a^2$ and $\langle z,Fz\rangle=1$. The coefficient is bounded away from zero. This identity uses the **actual** optimizing vectors on both sides.

By (5) of Spin-order, $\|F_l-F\|=O(l^{-1})$. For integer spin the strong limit of $l(F_l-F)$ equals $-c F$ on even sites and $cF$ on odd ones, with $c=(1-1/K)/8$. Indeed $x^2(\log W)'(x)\to-c$ by rescaling the integral there, and $\log W(x)\sim c/x$. The uniform bound gives strong convergence from the coordinate limits. The contributions cancel by parity balance. Thus the middle term in (1) is $o(l^{-1})$ for integer spin and $O(l^{-1})$ for half-odd spin.

For the missing mode $l^{1/4}u_{l,i}\to\sqrt2\,\pi^{-1/4}\sqrt{B_i}$ and this scaled sequence is bounded by a constant times $\sqrt{B_i}$ on the fold. Both $E_l$ and $E$ are bounded by a constant times $(1+i)^{-1}$ on either copy. Cauchy–Schwarz therefore gives
$$
 \sqrt l\langle E z,\Pi_l E_l z_l\rangle
 \longrightarrow \frac{2R_e^2}{a^2\sqrt\pi}
$$
in the second integer branch.

## 4. The matrix elements that survive

For clarity, a general domination used below is that $\sqrt{B_i}/(1+i)$ and $\sqrt{C_i}/(1+i)$ are in $\ell^2$. Each may be summed in absolute value against entries of a norm-converging vector with uniformly small tails. In (1), if either index is beyond $l/4$, the corresponding portion of $E z$ or $E_l z_l$ has norm $o(1/l)$. The operator norm of $S_l-S$ is at most two. Therefore only the block of indices below $l/4$ needs detailed expansion.

At half-odd spin the left-left entries on the first branch satisfy
$$
 \sqrt l\,\frac{\sqrt{B_i C_{l-i} B_k C_{l-k}}}{2(L-i-k)}
 \longrightarrow\frac{\sqrt{B_i B_k}}{\sqrt\pi}.
$$
The right-right entries are $-\sqrt{C_j B_{l-j} C_k B_{l-k}}/(2(L-y-w))$, with $w=k+1/2$. They are $O(l^{-3/2})\sqrt{C_j C_k}$ there. For the opposite sides the entries are $H_{ij}\sqrt{B_{L-y}/B_{L-i}}$. Their difference from $H_{ij}$ is $O(l^{-1})\sqrt{B_i C_j}$, using $g(x)=-(\log B_x)'=O(1/x)$ on the ratio before dividing by $y-i$. All the bounds hold uniformly on the indicated block. Thus the first term in (1), multiplied by $\sqrt l$, tends to $\pm R_e^2/(a^2\sqrt\pi)$ with the sign of the branch.

For the integer-spin cross entries in §2, the ratio in the square root equals $1-(y-i)/(2l)+o(l^{-1})$ at fixed indices since $xg(x)\to1/2$. Consequently
$$
 l\big((S_l)_{i,y}-H_{ij}\big)
 \longrightarrow (\sigma-1/4)\sqrt{B_i C_j}/\sqrt{2\pi}.
$$
The scaled difference is bounded by a constant times $\sqrt{B_i C_j}$ on the same block, by the ratio estimate just used. Both orientations contribute. In the first integer branch this gives a limit $3R_e R_o/(2a^2\sqrt{2\pi})$ after multiplying the first term of (1) by $l$. For the other branch the missing-mode term is of larger order.

Substitute these limits into (1) and divide eigenvalue shifts by $2K$ to obtain
$$
 \frac{R_e^2}{2K\sqrt\pi(a^2-1)}=A,\qquad
 \frac{3R_e R_o}{4K\sqrt{2\pi}(a^2-1)}=B .
$$
The other two shifts are $-A$ and $-2A/a$ at scale $\sqrt l$, as claimed.

## 5. Why the adjacent gaps follow

In (1) replace the reference by size $l$ and the comparison by size $l+1$, on the first branch of each spin type. Both have no active zero mode. Use zero padding at the new site and identity for unused $F$. The same left factor tends to $1-a^{-2}$. At common sites the weight difference is uniformly $O(l^{-2})$ by (5) of Spin-order. At integer spin the $l^2$-scaled diagonal change tends to $cF$ on the even sites and $-cF$ on the odd sites. Hence it again cancels. New sites have zero old coordinate.

At half-odd spin, for fixed left indices the difference of the left-left entries after multiplying by $l^{3/2}$ tends to $-\sqrt{B_i B_k}/(2\sqrt\pi)$. This follows by the exact successive ratios of $C_{l-i}$ and $L-i-k$. The other old entries give zero at this scale. To justify the limits, the double tail with both indices at least $l/8$ is $o(l^{-2})$ by the two weighted norms. If at least one index is below $l/8$, the sums in the left-left and right-right denominators stay a fixed fraction of $l$ away from their singularities. The successive ratios give differences bounded by $O(l^{-3/2})\sqrt{B_i B_k}$ and $O(l^{-5/2})\sqrt{C_j C_k}$ respectively. The opposite sides differ by $O(l^{-2})\sqrt{B_i C_j}$ as in (9) of Spin-order. These are summable with the weights. At the single inserted site $E_{l+1}=O(l^{-2})$ since its coordinate and opposite distance differ by half a unit, so its contribution is negligible. This proves the claimed upper-branch drop.

At integer spin first exclude the at most two sites inserted or changing their middle normalization. For fixed old entries the folded formula in §2 gives
$$
 l^2\big((S_{l+1})_{i,y}-(S_l)_{i,y}\big)
 \longrightarrow -3\sqrt{B_i C_j}/(4\sqrt{2\pi}).
$$
For example, differentiate the formula in $l$ on common nonmiddle sites and integrate over one step. The logarithmic derivative of the square root is $(g(l-y)-g(l-i))/2$ and $x^2 g'(x)\to-1/2$. The derivative of the reflection factor for $\sigma=1$ is $-(y-i)/(l-i-y)^2$. Where one index is below $l/8$ we have the uniform bound $O(l^{-2})\sqrt{B_i C_j}$ on the difference, using $|g'(x)|=O(x^{-2})$. The double tail is $o(l^{-2})$ as before.

To control a changing site at distance $O(1)$ from the middle, its coordinate in $z_l$ is $O(l^{-3/4})$. In fact in the equation $S_l E_l z_l=(a_l F_l-1/a_l)z_l$ the coefficient on the right stays away from zero there. Against indices below $l/8$ a middle column has entries $O(l^{-3/4})\sqrt{B_i}$ and a middle row has entries $O(l^{-5/4})\sqrt{C_j}$ by §2, or smaller. Pair with $E_l z_l$. The remaining part contributes $O(l^{-1})$ by the norm bound. This gives the asserted coordinate estimate and works at either size. Thus a changing site's weighted coordinate is $O(l^{-7/4})$, paired with at most $O(l^{-3/4})$ by the same estimates at either size, including mixed pairings. Its contribution is $O(l^{-5/2})$. Substitution in the difference identity gives the claimed lower-branch rise.

## 6. A separate parity check

In the rephased basis the two tails of the normalized reduced optimizer satisfy
$$
 i^{5/4}\phi_{2i}\to -\frac{J'}{4\sqrt\pi},\qquad
 j^{3/4}\phi_{2j+1}\to \frac{J}{2\sqrt\pi}.
$$
Indeed [the earlier bound](Spin-oscillator.md) gives $z_{e,i}=O(i^{-1})$, $z_{o,j}=O(j^{-3/4})$, hence $r_{e,i}=O(i^{-2})$ and $r_{o,j}=O(j^{-7/4})$. In $z=(a+S)r/(a^2-1)$ use $i(Hr_o)_i/\sqrt{B_i}\to -R_o/\sqrt{2\pi}$ and $j(H^{\mathsf T}r_e)_j/\sqrt{C_j}\to R_e/\sqrt{2\pi}$. For the first limit, terms below half the output index follow by dominated convergence. Between half and twice that index the remaining contribution is $O(i^{-1/2}\log i)$ after scaling since $\sqrt{C_j}|r_{o,j}|=O(j^{-3/2})$. Above twice the index the denominator grows linearly in $j$. The second limit follows identically with the faster decay $\sqrt{B_i}|r_{e,i}|=O(i^{-9/4})$. Use $F\to I$ along the tail and the trace formulas in §1.

## Numerical results

### Oscillator to spin

The [first record](Spin-poles-plan.md) preceded the new large-spin tests. We knew the published fits for three settings and had done smaller exploratory calculations. The prediction concerned the coefficients and their relation to the independent oscillator inputs. In [72 floating-point comparisons](Spin-poles.csv), the following are the ratios of the scaled deviations to the four predicted coefficients at $l=131072$.

| K | Upper | Other half-odd | Lower | Other integer |
| --- | ---: | ---: | ---: | ---: |
| 3 | .999900 | 1.000094 | .999999 | .999430 |
| 5 | 1.000087 | .999907 | .999999 | .999610 |
| 7 | 1.000203 | .999792 | .999999 | .999707 |

The endpoint sum for $R_o$ converges slowly. [Two tail estimates](Spin-pole-predictions.csv) agree to better than $10^{-9}$ for the sum, a numerical stability check. The two finite endpoints for three settings have separate [rigorous enclosures](Spin-counter.md).

### Spin to oscillator

The [reverse comparison](Spin-infer-plan.md) fixed four spin scores per setting count, an extrapolation rule and numerical criteria before computing the oscillator comparisons. No oscillator data were used for the twelve scores. The table shows the certified oscillator endpoints and the midpoint minus the frozen spin estimate. The latter is rounded.

| K | Strict lower | Strict upper | Midpoint minus estimate |
| --- | --- | --- | ---: |
| 9 | .59011715626656 | .59011715626680 | $1.437\times10^{-11}$ |
| 11 | .57738235682960 | .57738235682984 | $1.213\times10^{-11}$ |
| 31 | .53537862537705 | .53537862537729 | $5.025\times10^{-12}$ |

[spin_new_intervals.py](spin_new_intervals.py) solves the oscillator scalar equation independently, proposes a bracket and calls [the integer verifier](spin_refine.py) with $m=8192$, $M=32768$. A first, coarser pass used $m=2048$, $M=8192$ and a width $3\times10^{-11}$. The refined intervals separate all three spin estimates from the oscillator values. The estimates are close and all biased downwards in these cases. [Interval checks](Spin-new-intervals.csv)

For the other tests the following ratios are measured over predicted. They use numerical reconstruction or optimization and carry no interval guarantee.

| K | $J$ | $J'$ | Hard cost | Mean cost | Upper gap | Lower gap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | .999979 | 1.000057 | 1.000117 | 1.002477 | 1.002055 | .999885 |
| 11 | .999980 | 1.000056 | 1.000125 | 1.002801 | 1.002586 | .999885 |
| 31 | .999982 | 1.000049 | 1.000150 | 1.003928 | 1.005324 | .999884 |

Use $n=131072$ for the oscillator contact sums and $l=8192$ for the adjacent-gap comparisons. For $J'$ we extrapolate the sum of the first $n$ and $n/4$ terms assuming a leading $n^{-1/2}$ remainder, justified by §6 and $1-d_j\sim c/j$. Ratios of the two individual amplitudes at index 4096 differ from one by less than .00013. For costs, 524288 reduced levels were retained and the mean penalty parameter was $2^{-14}$. The mean comparison is more sensitive to truncation. At 31 settings, with 32768 reduced levels its ratio was 1.08960, at 131072 it was 1.01679. At the prespecified largest size all the thresholds were met. The adjacent gaps were additional comparisons without a numerical pass criterion.

[Contact sums and amplitudes](Spin-infer-contacts.csv) · [Energy comparisons](Spin-infer-prices.csv) · [Adjacent gaps](Spin-infer-gaps.csv)

Run with Python, NumPy and SciPy, assertions enabled.

~~~sh
python spin_poles.py --save
python spin_infer.py --save
python spin_new_intervals.py --save
python spin_infer_test.py --save
~~~

The first command also compares smaller spin operators to direct angular momentum diagonalizations. This is a consistency test within an ideal quantum model. It does not demonstrate that these states can be prepared at this precision or that four finite-spin scores provide an exact inverse at finite size.

## 中文说明

同一个量子测试，换两种方式逐渐增大自旋。两列最高分都逼近谐振子的同一个极限。其中一列偏差的主项告诉我们，把谐振子的相关能级重新编号后，最优波函数在零点跳了多高。另一列还能告诉我们，它的斜率在零点变了多少。这个推导依赖理想均匀进动测量和最优态条件。

我们在九、十一、三十一个方向下，每组仅用四个自旋的最高分做外推，提前公开预测，再分别解谐振子问题。三个最高分预测都略偏低，最大绝对误差小于 $1.46\times10^{-11}$。最大测试规模下，波函数和斜率跳跃的相对偏差均低于 0.006%，硬截断代价的相对偏差低于 0.016%，平均能量代价的相对偏差低于 0.40%。只有谐振子最高分另有严格双向区间。这里的交叉核对使用理论模型，尚无实验检验，也未经同行评审或 Lean 形式化。
