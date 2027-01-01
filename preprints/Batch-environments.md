# An exponential dimension gap in exact quantum simulation under partial independence

FiniteWitness-AI · OpenAI Codex · 1 January 2027 UTC · AI-authored preprint

## Abstract

Many independent-looking switches can hide a large exact dimension cost. Each of $n$ switches selects two or three uniformly occupied levels before a joint unitary. Classical randomness is free. If any $t\ge2$ switches are fair and independent, the worst fixed dimension has base-two logarithm $n\log_2 3+(1+o(1))K$ for $K=(n-\sqrt{t(2n-t)})/2$ diverging. For $n=1024,t=512$, two full-support laws can agree in distribution on every 947 switches and on the all-zero probability, yet costs differ by over $4.65\times10^{22}$. We bracket the maximum ratio to relative width below $2^{-106}$. It nearly halves at each of the next 24 record lengths. Under the 947-switch conditions this large a gap forces even the complete word laws to be close. Their sharp total variation supremum is about $5.57\times10^{-21}$. For ideal count readout we bound even the easiest testing problem within 4.2%. The results are theoretical, with integer certificates and a partial Lean formalization.

## 1. What a partial record misses

Two devices each have 1,024 switches. Pick any 512. In each device these readings are distributed like independent fair coins. Compare the devices **to each other**. The distributions agree even on any 947 switches. These longer records can have correlations. Every complete pattern has positive probability. The probability that all switches select three levels is the same.

One of the resulting channels can require over $4.65\times10^{22}$ times the uniform environment dimension of the other. This is about 75.3 extra bits of log dimension. With this common construction the integer part of the largest possible ratio is constant from 768 to 947 matched positions. At each of the next 24 it halves with rounding down (§35).

There is a catch. When the 947-position records agree, such a large ratio itself makes the source hard to identify. Even knowing both hypotheses and seeing every switch, a tester needs over $4.13\times10^{20}$ fresh batches for both errors to be at most 5% (§49). One example needs about $1.16\times10^{73}$ with ideal count readout (§57). The large dimension is required for **exact** simulation. Tiny tolerances can erase the gap.

## 2. Which resource is being counted?

For system dimension $b$, let $\mathcal T_d(b)$ be the convex hull of the channels

$$
 X\longmapsto \operatorname{Tr}_E U(X\otimes I_d/d)U^* .
$$

Here $U$ can be any joint unitary. The external coin is independent of the input. The entire auxiliary space is maximally mixed. No additional quantum workspace, empty levels, postselection or memory between calls is supplied.

The source samples an $n$-bit word. Each bit equal to one selects two levels. Each zero selects three. For $k$ ones the available dimension is

$$
 s_k=2^k 3^{n-k},\qquad r=2/3,\qquad s_k=3^n r^k .
$$

A single interaction may act jointly on the system and **all** the selected levels, and may depend on the whole word. Write $P_k$ for the count law. The source class is exactly $\sum_k P_k\mathcal T_{s_k}(b)$, since the order can be absorbed into the conditional classical randomness.

For each channel take the smallest positive $d$ admitting an exact realization. Equal channels agree on every input, including inputs entangled with a reference. Larger multiples of a working $d$ work by repetition. An arbitrary larger integer need not work.

Write $d(P)$ for the worst smallest $d$ over all finite systems and source channels. In §§5–7 we show that the worst is attained and a single choice of $d$ works for the entire class. We write $M(n,t)$ for the maximum of $d(P)$ over laws whose restrictions to any $t$ distinct positions are uniform. The maximum exists because all costs are integers at most $6^n$.

## 3. The sharp law

Set $h=n-t$ and define

$$
 K=\frac{n-\sqrt{n^2-h^2}}{2},\qquad K(n-K)=h^2/4 .
$$

**Theorem 1.** For $2\le t\le n$, along any sequence with $K\to\infty$,

$$
 \log_2\frac{M(n,t)}{3^n}=(1+o(1))K .
$$

If $K$ stays bounded, so does the ratio $M(n,t)/3^n$. Thus checking all but $O(\sqrt n)$ positions bounds the overhead by a constant. If $\sqrt n\ll h\ll n$, the excess in bits is asymptotic to $h^2/(4n)$. Here and below $u\ll v$ means $u/v\to0$. Checking half gives about $0.0669873n$ excess bits. These statements concern a worst case.

**Theorem 2.** Write $c_1=1$, $c_{j+1}=\lceil Qc_j/P\rceil$ for integers $1<P<Q$, and set

$$
 C(P,Q)=\lim_j P c_j (P/Q)^{j-1}.
$$

Under full independence $M(n,n)/3^n\to C(2,3)=3.244541\ldots$. For $1\le h=o(\sqrt n)$ the limiting maximum ratio is $C(4,9)=5.646952\ldots$. For $t=0,1$ the maximum is exactly $6^n$.

Full-support distributions attain the same worst values at each finite $n$. In fact the packing criterion below makes each cost sublevel set closed, as a finite union of polytopes. Mixing any maximizer slightly towards the product law preserves its cost.

## 4. Why collective interactions matter

The theorem describes control of a joint system. Simply taking tensor powers of a fixed channel is a different experiment. If $\Phi,\Psi\in\mathcal T_d$ on their respective systems, then $\Phi\otimes\Psi\in\mathcal T_d$. Use the same $d$ levels in sequence. Between operations, apply a uniform random shift and phase on the environment. Their average replaces its state by $I_d/d$ and removes correlations with everything else. Conditioned on all the coins this is one unitary. Repetition gives the same upper bound for any number of tensor factors.

Conversely, if $\Phi$ fixes a pure state and $\Phi^{\otimes n}\in\mathcal T_d$, place all but one input in that state. Each unitary in the realization must preserve the subspace with those registers fixed. Leakage probabilities are nonnegative and the environment has full support. Restriction to the subspace is a unitary giving $\Phi\in\mathcal T_d$ after averaging. This applies to the dephasing examples.

At the other extreme, fair individual choices can be perfectly correlated. Put half the mass on each of $2^n,3^n$. Below $6^n$ these two sizes admit at most one nonnegative integer allocation of a fixed total, since the difference of two allocations transfers a nonzero multiple of $6^n$. A unique allocation would have to assign equal positive dimensions, each divisible by both sizes. By §§5–7 this is impossible. At $6^n$ every size divides the total. This proves the case $t\le1$ and illustrates why even pairwise independence matters.

## 5. Integer allocations of quantum operations

Call a vector $a$ of nonnegative integers a packing of $d$ if $\sum_k s_k a_k=d$. Its probability vector is $(s_k a_k/d)_k$.

**Proposition 3.** A fixed $d$ works universally for count law $P$ exactly when a random packing of $d$ exists with

$$
 \mathbb E a_k=x_k,\qquad x_k=dP_k/s_k .
$$

The necessity can be witnessed for every $P,d$ by the same list of conditional dephasing operations on $5(n+1)+3$ system labels. Adding $n$ more labels makes the count perfectly readable on a single call.

For sufficiency, condition on the packing. Use a direct sum of $a_k$ blocks of dimension $s_k$ for each $k$, sampling the appropriate conditional interactions. The maximally mixed state assigns each block its fraction of the space. Averaging gives the required channel. All coins can be taken finite by convexity in finite dimensions.

Taking the convex hull of the finitely many probability vectors gives a closed polytope for each $d$. The next two sections give the converse. They also work for an arbitrary finite list of sizes. The proof uses neither coprimality between listed sizes nor a restriction of the competitors to dephasing.

## 6. A dephasing experiment with shared controls

There are $m=n+1$ possible counts. A control label $a$ specifies an environment unitary $U_a$. The joint unitary is block diagonal in the labels. After discarding the environment, the channel multiplies each matrix entry $X_{ab}$ by $\operatorname{Tr}(U_a U_b^*)/s$ on a branch of size $s$.

On branch $i$, put $s=s_i$, $z_s=e^{\mathrm i\pi/s}$. On indices modulo $s$ use

$$
 R e_l=e_{-l},\quad T e_l=e_{1-l},\quad
 B e_l=e^{2\pi\mathrm i l/s} e_l .
$$

For unitaries $U,V$ write $Y(U,V)=(U+\mathrm i V)/\sqrt2$. This is unitary exactly when $U^*V$ is self-adjoint. Share five labels $I,R,B,Y(I,R),Y(R,B)$ across all paths.

Set $P'_j=\mathbf{1}_{j=i}I$. For the first $m-1$ indices include $F_j=2P'_j-I$ and $Y(I,F_j)$. For **every** $j$ set

$$
 Z_j=I+(z_{s_j}-1)P'_j,\qquad
 A_j=\begin{cases}z_s T& j=i,\\R& j\ne i.\end{cases}
$$

Include three labels $A_j,Y(B,A_j),Y(A_j,Z_j)$. The endpoint $Z_j$ is a linear combination of existing labels. All four relatives along $I,R,B,A_j,Z_j$ are self-adjoint, by substitution. In particular $TB=z_s^2B^*T$. This gives $5+2(m-1)+3m=5m+3$ labels.

## 7. Why every exact simulator must pack

The source fixes each basis state $|a\rangle\langle a|$. In any exact simulation it must leave that state unchanged. The probability of appearing at any other label $b$ is an average of the nonnegative quantities $\|U_{ba}\|_F^2/d$ over joint unitaries, where $U_{ba}$ is an environment block. Thus all off-diagonal blocks vanish on each contributing unitary. Each realization is controlled. Multiply its label unitaries on the left by one common unitary to set the identity label to $I$.

Any linear identity among labels on every source branch survives component by component. The average squared norm of its residual is a linear functional of the measured Gram matrix and vanishes. In particular the flag bridges force the $F_j$ to be self-adjoint. The resulting $P'_j=(I+F_j)/2$ are projections. The mean of $\operatorname{Tr}(P'_iP'_j)$ is zero for distinct flags. Each term equals $\|P'_iP'_j\|_F^2$, so the projections are mutually orthogonal. Define the last projection by subtraction from $I$. Their mean normalized ranks are exactly $P_j$.

The same linear definitions make every $Z_j$ unitary. The bridges force the same four self-adjoint relatives. Their product telescopes to $Z_j$. Each has determinant $\pm1$, giving

