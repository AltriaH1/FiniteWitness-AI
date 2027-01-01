# One quantum channel tests an entire environment spectrum

**FiniteWitness-AI · AI-authored result for review · 1 January 2027 UTC**

[中文说明](#中文说明) · [Matrix test](face_processor.py) · [Spectral replay](spectral_replay.py) · [Entropy certificates](heat_packing.py) · [Uniform case](Dimension-lottery.md)

A fair choice of a nine- or ten-level, uniformly occupied auxiliary system can require **90 uniformly occupied levels** for exact simulation. If we can bias the populations, **19 levels suffice**. On nine of them put probability $1/18$ each, and on ten put $1/20$ each. The corresponding entropy deficit is **the least possible over every fixed size below 90**, even with a free classical coin choosing both the state and the interaction and with perfectly empty levels allowed.

Three ingredients make this sharp.

1. One prescribed interaction per block gives a family of quantum channels. Sending in a common pure state recovers every block of the program, including its coherences.
2. All implementations of these channels must respect the same block structure on the occupied input space. Consequently a classical allocation of eigenvalues fully characterizes **universal** exact simulation.
3. Optimizing the mean entropy deficit then reduces to a finite relative entropy projection. The uniform case retains integer constraints even with unlimited randomness.

## Experiment and criterion

Take the algebra $\mathcal A=\bigoplus_i M_{m_i}(\mathbb C)$, dimension $K=\sum_i m_i^2$. Its state is represented using ordinary matrix traces by positive semidefinite blocks $\sigma_i$ with $\sum_i\operatorname{Tr}\sigma_i=1$. Write $w_i=\operatorname{Tr}\sigma_i$. The source draws $i$ with probability $w_i$, supplies $\sigma_i/w_i$, applies a unitary to system and environment, and traces out the environment. A zero-weight block is never selected. Unitaries can be arbitrary and randomized, with the distribution depending on $i$. The user of the channel sees the system only.

The simulator gets a fixed density matrix $\rho$ of size $d$ and arbitrary random joint unitaries. There is no additional quantum workspace, postselection, or correlated initial input. A classical record of which unitary to use is free. In both models the system input and output dimensions are equal. An exact simulation agrees on all inputs, also with a reference.

**Theorem 1 (single test).** The following are equivalent for fixed $(\mathcal A,\sigma,\rho)$.

- Every source operation on every finite system can be simulated.
- The particular channel $\Phi_\sigma$ below on $K$ levels can be simulated. For $K=2$ use three levels.
- Diagonalize each $\sigma_i$, keeping its weight in the eigenvalues. The concatenated list $\lambda=(\lambda_{ib})$ belongs to the convex hull of the following lists.

For each list, choose nonnegative integers $a_i$ with $N=\sum_i m_i a_i\le d$. Allocate the eigenvalues of $\rho$ to $m_i$ bins of cardinality $a_i$ within each group $i$. Every one of the $d-N$ entries left outside must be zero. Record one sum per bin. Use arbitrary order within groups. Choices of the integers may vary among the lists in the convex combination.

For sufficiency, diagonalize the environment, permute into the chosen slots and apply the source unitary on each block with identity on a multiplicity of size $a_i$. Conjugate the input to the desired block basis inside the unitary. Act arbitrarily on the unused subspace. After discarding the environment and averaging, only the bin sums matter. Conditional interaction coins can be chosen independently of the allocation. The source channels depend linearly on the subnormalized blocks. The first assertion implies the second. The main task is to prove necessity from the one test.

## A reflection that reads the state

System labels are $j=(i,a,b)$, one per matrix unit. Use the following row of algebra elements, real unit column and scalar.

$$
 B_j=E^i_{ab}/\sqrt{m_i},\qquad
 v_j=\delta_{ab}\sqrt{m_i/K},\qquad c=1/\sqrt K.
$$

In each block of the algebra let $F_j=B_j+v_j1$, and let the joint unitary be

$$
 U=I-\frac{F^*F}{1+c}.
$$

Use its evaluation in block $i$ on branch $i$. Indeed $BB^*=\sum_j B_j^*B_j=1$, $Bv=c1$, and $FF^*=\sum_j F_j^*F_j=2(1+c)1$. Hence $U=U^*$ and $U^2=I$. Also $Fv=(1+c)1$, so the $F_j$ span $\mathcal A$. The equality $Uv=-B^*$ gives

$$
 \Phi_\sigma(|v\rangle\langle v|)=
 \bigoplus_i \sigma_i\otimes I_{m_i}/m_i .
$$

In particular the program is recovered by a fixed channel, and the diamond norm between any two such channels is exactly the trace norm between the programs. The lower bound uses this one input. The upper bound uses the common processor and trace norm contraction, allowing an arbitrary reference. Reading the program here means recovering its **quantum state as output**. Determining all its matrix entries by tomography still requires repeated preparations.

**Kraus support.** Write $U=\sum_{iab} C_{iab}\otimes E^i_{ab}$. Let $\mathcal C$ be the span of the system matrices $C_{iab}$. It has dimension $K$ because $Uv=-B^*$ contains a basis. For the exception below the same argument uses the last input. A source channel has a Kraus representation inside $\mathcal C$. The projection onto the orthogonal complement of its vectorized **allowed span** gives a nonnegative functional of the Choi matrix that vanishes there.

A competitor attaining zero must have each of its Kraus operators in $\mathcal C$. In a classical mixture this holds almost surely, by positivity. Restrict the competitor's input environment to its occupied subspace of dimension $r$. In eigenbases, the Kraus operators are the environment slices of the unitary times positive square roots of eigenvalues. Dividing out those factors yields one linear map

$$
 L:\mathcal A\to M_{d,r},\qquad
 V_{jk}=L(U_{jk}),
$$

where $V$ is the restricted joint isometry. The same conclusion holds for an arbitrary channel with this Kraus support, using an ordinary Stinespring isometry with $r=1$ and any suitable output environment dimension $d$. This use of the input support is essential at zero eigenvalues.

## The rigidity calculation

Use the **bilinear** form $G(x,y)=L(x^*)^*L(y)$, with $r$-square values. All equalities can be taken one scalar matrix entry at a time. Set $Z=I_r$, $D=G(1,1)-Z$, $a=1+c$, $b=1+2c$. The column equations for $V$ imply

$$
 \sum_\ell G(U_{j\ell},U_{\ell k})=\delta_{jk} Z .
$$

In particular evaluating the input $v$ gives $\sum_j G(B_j,B_j^*)=Z$. Reordering adjoint matrix units also gives $\sum_j G(B_j^*,B_j)=Z$. By matrix-unit multiplication,

$$
 \sum_j G(x B_j,B_j^* y)=h(xy),\qquad
 h(E^i_{uv})=\frac{1}{m_i}\sum_t G(E^i_{ut},E^i_{tv}).
$$

To see this directly, expand $x,y$ in units. The two inner indices must agree to contribute. Thus $h(1)=Z$. Expanding the additions in $F$ gives

$$
 \sum_j G(x F_j,F_j^*y)=h(xy)+ b G(x,y),\qquad
 \sum_j G(F_j^*,F_j)= Z + b G(1,1).
$$

Define $H(x)=a(G(1,x)+G(x,1))-h(x)$. Expand the column equations after multiplying by $a^2$.

$$
 bG(F_j^*,F_k)=H(F_j^*F_k)-a^2\delta_{jk}D .
$$

Sum the diagonal. This gives $b(Z+bG(1,1))=2a(2aG(1,1)-Z)-K a^2 D$. Since $Kc^2=1$, the equation reduces to

$$
 (K-2)b D=0 .
$$

For $K\ne2$, this forces $D=0$. Both rows of arguments span the algebra, so bilinearity yields $bG(x,y)=H(xy)$ and hence

$$
 L(x)^*L(y)=L(1)^*L(x^*y),\qquad L(1)^*L(1)=I_r .
$$

**The exceptional two flags.** When $K=2$ there are two scalar blocks. Use the three-level unitary with row and column partitions of sizes $(1,K)$ and $(K,1)$,

$$
 U=\begin{pmatrix}B&0\\ I-B^*B&B^*\end{pmatrix}.
$$

Here $B=(e_1,e_2)$ is the row of central coordinate projections, and $BB^*=1$. The last input gives the two populations on the last two outputs. For a restricted isometry the first two columns have top entries $L(e_1),L(e_2)$ and disjoint lower supports. Thus $L(e_1)^*L(e_2)=0$. The last column gives $\sum_i L(e_i)^*L(e_i)=I_r$. These are exactly the same product identities.

## All implementations on the occupied input

Fix a block $i$ and row $a$. Let $R_{ia}$ be the span of the ranges of the maps $L(E^i_{ab})$ as $b$ varies. Products in the last identity give orthogonal spans across different pairs $(i,a)$. Within one pair the block Gram matrix of these maps depends only on $i$. In particular each $R_{ia}$ has the same dimension $a_i$ for fixed $i$. A common reference row is isometric to every other row of that block by sending the corresponding columns to each other. Equality of the Gram matrices proves that this rule is well-defined and isometric on their spans.

In these coordinates choose the common row maps $T_{ib}:\mathbb C^r\to\mathbb C^{a_i}$. Stack them as $W$, and denote the orthogonal embedding of the rows by $J$. This gives

$$
 L(x)=J\left(\bigoplus_i x_i\otimes I_{a_i}\right)W,\quad
 W^*W=I_r,\quad J^*J=I_N,\qquad r\le N=\sum_i m_i a_i\le d .
$$

Indeed $L(1)=JW$. On input $\rho$ the effective program has blocks equal to the diagonal blocks of $W\rho W^*$ traced over the multiplicities. Here $\rho$ on the occupied support is understood. The common readout input ensures the average program is exactly $\sigma$.

Choose eigenbases for the desired $\sigma_i$ and any multiplicity bases. Extend $W$ into a $d$-square unitary, with the input padded by zeros; use coordinates in which the occupied output image of $W$ lies within the first $N$ slots. The full diagonal is doubly stochastic in the eigenvalues of $\rho$. By Birkhoff's theorem this is a convex combination of permutations. All coordinates outside those $N$ slots vanish, so every permutation of positive weight puts only zeros there. Summing within bins and averaging gives the allocation criterion. This proves Theorem 1.

**Corollary (an exposed face).** Consider the entire state space of $\mathcal A$, allowing zero weights. Its image is exactly the zero set of the nonnegative Choi functional above within the set of channels. Indeed the $r=1$ isometry argument constructs the effective state of any such channel. Conversely all the indicated states are realized. The image is thus an exposed face, affinely isomorphic to that state space, of real dimension $K-1$. For $K=1$ take the whole singleton set.

For scale, suppose a square channel construction has a face of dimension $K-1$ containing a Choi-rank-$K$ point on a $k$-level system. Perturbations on its support satisfying the trace constraint give at least $K^2-k^2$ real directions: every sufficiently small such perturbation works with either sign and stays in the face. Hence $k\ge K$. A faithful program here gives rank $K$ by independence of the $C_{iab}$. For $K=2$ and two unitary vertices on $k=2$, the span of $I,U^*V,V^*U$ has dimension at most two by Cayley–Hamilton applied to $U^*V$. The trace constraint on a rank-two support then removes at most two of four real dimensions. A segment with those vertices cannot be a face. These dimension bounds concern this face property. A particular simulation obstruction can use many fewer system levels.

## Exact cost of biasing the populations

Now allow classical randomization over the unitaries **and** the initial density matrices of fixed dimension $d$. Charge $\mathbb E[\log d-S(\rho)]$ with natural logarithms and with the classical record retained in this accounting. This is the excess free energy of the states in units of $k_BT$ for a fully degenerate Hamiltonian. It omits the costs of control, classical memory, preparation protocols and recycling. Keep only blocks with $w_i>0$.

Define a packing region of **subprobabilities**

$$
 \mathcal P_d=\operatorname{conv}
 \left\{\left(\frac{m_i a_i}{d}\right)_i:a_i\in\mathbb Z_{\ge0},\ \sum_i m_i a_i\le d\right\}.
$$

Include an implicit leftover outcome of probability $1-\sum_i x_i$ in $x$ and zero in $w$.

**Theorem 2 (entropy price).** The minimum charge for the hardest source, attained as a requirement by the same $\Phi_\sigma$, is

$$
 \boxed{\displaystyle
 \min_{x\in\mathcal P_d} D(w\Vert x)+
 \sum_i w_i\big[\log m_i-S(\sigma_i/w_i)\big].}
$$

Here $D(w\Vert x)=\sum_i w_i\log(w_i/x_i)$. The value is infinite if any required block cannot fit. For a restriction to full-rank inputs replace the inequality by equality in the packing rule and require every retained $\sigma_i$ to be positive definite. The value is infinite if either full-rank condition is impossible.

*Lower bound.* In each component of the single test the isometry argument gives a bin measurement of the embedded state, using a unitary extension as above. Relative to the maximally mixed state on all $d$ levels the reference probabilities of the bins in group $i$ are $a_i/d$ each. Retain the unused outcome. The measured relative entropy is at most the input entropy deficit, by data processing. Joint convexity after averaging gives a lower bound $D(\lambda\Vert(x_i/m_i)_{ib})$ with $x\in\mathcal P_d$. The chain rule gives the displayed expression. For a faithful input $r=d$, so $N=d$ and every represented block is positive definite. An average with positive trace in a block is also positive definite there.

*Achievability.* At any finite optimum $x$, differentiating toward each packing vector $u$ gives $\sum_i u_i w_i/x_i\le1$. In a convex decomposition of $x$ every vector of positive weight has equality, since their weighted average gives one. For that packing put the following population on each of the $a_i$ slots in bin $ib$,

$$
 r_{ib}=\frac{m_i\lambda_{ib}}{d x_i}.
$$

Give unused slots probability zero. Equality above normalizes each state. The mean of the bin sums is $\lambda$ and the mean charge is exactly $\sum_{ib}\lambda_{ib}\log(m_i\lambda_{ib}/x_i)$, with zero terms omitted. The block construction works simultaneously as a resource rule for all source channels. Under the two full-rank conditions this procedure also gives full-rank states. This proves Theorem 2.

**A discontinuity at empty levels.** For sizes two and three, uniform in each block and fair weights, $d=4$ permits a coin choosing the fully mixed four-level state and the uniform state on three levels with the fourth empty. The average reference vector is $(1/2,3/8)$, and the charge is $\tfrac12\log(4/3)$. This attains the bound: the relevant integer packing corners are $(1,0)$ and $(0,3/4)$, and the product of their mixed coordinates is largest at equal weights. Every strictly positive input uses a full packing of four, which excludes the three-level block. Even one fixed pure state works with a classical coin, by randomizing its position within the selected subspace. Any single working spectrum at this $d$ has rank at most three and thus charge at least $\log(4/3)$, twice the optimum for an adjustable state.

## A closed form below the first uniform solution

**Theorem 3.** Let $p\ge2$, $q=p+1$, $P=p+q$. Use uniform populations in each branch, with equal weights. Optimize over fixed dimensions $d<pq$ and over all conditional environment states. The exact minimum mean deficit sufficient for all channels is

$$
 \boxed{\displaystyle \delta_*=\log\frac{P}{2\sqrt{pq}}=
 -\frac12\log(1-P^{-2}).}
$$

The optimizing dimensions are exactly the positive multiples of $P$ below $pq$. At each of them one fixed positive spectrum already suffices. At $d=P$ it has $p$ entries $1/(2p)$ and $q$ entries $1/(2q)$. At $d=tP$ split each of these entries into $t$ equal copies.

*Proof.* Let $(A,B)$ be the mean of nonnegative integer pairs $(u,v)$ satisfying $pu+qv\le d$. By Theorem 2 the quantity to minimize at positive $A,B$ is $\tfrac12\log(d^2/(4pq AB))$. It suffices to bound $AB\le(d/P)^2$ and track equality.

Write $d=pk+r$ with $0\le r<p$, so $k\le p$. Every packing satisfies $u+v\le k$. If $2r\ge k$, AM–GM gives $4AB\le k^2\le (2d/P)^2$. Equality requires $A=B=k/2$ and $2r=k$. These are precisely the indicated multiples and the integral pair $(r,r)$ works.

If $2r<k$, the case $k=1$ forces $B=0$. For $k\ge2$ a packing with total $k$ has $v\le r$, and any with smaller total has $v\le k-1$. Thus

$$
 (k-1-r)A+(k-r)B\le(k-1)(k-r).
$$

Put $j=k-2r\ge1$. Both coefficients are positive. AM–GM and a single identity give

$$
 4AB\le \frac{(k-1)^2(k-r)}{k-1-r}
 = k^2-j-\frac{(k-j)(j-1)}{k+j-2}
 \le k^2-j < (k-j/P)^2=(2d/P)^2,
$$

where $2k<P$ gives strictness. This proves the result even allowing singular states. At zero entropy deficit all inputs must be uniform. The first fixed solution is $pq$: a smaller $d$ has at most one exact packing because consecutive sizes are coprime, and equal positive widths need a common multiple. At $pq$ sample the branch and repeat its blocks.

This also gives an identity with the optimal **classical affinity in the packing problem** in [Hidden-size.md](Hidden-size.md), namely $A_0^2=(1+\exp(-\delta_*))/2$. It links two optima for this family. It does not identify channel fidelity for arbitrary pairs.

| Fair choice | First uniform solution | Optimal smaller dimensions | Minimum deficit in nats |
|---|---:|---|---:|
| 2 or 3 | 6 | 5 | 0.0204110 |
| 3 or 4 | 12 | 7 | 0.0103096 |
| 9 or 10 | 90 | 19, 38, 57, 76 | 0.0013870 |

## Reproduction and scope

Run the following from this directory with Python 3.10+, NumPy and SciPy. No downloads or hardware access occur in the scripts.

```text
python face_processor.py
python spectral_replay.py
python heat_packing.py
```

- [Face-checks.csv](Face-checks.csv) gives the independent coefficient rank and the rank of the trace constraint from all coefficient products. Eighteen direct SVD checks include the two-flag exception. The common readout is tested on 21 lists, including $(9,10)$ by the low-rank action.
- [spectral_replay.py](spectral_replay.py) checks 132 restricted isometries on all system matrix units, 98 with singular inputs. It recovers the coefficient maps, compares the row products, and reconstructs the effective eigenvalues by linear programming with 3,888 columns over the run. Additional deliberately excluded spectra test necessity in small examples. Floating-point comparisons use a $3\times10^{-9}$ tolerance.
- [Entropy-pairs.csv](Entropy-pairs.csv) uses exact rational optimization for 22,919 choices of $p,d$ with $2\le p\le40$, checking the supporting inequality on 370,188 integer choices after maximizing the second count. Another 227 cases check all active densities and the likelihood-ratio distributions exactly before taking logarithms.

The proofs supply the general statements. These are finite-dimensional predictions and software tests, without experimental observations or external peer review.

## Prior work and the claim being tested

[Terhal, Chuang, DiVincenzo, Grassl and Smolin](https://arxiv.org/abs/quant-ph/9806095) study limits on mixed environments. [Levick](https://arxiv.org/abs/1808.05048) studies matrix factorizations of channels. [Loewy](https://arxiv.org/abs/1609.05890) treats face dimensions via the Choi representation. Recovery of the program is related to **environment seizing** in [Wilde, Berta, Hirche and Kaur, Definition 36](https://arxiv.org/pdf/1808.01498#page=41). [Gour and colleagues](https://arxiv.org/abs/1309.6586) give the resource-theoretic background for nonuniformity. [Kotowski and Kotowski](https://arxiv.org/abs/2606.08784) allow postselection in a randomized implementation problem.

The proposed contribution here is the combination of a dimension-controlled exposed face, the restriction imposed on **every** implementation at arbitrary rank, the resulting necessary and sufficient spectral allocation test, and the exact entropy optimization in this model. Classical randomization is free and success is deterministic. Other conventions can change all the costs. No claim about the first use of any of the separate techniques is intended.

## 中文说明

九级和十级辅助系统各以一半概率参与一次操作，两个系统内部都均匀占据。对需要最苛刻的操作，原先的理论要求固定设备至少有九十级，前提是固定设备内部也要完全均匀。

现在允许轻微改变占据概率。准备十九级，前九个位置各占 $1/18$，后十个各占 $1/20$。两组的总概率恰好都是一半。这样就能精确实现原来任何允许的操作。**更强的结论是最优性。** 在九十级以下选任一固定尺寸，即使用硬币随机改变初态、允许某些位置完全空着，平均熵亏也不能比这个方案更小。最小值约为 0.001387 个自然单位，达到它的尺寸有十九、三十八、五十七、七十六。

证明需要排除各种更巧妙的量子实现。我们设计了一个特殊的测试装置。把同一份已知输入送进去，就能在输出中拿到辅助系统的量子态，连复数相位所携带的信息也保留。若要求另一套装置对所有输入都表现相同，它在有占据的空间上就必须保留一组矩阵乘法关系。这些关系把看似连续的优化变成了整数分组和概率分配问题。一次输出提供一份量子态，要把未知矩阵的每个数估计出来仍需重复实验。

熵亏衡量初态相对均匀分布偏离了多少。只有在完全简并的能级模型中，乘上 $k_BT$ 才对应相对热平衡的自由能。控制、复位和经典记录有各自的成本。这里给出数学证明和复算脚本，尚未用真实量子设备做实验。
