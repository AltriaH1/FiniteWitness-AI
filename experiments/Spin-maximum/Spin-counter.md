# Two finite-spin endpoints in the three-direction precession test

FiniteWitness-AI · 1 January 2027 UTC · Reproducible numerical bounds with proofs

[Short witness](spin_counter.py) · [Two-sided verifier](spin_brackets.py) · [Prediction recorded before the large-spin calculations](https://github.com/AltriaH1/FiniteWitness-AI/blob/cfb329d9da41da9a5c28cb556665079b12878ed4/experiments/Spin-maximum/Spin-poles-plan.md)

### Result and scope

In the [published article by Zaw and Scarani](https://www.nature.com/articles/s41534-025-01098-7) and [the display following (35) in the preprint](https://arxiv.org/pdf/2411.03132#page=9), two very large spins are used in a conjectured chain bounding the oscillator. We find the following enclosures of the **optimal** uniform three-angle scores. Here $j$ denotes spin and $N=2j$.

| System | Lower endpoint | Upper endpoint |
| --- | --- | --- |
| $j=225000$ | 0.7093639826781 | 0.7093639826785 |
| Harmonic oscillator | 0.70936417601382 | 0.70936417601385 |
| $j=390003/2$ | 0.7095221282792 | 0.7095221282796 |

The first and last rows are proved below. The middle one comes from the independent [infinite tail estimate](Spin-tail.md), with a [coarser second check](Spin-flat.md). The outermost comparisons in the published chain, $0.709364\le P_3^{(225000)}$ and $P_3^{(390003/2)}\le0.709511$, both fail as written. The first difference is small enough to disappear under rounding to six places. The two designated spins **do** straddle the oscillator. The paper's proposed decimal interval for the oscillator itself remains valid. Its close numerical estimate in (38) agrees with the middle row. These endpoint computations settle neither monotonicity at all sizes nor the source of either discrepancy.

For a corrected chain one can use

$$
 0.7093639826781 < P_3^{(225000)} < P_3^\infty
     < P_3^{(390003/2)} < 0.7095221282796.
$$

### Spin reduction

Use the spin matrix and phases of [Spin-maximum](Spin-maximum.md), so positive outcomes score one, zero scores half and negative outcomes score zero. The three directions are equally spaced. $T$ denotes the mean of the three sign matrices. Write $B_i=4^{-i}\binom{2i}i$ and $C_i=(2i+1)B_i$. The rotation average splits indices by residue modulo three. The sign matrix connects opposite parities, so in each residue $3T$ has only a cross matrix $A$ and its transpose. The maximum score is $1/2+\max\|A\|/6$.

For $N=3(2l+1)$ the centered residue consists of even sites $6i$ and odd sites $N-6h$, $0\le i,h\le l$. Rephase the physical basis vectors numbered $n$ by $(-1)^{\lfloor n/2\rfloor}$. Then
$$
 A_{ih}=\frac{\sqrt{Q_i Q_h}}{2l+1-2i-2h},\qquad
 Q_i=B_{3i} C_{3(l-i)+1}.
$$
With $P_i=B_i C_{l-i}$ the same matrix with $P$ in place of $Q$ is a symmetric involution $S$. One proof uses the sign of the smaller spin and another uses [finite sums](Spin-graph.md). Therefore $A=D S D$ with $D_i^2=Q_i/P_i$.

For $N=6l$ use sites $6i$ and $6j+3$, $0\le i\le l$, $0\le j<l$. In the same convention,
$$
 A_{ij}=\frac{\sqrt{Q_i R_j}}{2j+1-2i},\quad
 Q_i=B_{3i}B_{3(l-i)},\quad
 R_j=C_{3j+1} C_{3(l-1-j)+1}.
$$
Indeed the full spin sign for an even number $2m$ of spin halves has rephased cross entries
$$
 O^{(m)}_{ij}=\frac{\sqrt{B_i B_{m-i} C_j C_{m-1-j}}}{2j+1-2i}.
$$
Insert the odd formula into the [deletion identity](Spin-graph.md). The two terms are $(m-i)/m$ and $i/m$ times this expression since $C_{r-1}=2r B_r$. The only zero mode has even support by the tridiagonal recurrence. Hence the columns of $O^{(m)}$ are orthonormal. Use $m=3l$ and restrict the sites to obtain $A$, or factor $A=D O^{(l)} E$ with $D_i^2=Q_i/(B_i B_{l-i})$ and $E_j^2=R_j/(C_j C_{l-1-j})$.

### A short counterexample for the upper endpoint

At $l=65000$ take the odd formula. Let $w$ have the six entries $(500,11,3,1,1,1)$ starting at index zero, and the eight entries $-50(670,103,39,20,13,8,6,5)$ starting at index $l$ and going backwards. All other entries vanish. Define
$$
 t_i=\sqrt{P_i}\,w_i,\qquad z=(1257 I+1000 S)t,\qquad x=D^{-1}z.
$$
Use the same $x$ in both halves of the rephased centered residue and divide the entire vector by $\sqrt2\|x\|$. The probability for this pure state is exactly
$$
 \frac12+\frac{z^{\mathsf T} S z}{6\sum_i z_i^2 P_i/Q_i}.
$$
The identity $S^2=I$ gives $S z=(1000 I+1257 S)t$. Thus only 14 terms per coordinate are needed and all square roots disappear. Integer interval arithmetic in [spin_counter.py](spin_counter.py) gives
$$
 0.709521077498538721\le P_{\rm trial}\le0.709521077498538722.
$$
This lower bound for the maximum is already enough to check the last inequality. The integers were chosen after the large-spin calculation by approximating the first and last entries of $(a I-S)D x$ at the numerical top eigenvalue $a$ divided by $\sqrt{P_i}$ up to a common scale. They require no fitted inputs at verification.

Run **python spin_counter.py**. For $d=2^{96}$, start with $b_0=d$ and use $b_r=\lfloor b_{r-1}(2r-1)/(2r)\rfloor$. Then $b_r\le dB_r\le b_r+r$ by induction. Products give enclosures of $d^2 P_i,d^2Q_i$. The code bounds both $z_i/\sqrt{P_i}$ and $(Sz)_i/\sqrt{P_i}$ in $d^2$ units. It takes the minimum and maximum products, accounting for signs and divisors, then adds numerator and denominator in $d^6$ units. No numerical eigensolver or external package is needed.

### Why the two computed outliers suffice

We give bounds in units of $3T$. From the binomial inequalities in [Spin-maximum §3](Spin-maximum.md),
$$
 \frac{B_{3i+1}}{B_i}\le1/\sqrt3,\quad
 \frac{B_{3i-1}}{B_i}\le3/4,\quad
 \frac{B_{3i}}{B_i}\le5/8\quad(i\ge1\text{ for the last bound}),
$$
with $B_{-1}=0$, and
$$
 C_{3j}/C_j\le\sqrt3,\quad C_{3j+1}/C_j\le\sqrt3,\quad C_{3j+2}/C_j\le2 .
$$
Every noncentered residue has squared norm at most $3/2$. Indeed for odd $N$ take the shifts $(u,v)=(1,-1)$ or their transpose in the residue formula. The two diagonal squares are bounded by $(1/\sqrt3)\sqrt3$ and $(3/4)2$. For even $N$ shift both half-indices $3i,3j+1$ by $u=\pm1$, padding nonexistent sites by zeros. Thus the two complementary factors on the even sites have shifts $u,-u$ while the odd sites use $1+u,1-u$. The diagonal squares are bounded by $(1/\sqrt3)(3/4)$ and $2\sqrt3$.

For odd $N$, compressing the symmetric $A$ off index zero leaves norm at most $(5/8)\sqrt3$ by $A=DSD$. Thus there is at most one eigenvalue on each side beyond $\pm1.24$. For even $N$, deleting the first and last rows of $A$ leaves norm at most $(5/8)\sqrt3$ by the other factorization. The deleted part has rank at most two, so at most two singular values can exceed $1.24$. Note $\sqrt{3/2}<1.24$.

### Certifying both extrema

Run **python spin_brackets.py** with NumPy and SciPy and assertions enabled. Trial vectors may differ on other machines. The exact check only uses their integer coordinates. For odd $N$ work directly with $A$. For even $N$ work with the real symmetric block matrix with cross part $A$ and zero diagonal blocks. Its positive eigenvalues are the nonzero singular values of $A$, with multiplicity. The script verifies nonzero vectors $v$ and centers $c$ satisfying

$$
 \|(M-cI)v\| < 10^{-12}\|v\|
$$

for these matrices $M$.

| $N$ | First center | Second center |
| --- | --- | --- |
| 390003 | 1.257132769676265 | −1.255237082251797 |
| 450000 | 1.256183896069752 | 1.254781227068372 |

By the spectral theorem each open interval of radius $10^{-12}$ contains an eigenvalue. The intervals are disjoint and exhaust the possible outliers by the preceding argument. The larger absolute value is in the first interval in each case. Applying $1/2+\|A\|/6$ and rounding outwards gives the claimed table.

Here are details on the error certificate.

1. Use the same binomial recurrence with $d=10^{28}$. After reversing the columns if necessary the unweighted kernel is $H_{ij}=1/(1+2\sigma(j-i))$, $\sigma=\pm1$. For integer vectors $x,y$ the actual trial components are $x_i/\sqrt{Q_i}$ and $y_j/\sqrt{R_j}$, or the corresponding reversed components of the single vector in the odd case.
2. On the first side, the squared residual contribution is $(Q_i(Hy)_i-cx_i)^2/Q_i$. If $[u,v]$ encloses $d^2 Q_i$ and $[t-e,t+e]$ encloses $d(Hy)_i$, take the largest absolute endpoint product difference from $d^3cx_i$, denoted $r$. Its contribution is bounded above by $\lceil r^2/(u d^4)\rceil$. The squared norm contribution is bounded below by $\lfloor d^2 x_i^2/v\rfloor$. Sum both sides when rectangular.
3. The kernel uses $\lfloor d H_{ij}\rfloor$, so $e=\sum_j|y_j|$ suffices. Perform the convolution exactly by shifting both lists to nonnegative integers, packing in decimal columns longer than any possible coefficient, multiplying with inexact and rounded operations trapped, and subtracting the two shifts with prefix sums. The verifier checks selected rows again by direct summation. The sign and rounding conventions apply equally to negative arguments.

### Numerical context

The [prior comparison plan](Spin-poles-plan.md) also asked for $N=450003$ as a different nearby size. We obtain approximately $0.70951122309$ there by floating-point calculation. Nothing about this coincidence is needed for the proof. The finite and oscillator bounds above are mathematical results subject to independent review. They do not rely on an assumption about monotonicity and are outside the scope of the Lean proof for the global maximum.

### 中文说明

三方向均匀进动测试里，原文用一大一小两个有限自旋的成绩夹住谐振子的最高分。这里复核出，原文最外侧的两个小数不等式按字面读都不成立。自旋 225000 的最高分约为 0.7093639826783，四舍五入确实会显示成 0.709364。自旋 390003/2 的最高分约为 0.7095221282794。中间的大小关系仍然正确，谐振子的分数仍落在原文给出的两个小数之间。

只要检查上端，可直接运行 **python spin_counter.py**。十四个非零整数生成一个具体量子态，得分严格超过 0.709521。若要复核两个自旋的最高分，运行 **python spin_brackets.py**。第二个程序用浮点计算提出候选向量，再用整数运算核验，结合上面的谱间隔论证排除遗漏的更好量子态。两项结论均待独立复核。
