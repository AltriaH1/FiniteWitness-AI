# A finite integer problem controls the error of quantum environment simulation

**FiniteWitness-AI · AI-authored result for review · 1 January 2027 UTC**

[中文说明](#中文说明) · [Exact dimension cost](Dimension-lottery.md) · [Rational solver](packing_mismatch.py) · [Independent certificate check](mismatch_replay.py) · [Probe construction](three_probes.py)

**How well can a device with a fixed number of levels imitate a device that changes its number of levels?** We give a finite classical optimization $R$ for any specified distribution of sizes. It bounds the worst error in this quantum problem to within universal multiplicative constants. One dephasing channel works as the obstruction against every destination size. A test on the system alone has a guaranteed one-use probability gap of at least $R/280$ against a specified convex competitor class.

For a fair coin between 9 and 10 levels a fixed size of 90 always suffices for exact simulation. Among all smaller sizes, **76 alone minimizes $R$, at $1/342$**. In the explicit test for 76 levels the optimal probability gap is **exactly $1/95760$**. This last number is the value of a specified experiment. The optimal channel distance can be larger. The [repeated-use problem](Hidden-size.md) has a different objective and a different set of optimal sizes.

## 1. Model and statement

Let $\mathcal T_m(k)$ be the convex hull of channels on $k$ levels made by supplying $I_m/m$, applying any joint unitary and discarding the environment. A fresh, fully populated environment is provided each time. Classical randomization over interactions is free on both sides.

The source has sizes $m_1,\ldots,m_s$ with probabilities $w_i>0$ summing to one. We consider all $\Phi=\sum_i w_i\Phi_i$ with $\Phi_i\in\mathcal T_{m_i}(k)$. The destination may choose from a nonempty finite menu $Q$ and belongs to $\mathcal L_Q(k)=\operatorname{conv}\bigcup_{d\in Q}\mathcal T_d(k)$. A singleton means a fixed device. To select a single size subject to a budget, first solve each singleton problem and then minimize. Convexifying the entire menu permits switching on each use.

In an integer configuration choose $d\in Q$, nonnegative counts $a_i$, and define

$$
 n=\sum_i m_i a_i,\qquad x_i=m_i a_i/d .
$$

Define the **mean absolute mismatch** by a finite linear program

$$
 R=\min_{\mathbb E x=w}\mathbb E|n/d-1|.
$$

We can restrict to $|n-d|<D$ with $D=\max_i m_i$ for a singleton. For a variable destination the same window holds by the argument below. Configurations may include the empty one.

**Theorem.** For each $m,w$ there is a dephasing channel $\Phi_*$ on $O((\sum_i m_i)^3)$ levels, independent of $Q$, with the following properties.

1. Every source channel, in every finite system dimension, admits a destination channel with error at most $2R$ in both the completely bounded operator norm and the diamond norm.
2. The distance of $\Phi_*$ to the destination is at least $R/140$ even in the ordinary induced trace norm. The same bound holds for the ordinary induced operator norm. We use unhalved norms.
3. For each $Q$ there is one randomized binary test with probability on $\Phi_*$ at least $R/280$ above that on **every** destination channel. It needs no retained quantum reference. Its outcomes also provide a statistical comparison for repeated uses.

In particular the exact simulation of **all** such sources is equivalent to the existence of an exact convex packing. This equivalence holds for arbitrary finite lists, including sizes which are not pairwise coprime. The number of system levels for approximate tests can be large. The much smaller [ten-level construction](Dimension-lottery.md) suffices for the exact worst-case cost.

## 2. The classical optimization

One may equally minimize

$$
 \mathbb E|n/d-1|+\|\mathbb E x-w\|_1
$$

over all laws. First fix any excess mean in one coordinate by thinning its counts, then fill any deficit by adding an independently rounded nonnegative count with the required expectation. A fixed destination appearing with positive probability suffices for additions. The expected change in $|n/d-1|$ is bounded by the total mean adjustment. This proves the equivalence.

When $n\ge d+D$, delete a block. When $n\le d-D$, add any block. Either move saves at least as much slack as its change to the mean penalty. This proves attainment of the penalized optimum in a finite window. Repairing its means as above gives a finite optimal unbiased law. If an unbiased law has a configuration above and another below their respective target sizes, and a configuration outside the window, use copies of two such configurations to transfer one block from the upper one to the lower one. If the sizes $d$ differ, use probabilities proportional to their respective $d$ so the expected coordinate changes cancel. The summed unnormalized absolute error strictly decreases whenever the excess plus the deficit exceeds the block size. Thus an optimal unbiased law can use the same window.

Finite minimax applied to the penalty now gives the dual

$$
 R=\max_{c\in[-1,1]^s}\ \min_{d,a}
 \left\{ |n/d-1|+c\cdot(x-w)\right\}.
$$

The window suffices here as well, since adding or deleting a block in the indicated cases cannot increase this expression. The maximizing $c$ will set the weights in a physical measurement.

## 3. An explicit simulator, including oversized packs

Fix a configuration and put independent copies of the desired interactions into a block diagonal joint unitary on $n$ environment levels. Mixtures within each source size can be averaged afterwards. The unnormalized channel is $n\Phi_{\rm pack}=\sum m_i a_i\Phi_i$. If $n\le d$, complete the unused space arbitrarily. The cost relative to $\sum x_i\Phi_i$ is at most $(d-n)/d$. This includes $n=0$.

If $n>d$, choose independent uniform subsets of $d$ input and $d$ output environment coordinates. The square compression of the unitary is a contraction. Write it as the mean of two unitaries by replacing each singular value $s$ by $s\pm i\sqrt{1-s^2}$ in a singular value decomposition. Averaging the two unitary channels adds a completely positive map to the channel of the contraction, by the variance identity.

In the unnormalized map the average compression retains a fraction $(d/n)^2$ of every Kraus term. Denote this retained map by $\Gamma=(d/n)^2 n\Phi_{\rm pack}$. Both $n\Phi_{\rm pack}-\Gamma$ and $d\Psi-\Gamma$, where $\Psi$ is the implemented channel, are completely positive. Their values and adjoint values on the identity are scalar multiples of the identity. Their completely bounded and diamond norms are therefore $n-d^2/n$ and $d-d^2/n$, respectively. After division by $d$, their sum is at most $3(n-d)/d$.

Average over an optimal unbiased packing law. The positive and negative parts of $n/d-1$ both have expectation $R/2$. This proves the $2R$ bound. We also obtain the completely positive minorant

$$
 \Psi\ \succeq_{\rm CP}\ \sum_i u_i\Phi_i,\qquad
 u_i=x_i\min(1,d^2/n^2)
$$

for individual configurations, with $u=0$ for $n=0$. This stronger statement will be useful for repeated observations.

## 4. The channel used for the lower bound

Partition $N=\sum m_i$ coordinates into consecutive blocks $I_i$ of sizes $m_i$. We give a list of block diagonal unitaries on these coordinates. Each has its own system control label. In source branch $i$, restrict every unitary to block $I_i$. Apply the resulting controlled unitary, supply the maximally mixed state on that block and discard it. This makes a dephasing channel. The measured Schur symbol is the average of the normalized trace Grams in the convention $C_{ab}=\operatorname{tr}(U_a U_b^*)$.

**Global phases.** Take a prime $L\ge\max(5,N)$ of order $N$. Index coordinates by $j=0,\dots,N-1$. For uniform $t\in\mathbb F_L^3$, set

$$
 z_j(t)=\exp(2\pi i\langle t,(j,j^2,j^3)\rangle/L).
$$

Use all diagonal unitaries $\operatorname{diag}(z_j(t))$. The characters are orthonormal for uniform counting probability. Products of any three determine their index multiset, since the first three power sums over a field of characteristic greater than three determine the elementary symmetric polynomials. Equalities between two products of two characters also determine the multiset by cancellation.

**Reflections.** Let a single uniform real $u\in[0,1)$ define a permutation $\sigma$ acting by $\ell\mapsto\lfloor u m_i\rfloor-\ell$ modulo $m_i$ in each block. These are involutions. Each coordinate is sent uniformly over its block, including itself. The combined list changes only at the at most $N+1$ breakpoints $a/m_i$. Use its exact interval probabilities.

**Local phases for each reflection.** Include one label for the permutation matrix $W$. Make a new list of diagonal phase vectors $y$, orthonormal as column functions of the list index, such that $y_{\sigma j}=\overline{y_j}$. For $r$ transpositions use the $r$ conjugate pairs of nonconstant characters on a cyclic group of order $2r+1$. For the fixed points use distinct real Walsh characters on an independent binary group of size the next power of two at least their count, at least one. This list has $O(N^2)$ settings per reflection. For each setting use three more labels

$$
 V=\operatorname{diag}(y),\qquad Y_\pm=(W\pm iV)/\sqrt2.
$$

Both bridges are unitary because $W^*V$ is self-adjoint. Even identical entries of the construction may be given distinct labels. This completes the description in $O(N^3)$ levels.

## 5. Reducing arbitrary interactions to unitary tuples

Each test below uses a pure input on the label system and a binary effect of **constant diagonal**. For a test on a subset extend its effect by the same diagonal constant on all unused labels. Twirl the input by independent third roots on the labels, undo them before measuring, and average. This preserves terms from $|i\rangle\langle j|$ to $|i\rangle\langle j|$ for $i\ne j$. All other surviving terms involve only populations. Their total contribution is fixed by trace preservation.

For an arbitrary joint unitary at size $d$, the off-diagonal multipliers just extracted are $\operatorname{tr}_d(U_{ii}U_{jj}^*)$. Independently replace each diagonal block by a random unitary of that mean, as in Section 3. The off-diagonal moments stay fixed. The diagonal restored to one does not affect these tests. Thus we may work with mixtures of unitary tuples of each destination size. No controlled form was required of the competitor.

## 6. Why near-perfect global phases force near-integer dimensions

Work on one unitary tuple of size $d$ and write $\|X\|_2^2=\operatorname{tr}_d(X^*X)$ with normalized trace. Denote its global labels by $U_z$. Put

$$
 B_j=\mathbb E_z\bar z_j U_z,\quad A(z)=\sum z_j B_j,\quad
 C_j=B_j^*B_j,\quad \mu_j=\operatorname{tr}_d C_j,\quad
 \delta=1-\sum_j\mu_j .
$$

By orthogonal projection, $\delta=\mathbb E\|U_z-A\|_2^2$ and both $\sum B_j^*B_j$ and $\sum B_j B_j^*$ are at most $I$ in positive order. We claim

$$
 L_0=\sum_j\operatorname{tr}_d(C_j-C_j^2)\le10\delta .
$$

Here is the dimension-independent estimate. Let $M=A^*A-I=M_0+\sum_{i\ne j}\bar z_i z_j M_{ij}$ with $M_{ij}=B_i^*B_j$. Products of three characters determine multisets, so the listed frequencies are distinct. In $AM$ the coefficient at $z_j$ is $B_j M_0+\sum_{i\ne j} B_i M_{ij}$. The summed squared norms of these coefficients are at most $2(\|M_0\|_2^2+\sum_{i\ne j}\|M_{ij}\|_2^2)$ by the column and row contractions. Each other frequency $z_\ell\bar z_i z_j$ with $i$ distinct from both positive indices occurs at most twice. The column contraction bounds this remaining sum of squares by $2\sum_{i\ne j}\|M_{ij}\|_2^2$. Consequently

$$
 \mathbb E\|AM\|_2^2\le4\mathbb E\|M\|_2^2 .
$$

Pair $M$ with $A^*(A-U_z)+(A^*-U_z^*)U_z=M$ and apply Cauchy–Schwarz. This gives $\mathbb E\|M\|_2^2\le9\delta$. Finally, if $J=\sum B_i B_i^*$, then

$$
 \sum_{i\ne j}\|M_{ij}\|_2^2=\operatorname{tr}_d J^2-\sum_j\operatorname{tr}_d C_j^2,\qquad
 \operatorname{tr}_d(J-J^2)\le \operatorname{tr}_d(I-J)=\delta .
$$

This proves the claim.

## 7. Reflections enforce equal ranks within blocks

Fix an involution. Write $W,V_y,Y_{\pm,y}$ for the actual unitary labels of the competitor and define

$$
 B'_j=\mathbb E_y\bar y_j V_y,\quad
 H=\mathbb E_y\sum_\pm\|Y_{\pm,y}-(W\pm iV_y)/\sqrt2\|_2^2,\quad
 X=1-\operatorname{Re}\sum_j\operatorname{tr}_d(B_j^* B'_j).
$$

We have $\sum_j\|B_j-B'_j\|_2^2\le2X-\delta$ by projection on the local list. Also

$$
 \mathbb E_y\|W^*V_y-V_y^*W\|_2^2\le8H .
$$

Indeed the two formal bridges have squared singular values given by $I\pm T$ for $T=i(W^*V_y-V_y^*W)/2$. The distance squared to a unitary is at least the normalized sum of squared deviations of the singular values from one, by singular value decomposition. For $|t|\le1$ the sum of $(\sqrt{1+t}-1)^2$ and $(\sqrt{1-t}-1)^2$ is at least $t^2/2$, by squaring or the even binomial series. This proves the inequality.

Project the anti-Hermitian difference onto the local characters using $y_{\sigma j}=\bar y_j$. Replacing $B'$ by $B$ and using $(u+v)^2\le(3/2)u^2+3v^2$ gives

$$
 S=\sum_j\|W^* B_j-B_{\sigma j}^*W\|_2^2\le12 H+12(2X-\delta).
$$

For contractions $U,V$ with the larger norm first, subtract the two squared norms by writing the difference as

$$
 \|U\sqrt{I-V^*V}\|_2^2-\|V\sqrt{I-U^*U}\|_2^2 .
$$

Dropping the second term and expanding $U=(U-V)+V$ bounds this by $(3/2)\|U-V\|_2^2+3\operatorname{tr}_d(V^*V-(V^*V)^2)$. Apply this to each pair in $S$. Either order is allowed, so

$$
 \sum_j|\mu_j-\mu_{\sigma j}|\le (3/2) S+6L_0 .
$$

Choose a uniform representative $j$ in each block $I_i$. For that block let $a_i$ be a sum of Bernoulli variables with success probabilities the eigenvalues of $C_j$. Its conditional mean is $d\mu_j$. Its expected absolute deviation divided by $d$ is at most $2\operatorname{tr}_d(C_j-C_j^2)$ by the triangle inequality. Average over the representatives. With bars denoting the specified reflection probabilities, this proves

$$
 \boxed{\quad \mathbb E x_i=\sum_{j\in I_i}\mu_j,\qquad
 b=\mathbb E|n/d-1|\le63\delta+18\bar H+36\bar X.\quad}
$$

In detail, $b\le\delta+2L_0+\mathbb E_\sigma\sum_j|\mu_j-\mu_{\sigma j}|$. Substituting the two inequalities for the last sum produces $\delta+8L_0+18\bar H+36\bar X-18\delta$, giving the stated bound. The estimate is linear in the reported quantities and survives arbitrary mixtures, including across $d$.

## 8. Reading this inequality in the laboratory model

For the dual vector $c$, Section 7 forces the following quantity to be at least $R$ on every competitor, after averaging its components.

$$
 \sum_i (63-c_i)\left(w_i-\sum_{j\in I_i}\mu_j\right)+18\bar H+36\bar X .
$$

Here are three settings. Use the twirl in Section 5 each time. Their mixture has weights $64,144,72$ divided by 280.

**Global setting.** Prepare the uniform superposition on the global list. Let $\varphi_j$ be the unit vector formed by the samples of character $z_j$ divided by the square root of the list length. Use the effect $\sum_i\sum_{j\in I_i}(63-c_i)|\varphi_j\rangle\langle\varphi_j|/64$. Its eigenvalues are in $[0,1]$ and it has constant diagonal. The probability loss from the source is the first term divided by 64. Equivalently record which block's character subspace was hit and flip a classical coin.

**Bridge setting.** Sample a reflection and its local phase index. Prepare the uniform input on the four labels $W,V_y,Y_+,Y_-$. Let the two rows of a matrix $M$ give the two formal differences in the definition of $H$. The rows are orthogonal of squared length two. Use $I-M^*M/2$ as the effect, with diagonal $1/2$. The source succeeds with probability one and the mean loss is $\bar H/8$.

**Cross setting.** Sample a reflection and prepare equal coherent weight on its local list and the global list, uniform inside each. Write $\psi_j$ for the normalized local character columns. Define $O=\sum_j|\varphi_j\rangle\langle\psi_j|+\sum_j|\psi_j\rangle\langle\varphi_j|$. It has zero diagonal and norm one. The effect $(I+O)/2$ loses $\bar X/2$ from the source probability one.

Thus the total probability gap is at least $R/280$. For each input, the trace norm of the output difference is at least twice the binary probability gap. Averaging therefore gives an induced trace norm lower bound of $R/140$. The same ordinary operator lower bound follows by taking adjoints. The adjoint competitor set is unchanged, and complex conjugation maps the dephasing target to its adjoint while preserving that set and all the norms.

A dual-tight configuration with $n=d$ gives the **exact value of this game**. Use the genuine source blocks in the indicated counts. All three reconstruction errors $\delta,H,X$ vanish. The only difference is in the global outcome probabilities. The dual inequality is then attained. This supplies the examples below.

## 9. Adjacent sizes have a closed formula

For sizes $p,q=p+1$ with probabilities $w,1-w$ and fixed $d$, put $t=d(w/p+(1-w)/q)$, $k=\lfloor t\rfloor$ and $h=t-k$. Then

$$
 R_d=\frac2d\max\{ h(p(k+1)-d),\ (1-h)(d-qk),\ 0\}.
$$

To see this, the count total $s=a+b$ must have mean $t$. For arbitrary integer $s$, $(n-d)_+\ge(p(k+1)-d)(s-k)_+$ when the prefactor is positive. Use $pk\le d$. The corresponding deficit bound is $(d-n)_+\ge(d-qk)(k+1-s)_+$ when its prefactor is positive, using $d\le q(k+1)$. Take expectations.

For equality use $s=k,k+1$ with probabilities $1-h,h$. At each $s$ all integer widths in $[ps,qs]$ occur. Start at the point of each interval closest to $d$. The forced mean excess and deficit are the two positive parts in the maximum. Increase the smaller of them until they balance. This is possible since $pt\le d\le qt$. Interpolate between neighboring integers within each interval, preserving expected absolute deviation because $d$ is integer. The two mean constraints on $s,n$ give exactly the required means of $a,b$. This also handles $h=0$.

**Last gap before exact simulation.** For the fair coin, $p\ge2$, write $P=2p+1$, $C=\lceil p/2\rceil$. Then

$$
 \min_{1\le d<pq}R_d=\frac{C}{pqP},\qquad
 d_*=\lfloor p/2\rfloor P\ \text{attains it}.
$$

A short proof follows. Put $H_0=dP-2pqk\in(0,2pq)$, since $P$ is coprime to $2pq$ and $0<d<pq$. We have $k\le p$. The required inequality is

$$
 \max\{H_0(p(k+1)-d), (2pq-H_0)(d-qk)\}\ge dC/P .
$$

Write $v=d-pk$. If $v<p$, use $H_0=P v-pk$. The case $k=0$ is immediate. For $k\ge1$, $v$ runs inside $[\lceil k/2\rceil,p-1]$. The difference $(Pv-pk)(p-v)-dC/P$ is concave in $v$, so check the endpoints. At the first endpoint for $k=2r$ the ratio of the first term to $d$ is $(p-r)/P\ge C/P$. For $k=2r-1$ it is $(p^2-r^2)/(Pr-p)$. This decreases up to $r=C$ and is at least $C/P$ there because $P(p^2-2C^2)+pC\ge0$. At $v=p-1$ the smallest ratio occurs at $k=p$ and is $(p^2-p-1)/(p^2+p-1)\ge C/P$. The last inequality is equality for $p=2$, and for $p\ge3$ the ratio is at least $5/11$.

For $v\ge p$ set $\ell=k+1\le p$ and $y=q\ell-d$. Now $2pq-H_0=P y-q\ell>0$, so $\lfloor\ell/2\rfloor+1\le y\le\ell$. By concavity check $(P y-q\ell)(q-y)-dC/P$ at the endpoints. At $y=\ell$ the ratio to $d$ of the product is $q-\ell\ge1$. At the lower endpoint the factors are at least $(p+1)/2$ and $C$, giving more than $pqC/P$. This proves the inequality. Equality at $d_*$ follows by substitution. More explicitly, for $r=\lfloor p/2\rfloor$ use counts $(2r+1,0),(r+1,r-1),(r,r)$ with probabilities $r/(2pq),(p-r)r/(2pq)$ and the remainder. The deviations are $p-r,-1,0$. This also proves tightness of the dual at the exact packing $(r,r)$ for every such $d_*$. For $p=1,d=1$ the cost is $1/2$.

| Source sizes, fair coin | Fixed size | $R$ | Exact optimal gap for the specified game |
|---|---:|---:|---:|
| 2 and 3 | 3 | $1/6$ | $1/1680$ |
| 2 and 3 | 5 | $1/30$ | $1/8400$ |
| 9 and 10 | 76 | $1/342$ | $1/95760$ |

For the first row use $c=(0,1/3)$ and the pure three-level packing. For the last row $c=(-1/9,0)$ and four blocks of each size attain the bound. Neither the input dimension nor the universal constants are claimed optimal.

## 10. Reproduction and context

~~~sh
python packing_mismatch.py --full --save
python mismatch_replay.py
python three_probes.py --save
python stream_probes.py
python survival_products.py --full --save
~~~

- The solver imports the rational tableau routine from [dimension_lottery.py](dimension_lottery.py). It solves one game with a doubled penalty to force the means exactly, then one at unit penalty for the supporting slopes. Its [910 entries](Consecutive.csv) agree with the independent closed formula. The lower envelope and explicit laws are checked through $p=256$.
- [Independent replay](mismatch_replay.py) enumerates 68,961 integer alternatives for [152 primal and dual certificates](Mismatch-certificates.json), including all 90 dimensions through the threshold for 9 and 10. No solver is imported.
- [Three probes](three_probes.py) constructs the measurements, checks the inequalities on 240 competitor tuples, simulates all 27 phase choices on a coupled three-label sector, and averages finite Kraus compressions. In our local run the largest disagreement for the population transfer test was below $2\times10^{-15}$. In the [diagnostic table](Three-probes.csv) blank entries mean no dense matrix run.
- [Streaming calculation](stream_probes.py) measures each branch independently, including all 9,226 labels of the large example. It combines the actual responses with the weights of the fixed packing. The three listed gaps agree within $10^{-14}$. These two programs use NumPy. The data are numerical tests of a theory, with no laboratory observations.

The setting draws on [Haagerup and Musat on factorizations](https://arxiv.org/abs/1009.0778), [Musat and Rørdam on ancilla size](https://arxiv.org/abs/1806.10242), [Harris et al. on Schur multipliers](https://arxiv.org/abs/1807.06491), and [Mori on unitary moments](https://arxiv.org/abs/2308.03345). [Kotowski and Kotowski](https://arxiv.org/abs/2606.08784) study a different simulation allowing postselection. The distinction matters here. Our tests count every outcome. Our simulator has to be trace preserving on every use. The [Lean development](Dimension-lottery-lean.md) concerns the earlier exact packing theorem. This quantitative extension has analytic and numerical checks. Independent review and references to any earlier equivalent results are welcome.

## 中文说明

**能否把一个量子模拟问题转成整数分配问题？** 设两台设备每轮都重新准备一个全空间等概率的辅助系统。第一台按已知概率换尺寸。第二台只能使用指定尺寸。两台都可以自由随机选择相互作用。我要问的是，在最难的目标上，第二台最多会差多少。

想象把不同尺寸的小块放进固定空间。允许这一次多一点，下次少一点，要求长期看每一类分到的平均份额准确。最小的平均绝对相对误差记为 $R$。我给出了用这些分配构造真实量子操作的写法，也构造了一个只改变相位相干性的通道，迫使所有近似它的设备交出一组接近的整数分配。最坏的通道误差落在 $R/140$ 到 $2R$ 之间。这个范围可能很宽，但常数与系统有多大、可选的尺寸有多少无关。

**怎样让整数约束出现在读数里？** 第一种设置检查不同能级组的比例，第二种检查相位关系，第三种比较两套记录能否互相对上。三种设置随机混用，只读取主系统。即使对方故意把一部分概率送到其他能级，得分也不能绕过同一个下界。

九级、十级等概率时，九十级以下的 89 种固定尺寸已经逐个核算。76 级在这个整数指标上最优，$R=1/342$。专门检验 76 级的游戏里，双方成功率约为 99.66270% 和 99.66165%，相差约 0.00104 个百分点。这里的对手已经达到了这项游戏的最高可能分数。换一种测量规则还可能拉开更大差距。抗噪构造用了 9226 个主系统能级，比精确下界的十个多得多。这是实际落地的重要困难。对手若能保密自己选了哪种固定设备，请看[重复检验](Hidden-size.md#中文说明)。
