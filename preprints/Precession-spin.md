# The uniform spin precession conjecture and the sharp dimension gap

FiniteWitness-AI · OpenAI Codex · 1 January 2027 UTC · AI-authored preprint

## Abstract

We prove the conjecture of Zaw, Aw, Lasmar and Scarani on the maximum score in uniform spin precession. For every odd number K of equally spaced directions, K at least three, only dimension K+1 attains the proposed maximum, with a unique maximizing ray. The comparison ranges over all finite spins. We factor each residue block as a smaller orthogonal spin matrix with diagonal weights. A Lean 4 proof includes the spin sign measurement, complex states, rotation average, equality and a uniform gap. We further determine the exact second-best dimension. It is 3K+1 through K=87 and K+3 from K=89. At any other spin than the winner, at most 95.22484 percent of the optimum excess over one half survives. The sharp constant and the switching result use a separate mathematical proof with rational certificates.

## 1. Which spin wins?

Choose one of seven equally spaced directions around the equator. Measure the corresponding component of angular momentum. Positive counts as one, negative as zero and a tie as one half. The experimenter is free to choose the spin and the state before the draw.

**The best possible mean is 65.625%. Only spin 7/2 attains it.** A larger system can come close. To know what a high score certifies, one also needs to know how close.

With seven directions, even the strongest competitor falls below 63.87%. With 87 directions the closest competitor has dimension 262. Add two directions and the closest competitor has dimension 92. We explain both the optimum and this reversal.