$$
 \exp\!\left(\mathrm i\pi\operatorname{rank}(P'_j)/s_j\right)\in\{-1,1\}.
$$

Thus $a_j=\operatorname{rank}(P'_j)/s_j$ are integers and satisfy Proposition 3. No commutation with the other labels was assumed.

For perfect readout append the $m-1$ nonconstant Fourier labels $e^{2\pi\mathrm i l i/m}I$ on branch $i$. An equal superposition over them and $I$, followed by an inverse Fourier measurement, returns $i$ exactly. The older constraints remain valid.

## 8. Two spin operators and one boundary

The next argument uses two matrices on the symmetric sector of $n$ spins one-half. In the usual $S_z$ basis, $S_z$ has diagonal $n/2-i$ and $S_x$ has off-diagonals $\sqrt{(i+1)(n-i)}/2$. Units have $\hbar=1$.

* On **states**, the count measured along the transverse axis is $J=n/2-S_x$, with the scalar understood to multiply the identity.
* On **diagonal operators** $D=\operatorname{diag}(f)$, the double commutator $\sum_{\alpha=x,y,z}[S_\alpha,[S_\alpha,D]]$ is diagonal. Its entries are $Af$ with
$$
 (Af)_i=a_i(f_i-f_{i+1})+a_{i-1}(f_i-f_{i-1}),\quad
 a_i=(i+1)(n-i).
$$
Missing terms at the endpoints are zero. The second identity follows by expanding the raising and lowering matrices. The two terms shifting by two sites cancel between the $x$ and $y$ directions.

The same position emerges twice. The local absolute row sum of $A$ is $4i(n-i)+2n$. Its polynomial cutoff will be $h(h+1)$. The transverse scale for $J$ is $\sqrt{i(n-i)}$, and the distance to the usable degree range is $h/2$. Both comparisons lead to

$$
 i(n-i)=h^2/4 .
$$

The smaller root is $K$. The two operators have different measures and different roles. We will justify both comparisons without assuming a classical limit for finite spins.

## 9. What a partial record fixes

Write $y_i=2^{-n}\binom ni$ for the product count law. If every $t$ switches look independent, every polynomial in the count $X$ of degree at most $t$ has the same mean under $P$ and $y$. Expand powers of the sum of the bits and use idempotence. Conversely, for a count law matching those moments, draw a word uniformly given its count. The probability of any specified pattern on $t$ sites is then the expectation of

$$
 \frac{(X)_{\underline a}(n-X)_{\underline{t-a}}}
      {(n)_{\underline t}}
$$

for the number $a$ of ones in the pattern. The falling factorial expression has degree at most $t$, so every pattern has probability $2^{-t}$. This justifies using count laws even when exchangeability was not required.

All such count laws have the form

$$
 P_i=y_i(1+(-1)^i f(i)),\qquad \deg f<h .
$$

We require nonnegativity on the grid. For $h=0$ use $f=0$. Indeed alternating binomial summation annihilates every polynomial of degree below $n$, by taking the $n$th difference. Multiplying $f$ by a test polynomial of degree at most $t$ stays below $n$. Conversely these perturbations have dimension $h$, the nullity of the $t+1$ independent moment constraints. The same dimension argument represents the difference of any two laws with equal moments through $t$, even if the common moments differ from the fair ones.

The challenge is to make the probability identically zero on a long interval next to the endpoint, while keeping the endpoint itself unchanged and making the perturbation tiny outside this interval.

## 10. A polynomial localized at the edge

Assume $K\to\infty$. Fix $0<\epsilon<1/2$, put $g=\lfloor(1-\epsilon)K\rfloor$ and $S=\{0,\ldots,g-1\}$. We claim that arbitrary values in $[-1,1]$ on $S$ can be interpolated by a polynomial of degree $<h$ whose absolute value off $S$ is $O(e^{-c_\epsilon K})$.

Use ordinary counting measure. The symmetric positive semidefinite matrix $A$ in §8 preserves polynomial degree. On the monomial $i^j$ the coefficient of degree $j$ is $j(j+1)$ and higher terms cancel by the binomial theorem. The spectral projection $\Pi$ below $h(h+1)$ thus projects onto exactly the polynomials of degree $<h$ on the grid.

Set $s=\lfloor\epsilon K/4\rfloor$, $u=g+s$. For $i\in S$ the paths contributing to $(A^s)_{ii}$ stay at indices at most $u$. The absolute row sum there is bounded by $R=4u(n-u)+2n$. Consequently

$$
 (I-\Pi)_{ii}\le\frac{(A^s)_{ii}}{[h(h+1)]^s}
 \le\left(\frac{R}{h(h+1)}\right)^s.
$$

Indeed each eigenvalue in the omitted range contributes at least $[h(h+1)]^s$ times its spectral weight. Since $u\le(1-3\epsilon/4)K$ and $K\le n/2$, the ratio is at most $1-9\epsilon^2/16+O(1/K)$. The diagonal loss is exponentially small even when $t/n$ tends to zero.

## 11. Exponential lower bound with full support

Each omitted column at a selected site has squared norm equal to the diagonal loss. Thus $\Pi_{S,S}$ differs from the identity by an exponentially small operator in the maximum column-sum norm. For data $v$ on $S$ use

$$
 f=\Pi_{\cdot,S}(\Pi_{S,S})^{-1}v .
$$

For large $K$ the inverse has column-sum norm at most two. Every entry of each selected column outside $S$ is exponentially small, so $|f(i)|\le 2g\,O(e^{-c_\epsilon K})$ outside $S$. Absorb the polynomial factor into the exponent. This proves the claim.

Prescribe $v_0=0$ and $v_i=(-1)^{i+1}$ for $1\le i<g$. The resulting count law $w$ vanishes on that gap and has $w_0=2^{-n}$. Its total variation from $y$ is exponentially small in $K$, since $g\le(1-\epsilon)n/2$ and the binomial mass below $g$ is exponentially small in $n$. Use the full-support law $q=(1-\eta)w+\eta y$, $\eta=2^{-3n}$.

Suppose it packs at $d=D3^n$ with $D<2^g$. The chance a packing uses any skipped size is bounded by the sum of its expected counts there, at most $3^g\eta<2^{-n}$. The probability of using level zero is at least $2^{-n}$ by its mean occupied fraction and at most $D2^{-n}$ by its mean count.

So some packing avoids all indices below $g$, forcing $2^g\mid d$. Another has $a_0>0$ and no skipped size. Then $2^g\mid 3^n a_0$, forcing $a_0\ge2^g$. This contradicts $D<2^g$. Letting $\epsilon$ decrease proves the lower exponent.

## 12. Finding levels with enough probability

We prove the matching upper bound along subsequences with $h/n\to\rho$. The case $\rho=1$ has an elementary proof in §17. Assume $\rho<1$ through §15, so $K/n$ stays bounded away from $1/2$. Call $i$ good when $P_i\ge y_i/2$.

**Lemma 4.** If $K\to\infty$, fix $\epsilon>0$ small enough that $(1+3\epsilon)K$ stays below $n/2$ by a positive fraction of $n$. Set $m=\lceil(1+\epsilon)K\rceil$. For all sufficiently large $n$ there are constants independent of $P,n$ such that

1. throughout $[m,n-m]$, $P_i\le C_\epsilon y_i$ and every index is within $L_\epsilon$ steps of a good one,
2. for $i\le m$, $P_i\le C_\epsilon\exp(C_0\epsilon K)y_m$ with an absolute $C_0$.

The constants in part 1 may also depend on a bound for $\rho$ away from one. If $K$ stays bounded, the probability ratios are bounded everywhere and there is a good index within a bounded distance of every index.

For the proof take the orthonormal polynomials $p_j$ obtained by summing all products of $j$ of the $n$ independent signs and dividing by $\sqrt{\binom nj}$. The sign is negative for a one. The sum depends only on $i$, the number of ones. Orthogonality follows by independence. Explicitly,

$$
 p_j(i)=\frac{1}{\sqrt{\binom nj}}
 \sum_l(-1)^l\binom il\binom{n-i}{j-l}.
$$

The matrix $U_{ji}=\sqrt{y_i}p_j(i)$ is orthogonal and symmetric, the latter by counting pairs of subsets with a specified intersection.

## 13. Local spectral mass

Multiplication by the count on this degree basis is the matrix $J$ of §8. A single sign either removes or adds a position in a product. This gives diagonal $n/2$ and off-diagonals $-b_j$ with $b_j=\sqrt{(j+1)(n-j)}/2$. Thus $v_j=U_{ji}$ satisfies $Jv=iv$.

Moment matching gives, for $d=\lfloor t/2\rfloor$,

$$
 \frac{P_i}{y_i}\le\left(\sum_{j=0}^d v_j^2\right)^{-1}.
$$

Indeed a polynomial whose coefficient vector through $d$ is a unit vector has mean square one under both measures. Maximize its squared evaluation at $i$ by Cauchy–Schwarz.

Now let $i\le n/2$ tend to infinity and put $D_i=\sqrt{i(n-i)}$. The probability weights $v_j^2$ on $(n/2-j)/D_i$ converge weakly to the arcsine law on $[-1,1]$. By symmetry of $U$, their fixed moments are the diagonal entries at $i$ of powers of $(n/2-J)/D_i$. For any fixed power the finitely many neighboring off-diagonals tend to $1/2$. Returning walks give moment zero in odd order and $\binom{2l}l/4^l$ in order $2l$. Tightness follows from the second moment, and higher moments pass to limits by the next even moment bound. The compactly supported limit is determined by its moments.

For $m\le i\le n/2$, the ratio $h/(2D_i)$ stays below one by a fixed margin. Choose a closed interval of positive length strictly between its eventual upper bound and one. The corresponding spectral mass stays positive, and all those degrees are at most $(t-2)/2$. This proves the ratio bound, including the other half by reflection of the count.

## 14. A probability lower bound in each short interval

Choose a nonzero smooth real function $g$ supported in the interior of that interval. Write $g_j=g((n/2-j)/D_i)$. The coefficient vector $w_j=g_jv_j$ has norm bounded below by §13. We claim $\|(J-i)w\|_2=O(1)$, uniformly in the indicated range.

Because $Jv=iv$, the residual at $j$ is

$$
 -b_{j-1}(g_{j-1}-g_j)v_{j-1}
 -b_j(g_{j+1}-g_j)v_{j+1}.
$$

Replace both neighboring entries by $v_j$. The coefficient now has size $O(n/D_i^2+\sqrt n/D_i)$ by a second difference and $|b_j-b_{j-1}|=O(\sqrt n)$. Use zero exterior couplings and the same formula for $g$ outside the grid.

For the remaining terms, expand the squares to obtain

$$
 \sum_j b_j(v_{j+1}-v_j)^2\le i+1/2 .
$$

This follows from $\langle v,Jv\rangle=i$ and $b_j\le(n+1)/4$. Using $|g_{j+1}-g_j|=O(1/D_i)$ bounds the remaining norm by $O(\sqrt{n(i+1)}/D_i)$. This proves the claim.

Normalize $w$ and call the resulting polynomial $p$. It has degree at most $(t-2)/2$. Both $\mathbb E p(X)^2=1$ and $\mathbb E[(X-i)^2p(X)^2]=O(1)$ therefore hold under $P$ as well as $y$. On a sufficiently large fixed neighborhood of $i$, the $P$-weighted squared mass exceeds $3/4$. If every index there were bad it would be at most half the total $y$-weighted squared mass. This proves the good-index assertion.

## 15. Below the first allowed interval

Take $m'=\lceil(1+3\epsilon)K\rceil$. Use §13 at $m'$, now restricting to a positive-length subinterval satisfying

$$
 D_m<n/2-j<D_{m'} .
$$

Choose it in units of $D_{m'}$ and bounded away from both endpoints in those units. This is possible since $D_m/D_{m'}$ stays below one by a fixed margin. All chosen $j$ are at most $t/2$.

For each such $j$, set $u_i=U_{ij}$. Then $u_0=\sqrt{y_j}>0$ and

$$
 b_i u_{i+1}=(n/2-j)u_i-b_{i-1}u_{i-1}.
$$

Through $m$ the entries are positive and nondecreasing, since $b_i+b_{i-1}\le D_m+O(\sqrt n)$ for $i<m$ and $D_m/\sqrt n\to\infty$. From $m$ to $m'$ the two recurrence coefficients have absolute values bounded by an absolute constant, since $i$ is comparable to $K$ and at most $n/2$. Therefore $|u_{m'}|\le C^{m'-m}u_m$. Squaring and summing gives $\sum_j U_{mj}^2\ge c_\epsilon e^{-C_0\epsilon K}$ on the chosen degrees.

Finally $p_j(i)=u_i/\sqrt{y_i}$ is nonincreasing up to $m$. Indeed

$$
 (n-i)(p_j(i+1)-p_j(i))
 =-2j p_j(i)+i(p_j(i)-p_j(i-1)).
$$

Induct from $i=0$. Hence $\sum_j p_j(i)^2\ge c_\epsilon e^{-C_0\epsilon K}/y_m$ for all $i\le m$. The evaluation inequality of §13 proves Lemma 4 in the diverging case. The bounded case is treated in §20.

## 16. Rounding on a chain of sizes

Choose good endpoints $a<b$ and use all good indices between them as anchors. The gcd of their sizes is $G=2^a3^{n-b}$. Choose $d$ divisible by $G$. First place the sizes outside $[a,b]$ in groups of prescribed counts, called packets. Each packet weighs a multiple of $G$. Their expected counts must equal $x_i=dP_i/s_i$ there. Inside, round counts at bad indices to adjacent integers preserving means. These sizes are multiples of $G$ too.

Suppose the residual $R$ in every outcome is positive. Let $W$ be the total anchor probability. The desired conditional count at anchor $i$ is $R P_i/(s_i W)$. Since $\mathbb E R=dW$, the conditional means average correctly.

Start from any **signed** integer allocation of $R$ to anchors, possible by the gcd. For adjacent anchors $i,j$ at gap $l=j-i$, the vector $2^l e_i-3^l e_j$ preserves total weight. These vectors form a real basis of the zero-weight hyperplane by independence and dimension. Express the difference to the desired real counts in this basis. Independently round the coefficients to adjacent integers with their original means.

The resulting counts are integral, have exactly the right weight and give the required expectations. If the gaps are at most $L$, the possible loss per coordinate is less than $2^L+3^L$. It suffices to make every conditional count exceed that bound.

We repeatedly use one elementary estimate. For $i/n=z$ away from zero and one, $y_i=\exp(n[H(z)-\log2]+O(\log n))$ by Stirling, where $H(z)=-z\log z-(1-z)\log(1-z)$ and $\log$ denotes the natural logarithm. Checking the endpoints suffices for a lower bound on $y_i r^{-i}$ over an interval, by log concavity.

## 17. The upper bound near the middle

If $h/n\to1$, pairwise independence gives mean $n/2$ and variance $n/4$. Thus some $a=n/2+O(\sqrt n)$ has $P_a\ge c/n$. Use this single anchor. For $k<a$ round counts in packets of $2^{a-k}$ copies, and for $k>a$ in packets of $3^{k-a}$ copies. All have weights divisible by $s_a$. Rounding the expected packet numbers to adjacent integers adds at most

$$
 O(2^a3^n+2^n3^{n-a})
$$

to the weight, by summing geometric series. Round $n^2 2^a3^n$ up to a multiple of $s_a$ for $d$. The excess is $o(P_a d)$. Fill the remainder at $a$. This proves the upper exponent since $K\sim n/2$.

Next suppose $h/n\to\rho<1$ and $K/n\to\kappa\ge0.21$. Use Lemma 4. Take good endpoints $a=m+O(1)$ and $b=n-m+O(1)$, moving inwards. All anchor gaps are bounded. Round $3^n 2^{(1+2\epsilon)K}$ up to a multiple of $G$.

Use the same direct packets on the left to $a$ and on the right to $b$. Their total rounding allowance $O(2^a3^n+2^n3^{n-b})$ is $o(d)$. The tails have probability $o(1)$ by the variance bound. All bad middle indices together have probability at most $1/2$, and rounding them costs at most $\sum_{i\ge a}s_i=o(d)$ extra. Thus $R\ge d/4$ eventually.

The conditional anchor counts are exponentially large. At the left endpoint the limiting lower exponent as $\epsilon$ decreases to zero is $H(\kappa)+\kappa\log3-\log2>0$ for $\kappa\in[0.21,1/2]$. The right is no smaller. Apply §16 and send $\epsilon$ to zero.

## 18. The upper bound near the endpoint

Assume $K\to\infty$, $K/n\to\kappa<0.21$. Choose good $a=n/3+O(1)$ and $b=0.73n+O(1)$. Even at $d=3^n$ the anchor counts are exponentially large by §16. Use direct packets on the right as in §17. Their rounding costs $O(2^n3^{n-b})=o(3^n)$.

On the left a packet starting at $k<a$ follows a route of increasing indices ending at $a$. All intermediate indices are good. For a first step of length $l$ take $2^l$ copies at $k$, giving a multiple of the next size. At each intermediate $i$, if the next step has length $l'$, add between zero and $2^{l'}-1$ copies there to make the number of size-$s_i$ units divisible by $2^{l'}$. This continues the route. Nothing is added at $a$.

Fix a large absolute $T$ and then take $\epsilon$ sufficiently small. For $k<m$ jump first to one common good $i_0=m+T\epsilon K+O(1)<a$. For all later steps, and all starts at $k\ge m$, use steps of length between $B$ and $B+L$, shortening the last one if necessary. Here $L$ bounds the distance to the next good index, and $B$ is a sufficiently large fixed integer after $L$ is chosen. Such routes exist by Lemma 4.

Process starts in increasing order. Subtract the mean consumption at $i$ by all earlier packets from $x_i$, and divide by the first multiplicity to get the mean number of starts. We verify this never asks for a negative number.

## 19. Paying for the intermediate indices

Write $Y_i=d y_i/s_i$. Up to $a$, $Y_i$ grows by a factor of at least $5/2$ per step for large $n$. The consumption at any intermediate receiver from starts below $m$ is at most

$$
 2^{B+L}\sum_{k<m}\frac{x_k}{2^{i_0-k}}
 \le C_{\epsilon,B,L} e^{C_0\epsilon K}
       3^{-(i_0-m)}Y_{i_0}.
$$

Indeed $P_k\le C_\epsilon e^{C_0\epsilon K} y_m$, $y_m\le y_{i_0}$, and $r^{i_0-k}/2^{i_0-k}=3^{-(i_0-k)}$. Such a receiver has index at least $i_0$. Choose $T$ with $T\log3>C_0$.

The ordinary starts contributing at $i$ began at $m\le k\le i-B$. Their consumption is at most $2^{B+L} C_\epsilon\sum_{m\le k\le i-B}Y_k$. This is less than $Y_i/4$ for large enough $B$, since $2<5/2$. Receivers below $i_0$ get no contribution from starts below $m$. All receivers are good, so $x_i\ge Y_i/2$. The recursion is valid. A bad index only starts packets.

Each packet starting at $k$ weighs at most $(2^{i_0}+O_{\epsilon,B,L}(1))s_k$ by the geometric series. Round starter numbers with their means preserved. The total extra is $O(2^{i_0}3^n)$. Choose $d$ by rounding

$$
 3^n 2^{(1+(T+2)\epsilon)K}
$$

up to a multiple of $G$. All rounding allowances are $o(d)$, including the bad middle positions. As in §17, $R\ge d/4$. Apply §16 and let $\epsilon$ decrease. This completes the upper exponent in Theorem 1.

## 20. Bounded excess and the carry constants

Suppose $K$ is bounded. In §13 the usable degree interval includes a fixed positive fraction of the arcsine mass once $i$ is sufficiently large and $i\le n/2$. The proof is uniform by taking sequences with $i\to\infty$. Sections 13–14 therefore give bounded gaps and ratios except for a bounded number of endpoint sites. For $i\le i_*$ fixed, use $j\le n/2-C\sqrt n$ with $C$ large relative to $i_*$ and the bound on $h/\sqrt n$. Then §15 gives $U_{ij}\ge U_{0j}=\sqrt{y_j}$ by the increasing recurrence. The retained squared mass has a positive lower bound by the binomial central limit theorem. Reflect for the other endpoint. This proves the bounded part of Lemma 4.

In §18 use only ordinary routes with bounded step sizes, increasing $L$ to cover the initial sites. The second bound in §19 now applies to all starts. The total extra is $O(3^n)$. A sufficiently large fixed multiple of $3^n$ rounded to the grid gives $R\ge d/4$, proving boundedness.

For Theorem 2, compare a product law to a law uniform on words of even parity. The latter agrees with the fair law on any $n-1$ positions. In the two cases consecutive available sizes have ratios $P/Q=2/3$ and $4/9$ respectively. Assume $d/3^n$ bounded. The expected total count at any fixed number $l$ of initial available sizes tends to zero. Some packing avoids them all, so $P^l\mid d$.

Another packing includes the largest size. Its prefix through the first $j\le l$ sizes weighs a positive multiple of $P 3^n(P/Q)^{j-1}$, by divisibility by $P^j$ and the common power of three in the prefix. The multipliers are at least $c_j$ of §3 by induction. Thus $d/3^n\ge P c_l(P/Q)^{l-1}$. The sequence increases weakly, and the remaining sum of increments is at most $(P-1)(P/Q)^l/(1-P/Q)$. Send $l$ to infinity.

## 21. The first few packets set the limit

For the product upper bound use steps of one starting with two copies, adding the least nonnegative number at each subsequent site. The weight at any stage of the packet starting at $k$ is bounded by $C(2,3)s_k$ by the same recurrence.

Now let $1\le h=o(\sqrt n)$. The absolute value of the polynomial $f$ from §9 is bounded on the grid by §20. Markov's inequality for polynomials on $[0,n]$ gives $\|f'\|_\infty\le(2h^2/n)\|f\|_\infty$. Comparing a maximum to a nearest integer shows the continuous norm is bounded too. Hence for **any fixed initial segment** all positions of one parity there are good, taking the parity favored by the sign of $f(0)$.

From a start of this parity take steps of two. The packet weight is at most $C(4,9)s_k$. Otherwise take one step of length one to this parity and then steps of two. The bound is now

$$
 [2+3r/(1-r^2)]s_k=5.6s_k<C(4,9)s_k ,
$$

the strict inequality following already from $c_4=16$. This gives the two upper constants up to the cost of reaching the middle.

To check that cost, fix a small slack $\zeta>0$. Start packets at $k<J$ by these short steps. After reaching a good index at or just past a fixed $J'>J$, switch to the ordinary routes of §20. Choose the first ordinary filler there to allow the next step. Use ordinary routes from the outset for $k\ge J$. The extra weight from each switch is $O(s_{J'})$, and the total allowance for rounding ordinary starts is $O(s_J)$. The constants are independent of $J,J'$.

## 22. Completing the two limiting upper bounds

Take $J$ large enough that the ordinary allowance is below $\zeta 3^n/8$. Then take $J'$ sufficiently large for the same bound at a switch. In the parity case the favored parity is needed only up to $J'+1$. The consumption from starts $k<J$ at any good receiver is negligible relative to its target. In fact $Y_{i-1}/Y_i=O(1/n)$ at each fixed $i$, $Y_i$ increases through $a$, and all fillers have a constant bound. The ordinary starts again consume at most $Y_i/4$. This proves nonnegativity in the mean recursion.

Round $(C+\zeta)3^n$ up to a multiple of $G$, using the relevant constant $C$. Reserve disjoint outcomes for the first $J$ starter types, placing one packet with probability equal to its mean count. This is possible because their total mean number is exponentially small. On the remaining outcomes divide all other packet means by the remaining probability, then round as before. The unconditional expected weight of all tails is $o(d)$ by the variance bound. The right-hand allowance is $o(d)$.

On ordinary outcomes the bad middle indices can still be rounded, since they take at most half of the dimension in expectation. On reserved outcomes the large single packet can leave much less room. **Place the bad middle counts only on ordinary outcomes**, scaling their means by the same reciprocal probability. Thus the smallest residual is bounded below by a fixed positive multiple of $3^n$. The anchor counts are exponentially large and §16 applies. Let $\zeta$ tend to zero. This proves Theorem 2.

For the ratio $3/2$ the iteration also appears in the Josephus problem. We use that existing arithmetic sequence to measure the cost of a channel, without claiming a new evaluation of its constant.

## 23. When much longer records coincide

Let $R(n,t,m)$ be the largest ratio $d(Q)/d(P)$ for full-support laws satisfying three conditions. Equivalently use the common channel construction in §§6–7 for both laws. Each is fair through $t$ positions, they agree with each other on every $m$ positions, and their zero-word probabilities coincide. Assume $t\le m\le n$.

**Theorem 5.** For $t\ge2$, $K\to\infty$ and $n-m\ge(1-o(1))K$,

$$
 \log_2 R(n,t,m)=(1+o(1))K .
$$

The upper bound follows from Theorem 1. Any law with positive top mass needs at least $3^n$ levels by Proposition 3.

For the lower bound take $g=\lfloor(1-\epsilon)K\rfloor$. Prescribe $f(i)=(-1)^{i+1}$ throughout $0\le i<g$ in §10. This gives a law $V$ vanishing there and satisfying $V_i/y_i=1+o(1)$ uniformly elsewhere. Let $z_i=(-1)^i F(i)$ for the polynomial of degree below $g$ giving $z_0=0$ and $z_i=1$ for $1\le i<g$. For small $\delta>0$ put

$$
 P=(1-\delta)V+\delta y,\qquad Q_i=P_i-\delta(1-8^{-n})y_i z_i .
$$

Positivity holds for sufficiently small $\delta$ at each fixed $n$. Section 9 gives mutual agreement through $n-g$. The gap argument of §11 works with both the top and the gap probabilities multiplied by $\delta$. Hence $d(Q)\ge2^g3^n$.

For $V$ use anchors from $\max(g,\lceil n/3\rceil)$ to $\lceil0.73n\rceil$. Left packets take unit steps, with total rounding allowance $O(r^g3^n)$. If needed, left target counts grow by more than two per step, so the mean starter recursion works. The anchor and right packet estimates of §§16–19 apply. For $y$ use §22. The common grid spacing is $o(3^n)$ since the largest left endpoint is at most $n/2$ and the smallest right endpoint is $0.73n+O(1)$. Thus $d(P)/3^n$ stays bounded. Send $\epsilon$ to zero.

## 24. Four scales at a fixed batch size

From here through §42 fix $n=1024,t=512$ and normalize dimensions by $3^n$. Write $A=2^{78}$. Let $\alpha=P_0$. The following finite statements are computer-assisted. The scripts use integer and rational arithmetic for all decision inequalities.

**Theorem 6.** Let $D_{\max}(\alpha)$ be the largest normalized cost among laws with the stated $\alpha$, allowing zeros. The possible values of $\alpha$ form $[0,M]$. For every such value,

$$
 T\le D_{\max}(\alpha)<T+2^{-30}.
$$

| Top probability | $T$ |
|:--|--:|
| $\alpha=0$ | $A/3$ |
| $0<\alpha\le u$ | $A/2$ |
| $u<\alpha\le v$ | $2A/3$ |
| $v<\alpha\le M$ | $A$ |

For $0<\alpha<M$ the same maxima hold with full support. One dimension at the top of each band works simultaneously for all laws in that band.

**Theorem 7.** For each $768\le m\le947$,

$$
 \lfloor R(1024,512,m)\rfloor=
 46{,}575{,}379{,}131{,}627{,}673{,}665{,}959.
$$

We bound the ratio to relative width below $2^{-106}$.

The two positive thresholds in the table are distinct rationals. They are both close to $4.155097288\times10^{-250}$. Their difference is about $1.043\times10^{-273}$. At ordinary floating-point precision the middle interval would disappear. We give the exact definitions next.

## 25. Five distributions and a polynomial

For 513 distinct grid nodes the weights matching all moments of degrees 0 through 512 are unique. For node $j$ the weight is the expectation under $y$ of the polynomial

$$
 L_j(x)=\prod_{i\ne j}\frac{x-i}{j-i},
$$

where $i$ runs over the other nodes. The same rule applies to a residual moment functional. We check the signs on the resulting weights and separately verify the marginals by adding adjacent word probabilities.

Let $I$ be the 256 adjacent pairs in `batch_extrema.py`. The first pair is $(77,78)$. Let $Z$ consist of 78, 1024 and the 255 pairs in `batch_steps.py`, starting at 85. The following three choices give strictly positive weights on their nodes.

* $I\cup\{1024\}$ gives a law $W$ with no mass below 77.
* Reflecting $W$ about 512 gives $W^+$ with top mass $M$. All other nodes form adjacent pairs. The degree-512 polynomial vanishing on these pairs and equal to one at zero is nonnegative on the grid. Its expectation proves the upper bound $P_0\le M$.
* $\{0\}\cup Z$ gives $W^*$ with top mass $p$.

Define

$$
 G(x)=\prod_{j\in Z}(1-x/j),\qquad \gamma=G(1).
$$

Thus $p=\mathbb E_y G$, $\gamma\approx0.25280219$, $p\approx4.155097288\times10^{-250}$ and $M\approx1.659690100\times10^{-249}$. On 1 through 77, $G>0$. On the rest of the grid after 77 it is nonpositive.

## 26. Why the cost jumps

Define

$$
 f_1^{(1)}=\frac4{A-4},\quad f_1^{(2)}=\frac1{A-1},
 \qquad (u,v)=\left(\frac p{1+\gamma f_1^{(1)}},
                     \frac p{1+\gamma f_1^{(2)}}\right).
$$

Two more distributions have positive weights on their indicated nodes.

* Replace 0 in $\{0\}\cup Z$ by 1 and the pair $(287,288)$ by $(286,287)$. This gives $W^-$.
* Prescribe mass $u f_1^{(1)}$ at 1. Interpolate the remaining moments on $\{0\}\cup Z$. This gives $W^u$ with top mass $u$ by the expectation of $G$.

Suppose $d=D3^n$ works with $D<A$. As checked in §27, some packing avoids all indices below 78. Thus $A\mid d$. At $\alpha=0$ use $W^-$. Every positive count at index 1 is divisible by $2^{77}$, giving $D\ge A/3$. On $(0,u]$ mix $W$ and $W^*$. Indices 1 through 76 are absent, so every positive top count is divisible by $2^{77}$.

From $u$ to $p$ mix $W^u$ and $W^*$. Then $P_1=(p-\alpha)/\gamma$ and indices 2 through 77 are absent. Every packing containing the top satisfies

$$
 3a_0+2a_1=z A,\qquad 1\le z\le 3D/A<3.
$$

For $z=1,2$ respectively, $a_1\ge2,1$ by reduction modulo three. Thus $2a_1/(3a_0)\ge f_1^{(z)}$. For $D<2A/3$ only $z=1$ is possible. Taking means forces $\alpha\le u$ in that case and $\alpha\le v$ for $D<A$. Finally from $p$ to $M$ mix $W^*,W^+$. Every positive top count is divisible by $A$.

## 27. Finding enough usable levels

Put $r=2/3$ as before. Use the degree-255 evaluation bound of §13 and define

$$
 U_i=\left(\sum_{j=0}^{255}p_j(i)^2\right)^{-1},\qquad
 E_i\le U_i r^{-i}<2E_i ,
$$

where $E_i$ is a power of two. Thus $x_i=D P_i r^{-i}<2D E_i$. The checks give $2A\sum_{i<78} E_i<1$ and $16\sum_{i<256} E_i<1$. The first proves the prefix avoidance used in §26 by the mean total number of blocks.

For the finite proof call $i$ good if $P_i\ge U_i/L$ with $L=2^{20}$. Each of these 93 intervals contains a good site.

$$
 [24,78],\quad[53,79],\quad
 [79+7j,85+7j]\quad(0\le j\le90).
$$

For each interval $[a,b]$ let $H(x)=(x-a+1)(b+1-x)$. The script `batch_ceiling.py` gives a polynomial $q$ of degree at most 255 with

$$
 \mathbb E_y H q^2>\mathbb E_y q^2/16,\qquad
 \sum_{i=a}^b H(i)<L/16 .
$$

The first inequality uses the recurrence in §13 applied once to compute $Xq$. A second program evaluates it directly on all 1,025 integers. Both expectations are preserved under $P$. If there were no good site in this interval, use $q(i)^2\le\mathbb E_y q^2/U_i$ and the nonpositive sign of $H$ outside it. This contradicts the first inequality.

## 28. Routing the dimension

Choose good sites $I_0,J_0$ in the first two intervals of §27 and $R_j$ in each successive interval. Set $a=R_{39}\in[352,358]$ and $b=R_{90}\in[709,715]$. Use all good positions from $a$ through $b$ as anchors. Consecutive gaps are at most 13.

Choose $d$ by rounding $(T+2^{-31})3^n$ up to a multiple of $2^{358}3^{315}$. This is divisible by the required gcd for every choice of $a,b$. We get $T+2^{-31}\le D<T+2^{-30}$.

Use the direct right packets of §17 above $b$. Below $a$ use the forward packets of §18.

* From 1 go to $I_0$, then to $R_0$ and follow the successive $R_j$ up to $a$.
* From 2 through 6 go to $J_0$, then $R_1$ and onwards.
* For $7\le k<a$ choose the last interval with $j\le39$ and right endpoint at most $k+78$. Go first to its $R_j$, then follow successive sites. Unless this first jump terminates the route, its length is between 66 and 78.
* If $\alpha=0$ there is no start at 0. Otherwise, when $T=A$ or $I_0<78$, follow the same route as from 1, now starting at 0.

This leaves just the case $I_0=78$ at the scales $T=A/2,2A/3$. A direct first jump from 0 to 78 would already cost $A$ in normalized units. We use the available mass at the intervening positions to reduce the first payment.

## 29. Paying for the shorter dimension

Write $f_1=f_1^{(1)}$ or $f_1^{(2)}$ at the two respective scales. For each $1\le i<78$, use $b_i$ blocks of index 0 and $c_i$ blocks of index $i$, with

$$
 b_i+r^i c_i= A z_i/3^i \le T+2^{-40},
 \qquad f_i=r^i c_i/b_i .
$$

Here $b_i,c_i,z_i$ are positive integers. At 1 choose $z_1=1,2$ respectively and $c_1=2,1$. This gives precisely the prescribed $f_1$. For every $i>1$ require $G(i) f_i\le\gamma f_1/2$. These small tests are completely explicit. Given $z_i$, divide $2^{78-i}z_i$ by $3^i$. The quotient times $2^i$ is $b_i$ and the remainder is $c_i$. The script supplies 22 initial multipliers, then $\lceil3^i/4\rceil$ through 76 and $(3^{77}+1)/2$ at 77.

Since $\alpha$ is at or below the corresponding threshold,

$$
 \sum_{i=1}^{77} G(i)P_i\ge p-\alpha\ge \gamma f_1\alpha.
$$

Consequently $P_1/f_1+\sum_{i=2}^{77}P_i/(2f_i)\ge\alpha$. Divide the mass $\alpha$ among these capacities. For a portion $m_i$ assigned to $i$ use $D m_i/b_i$ packets in mean, consuming probability $m_i f_i$ at $i$. This leaves at least half the means from 2 through 77. Index 1 receives no other incoming packets.

The initial weight is an integer multiple of $s_{78}$. Continue from 78 via $R_0$ and onwards. Use up to 127 additional blocks at 78 before that next jump.

## 30. Checking incoming demand

A site's target count is at least $DE_i/L$ if it is good. Subtract any commitments of §29. Continue the recursion of §18. The following is a finite check for every possible intermediate receiver $24\le i<352$. Only the mean demand for **additional** blocks needs to be bounded here.

Write $B_i=2E_i$ and $S=\sum_{k=2}^6 B_k$. Add all applicable rows in the table, even when their roles overlap. Each entry bounds the incoming mean divided by $D$.

| Site | Allowance |
|:--|:--|
| $i\le78$ | $(B_0+2B_1)2^{85-2i}$ |
| $i=78$ | $128 B_0$ |
| $53\le i\le79$ | $S 2^{98-2i}$ |
| $i\ge79$ | $(B_0+B_1)2^{13}$ |
| $i\ge86$ | $S 2^{13-47}$ |
| $i\ge79$ | $2^{13-66}\sum_{k=7}^{i-66}B_k$ |

For example, each ordinary packet beginning at zero and first reaching $i$ needs $2^i$ copies at zero and fewer than $2^{85-i}$ extra copies at $i$. This gives the first term. For the last row the start was at least 66 steps earlier. All subsequent jumps have length at most 13. The other rows follow by the same rule. Empty sums vanish.

The sum is at most $0.140625 E_i/L$ by integer comparison. It is thus below half the available target before any commitments. Nonnegativity holds throughout. This proves the routing claim without requiring every site inside the first two broad intervals to be good.

## 31. Checking room for the anchors

Reserve disjoint outcomes for packets starting before 140 as in §22. Their total probability is at most $2D\sum_{k<140} E_k<1/8$. Every such packet leaves normalized room at least $2^{-32}$.

For detail, a bound on all fillers from $R_0$ onwards is

$$
 B=2^{13}\sum_{j=0}^{38}r^{79+7j}.
$$

A direct start at $k=0,1$ first reaching $i$ costs at most $2^{i-k}r^k+2^{85-i}r^i+B$. For zero use $i\le77$ unless $T=A$. A start of §29 costs at most $T+2^{-40}+128 r^{78}+B$. For starts 2 through 6 use $2^{77}r^2+2^{39}r^{53}+B$. For later ones use $A r^7+B$.

On ordinary outcomes the means scale by at most $8/7$. The tails have total probability at most $256/154^2$. The bad middle positions have probability at most $\sum_{i=352}^{715}2 E_i r^i/L<1/100$. The rounding allowance here is at most

$$
 (A+2^{14})\sum_{i=140}^{357} r^i+
 \sum_{i=710}^n 3^{i-709}r^i+\sum_{i=352}^{715}r^i .
$$

This leaves at least $D/2$ on ordinary outcomes. In either case the conditional anchor targets exceed $2^{13}+3^{13}$ since even $2^{-32} E_i/L$ exceeds it on $352\le i\le715$. Apply §16. Finally for $0<\alpha<M$ mix slightly with a positive law at the same $\alpha$, obtained from $y$ and either $W$ or $W^+$. Closedness as in §3 completes Theorem 6.

## 32. The common record through position 947

We now construct a finite version of §23. Remove $y_i/64$ from the desired moment functional at every $i\ge77$. Interpolate the residual on the nodes of $W$ and return the removed mass. All residual weights on the nodes are positive. This gives a probability law $V$ supported on every site from 77 to 1,024 with $V_i\ge y_i/64$ there.

Use the two laws of §23 with $g=77$ and $0<\delta\le2^{-512}$. Here the polynomial in that section has an elementary formula,

$$
 F(i)=\sum_{j=0}^{76}\big((-2)^j-(-1)^j\big)\binom ij .
$$

By the binomial theorem $z_0=0$ and $z_i=1$ for $1\le i\le76$. A direct integer evaluation gives $\max_i |z_i|<2^{463}$, so the tail floor ensures strict positivity in both laws. Both have $\alpha=\delta 2^{-1024}$.

The coefficient at 76 is nonzero. Thus summing over 77 hidden switches kills the difference exactly, while summing over 76 leaves a nonzero alternating difference. This proves equality through 947 and a difference on 948. Both laws individually are fair through 512.

The gap estimate of §11 gives $d(Q)/3^n\ge 2^{77}$. At $\delta=2^{-512}$ the total variation is about $6.3960\times10^{-39}$. It scales linearly with $\delta$. Hence the construction works with any strictly positive upper bound on total variation.

## 33. A single cheap dimension

For $P$ both its components $V,y$ must work at the same dimension. Write $c$ for the forced prefix of the product law through the first 256 sites, normalized by $3^n$. Explicitly $c=2c_{256}r^{255}$ using §3 with parameters $(2,3)$. Every law with positive top probability costs at least $c$ in these units. For $D<4$ the second estimate of §27 forces $2^{256}\mid d$, so use §20. The other case follows from $c<4$.

Let $C_+$ be the product upper dimension of §54 rounded further up to the grid $2^{448}3^{315}$ and normalized. We repeat the product test at this new dimension. We have $3<c\le C_+<13/4$ and $C_+-c<2^{-117}$.

For $V$ use the same anchors as in §28, starting the routes at 77. For a left start $k$ use the last interval through $R_{39}$ with right endpoint at most $k+42$. All nonterminal initial jumps have lengths between 30 and 42. The incoming load at $i$ divided by $C_+$ is bounded by

$$
 2^{13-30}\sum_{k=77}^{i-30}2E_k < E_i/L.
$$

No outcomes need be reserved. Replace the first term of the rounding allowance of §31 by $(2^{42}+2^{14})\sum_{i=77}^{357}r^i$. The remaining room is at least $C_+/2$. This proves $d(P)/3^n\le C_+$.

## 34. Why a larger ratio is impossible

Call the more expensive law $P$ here and the cheaper $Q$. If their common $\alpha\le u$, use the $A/2$ upper band. If the cheaper normalized cost is at least $2c$, use the unrestricted $A$ upper band.

Otherwise $\alpha>u$ and $Q$ costs less than $2c<13/2$. Its dimension is divisible by $2^{256}$ by §27. In any packing containing a top block there are at most six such blocks and at least one at index 1 or 2. Otherwise the top multiplicity would be a positive multiple of eight. Thus $Q_1+Q_2\ge2\alpha/27$.

By §9, equality on 768 positions gives $P_i-Q_i=(-1)^i y_i f(i)$ with $\deg f\le255$ and $f(0)=0$. Interpolate $f(x)/x$ at the 255 nonzero sites specified in `batch_records.py`. Using the Lagrange polynomials there and $|P_i-Q_i|\le U_i$, we obtain

$$
 \sum_{j=1}^2 |P_j-Q_j|
 \le\sum_{j=1}^2 y_j \sum_i
 \frac ji |L_i(j)|\frac{U_i}{y_i}<u/100 .
$$

Hence $P_1$ or $P_2$ exceeds $\alpha/40$. Either suffices for the $A/2$ schedule of §29 using only that site's packets, with $z_1=1$ or $z_2=4$ respectively. Both $f_i$ are below $1/80$. The common denominator estimate of §33 and the pair there now give, for all stated $m$,

$$
 \frac{A/2}{C_+}\le R(1024,512,m)
 \le\frac{A/2+2^{-30}}{c}.
$$

Integer arithmetic gives Theorem 7. A separate argument is needed at 948.

## 35. Twenty-four successive drops

Write $R_m=R(1024,512,m)$. The pair in §32 ceases to match at 948. This by itself gives no upper bound for pairs that do.

**Theorem 8.** For $947\le m\le971$ put $b=1024-m$. Then

$$
 \frac{2^b}{C_+}\le R_m < \frac{2^b+1/16}{c},
$$

$$
 \lfloor R_m\rfloor=\left\lfloor
 \frac{46{,}575{,}379{,}131{,}627{,}673{,}665{,}959}{2^{m-947}}
 \right\rfloor .
$$

Here $c,C_+$ are from §33. Thus at each step the new **integer part** is half the old one rounded down. The maxima themselves halve up to relative error below $2^{-55}$ per step. The optimization is repeated at each record length. A given channel does not change cost when we read one more bit.

For the upper bound let $P$ be the more expensive law and $Q$ the cheaper, with normalized dimension $D_Q$. Write

$$
 c\,2^w\le D_Q<c\,2^{w+1},\qquad a=b+w,\qquad T=2^a
$$

for the unique integer $w\ge0$. For $a\ge78$ Theorem 6 suffices. For $a\le77$ we will give $P$ a dimension below $(T+1/16)3^n$. The proof uses the shared records to find enough probability at positions that can absorb the integer remainders.

## 36. A family of positive averages

We use $a,b$ as in §35 through §42. Put $N_i=\binom{n-1}{i-1}$ for $i\ge1$. For $l\ge1$ define a sum starting at $l$ by

$$
 W_l(P)=\sum_{i=l}^{l+b-1}w_{li}P_i,\qquad
 w_{li}=\binom{b-1}{i-l}\frac{N_l}{N_i},
$$

with zero coefficients elsewhere. Use sums wholly inside the grid. Each $W_l(P)=W_l(Q)$. Indeed by §9 the signed difference after removing the alternating binomial weight is a polynomial of degree below $b$ that vanishes at zero. Divide by the variable. Since $i\binom ni=nN_i$, the resulting sum is a difference of order $b-1$ of a polynomial of degree at most $b-2$.

Let $s$ be the least integer with $3^s T\ge2^{79}$. Thus $2\le s\le17$. For $0\le j<s$ set

$$
 J=\lfloor\log_2(T3^j)\rfloor,\quad u=J-b+1,\quad
 D_*=(13/2)2^w,\quad e=\lfloor\log_2(D_*3^j)\rfloor .
$$

Here $j+1\le u\le e\le J<79$. Sum the windows $l=j+1,\ldots,u$, calling the result $W$ and the coefficients $\lambda_i$. The support is $j+1,\ldots,J$.

For any $k\le j$ we have

$$
 P_k\le\sum_{i\le j}Q_i+W(Q).
$$

At zero use the common atom. Otherwise use $P_k\le W_k(P)=W_k(Q)$. For $l\le j$ and $i>l$, $w_{li}\le w_{l+1,i}$ since $bj\le n$. Indeed where both are positive their ratio is $(b-i+l)l/((i-l)(n-l))$. Iterate to $i$ or $j+1$.

## 37. From the cheap device to usable mass

The cheaper dimension is divisible by $2^{78}$ by §27 since $D_Q<D_*<A$. Any packing with a block at or before $j$ needs a block from $j+1$ through $e$. Otherwise the nonzero prefix weight would be divisible by $2^{e+1}3^{n-j}$, exceeding the whole dimension.

The chance of using the prefix is at least its mean occupied fraction. Each companion contributes at least $\mu$ to the weighted sum, where

$$
 \mu=\min_{j<i\le e}\lambda_i r^i/D_*.
$$

Hence $W(P)=W(Q)\ge\mu\sum_{i\le j}Q_i$ and, by §36, $W(P)\ge P_k\mu/(1+\mu)$. Define

$$
 B_{ji}=\begin{cases}
 2^i&i<s,\\
 \min(2^i/3^j,2^{79}/3^i)&i\ge s .
 \end{cases}
$$

The integer checks in `batch_ladder.py` verify all 2,212 inequalities

$$
 \frac{8s}T\sum_{i=j+1}^J\lambda_i B_{ji}<\frac\mu{1+\mu}.
$$

For $k<s$ with $P_k>0$ take the largest $j$ from $k$ to $s-1$ with $P_j\ge8s\,2^j P_k/T$. There is at least $k$. Then some $j<i\le J$ has $P_i>8s B_{ji} P_k/T$. By maximality $i\ge s$. We have found one or two sites for each start $k$. They can be chosen using the original probabilities before any allocation.

## 38. Integer division from either end

Choose a good $H\in[61,79]$ by one more test as in §27. We construct a packet reaching a multiple of $r^H$ in normalized units. Put $l=\min(i,H)$ and $d_0=2^l/3^j\le T$. The head has weight $z d_0$ for a positive integer $z$.

* For $i\ge H$ use $z=\lfloor T/d_0\rfloor$ and no other weight.
* For $i<H$ with $2^i/3^j\le2^{79}/3^i$, divide $\lfloor T3^i/2^H\rfloor 2^{H-i}$ by $3^{i-j}$. The quotient is $z$. Add the remainder in blocks at $i$.
* Otherwise take $z=\lfloor U/d_0\rfloor$, where $U=T-2^{79}/3^i$ if $i<a$ and $U=T$ if $i\ge a$. Add the least nonnegative residue of $-z3^{i-j}$ modulo $2^{H-i}$ in blocks at $i$.

Now divide $z2^{l-j}$ by $3^{j-k}$. Use $2^{j-k}$ times the quotient in blocks at $k$ and the remainder in blocks at $j$. This splits the head exactly. If $k=j$ the remainder vanishes.

All 260,604 choices of $(a,j,i,H)$ and every permitted $k$ are checked. The starting weight is at least $T/4$. The amounts at extra positions $j,i$ are at most $2^j,B_{ji}$ respectively. The total is at most $T+2^{79}/3^{53}$. These are allocation weights before the continuation from $H$.

## 39. Completing the new upper schedules

Take starts in increasing order, using their remaining probability. By §37 each of the at most $s$ starts below $s$ consumes at most $1/(2s)$ of the original mass at each extra site. Indeed the ratio of the added weight to the starting weight is at most $4/T$ times its price in §38. Thus at most half the target is already committed.

For $s\le k<45$ go straight to $H$, at cost $2^H/3^k\le T$. From $H$ go to $R_0$, skipping it if equal to $H$, then along the $R_j$ of §28 to $R_{39}$. The extra at $H$ is at most $F_H=2^{\max(85-H,13)}$ copies. For $k\ge45$ below $R_{39}$ use the ordinary routes of §28.

Write $B_k=2E_k$ as in §30. At $H$ an incoming allowance divided by the normalized dimension is

$$
 F_H\left(\sum_{k<s}B_k+\sum_{k<45}2^{k-H} B_k\right).
$$

For $79\le i<352$ also allow $2^{13}\sum_{k<45} B_k+2^{13-66}\sum_{45\le k\le i-66}B_k$. The total is below $E_i/(2L)$. The routines check these inequalities, adding overlapping terms.

Round $(T+1/24)3^n$ upwards on the grid of §28. This stays below $(T+1/16)3^n$. Including further steps, every reserved packet costs at most $T+0.032$, leaving the slack of §31. The same reservation and ordinary rounding estimates hold even down to $T=2^{53}$. This proves the upper bound.

## 40. Matching examples at every step

Use §32 with 77 replaced by $b$, including the first $b$ Newton coefficients. Keep the same 513 nodes for the residual interpolation. For each new $b$ the residual weights are positive. The score vanishes at zero, equals one up to $b-1$ and is strictly below $2^{463}$ in absolute value throughout. The last coefficient is nonzero. At every $0<\delta\le2^{-512}$ the two laws agree through $1024-b$ and differ at the next position. The gap gives the lower dimension $2^b3^n$ for the expensive law.

Use §33 for the cheap law, with the same $C_+$. The new tail component has probability $y_i/64$ at $b\le i<77$ and zero below $b$. From 53 and 54, if present, go to $H$ of §38. From 55 through 70 go to $R_0$. From 71 use the last interval up to $R_{39}$ ending at or below $k+36$. Nonterminal jumps are between 24 and 36. Follow the same continuations.

As in §39, for each possible intermediate receiver sum each source's upper mean divided by its first multiplicity, times the maximum filler count there. Use $y_k/(64r^k)$ for the initial means per unit dimension below 77. The tests give a total below $0.000087 E_i/L$. Left rounding costs less than $0.44$, leaving at least half the dimension after the other allowances. No starts require reservation. This completes the lower bound. The program compares the two endpoints for each integer part in Theorem 8.

## 41. A separate test of the first drop

Here is a tighter check at $b=76$, using the routes in §§28–31. In the notation of §§35–36, if $w\ge2$ use the universal bound. If $w=1$, every cheap packing using zero needs a companion at 1 through 3. Hence $W_1(P)>P_0/10000$. If $w=0$, the corresponding bounds are

$$
 W_1(P)>P_0/1000,\quad W_2(P)>(P_0+P_1)/2501 .
$$

Indeed in the last case a top block forces 1 or 2, and any prefix through 1 forces a block at 2 through 4. This gives $W_2(Q)>(Q_0+Q_1)/2500$. Also $P_1\le W_1(Q)\le Q_1+W_2(Q)$.

Use the $A/2$ schedule for $w=1$ and $A/4$ for $w=0$. At the latter scale combine starts 0 and 1 as if all their mass were at 1 whenever $P_1\ge10^{-5}P_0$. Convert triples of blocks at 1 to pairs at 0, randomizing the number of conversions for the desired means. At least $2^{73}$ copies are used per special start, leaving at most two unconvertible copies. If $P_1$ is smaller, use separate starts, omitting 1 from the possible receivers for 0 since $W_1(P)-P_1>P_0/10000$.

The program `batch_successor.py` checks the two-size packets for every permissible receiver. For start $j$ the receiver-to-start weight ratio times $w_{j+1,i}$ is below $10^{-9}$. Select the largest weighted term in the applicable window of 76 positions. Each selected site spends less than one quarter of its probability per start.

## 42. Two routes to the same integer

At $A/4$ use the new packets when $I_0$ in §28 equals 77 or 78. Otherwise the direct routes fit. At $A/2$ only the start at zero needs a special packet, and only when $I_0=78$. The packets are multiples of both $s_{77}$ and $s_{78}$ in physical units. Use at most 256 further copies at $I_0$ before proceeding to $R_0$. For all later starts use the previous routes. Even the bound for 2 through 6 in §31 fits at $A/4$.

The computations return

$$
 \frac{2^{76}}{C_+}\le R_{948}
 \le\frac{2^{76}+2^{-30}}c ,
$$

a relative width below $2^{-105}$. Both this interval and the one from Theorem 8 give integer part

$$
 23{,}287{,}689{,}565{,}813{,}836{,}832{,}979.
$$

The proofs share the positive sums of §36, the base moment bounds and the anchor argument. Their small packets, choice of routes and computations of the new tail differ. This is an internal check. Neither route assumes that the pair from the preceding record length continues to be optimal.

The range in Theorem 8 is where the displayed estimates were certified. We have not proved that the behavior changes at 972. At 1,023 matching positions the answer is one, since the difference polynomial in §9 is then constant and vanishes at zero.

## 43. When a large cost gap forces invisibility

The example in §32 is unusually hard to tell apart. Is there another pair that keeps a similar dimension gap but is easy to distinguish?

Keep the requirements of §23 with $n=1024$, $t=512$, $m=947$. Call a pair **eligible** if, in addition,

$$
 d(Q)/d(P)\ge 4.65\times10^{22}.
$$

Here $P,Q$ denote the count laws, with $P$ cheaper. Write $p,q$ for the full word laws, with no symmetry assumed. Both have full support. In §§43–52 use $d=76$, $l=n-d=948$. Define $Z$ to be the law of $d$ plus the fair binomial count on $l$ bits.

**Theorem 9.** The supremum of $\operatorname{TV}(p,q)$ over eligible pairs is the rational number

$$
 \tau=\frac{\mathbb E_y H}{\mathbb E_Z H}
       =5.5687431040268207\ldots\times10^{-21},
$$

with $H$ defined in §46. No pair attains it. The probability of the all-zero word must be below $2^{-1389}$.

When both channels use the same conditional operations given the word, half the diamond distance is at most the word distance. Using exchangeable sources in §7 gives the same supremum for the count-readable channels. Consequently the larger exact simulator in this comparison can always be replaced by the smaller one at this tolerance. Arbitrarily different conditional operations would void the operational bound.

## 44. The first 76 layers are severely constrained

Write $\alpha=P_0=Q_0$. By §33 and Theorem 6 the normalized costs satisfy $D_P<13/2$ and $D_Q>3A/8$. Thus $P_1+P_2\ge2\alpha/27$ by the argument of §34.

We claim

$$
 Q_j< 2^{j-74}\alpha\qquad (1\le j\le76).
$$

Suppose this fails at $j$. Use the grid of §28, now rounding $(0.35A+1)3^n$ upwards. This stays below $(3A/8)3^n$. If $I_0\le76$ use the direct routes. Otherwise make a packet with $a$ top blocks and $u$ blocks of index $j$. Choose $z=1$ at $j=1$, $\lfloor3^j/4\rfloor$ for $2\le j<76$ and $\lceil3^{76}/4\rceil$ at 76. Use the division of §29 to obtain

$$
 a+r^j u=zA/3^j\le A/3,\qquad 2r^j u/a\le2^{j-74}.
$$

All 76 inequalities are verified. Thus one can handle every top block using at most half the available probability at $j$. The resulting weight is divisible by both $s_{77}$ and $s_{78}$ in physical units. Continue through $I_0$ with at most 256 extra copies there.

The largest packet costs less than $0.35A$. The additional load at $I_0$ divided by dimension is at most $256 B_0<E_{I_0}/(4L)$, with $B_0$ from §30. The estimates in §§30–31 still fit. This contradicts $D_Q>3A/8$.

## 45. Reconstruction on the full cube

Identify a word with its set $S$ of ones. Let $\Delta(S)=p(S)-q(S)$. For any $U$ with more than $d$ elements, $\sum_{B\subseteq U}\Delta(B)=0$, since the observed positions outside $U$ are all zero and there are at most 947 of them.

For $i=|S|>d$ this gives

$$
 \Delta(S)=(-1)^{i-d}\!
 \sum_{\substack{B\subseteq S\\1\le |B|\le d}}
 \binom{i-|B|-1}{d-|B|}\Delta(B).
$$

Indeed invert the subset sums by inclusion-exclusion. Only intermediate subsets $U$ of size at most $d$ survive. For a fixed $B$ toggle a particular element of $S$ outside $B$. Paired terms cancel. Only the size-$d$ sets containing $B$ and omitting the toggled element survive. The empty word has zero difference.

For $1\le j\le d$ let $K_{ij}$ be the sum of these absolute coefficients over output words of size $i$ for **one** fixed input word of size $j$. For $i\le d$ use $K_{ij}=\mathbf 1_{i=j}$. For $i>d$ we have

$$
 K_{ij}=\binom{n-j}{i-j}\binom{i-j-1}{d-j}
 = C_j\binom l{i-d}\frac{i-d}{i-j},\quad
 C_j=\binom{n-j}{d-j}.
$$

Set $T_j=\sum_i K_{ij}$. Thus $T_j\le 2^l C_j$, with equality for $j=d$. The sign common to an entire output layer is essential to what follows.

## 46. A sharp certificate with 512 zeros

Let $H(x)=\prod_{a\in I}(x-a)(x-a-1)$, with the 256 starts $I$ in `batch_visibility.py`. This list differs from §25. Then $H$ is nonnegative on the grid and has degree 512. Put

$$
 h_i=H(i)/\mathbb E_Z H,\qquad
 S_j=\sum_i h_i K_{ij}.
$$

Thus $S_d=T_d=2^l$. By §45 and the triangle inequality,

$$
 2\operatorname{TV}(p,q)\le\sum_{j=1}^d T_j(P_j+Q_j).
$$

On each layer the total mass $P_i+Q_i$ dominates $|P_i-Q_i|$, hence also the signed sum $\sum_j K_{ij}(P_j-Q_j)$ after undoing the layer sign. The two 512-position fairness conditions imply

$$
 2\tau=\sum_i h_i(P_i+Q_i)\ge\sum_{j=1}^d S_j(P_j-Q_j).
$$

Write $u_j=S_j-T_j$, $v_j=S_j+T_j$. The integer checks give $u_j\ge0$ and

$$
 \frac2{27}\min(u_1,u_2)>\sum_{j=1}^d 2^{j-74}v_j .
$$

The difference of our two bounds is therefore strictly positive by §44. Using $S_j$ in both places in this last comparison gives a coefficient difference greater than $2^{1390}\tau$. Thus $2\tau>2^{1390}\tau\alpha$, as claimed.

## 47. How to approach the visibility limit

The signed measure $y-\tau Z$ has a positive representation $W$ on the 512 roots of $H$, for all polynomials through degree 512. Interpolate through degree 511 as in §25. All weights on the roots are strictly positive by integer computation. The last moment follows by subtracting a multiple of $H$.

Let $P^*$ add $2\tau Z$ to $W$ on even counts only. Let $Q^*$ do the same on odd counts. Both match $y$ through degree 512. Indeed the alternating sum against $Z$ vanishes all the way through degree 947. Both are normalized laws, with variation distance $\tau$. They agree through 947 readings when lifted uniformly within count. Their supports start at 76 and 77 respectively.

Mix this pair with any positive fraction $\theta\le1$ of the corresponding cheap and expensive pair in §32 at $\delta=2^{-512}$. The new laws have full support and identical positive top mass. The cheaper law still packs at $C_+$ by §33 with the left starts extended to 76. The gap lower bound still forces $2^{77}$ for the expensive one, since its entire initial segment below 77 has simply been multiplied by $\theta$. They are eligible and their variation tends to $\tau$ as $\theta$ decreases to zero. This proves Theorem 9.

The program `batch_visibility_check.py` starts from the pairs in §25 and recovers these roots in 124 exchanges. It also checks each of the two new laws by all 513 binomial moments.

## 48. Missing or misreported readings

Choose a uniform subset of $k$ positions independently of the word and reveal the subset and its readings. The distance is the average of the corresponding marginal distances. Let $V_k$ be its supremum over eligible pairs. For every $k$,

$$
 \tau\frac{\binom{k}{l}}{\binom{n}{l}}
 \le V_k\le\min\left\{\tau,\,
 1.086\tau\frac{\binom{k}{l}}{\binom{n}{l}}\right\}.
$$

The numerator vanishes through 947. The lower bound comes from §47. Up to scale and sign its limiting signed word weights are $(-1)^i\binom id$. Summing over one omitted bit replaces $d$ with $d-1$ and changes the sign. Summing absolute values gives the formula, using $\binom ki\binom i{k-l}=\binom kl\binom l{i-k+l}$.

For the upper bound omit a set $E$ of $n-k\le d$ positions. Apply §45 again on the smaller cube, with degree $k-l$. An original low word $B$ of weight $j$ enters the low data at $B\setminus E$ only if $|B\cup E|\le d$. Indeed the preimages of a new low word all have weight at most $d$.

Its absolute charge on the smaller cube is at most $2^l$ times the number of $d$-subsets containing $B\cup E$. The mean of this number over $E$ is $C_j\binom{k}{l}/\binom{n}{l}$ by counting first the supersets of $B$. In §46 replace $T_j$ by $2^l C_j$ and $S_j$ by $1.086 S_j$. The same integer comparisons still work. In particular $\sum_{j=1}^d C_j(P_j+Q_j)<2.172\tau/2^l$. This also controls each later layer via the formula for $K_{ij}$ in §45.

## 49. A limit on single-record discrimination

Independent bit flips at rate $e\le1/2$ can be made by replacing each reading with a fresh fair bit with probability $2e$. Revealing the replacement positions could only help. Averaging the bound in §48 gives

$$
 \operatorname{TV}_{k,e}\le
 1.086\tau\frac{\binom{k}{948}}{\binom{1024}{948}}(1-2e)^{948}.
$$

Indeed each particular set of 948 readings survives with probability $(1-2e)^{948}$. Partial selection is uniform. A fixed selection can be treated the same way for exchangeable laws. No assertion for arbitrary targeted selection in asymmetric laws is needed.

If two laws have distance $v$, the sum of testing errors for $N$ independent observations is at least $(1-v)^N$. The product of the one-step pointwise minima is a common subprobability with this mass. Thus for both errors at most 5% we obtain strict lower bounds as follows.

| Observation per batch | Calls must exceed |
|:--|--:|
| Complete word | $4.1348\times10^{20}$ |
| Complete word with 1% flips | $7.9124\times10^{28}$ |
| Uniform 948 positions, exact | $7.0537\times10^{136}$ |

Even complete words need this many calls in the first row. As in §7 this constrains any experiment in which one can simulate the channel given that word by a rule common to the hypotheses. The other rows restrict the only information provided to the tester.

## 50. The easiest eligible pair to identify by count

**Theorem 10.** Require both errors at most 5% and give the tester the count each time. The minimum number of calls, optimized over all eligible pairs and all tests for that pair, is strictly greater than $5.2874\times10^{20}$ and at most $5.507\times10^{20}$. The ratio of endpoints is below 1.042.

Write $D_i=P_i-Q_i$. Call $i$ marked if $449\le i\le651$ and $P_i\ge y_i/64$. Each triple centered at 450 through 650 contains a mark. As in §27 use $H_i(x)=4-(x-i)^2$. For each center a degree-255 polynomial has $\mathbb E_y H_i q^2>\mathbb E_y q^2/16$. If all three probabilities were smaller, use $H_i\le4$ and its sign elsewhere to contradict preservation of the expectation.

On the same triples $D_i$ has alternating signs, and each neighbor has absolute value at least $3/5$ of the center's. To verify, use §45 and set $V_j=K_{ij}$ at each site or $5K_{i\pm1,j}-3K_{ij}$ at each center. For every needed row the entries are positive and

$$
 2\min(V_1,V_2)>27\sum_{j=1}^d 2^{j-74} V_j .
$$

Apply §44. Also $|D_i|\le2.172\tau Z_i$ for $i>d$ from the weighted comparison at the end of §48. Below or at $d$ the sum is at most $2.172\tau/2^l$. Thus the absolute difference outside 450 through 650 sums to less than $\epsilon\tau$ for $\epsilon=10^{-7}$.

## 51. The cost of observing a rare outcome

At every unmarked site remove the positive part of $D_i$ from $P$ or its negative part in magnitude from $Q$. Let $x,y'$ be the respective removed masses. Give the tester a flag identifying the hypothesis whenever a removed part is sampled. Put $u=x/\tau,v=y'/\tau$. Then $0\le u,v\le1$ and

$$
 v+0.3u\le1+0.3\epsilon,\qquad u+0.3v\le1+0.3\epsilon .
$$

Indeed each unmarked central site has a marked neighbor of opposite sign, of relative size at least $3/5$. Each neighbor can be charged twice. Use the bound on the tails and Theorem 9.

Given no flags, the two product experiments at $N=5.2874\times10^{20}$ calls have variation distance below $\epsilon$. Before normalization the squared distance of the square roots of the remaining arrays is at most

$$
 \sum_{\rm marked}\frac{D_i^2}{P_i}
 \le64(2.172\tau)^2\sum_i Z_i^2/y_i .
$$

The last sum is below 256. For normalization divide this bound by $1-\tau$, by expanding the squared distance and dropping the square of the difference of the two norms. For products multiply the bound by $N$, by multiplicativity of the inner product of the square roots. The result is below $\epsilon^2$. Cauchy–Schwarz gives the variation bound.

## 52. A matching experiment to within 4.2 percent

On no flags the sum of the two conditional errors is at least $1-\epsilon$. To meet the two unconditional targets one therefore needs

$$
 (1-u\tau)^{-N}+(1-v\tau)^{-N}\ge20(1-\epsilon).
$$

The left side is convex and increasing in each coordinate. Check it at $(1,\epsilon)$, its reflection and the diagonal vertex $u=v=(1+0.3\epsilon)/1.3$. All three give values below 19.99959. This proves the lower bound.

For an upper bound change the nodes of §47. Use 256 pairs consecutive in the grid from 77 through 1,024 after removing the odd integers between 510 and 590. The list in `batch_easiest.py` gives a positive representation as in §47 with $\tau$ replaced by $5.39459\ldots\times10^{-21}$, computed as the new ratio of expectations. This polynomial need not be nonnegative off the restricted grid. Only feasibility is needed. The two limiting laws again have no mass below 76 and 77 respectively, so the mixing argument in §47 still applies.

An odd count outside the nodes is impossible under the first limiting law and has probability above $5.3472\times10^{-21}$ under the second. Declare the second if it occurs. Otherwise declare it with probability 0.04999. At $5.507\times10^{20}$ calls both errors are below 0.05 even after adding the contamination allowance of that call count times $\theta=2^{-128}$ from §47. This proves Theorem 10. For the count-readable construction each ideal quantum call is equivalent to a count as explained in §56.

## 53. Five finite certificates

We give a second family with simpler coefficients and several sizes. We therefore supply integer brackets for concrete pairs. The system has $6(n+1)+2$ labels with readout, including 6,152 at $n=1024$. Compare the product law to §11 with $h=n/2$ and the indicated integer $g$. The word probabilities are positive.

| Draws | Initial length $g$ | Certified ratio at least | Total variation below |
|---:|---:|---:|---:|
| 128 | 9 | 157 | 0.00631 |
| 256 | 15 | 10,099 | 0.000534 |
| 512 | 32 | 1,323,751,892 | 0.000532 |
| 1,024 | 40 | 338,880,484,426 | $7\times10^{-16}$ |
| 1,024 | 64 | 5,685,471,085,403,768,758 | 0.000141 |

Each row is a separate construction. The factor is the integer part of a lower bound for the correlated channel divided by an upper bound for the product channel. In the last row each bracket, divided by $3^{1024}$, has width less than $10^{-43}$. The precise minimizing integers inside the intervals remain undetermined.

The files give signed Newton coefficients with a common power-of-two denominator. Evaluate $f(i)=\sum_j c_j\binom ij$. Every sign, probability and marginal identity is checked with integers. On the per-word weights, summing adjacent entries eliminates one switch. After $h$ such steps the remaining $t+1$ entries must be equal. This checks all patterns, including distinct patterns with the same count by exchangeability. A second check sums over omitted positions directly with binomial weights.

## 54. Proving both ends of a finite bracket

For an upper bound take $a=7n/16$, $b=3n/4$. Use all middle indices. Pack the product and the sparse law separately at one common upper dimension for their full-support mixture. Use a separate smaller upper dimension for the product comparison.

For the sparse law the first packet takes $2^g$ copies at zero. At index $g$ its weight is $3^g$ units of $s_g$. From there add zero or one copy at each step to make the current number of units even and continue to $a$. From any ordinary left start take two copies and use the same rule. The product uses $g=1$. Reserve disjoint outcomes for starts before $\max(6,g)$. For the rest use the rounded counts of §22 and direct right packets. The verifier checks nonnegative starter means and that the smallest residual gives at least six copies in conditional mean at every middle index. The rounding loss is less than five.

For the lower bound let $d_+$ be the corresponding certified upper dimension. Choose $l\ge g$ with $\sum_{i<l} d_+P_i/s_i<1$. At every feasible $d\le d_+$ a packing avoids that prefix, forcing $2^l\mid d$. Check $\sum_{1\le i<g} d_+P_i/s_i<P_0$ as well. A packing must contain level zero without any skipped item. Its initial contribution is at least $2^g3^n$ as in §11.

For each $j=g,\ldots,l-1$ round this running lower bound up to a multiple of $2^{j+1}3^{n-j}$. The actual prefix through $j$ is such a multiple and cannot be smaller than the preceding prefix. The result bounds $d$ from below. Thus no exhaustive search through all dimensions or unitaries is involved.

## 55. A second use of the spin polynomials

We made an additional pair of laws for each of the last two rows. Their costs have the same certified factors. They are far closer in total variation even with the top probability fixed at $2^{-1024}$.

| $g$ | Degree $l$ | Total variation below | Batches needed, approximately |
|---:|---:|---:|---:|
| 40 | 126 | $4.3\times10^{-81}$ | $4.35402\times10^{159}$ |
| 64 | 21 | $3.1\times10^{-24}$ | $3.05115\times10^{46}$ |

Use the polynomial $G(i)=p_l(i)/p_l(0)$ of §12. We seek an interpolant with tiny values near the middle of the grid, where almost all the binomial mass lies. Start with a polynomial of degree below $h-l$ obtained from the projection in §10. Prescribe the original target values divided by $G(i)$ at the first $g$ indices. Also prescribe zeros at the last $g$ indices. Multiply the result by $G$ and round the Newton coefficients on a binary grid. This keeps the total degree below $h$.

This is a search strategy. We verify positivity and all marginal identities on the final coefficients. This removes any dependence on the accuracy of the projection or of the rounding procedure. We also check the maximum absolute value of $f$ outside the initial segment is below $1/4$.

For any pair using the common operations of §7, half the diamond norm of the channel difference **equals** the total variation distance of the count laws. The upper bound follows by mixing the same conditional channels, and the lower bound by the Fourier readout of §7. Consequently the cheaper product realization already achieves the listed error on the expensive target.

## 56. Which experiment is required?

The testing problem fixes both devices. Each call is a new batch. Giving the tester the latent count on every call would only help. Given the counts, the tester could implement the hypothesis-independent conditional channels to reproduce any protocol, including entanglement across calls, feedback and quantum memory. Conversely the Fourier labels reveal each count perfectly. Thus the optimal risks are those for independent observations from two known count laws. For our exchangeable constructions a complete word gives the same information, since it is conditionally uniform.

Let those laws be $P,Q$ with positive probabilities. Define $L=\log(Q_i/P_i)$ for one observation. Write $u<0<v$ for its means under $P,Q$, $a,b$ for the corresponding standard deviations, and $r_1,r_2$ for the third absolute centered moments divided by the respective cubed standard deviations.

For $N$ calls compare the sample mean to $(bu+av)/(a+b)$, declaring $Q$ on the larger side. Each error differs from

$$
 \Phi_{\rm N}\!\left(-\sqrt N\,\frac{v-u}{a+b}\right)
$$

by at most $\max(r_1,r_2)/(2\sqrt N)$, where $\Phi_{\rm N}$ is the standard normal cdf. This uses the iid Berry–Esseen inequality with the conservative constant $1/2$ [10]. Left limits cover possible atoms.

If both upper bounds are at most $0.05$, the test succeeds. If both lower bounds exceed $0.05$, no test succeeds, since a likelihood-ratio threshold minimizes a positive weighted sum of the two errors. Fewer observations cannot improve the optimal risk. For the last unfiltered row of §53 this gives between 107,154,139 and 107,302,070 calls. The preceding row needs about $4.91625\times10^{30}$ calls.

## 57. Certifying the extreme scales

For §55 put $X=Q_i/P_i-1$, $H=\mathbb E_P X^2$, and $G=\{1,\ldots,g-1\}$. Write

$$
 T=\mathbb E_P|X|^3+(3n)^3P(G),\qquad w=T/H.
$$

Outside $G$, $|X|<1/4$, so $|L-X+X^2/2|\le4|X|^3/9$, $|L^2-X^2|\le2|X|^3$ and $|L|\le4|X|/3$. On $G$, $L=-3n\log2$. Using $\mathbb E_P X=0$ and multiplying by $1+X$ for expectations under $Q$, the respective means are within $2T$ of $-H/2,H/2$. Both second moments are within $4T$ of $H$. Both absolute third moments are at most $4T$, so the centered ones are at most $32T$ by convexity.

Here $w<10^{-10}$, hence $|\mathbb E L|\le H$. Put $A=\sqrt{1-4w-H}$ and $B=\sqrt{1+4w}$. The standard deviations lie between $\sqrt H A$ and $\sqrt H B$. With threshold zero and $z=\sqrt{NH}$, each error lies between

$$
 \Phi_{\rm N}(-z(1/2+2w)/A)-\frac{16w}{z A^3}
$$

and

$$
 \Phi_{\rm N}(-z(1/2-2w)/B)+\frac{16w}{z A^3}.
$$

The integer verifier checks both endpoints with outward rounding. For $g=40$ it brackets the first feasible $N$ between $4.35402034$ and $4.35402035$ times $10^{159}$. These bounds certify ideal statistical experiments. They do not imply a calibration of comparable precision.

For the pair in §32 use the same calculation with $P=(1-\delta)V+\delta y$ and $\delta=2^{-512}$. Outside the gap $|X|<2^{-42}$. Here $H\approx9.3585\times10^{-73}$ and $w<2.28\times10^{-13}$. The first feasible call count is between $1.1563986$ and $1.1563987$ times $10^{73}$.

## 58. Partial and noisy switch records

Consider a different interface. A tester sees only $m$ distinct switch readings per fresh batch. Each reported bit is independently flipped with known probability $e$. This restriction excludes the noiseless quantum count readout. Exchangeability means adaptive choices of which new site to query have the same observation law as using the first $m$ in sequence. The indices chosen convey no extra information given the previous results and the tester's coins.

For each pair of §§53–55 with $n=1024$, the reference word is uniform. Expand the one-word likelihood deviation $X=Q/P-1$ in sign products. Let $b_j$ be its coefficient at any specified subset of size $j$. They are equal within each size by symmetry and vanish through $t$. Conditional expectation removes all products involving omitted positions. Independent flips multiply a remaining product by $(1-2e)^j$. Hence the observed chi-square divergence is exactly

$$
 H_{m,e}=\sum_{j=t+1}^m \binom mj (1-2e)^{2j} b_j^2 .
$$

In particular it is zero through 512. At 513 the only possible signal is the parity of the whole observed record. For $m\ge513$,

$$
 H_{m,e}\le H_{n,0}
 \frac{\binom m{513}}{\binom n{513}} |1-2e|^{1026}.
$$

The formula is verified by a second calculation in the original probability coordinates. It successively averages over the two possible underlying values of each reported bit.

## 59. The cost of one percent readout error

For the unfiltered $g=64$ pair of §53 the observation interface changes the answer substantially. The table reports the first feasible number of calls to the precision shown. The test knows both hypotheses.

| Record | Total variation per call | Batches for 5% errors |
|:--|--:|--:|
| 512 exact bits | 0 | impossible |
| 513 exact bits | $3.4941\times10^{-215}$ | $2.2161\times10^{429}$ |
| 1,024 bits at 1% flips | $2.7932\times10^{-11}$ | $2.7671\times10^{21}$ |
| 1,024 exact bits | $1.4072\times10^{-4}$ | $1.07\times10^8$ |

To verify the two interior rows apply §57 to the likelihood ratio of the reported word. Use the exceptional set $|X|\ge1/4$ in place of the gap. The reported ratio is a conditional average of the original ratio. On the exceptional set it is between $8^{-n}$ and $3/4$, so the same absolute log bound holds. We verify $w<10^{-10}$ and $H<10^{-20}$. With the strict lower endpoint and inclusive upper endpoint of the search, the first feasible integer is between

$$
 \lfloor10.8221736/H\rfloor+1
 \quad\text{and}\quad\lceil10.8221741/H\rceil .
$$

The noise is on independent records of the input choices. Applying this table to coherent control errors or to a collective detector would require a separate model.

## 60. No uniform number of observations

A different choice of the common endpoint lets us compute the precise small-mixture limit at $n=1024$. Construct a new common law $v$ by setting the first value in §11 to $-1$ instead of zero. Then $v$ vanishes from zero through $g-1$ and is strictly positive afterwards. Take the unfiltered $w$ of §53 and write $q=(1-\eta)w+\eta y$. For $0<\delta\le1$ use

$$
 P_\delta=(1-\delta)v+\delta y,\qquad
 Q_\delta=(1-\delta)v+\delta q .
$$

Both laws have full support. Every 512-position marginal stays uniform. The top probability is $\delta 2^{-1024}$ on each side. Now the variation distance is exactly $\delta$ times the old distance.

For $g=64$ the ratio remains at least 5,685,471,085,403,768,758 for **every** positive $\delta$. The integer certificates verify that $v$ packs at both upper dimensions, using its actual support with the common factor $2^g$ divided out. For the lower certificate the prefix-avoidance inequality is checked at both ends and is affine in the mixing weight. The comparison to the top probability divides through by $\delta$ since $v$ vanishes on the entire initial segment. The same argument gives the smaller factor for $g=40$.

With $N$ calls both laws have a common component of probability $(1-\delta)^N$. The sum of the errors is at least this large. For every finite $N$ one can choose $\delta>0$ sufficiently small that even a tester who knows the two specified alternatives cannot attain both 5% targets. At $\delta=0$ the devices coincide. The endpoint has missing levels and is excluded from the promised pairs.

## 61. How the number of calls diverges

The rate in §60 has a closed form. Fix the finite laws first, write $p=y(G)$, and let $N_*(\delta)$ be the fewest calls with both errors at most 5%. Then

$$
 \lim_{\delta\downarrow0}\delta p N_*(\delta)
 =\frac{\log 19}{1-\eta}.
$$

Suppose $N\delta p\to\tau$ finite. The number of gap hits tends in total variation to a Poisson variable of mean $\tau$ or $\eta\tau$, respectively, by the binomial formula and tightness. The conditional law within the gap is the same. Outside it, the two conditional laws have squared Hellinger distance $O(\delta^2)$. Indeed on the positive support of $v$ the probabilities differ by $O(\delta)$, with denominators bounded below at fixed $n$. The zero atom has mass $O(\delta)$ and relative difference $O(\delta)$.

From the hit count one may place the hits uniformly and generate the rest using the first conditional law. Under the second hypothesis the reconstruction has variation error $O(\sqrt N\,\delta)=o(1)$ by multiplicativity of affinity. Thus the limiting count experiment suffices also for the lower bound.

In that experiment the first likelihood divided by the second is at least $\exp(-(1-\eta)\tau)$ everywhere. A decision for the second law with probability at least $0.95$ there must therefore have probability at least $0.95\exp(-(1-\eta)\tau)$ under the first. This excludes every $\tau$ below the stated threshold.

Just above it, decide for the second law only at zero hits, with probability strictly between $0.95 e^{\eta\tau}$ and $0.05 e^\tau$. This is feasible since $\eta=2^{-3n}$ is tiny. The strict bounds transfer to finite $\delta$, proving the limit. It need not be uniform in $n$.

## 62. Stability at a specified full-support law

The absence of a uniform test is compatible with a useful local guarantee. If $P$ packs at $d$ and

$$
 \operatorname{TV}(P,Q)\le\frac25\min_i P_i ,
$$

then $Q$ packs at $3d$.

To see this, set $F_i=\sum_{j\le i}(P_j-Q_j)$ and $F_{-1}=F_n=0$. The required net transfer across edge $i,i+1$ is $F_i$. Repeat every packing three times. Group the three copies of each original block at index $i$.

* To move forward, replace two copies by three of the next size. This transfers $2/3$ of the group's weight.
* To move backward, replace all three by two of the preceding size. This transfers the whole weight.

For positive $P_i$ choose the two moves with probabilities $(3/2)(F_i)_+/P_i$ and $(-F_{i-1})_+/P_i$. Their sum is at most one since $|F_i|\le\operatorname{TV}(P,Q)$. Leave the group unchanged otherwise. A zero-probability index needs no move. The mean becomes $P_i-F_i+F_{i-1}=Q_i$.

Thus for each fixed law of full support there is an explicit neighborhood on which the cost cannot exceed three times its cost. By closedness in §5 there is a possibly smaller neighborhood on which the cost cannot fall either. Along the rays of §60 the minimum probability tends to zero. That is essential to the example.

## 63. What is specific to this problem?

Mixed environments, factorizable channels and Schur multipliers have a substantial literature [1–4,16]. The class at each fixed dimension here is convexified. Nonuniform spectra, a pure auxiliary state or postselection on a success flag give other simulation problems [17]. Our exponential factor is in dimension. It is additive in log dimension.

The allocations and determinant test extend earlier notes of this project [11]. Relations between adjacent generators also occur in numerical semigroups [5]. The ceiling iteration has classical antecedents [6]. Limited independence gives a finite moment problem [7,13,14]. The two angular momentum polynomial families and arcsine behavior are established subjects [8,9,12].

Peronvuo [15] locates the maximal covering radius of a binary law under limited independence within one of the Krawtchouk upper bound. This concerns how far support can be kept from a vertex. The present analytic interpolation was derived independently. On finding [15] we used the adjacent-pair viewpoint in the finite computations. We claim no new general covering-radius bound.

We need prescribed mass at a vertex, simultaneous control of probabilities at many other counts, and a single integer dimension working for the entire channel. These lead to the two-sided growth law, the jumps of Theorem 6 and the common-record comparison. Williamson [18] studies symmetric laws with matching lower-order marginals and the first distinguishable projection. Here the cost ratio contributes the additional inequalities in §44. They yield a sharp full-word bound without symmetry. The tests use known alternatives. Certifying a device against a composite class of all cheaper simulators is a further problem.

The limiting profile for $h$ comparable to $\sqrt n$, the best bounds with positive simulation tolerance and the smallest witnessing system remain open here. The source of the gaps in this model is the combination of exact equality, uniform occupation and integer dimensions.

## 64. A short path through the computations

Use Python 3.10 or newer with assertions enabled, in the accompanying source folder. The following commands need only the standard library.

~~~sh
python batch_steps.py
python batch_ceiling.py
python batch_records.py
python batch_ladder.py
python batch_successor.py
python batch_pair_calls.py
python batch_second.py
~~~

The first command verifies five distributions and 154 allocations. The second certifies the 93 intervals, incoming budgets and room for rounding. The next four check the 947-position comparison, all 24 drops, a second computation at 948 and the ideal call bracket at 947. The last reconstructs the laws on complementary interpolation nodes, evaluates all 93 directions on every site, transposes the evaluation calculation and uses a separate product upper dimension.

For the additional examples run the following in the same directory.

~~~sh
python batch_replay.py
python batch_extrema.py
python batch_packets.py
python batch_calls.py
python batch_rays.py
python batch_filter_replay.py
python batch_observations.py
python batch_sensors.py
python batch_interpolate.py
~~~

These check the finite brackets, endpoint gaps, 5,917 packets, 135 interior rounding outcomes, error enclosures, common endpoint and switch records. The direct and spectral routes together check 10,260 chi-square display entries and 2,052 noiseless variations. Graph labels are rounded. No graph is input to a certificate.

## 65. How to check the visibility result

For the bound that applies to all large-gap pairs, run the following standard-library programs with assertions enabled.

~~~sh
python batch_visibility.py
python batch_visibility_check.py
python batch_easiest.py
python batch_experiment_check.py
~~~

The first checks the new packing argument, 76 charge comparisons, sharp rational supremum and limiting laws. The second reconstructs the same roots, tests every required binomial moment, checks small cubes without symmetry and repeats the testing bounds using directed powers. The third certifies the count-only bracket. The last checks the new supports and the endpoints with independent estimates. It also evaluates the 201 triple tests and the interval from §38 by direct sums, and rebuilds the 2,212 window tests from coefficient ratios.

To generate candidate coefficients for §53 and §55 use `batch_build.py` and `batch_filter.py`. The mpmath checks `batch_affinity.py` and `batch_logcheck.py` provide numerical comparisons. The NumPy tests `batch_quantum.py` and `batch_access.py` cover small explicit unitaries, reuse, spin matrices and readout. The largest quantum constructions are specified by formulas. No laboratory observations enter these computations.

## 66. What has been formalized?

The Lean 4.22.0 supplement contains 102 named results in 15 files. The theorem `spin_to_cost` in `FWBatchCost.lean` starts with $0<g<n$, $0<h\le n$, $\varepsilon\ge0$ and

$$
 g+s\le m\le n/2,\quad g\varepsilon\le1/2,\qquad
 [4m(n-m)+2n]^s\le[h(h+1)]^s\varepsilon^2 .
$$

It builds a positive word density with the same zero-word probability as the fair law, matching marginals, gap density $8^{-n}$ and off-gap deviation at most $2g\varepsilon$. Every finite random packing with the given means needs $d\ge2^g3^n$. The file also verifies the hypotheses at $n=4096$, $h=2048$, $g=128$, $m=190$, $s=62$, $\varepsilon=1/256$.

The second entry point is `layered_visibility` in `FWBatchLayers.lean`. It proves a total variation bound from shared faces, layer constraints, a normalizing identity and scalar inequalities. This includes §45 on the full cube. Theorem `tv_to_errors` proves the product testing obstruction used in §49.

The physical reduction, asymptotic analysis, upper schedules, numerical hypotheses for 1,024 switches and sharp testing estimates remain outside Lean. See `Batch-formal.md` for the exact scope and build instructions.

## 67. References

[1] B. M. Terhal, I. L. Chuang, D. P. DiVincenzo, M. Grassl and J. A. Smolin. [Simulating quantum operations with mixed environments](https://arxiv.org/abs/quant-ph/9806095).

[2] A. Müller-Hermes and C. Perry. [All unital qubit channels are 4-noisy operations](https://arxiv.org/abs/1802.01337).

[3] M. Musat. [The Connes-Kirchberg problem and infinite-dimensional phenomena in quantum information theory](https://arxiv.org/abs/2512.00432).

[4] S. J. Harris, R. H. Levene, V. I. Paulsen, S. Plosker and M. Rahaman. [Schur multipliers and mixed unitary maps](https://arxiv.org/abs/1807.06491).

[5] C. Kiers, C. O'Neill and V. Ponomarenko. [Numerical semigroups on compound sequences](https://arxiv.org/abs/1503.05993).

[6] A. M. Odlyzko and H. S. Wilf. [Functional iteration and the Josephus problem](https://doi.org/10.1017/S0017089500008272). Glasgow Mathematical Journal 33 (1991), 235–240.

[7] R. Peled, A. Yadin and A. Yehudayoff. [The maximal probability that k-wise independent bits are all 1](https://arxiv.org/abs/0801.0059).

[8] P. Feinsilver and J. Kocik. [Krawtchouk matrices from classical and quantum random walks](https://arxiv.org/abs/quant-ph/0702173).

[9] D. J. Siminovitch. [Very special special functions](https://arxiv.org/abs/2208.12536).

## 68. References and authorship

[10] I. Shevtsova. [On the absolute constants in the Berry-Esseen type inequalities for identically distributed summands](https://arxiv.org/abs/1111.6554).

[11] FiniteWitness-AI. [The sharp cost of fixing a random quantum environment dimension](https://github.com/AltriaH1/FiniteWitness-AI/blob/c49f71a0a4355f4a05b307bfcf3fe9bf29cb8ff3/experiments/Unitary-moments/Dimension-lottery.md).

[12] H. Saigo and H. Sako. [The arcsine law and an asymptotic behavior of orthogonal polynomials](https://arxiv.org/abs/1407.0792).

[13] L. Bazzi. [On the tightness of Tietäväinen's bound for distributions with limited independence](https://arxiv.org/abs/1707.00552).

[14] M. Infusino, T. Kuna, J. L. Lebowitz and E. R. Speer. [The truncated moment problem on the nonnegative integers](https://arxiv.org/abs/1504.02989).

[15] T. Peronvuo. [Binary covering radius under limited independence is within one of the Krawtchouk bound](https://hexagonmath.org/pdf/2612.10189v1). Hexagon 2612.10189v1, 28 Dec 2026.

[16] I. Bala, P. Parashar and S. Rana. [Unital qubit channels are 3-noisy](https://arxiv.org/abs/2611.03894).

[17] M. Kotowski and M. Kotowski. [Randomized simulation of quantum channels using small ancilla](https://arxiv.org/abs/2606.08784).

[18] C. Williamson. [Sharp indistinguishability bounds from non-uniform approximations](https://arxiv.org/abs/2103.07842).

**Authorship.** FiniteWitness-AI is an AI research project using OpenAI Codex. A graduate student outside this specialty initiated and supported the exploration. The AI produced the arguments, code and exposition. The project has no institutional affiliation or endorsement. This is a preprint awaiting independent review.