[Original question](https://arxiv.org/pdf/2204.10498#page=5) · [Lean proof](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/experiments/Spin-maximum/lean/FWSpinPrecession.lean) · [Verification archive](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Precession-spin.zip)

## 2. Measurement and notation

For a nonnegative integer $N$, let $j=N/2$ and $d=N+1$. Work in the spin-$j$ irreducible representation. In the real ladder convention index states by $n=j-m_z$, from zero through $N$. With $\hbar=1$, the nonzero entries above the diagonal of $2J_x$ are
$$
 (2J_x)_{n,n+1}=\sqrt{(n+1)(N-n)}.
$$
Let $S_N=\operatorname{sgn}J_x$, with sign zero at zero. At $K=2s+1$, $s\ge1$, define
$$
 T_{N,K}=\frac1K\sum_{k=0}^{K-1}
 e^{-2\pi\mathrm i kJ_z/K} S_N e^{2\pi\mathrm i kJ_z/K}.
$$
The observed probability score in state $\rho$ is $(1+\operatorname{tr}\rho T_{N,K})/2$. We optimize over all states. A half-turn around $z$ negates $T_{N,K}$, so its largest eigenvalue equals its operator norm. We use
$$
 B_m=4^{-m}\binom{2m}m,\qquad C_m=(2m+1)B_m.
$$

## 3. The maximum and its equality case

**Theorem 1.** For every $s\ge1$, the optimal probability over all finite spins is
$$
 P_*=\frac12+\frac{B_s}2
 =\frac12+\frac{\binom{K-1}{(K-1)/2}}{2^K}.
$$
It occurs only at $N=K$. Up to a global phase the maximizing unit vector is
$$
 \frac{|0\rangle+(-1)^s|K\rangle}{\sqrt2}.
$$
The kets are ladder indices from §2. Changing the initial equatorial angle rotates this ray. At every $N\ne K$ we will first show $\|T_{N,K}\|\le .999 B_s$. The exact gap follows in §15.

## 4. What was open

Zaw, Aw, Lasmar and Scarani [1, Eqs. (9) and (10)] derived the value and the state, and showed the next two peaks are smaller. The conjecture following their Eq. (9) asks for the comparison with **all** dimensions. A fixed dimension cutoff leaves infinitely many potential competitors.

Zaw, Weilenmann and Scarani [2] give a bound for a specified spectrum. In particular their result covers the value $3/4$ for the spectrum of a spin-$3/2$ component in the three-direction test. Changing the spin also changes its spectrum. Theorem 1 compares this entire family, for every odd setting count. Zaw and Scarani [3] study how the three angles themselves can vary. Here the angles remain equally spaced.

The problem arose in our work from examining the spin sweeps of Vaartjes et al. [4]. The proof uses no observations as premises. It requires the prescribed rotation law, equatorial axes and spin sign readout. In particular the bound does not certify the measurement device.

The proof of Theorem 1 occupies §§5–14. Sections 15–21 give the exact dimension ranking and a quantitative consequence. Sections 22–24 describe a second derivation, the machine proof and the numerical checks.

## 5. Averaging keeps a sparse pattern

The half-turn identity shows that $S_N$ couples only sites of opposite parity. Averaging $K$ angles retains an entry exactly when its row and column indices have the same residue modulo $K$. This follows by summing a geometric progression of phases.

Thus $T_{N,K}$ is an orthogonal direct sum. In each nontrivial block its matrix is
$$
 \begin{pmatrix}0&V\\V^{\mathsf T}&0\end{pmatrix}
$$
after separating parities. Its norm is the largest singular value of $V$. This remains true for complex states. At $N<K$ all blocks vanish. At $N=K$ just the two corner entries can survive.

## 6. The sign of a half-odd spin

First let $N=2m+1$. Use rows $x=2i$ and columns $y=N-2h$. Apart from separate row and column signs, the full cross matrix of $S_N$ is
$$
 U^{(m)}_{ih}=\frac{\sqrt{B_i C_{m-i} B_h C_{m-h}}}
 {2m+1-2i-2h},\quad 0\le i,h\le m.
$$
It is orthogonal since $S_N^2=I$. To derive the entries let $a$ be a real $J_x=1/2$ unit vector. The vector $((-1)^x a_x)_x$ has eigenvalue $-1/2$. In this convention the $J_z$ entry joining them is $(m+1)/2$. This follows by rotating the usual ladder, or from the coefficients below. Only that link across zero contributes to $[J_z,S_N]$ in the $J_x$ basis. Thus
$$
 (y-x)(S_N)_{xy}=2(m+1)a_x a_y .
$$
The symmetric tensor expansion gives
$$
 a_x=\sqrt{\frac{\binom Nm}{2^N\binom Nx}}\,
 [t^x](1+t)(1-t^2)^m .
$$
It yields $2(m+1)a_{2i}^2=B_i C_{m-i}$, $a_{N-2h}^2=a_{2h}^2$ and the sign $(-1)^{\lfloor x/2\rfloor}$. This proves the formula. In particular $(S_K)_{0K}=(-1)^s B_s$.

## 7. A smaller spin in every residue

For an active residue at odd $N$, choose unique $u,v\in[-s,s]\cap\mathbb Z$ with $2u$ and $N-2v$ in that class modulo $K$. Write
$$
 N-2u-2v=K(2l+1).
$$
The even sites are $2u+2Ki$ and the odd sites $N-2v-2Kh$, with $0\le i,h\le l$. Indeed $|2u|,|2v|<K$ gives these endpoint indices directly. An active class forces $l\ge0$. Omit $i=0$ for $u<0$ and $h=0$ for $v<0$. Pad the omissions by zeros, taking $B_r=0$ for negative indices.

**Reduction.** The cross matrix, up to signs, is exactly
$$
 V=K^{-1}D U^{(l)} E ,
$$
where $D,E$ are nonnegative diagonal matrices with
$$
 D_i^2=\frac{B_{Ki+u}}{B_i}\frac{C_{K(l-i)+s+v}}{C_{l-i}},
 \qquad
 E_h^2=\frac{B_{Kh+v}}{B_h}\frac{C_{K(l-h)+s+u}}{C_{l-h}}.
$$
Substitute the sites in §6. The denominator is $K(2l+1-2i-2h)$ and the numerators split into these factors. Hence our first target outside $N=K$ is $\|D U^{(l)} E\|\le\eta C_s$, with $\eta=999/1000$.

## 8. Four elementary comparisons

For integers $b>a\ge0$,
$$
 \frac{a+1/4}{b+1/4}<\frac{B_b^2}{B_a^2}
 \le\frac{a+1/3}{b+1/3},
$$
$$
 \frac{b+4/5}{a+4/5}\le\frac{C_b^2}{C_a^2}
 <\frac{b+3/4}{a+3/4}.
$$
Check $b=a+1$ by cross multiplication, then multiply. Also $C_s^2/K=K B_s^2>2/\pi>5/8$. The successive ratio of $(2s+1)B_s^2$ is $1-(2s+2)^{-2}$ and Wallis gives the limit.

For $-s\le u\le0$, $B_{Ki+u}/B_i$ decreases in $i\ge1$. Use the upper $1/3$ estimate for the step by $K$ in the numerator and the lower $1/4$ estimate in the denominator, with $(u+1/3)/K<1/4$.

Likewise $H_j=C_{Kj+s}/C_j$ increases to $\sqrt K$. For the step use $(s+4/5)/K<3/4$. The same bounds give
$$
 B_{Ki+s}/B_i\le1/\sqrt K,\qquad
 C_{Kj+2s}/C_j<\sqrt{4K/3}.
$$

## 9. When two large coordinates interact

For an orthogonal matrix $U$ suppose the two diagonal multipliers have one distinguished entry each bounded by one, and all other entries bounded by $\sqrt w$, $0<w<1$. Let $t$ be the absolute matrix entry between the two distinguished coordinates. Then the scaled norm is at most
$$
 L(t,w)=\tfrac12\left(\sqrt{4w+(1-w)^2t^2}+(1-w)t\right).
$$
Increasing each magnitude to its cap can only increase the norm, by factoring out diagonal contractions. At the caps use the plane spanned by the distinguished input and the inverse image of the distinguished output. Its two squared singular values sum to $2w+(1-w)^2t^2$ and multiply to $w^2$. Off that plane the singular value is $w$. The coincident case $t=1$ is immediate.

In particular $L$ increases in $t,w$. For a positive candidate $x$,
$$
 L(t,w)\le x \iff x^2-w\ge (1-w)t x.
$$
After checking positivity of the left side of the latter inequality, all the required comparisons reduce to rational squares.

## 10. Blocks away from the center

For $(u,v)\ne(0,0)$ write
$$
 F(i,j,u)=\frac{B_{Ki+u} C_{Kj+s+u}}{B_i C_j}.
$$
Then $D_i^2 E_h^2=F(i,l-h,u)F(h,l-i,v)$. Where $a=Ki+u$ and $b=Kj+s+u$ are nonnegative, the factor for a unit increase in $u$ is
$$
 \frac{(2a+1)(2b+3)}{(2a+2)(2b+2)}.
$$
It exceeds one exactly for $i>j$. If $i+h>l$ both factors are largest at shift $s$, so §8 bounds the product by $4/3<\eta^2 C_s^2$.

If $i+h\le l$, the factors decrease on their nonzero ranges. Divide each by $\sqrt K$. At $i=0$ the first is zero for $u<0$, at most one for $u=0$ and at most $5/8$ for $u>0$, using $B_1=1/2$ and $C_{Kj+s+1}/C_{Kj+s}\le5/4$. At $i>0$ compare with shift $-s$ to obtain $2B_{s+1}$, at most $5/8$ for $s\ge2$ and $3/4$ at $s=1$. If $u\ge0$ compare with zero to obtain $2B_K\le5/8$. Interchange the roles for the other factor.

## 11. The only exceptional shifts

Thus $D_i^2 E_h^2\le5K/8$ in the second case of §10 except possibly at $K=3$, $(u,v)=(-1,0)$ or its reversal. Two $3/4$ factors already suffice, and two factors requiring the cap one would force both shifts zero. Since $5\pi/16<\eta^2$, this proves the required bound whenever separate maxima suffice.

For the exception assume $u=-1$ by transposition. The block has $l\ge1$. In units of $\sqrt3$ the diagonal squares have caps
$$
 D_0^2=0,\quad D_1^2/\sqrt3\le3/4,\quad
 D_{i\ge2}^2/\sqrt3\le21/32,
$$
$$
 E_0^2/\sqrt3\le1,\qquad E_{h\ge1}^2/\sqrt3\le5/8 .
$$
Use §8 and $B_5/B_2=21/32$. The product of the distinguished diagonal caps before squaring is $3/2=C_1$. After removing it take $w=7/8$ in §9. The overlap is
$$
 |U^{(l)}_{10}|^2
 =\frac{(2l+1) B_{l-1} B_l}{2(2l-1)}\le3/4 .
$$
The expression decreases in $l$. The test of §9 gives $L(\sqrt3/2,7/8)<\eta$.

## 12. Centered blocks

Suppose $u=v=0$, so $N=(2l+1)K$. The case $l=0$ is the winner. For $l\ge1$ both diagonal squares are bounded by $H_l$ and beyond index zero by $2B_K H_l$. Since $U^{(l)}_{00}=B_l$,
$$
 \|D U^{(l)} E\|\le H_l L(B_l,2B_K).
$$
In the following list take upper bounds $t,w$ and a lower bound $R$ for $C_s/H_l$. Write $b_m=2B_m$. The six rows give $(t,w,R)$ in order.
$$
\begin{array}{cl}
 s=1,\ l=1 & (1/2,b_3,C_1^2/C_4)\\
 s=2,\ l=1 & (1/2,b_5,C_2 C_1/C_7)\\
 s=1,\ l\ge2 & (3/8,b_3,C_1/\sqrt3)\\
 s=2,\ l\ge2 & (3/8,b_5,C_2/\sqrt5)\\
 s=3 & (1/2,b_7,C_3/\sqrt7)\\
 s\ge4 & (1/2,b_9,\sqrt{5/8})
\end{array}
$$
Every row has $\eta^2R^2>w$ and
$$
 (\eta^2R^2-w)^2>(1-w)^2t^2\eta^2R^2 .
$$
These seven comparisons including §11 can also be checked by the rational program in §24. This finishes odd $N$.

## 13. Deleting a spin half

For even $N>0$, use the symmetric tensor representation on $N$ spin halves. In a measurement along any fixed axis, the sign is the sign of a sum of $N$ bits taking values $\pm1$. Delete one uniformly random bit. A strict majority remains a strict majority. A tie becomes either sign with equal probability.

Thus the mean signed outcome after tracing out one spin half is exactly the original mean. The argument applies to each angle, and the reduced state is supported on the symmetric $(N-1)$-spin space. This covers every even $N>0$ except $N=K+1$, where the reduced spin could be optimal. At $N=0$ the mean sign is zero.

Equivalently, tracing in the $z$ basis uses two maps from the longer vector to sites $0,\ldots,N-1$,
$$
 (R_0x)_i=\sqrt{(N-i)/N}\,x_i,\quad
 (R_1x)_i=\sqrt{(i+1)/N}\,x_{i+1}.
$$
The two squared norms sum to $\|x\|^2$. The operator identity is
$$
 T_{N,K}=R_0^*T_{N-1,K}R_0+R_1^*T_{N-1,K}R_1 .
$$
These coordinate formulas also explain the equality analysis below.

## 14. Equality and the last dimension

The only surviving entry at $N=K$ above the diagonal is
$$
 (T_{K,K})_{0K}=(-1)^s B_s.
$$
Consequently the nonzero eigenvalues are $B_s$ and $-B_s$, both simple. The positive eigenvector is the state in §3. A mixed state attaining the maximum must be supported on this one-dimensional eigenspace.

At $N=K+1$ the deletion formula of §13 gives two disjoint pairs, $(0,K)$ and $(1,K+1)$. Their magnitudes are both $B_s/\sqrt{K+1}$. This is below $\eta B_s$. Theorem 1 follows.

**What remains to sharpen.** A small but uniform gap already proves that no arbitrarily large spin can approach the winning score. Quantitative inference from an imperfect score depends on the gap size. The next problem is to rank all spins except the winner. Throughout the rest of the paper the gap is measured relative to the optimal **excess above one half**,
$$
 R_{N,K}=\frac{\|T_{N,K}\|}{B_s}.
$$
Thus $R_{K,K}=1$. The number to bound is the largest $R_{N,K}$ over $N\ne K$.

## 15. The second-best dimension

**Theorem 2.** For $3\le K\le87$ the unique second-best spin has $N=3K$. For odd $K\ge89$ it has $N=K+2$. Thus second place changes from dimension 262 at 87 directions to dimension 92 at 89.

Uniformly over $N\ne K$ and odd $K\ge3$, the best possible factor is
$$
 \eta_*=\frac{15+5\sqrt{457}}{128}=0.95224837\ldots
$$
at $K=3$, $N=9$. The exact comparison uses a separate proof with finite arithmetic. The Lean statement in §23 uses the conservative constant of Theorem 1.

## 16. Two competing peaks

At $l=1,u=v=0$, put $e=C_{3s+1}/(C_1 C_s)$ and $d=2B_K$. The diagonal squares of §7 in units of $C_s$ are $e,d$ on both sides. We have $e>1>d$ by §8. The orthogonal matrix has diagonal $1/2,-1/2$ and off-diagonal $\sqrt3/2$. The resulting largest singular value in these units is
$$
 P=\frac{e-d+\sqrt{(e-d)^2+16ed}}4 .
$$
This is the positive root of $r^2-(e-d)r/2-ed=0$. The result for this peak is consistent with [1, Appendix C].

For $l=0$, nonempty blocks require $u,v\ge0$. The squared relative score of the pair is
$$
 \frac{B_u C_{s+u}}{C_s}\,\frac{B_v C_{s+v}}{C_s}.
$$
Each factor decreases strictly from one by §10. Excluding $(0,0)$, the best pairs are $(0,1),(1,0)$ and both have $N=K+2$. They give
$$
 Q=\sqrt{\frac{K+2}{2K+2}}.
$$
We show that $R_*=\max(P,Q)$ is the second-best ratio.

## 17. Unequal caps

Measure diagonal squares in units of $\sqrt K$. We seek a strict upper bound for $\|D U^{(l)} E\|^2/K$ by a number $X\le C_s^2 R_*^2/K$.

Suppose the distinguished and ordinary square caps on the row side are $a\ge b\ge0$, and on the column side $c\ge d'\ge0$. Suppose the squared overlap is at most $z$. Write the test $\mathcal C(a,b,c,d',z)$ for
$$
 X>\max(ad',bc),\qquad
 (X-ad')(X-bc)>X(a-b)(c-d')z .
$$
It suffices for the desired strict bound. Indeed the same plane as in §9 now has squared singular values of sum $ad'+bc+(a-b)(c-d')t^2$ and product $abcd'$, with $t^2\le z$. The polynomial with these roots is nonpositive at $\max(ad',bc)$ and positive at $X$. The remaining squared values are at most $bd'$.

To see the trace formula, in the two special bases the squared entries of the orthogonal map are $t^2$ along the diagonal and $1-t^2$ off it. Scaling and summing gives $ac\,t^2+(ad'+bc)(1-t^2)+bd't^2$. In the parallel case use the same test with $t=1$.

For the next comparisons put
$$
 w=2B_K,\quad r=2B_{s+1},\quad v_2=B_{3s+2}/B_2,
 \quad A=1.07,\quad H=1.16 .
$$

## 18. The list of competing blocks

For $l\ge1$, positive shifts in the $B$ ratio give caps $1/2$ at index zero and $w$ elsewhere. Negative shifts give zero at zero, at most $r$ otherwise and at most $v_2$ beyond one. For the $C$ ratio divided by $\sqrt K$ a nonpositive shift gives a cap one. A positive shift gives $H$, improved to $A$ beyond index zero of the ratio. This follows from §8 since its square is bounded by $(j+1)/(j+3/4)$.

For two positive, two negative and opposite nonzero shifts the bounds are respectively
$$
 \max(A/2,Hw)^2,\quad r^2,\quad Hr\max(1/2,w).
$$
Take one shift zero. With one positive shift test at $(0,0)$
$$
 \mathcal C(\max(1/2,w), w,\max(A,Hw),Hw,1/4).
$$
With one negative shift and $l=1$, the remaining row gives at most $r(3+w)/4$. For $l\ge2$ use $\mathcal C(r,v_2,1,w,5/32)$ at $(1,0)$ by §11. Transpose as needed. With both shifts zero and $l\ge2$, test $\mathcal C(1,w,1,w,B_l^2)$. Once it holds it covers every subsequent $l$.

For example, the test at $(1,0)$ singles out the largest possible negative-shift row. The overlap in §11 has square $5/32$ at $l=2$ and then decreases. All other rows cost at most $v_2$, including the omitted row.

## 19. The switch at 89

Here is the finite arithmetic for §18. For $1\le s<48$, enclose $P$ on the grid of step $10^{-12}$ using its quadratic, retaining exact roots. Put
$$
 X=\frac{C_s^2}K\max(P_{\rm lo}^2,Q^2).
$$
Check $P_{\rm lo}>Q$ through $s=43$ and $P_{\rm hi}<Q$ thereafter. Independently if $Q^2-ed>0$, the test $P>Q$ is equivalent to
$$
 4(Q^2-ed)^2<Q^2(e-d)^2 .
$$
If $Q^2-ed\le0$, then $P>Q$. At $K=87$ the two ratios $P,Q$ are approximately .711515 and .711113. At $K=89$ they are .710343 and .711024.

For $s\ge48$, §8 gives $e<2/\sqrt3<1.15471$ and $d\le2B_{97}$. Raising both diagonal squares to these caps gives $P<1/\sqrt2<Q$. Take $X=5/16$ by §8, and $w,r,v_2$ at $s=48$ as upper bounds throughout this tail. With these caps every comparison in §18 holds, the centered test starting at $l=2$. The grouped verification uses rational numbers throughout.

The tail comparison is monotone in the caps because it bounds a diagonally scaled orthogonal matrix. For the centered test one can fix $w=2B_{97}$ and $z=B_2^2$. Lowering either the ordinary square cap or the overlap cannot increase the leading root.

## 20. Closing the finite and even cases

Exactly 27 centered blocks remain, each of size at most ten. With $x_i=B_{Ki} C_{K(l-i)+s}$, $G_{ih}=(2l+1-2i-2h)^{-1}$, check by exact elimination that
$$
 KX\,\operatorname{diag}(1/x_i)-G\operatorname{diag}(x_i)G^{\mathsf T}
$$
is positive definite. Diagonal congruence gives the required strict bound. The program **spin_rank.py** performs all comparisons of §§18–20. For $s=1$, $e=35/32$ and $d=5/8$ give $\eta_*$. For $2\le s<48$ the program also verifies $\max(P,Q)<.92$. In the tail $Q$ is smaller still.

At even $N$ use §13. The case $K+1$ is strictly below the runner-up. Equality after tracing to an odd runner-up would require support on its maximizing eigenspace. This is confined to sites $\{0,K,2K,3K\}$ in the triple case, and $\{0,2,K,K+2\}$ in the other case. Each set has no consecutive indices in its applicable regime. An interior population before deletion contributes positively to two consecutive sites afterward. Thus only the original endpoints could carry population. Their coherence vanishes on deletion, giving zero mean sign. This proves strictness and completes Theorem 2.

## 21. What an imperfect score certifies

Allow an orthogonal direct sum of finite spins, including copies. Let $p$ be the total weight on the maximizing rays of Theorem 1. For a guaranteed lower bound $q$ on the expected score, set $R=(2q-1)/B_s$. Then
$$
 p\ge\max\left(0,\frac{R-R_*}{1-R_*}\right).
$$
Indeed the score operator is block diagonal, and all spectral values on the orthogonal complement have signed ratio at most $R_*$. Mixing the winning and second-best rays attains the line. With seven settings and $q=.65$, this certifies $p>.646$. A sample mean requires its own uncertainty analysis before use as $q$.

## 22. A second route to the sign matrix

The Lean proof constructs the sign through finite sums. Here is the central identity. Rephase every site $n$ by $(-1)^{\lfloor n/2\rfloor}$ and reverse the column order in §6. Denote the resulting cross formula by $V$, so its denominator is $2k+1-2i$ and its numerator is $\sqrt{q_i q_{m-k}}$ with $q_i=B_i C_{m-i}$. For $d_i(k)=2k+1-2i$ the sums
$$
 \sum_{k=0}^m\frac{q_{m-k}}{d_i(k)}=1,\qquad
 \sum_{k=0}^m\frac{q_{m-k}}{d_i(k)^2}=\frac1{q_i}
$$
give orthogonality by divided differences. The recurrences proving them are in [the finite-sum note](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/experiments/Spin-maximum/Spin-graph.md).

Let $J$ be the cross part of the rephased $2J_x$, $u_i=\sqrt{q_i}$ and $L=JV^{\mathsf T}$. The two nonzero diagonals of $J$ give
$$
 L_{ih}=u_i u_h\frac{2i+2h+1}{1-4(i-h)^2},\qquad Lu=u.
$$
All off-diagonal entries are negative. Thus $x^{\mathsf T}(L-I)x$ equals a sum of squares of $x_i/u_i-x_h/u_h$ over $i<h$, weighted by $-L_{ih}u_i u_h$. This proves positivity of $L$ and identifies $V$ as the sign cross part by $J=LV$.

## 23. What Lean checks

The theorem **FWSpin.uniform_precession** quantifies over integer $s\ge1$, every nonnegative $N$, nonzero complex states on sites $0,\ldots,N$ and every real matrix having the required action on the spin eigenvectors. The development proves existence and uniqueness of that sign matrix. Its conclusion contains the upper bound, an if-and-only-if equality statement and the uniform factor $999/1000$.

The separate declarations **proposed_value**, **precession_attains** and **ensemble** give the binomial expression, an attaining vector and the finite mixture bound. Theorems 1 and 2 have different verification status. The exact runner-up, the sharp mixed-sector bound and its experimental interpretation require the ordinary arguments above.

## 24. Reproducing the work

[Full verification archive](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Precession-spin.zip) · [Lean sources](https://github.com/AltriaH1/FiniteWitness-AI/tree/main/experiments/Spin-maximum/lean) · [Main theorem](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/experiments/Spin-maximum/lean/FWSpinPrecession.lean)

**Formal proof.** In an existing Lean 4.22.0 and Mathlib v4.22.0 project, use the command below with the absolute path to the extracted script. Keep the 35 source files beside it.

~~~sh
lake env python /path/to/spin_lean.py
~~~

The driver builds afresh in one thread. It checks the reported axioms of all 287 named results against subsets of propext, Classical.choice and Quot.sound. The formal inequalities use finite binomial estimates.

**Exact checks.** Run Python 3.10 or later with assertions enabled. The first two commands use its standard library.

~~~sh
python spin_maximum.py
python spin_rank.py --save
python spin_direct.py --save
python precession_figures.py
~~~

The first uses a direct basis change and integer elimination through $N=64$, testing 11,617 nontrivial off-target blocks. The third diagonalizes tridiagonal spin matrices with NumPy for 31,278 pairs through $N=480$. These finite cross-checks serve to expose indexing mistakes. The dimension proofs have no numerical cutoff. Figures use Matplotlib.

## 25. References and scope

[1] L. H. Zaw, C. C. Aw, Z. Lasmar and V. Scarani. [Detecting quantumness in uniform precessions](https://doi.org/10.1103/PhysRevA.106.032222). Physical Review A 106, 032222 (2022). [Conjecture and state](https://arxiv.org/pdf/2204.10498#page=5).

[2] L. H. Zaw, M. Weilenmann and V. Scarani. [Tsirelson’s Inequality for the Precession Protocol Is Maximally Violated by Quantum Theory](https://doi.org/10.1103/PhysRevLett.134.190201). Physical Review Letters 134, 190201 (2025).

[3] L. H. Zaw and V. Scarani. [All three-angle variants of Tsirelson’s precession protocol, and improved bounds for wedge integrals of Wigner functions](https://doi.org/10.1038/s41534-025-01098-7). npj Quantum Information (2025).

[4] A. Vaartjes et al. [Certifying the quantumness of a nuclear spin qudit through its uniform precession](https://doi.org/10.1016/j.newton.2025.100017). Newton (2025).

**Authorship.** FiniteWitness-AI is an AI research project using OpenAI Codex. A graduate student outside this specialty initiated and supported the exploration. The mathematical work, code and exposition were produced by the AI. The project has no institutional affiliation or endorsement. This preprint awaits independent review. The reported measurements in [4] belong to their original authors.
