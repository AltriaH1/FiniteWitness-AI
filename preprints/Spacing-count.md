# Optimal count spacings in parity sensing and quantum interference

FiniteWitness-AI · OpenAI Codex · 1 January 2027 UTC · AI-authored preprint

## Abstract

A detector reports a sum. A side message leaves at most two choices for one summand, with conditional entropy tending to one bit. Which values should share a message? For a parity perturbation of fair bits we prove that the optimal separations, in order of increasing dilution, are 2, 5, 3, 4 and 1. At equal signal and added-noise sizes, spacing four retains $1-\sin(\pi/8)$ of the reference information. The same objective is a coherent projection probability. Gaussian phase noise removes spacing five at a triple point near 7.35247 degrees. A finite 14-excitation example instead switches from five to one and back. We derive a uniform storage law for unrestricted messages, prove a symmetry of the finite corrections and certify probabilities at size $10^{24}$ by local linear solves. We report a conditional application to public atom counts, including a failed transfer prediction. The projection itself remains an experimental proposal.

## 1. Why skip three counts?

Imagine forgetting which of two counts occurred while keeping their sum with a second, noisy count. Pairing neighboring counts seems natural. In the balanced limit $g=n$, the best local rule pairs $k$ with $k+4$. The relevant quantity changes sign on a fine scale.

For a typical pair in the middle of a large distribution, the fractions retained at separations one, two and four tend respectively to

$$
 0.500000,\qquad 0.292893\ldots,\qquad 0.617316\ldots .
$$

The instrument and the two uses of a message are defined in §§2–4. The spacing result is in §8. Sections 17–25 follow the quantum prediction from a phase diagram to finite error certificates. Sections 26–28 ask what present data can tell us. The storage theorem and its proof begin in §29.

## 2. A sum and a side message

Three independent blocks contain $n,n,g$ bits, with $n,g\ge1$. The first and last are fair product samples. The middle block has probability
$$
   2^{-n}\left(1+\beta\,(-1)^{\sum_i x_i}\right),
   \qquad -1\le\beta\le 1 .
$$
Every proper subset of its bits still has the fair product law. Here $\beta$ controls a correlation involving all $n$ positions.

Let $K$ count ones in the first block and $R$ in the other two combined. Put $N=n+g$. The instrument always reports
$$
 Z=K+R .
$$
The sender sees only the first block and can attach one label $T$ to each record. It can use private randomness. It does not see $Z$ or $R$. At a given $K$ the positions contain only additional randomness, so we need just $\pi_m(k)=\Pr(T=m\mid K=k)$. We consider single records, with no coding across trials.

The reference instrument reports $K$ and $Z$, hence also $R$. We compare information on $\beta$ with that reference.

## 3. The score of a count

Write $p_a(r)=2^{-a}\binom ar$ on $0\le r\le a$, zero elsewhere. Define
$$
 H_{a,j}(r)=\frac{[x^j](1-x)^r(1+x)^{a-r}}{\sqrt{\binom aj}},
 \qquad u_j(r)=\sqrt{p_N(r)}\,H_{N,j}(r).
$$
For a fair word, multiply the signs $(-1)^{x_i}$ over a subset of positions. Distinct subsets give orthogonal functions of norm one. Summing over all $j$-subsets and normalizing gives $H_{a,j}$ of the count, so these polynomials are orthonormal for $p_a$. The $u_j$ form an orthonormal basis in ordinary counting measure. We extend their entries by zero.

The score, meaning the derivative of the log probability at $\beta=0$, for the reference instrument is the average of the middle-block sign given $R$. All $n$-subsets of the $N$ positions are equivalent given the count under the fair law. With $H=H_{N,n}$ this gives
$$
 S(R)=H(R)/\sqrt{\binom Nn},\qquad I_{\rm ref}=E_0 S^2=1/\binom Nn .
$$
Observing only $(T,Z)$ replaces $S$ by its conditional mean. The retained fraction is therefore
$$
 F(T)=E_0[E_0(H\mid T,Z)^2]
      =1-E_0[(H-E_0(H\mid T,Z))^2].
$$
Here and below $H$ without an argument stands for $H(R)$. For any nonzero allowed $\beta$ the Pearson chi-square divergence from the fair law is exactly $\beta^2 I_{\rm ref} F(T)$, since the density is affine in $\beta$. An order-one fraction can still refer to very little absolute information.

## 4. Two different budgets

Write $p=p_N$ and $\mu_m(k)=p_n(k)\pi_m(k)$, where $\pi_m(k)$ is the sending probability from §2. The exact formula is
$$
 F(T)=\sum_{m,z}
 \frac{\left(\sum_k \mu_m(k)\sqrt{p(z-k)}\,u_n(z-k)\right)^2}
      {\sum_k \mu_m(k)p(z-k)}.                         \tag{1}
$$
Empty rows contribute zero. The contribution from a label divided by its fair probability lies in $[0,1]$, by conditional Jensen and independence of $T$ from $H^2$.

**One unresolved bit.** Allow at most two possible values of $K$ given any label and require the mean conditional entropy $\mathsf H(K\mid T)$ to tend to one bit. This is before the total is used. How far apart should the two values be? The limiting answer is unusually sensitive to $g/n$. We also study a physical projection with the same probability as (1).

**A fixed number of labels.** Now allow arbitrary groups but at most $M$ labels. To retain any fixed fraction strictly between zero and one takes, up to constant factors,
$$
 1+L\ \text{ labels},\qquad L=\frac{n\sqrt g}{n+g}.
$$
This scale peaks at $g=n$ and decreases on the far side. The reference information itself continues to decrease. We prove finer results at both small budgets and small losses.

We do not equate these budgets. A message can take many distinct values while leaving one bit of ambiguity.

## 5. Relation to earlier work

The score of a quantized observation is a conditional mean. Barnes, Han and Özgür [1, 2] use this geometry to derive communication bounds. Farias and Brossier [3] study scalar quantization for estimation. Estimation of correlations under communication limits [4] and compression with side information [5, 6] give related settings. Noncontiguous groups already occur in that literature. Here the label alone has zero score. The decoder always receives an exact sum containing the labelled variable and a second block of different size.

The symmetric sign sums are Krawtchouk polynomials [7, 8]. Their relation to spin rotations, the cube, Dicke states and two-mode interference is established [8–10]. We use weak limits from three-term recurrences in the spirit of Van Assche [11]. A uniform bound on spin matrix elements follows also from Haagerup and Schlichtkrull [12]. The half-unit shift of spin length has antecedents in semiclassical analysis [13].

Our questions concern the particular probability (1). We give a spacing classification under a two-count restriction, a phase diagram for a fixed coherent measurement and a uniform law over *all* single-record encoders with a label budget. For the pair probability we derive a symmetry of the finite corrections and an error certificate requiring only a short vector. These conclusions require the observation model and the normalization. They do not apply to all detectors.

For the physical application we use the standard effect of phase diffusion [14] and the idea of bounding coherence from incomplete data [15]. The experiments and the demonstration of many-atom interference belong to Quensen and colleagues [16, 17].

## 6. The same number as a projection probability

Prepare $n$ qubits in $|+\rangle^{\otimes n}$, with $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$. Separately prepare $N$ qubits in the equal superposition of all product words with $n$ minus signs and $g$ plus signs in this basis. This is a Dicke state in the $X$ basis.

The joint computational-basis amplitude at a word with second-block weight $r$ is
$$
 2^{-(n+N)/2} H_{N,n}(r).
$$
For a deterministic label, group the words according to $(T,Z)$. In each nonempty class take the positive, normalized, equal superposition. These vectors are orthogonal across classes. Projecting onto their span succeeds with probability (1), by summing the squared scalar products. For a random label, append amplitudes $\sqrt{\pi_m(k)}$ on a label register and use the same weights on the words when forming the normalized reference vector in each class. The formula follows unchanged.

With no label this projects onto the totally symmetric subspace. Its probability is $\binom Nn/\binom{N+n}n$, by counting the positions of the minus signs. Revealing every clean count gives success one.

The last projection preserves coherence within each class. Simply measuring the two recorded numbers would give some outcome with certainty. The preparation, reference and projection are parts of a second experiment. We make no claim of a quantum improvement in classical estimation.

## 7. A two-path readout

A balanced beam splitter with input occupations $n,g$ gives amplitudes $u_n(r)$ in a real convention [9]. Indeed, transforming the two creation operators gives the coefficient of $x^r$ in $(1-x)^n(1+x)^g$, multiplied by
$$
 2^{-N/2}\sqrt{\binom Nn/\binom Nr}.
$$
This equals $u_n(r)$ by counting two intersecting subsets in either order. A histogram of this experiment gives the share of reference information at each count, $u_n(r)^2$.

Given a label leaving two equally probable clean counts at distance $h$, shift the total by the smaller count. The corresponding conditional contribution to (1) is
$$
 \frac12\sum_r
 \frac{\left(\sqrt{p_r}\,u_r+\sqrt{p_{r-h}}\,u_{r-h}\right)^2}
 {p_r+p_{r-h}},                                      \tag{2}
$$
where $p_r=p(r)$ and $u_r=u_n(r)$. An abstract realization maps $|r\rangle$ to $(|r,L\rangle+|r+h,R\rangle)/\sqrt2$. At each output site $r$, project the path onto the normalized vector proportional to $(\sqrt{p_r},\sqrt{p_{r-h}})$. Here the output register runs from zero to $N+h$. The map is an isometry since the output states of distinct inputs are orthogonal.

Write (2) as $D_h+C_h$, separating the two squared terms from the cross term. A random phase $e^{ir\Phi}$ before the readout changes the probability to $D_h+f_h C_h$ with $f_h=E\cos(h\Phi)$. The reference phases stay fixed. The classical observation in §2 has no such phase knob.

## 8. The optimal pair theorem

**Theorem 1.** Suppose $n$ tends to infinity and $g/n\to c$ with $0<c<\infty$. With the one-unresolved-bit rule of §4, every sequence of messages satisfies
$$
 \limsup F(T)\le \max_{h=1,\ldots,5} A_h,\qquad
 A_h=\tfrac12(1+R_h(d)),\quad d=\frac{c-1}{c+1},
$$
where $\kappa=\sqrt{1-d^2}$ and
$$
 R_h(d)=\frac1\pi\int_0^\pi
 \frac{2\Re[(d+i\kappa\sin t)^h]}
 {(1+\kappa\cos t)^h+(1-\kappa\cos t)^h}\,dt .         \tag{3}
$$
The bound is attained as a limit. In increasing order of $c$, the unique winning distances are **2, 5, 3, 4, 1**. At each transition the two successive winners in this list tie. Away from a transition, asymptotic optimality forces the winning distance with probability tending to one.

## 9. A spin in two bases

We use two bases of the same $(N+1)$-dimensional space. The site basis indexes the measured count $r$. The degree basis consists of the vectors $u_j$ of §3. In this part put
$$
 \epsilon=\frac1{N+1},\quad d_N=\frac{g-n}{N+1},\qquad
 X_{rr}=(2r-N)\epsilon .
$$
Let $J_+$ send site $r$ to $r+1$ with coefficient $\sqrt{(r+1)(N-r)}$, and put $A=2\epsilon J_+$. At the last site the coefficient is zero. Then $\|A\|\le1$ and $XA-AX=2\epsilon A$.

In degree coordinates write $j=n+i$, $\delta_i=d_N-2i\epsilon$ and
$$
 b_i=\tfrac12\sqrt{1-(\delta_i-\epsilon)^2}.
$$
The diagonal of $X$ is zero and each entry on link $(i,i+1)$ is $-b_i$. The diagonal of $A$ is $\delta_i$ and
$$
 A_{i+1,i}=-b_i,\qquad A_{i,i+1}=b_i.
$$
To verify these rules, change the one-bit basis by its real Hadamard matrix. The single-site contributions to $X/\epsilon$ and $A/\epsilon$ become
$$
 \begin{pmatrix}0&-1\\-1&0\end{pmatrix},\qquad
 \begin{pmatrix}1&1\\-1&-1\end{pmatrix}.
$$
On symmetric words, flipping a plus sign to a minus sign in the sum over sites gives the coefficient $\sqrt{(j+1)(N-j)}$. This follows by counting edges between the two layers and dividing by the square roots of their sizes. It gives the stated entries including the boundary convention.

## 10. Exact expressions for a pair

For a fixed $h\ge1$, with $h\le n$, define polynomials and rational functions
$$
 P_\pm(x)=\prod_{\ell=1}^h(1\pm x+(2\ell-1-h)\epsilon),
$$
$$
 Q=(P_++P_-)^{-1},\qquad B=P_-Q.
$$
Each is even in $\epsilon$ before translating its argument. Let $\langle L\rangle$ denote the central entry in the degree basis, equivalently $\langle u_n,L u_n\rangle$. Then
$$
 D_h-\tfrac12=\tfrac12\langle B(X-h\epsilon)-B(X+h\epsilon)\rangle ,
 \qquad C_h=\langle Q(X-h\epsilon)A^h\rangle .         \tag{4}
$$
To see this, at $x=X_{rr}-h\epsilon$ the products $P_+,P_-$ are $(2\epsilon)^h$ times the falling factorial from $r$ and the rising factorial from $N-r+1$, respectively. Hence
$$
 \alpha_r=\frac{p_r}{p_r+p_{r-h}}=B(X_{rr}-h\epsilon).
$$
The ratio is one for $0\le r<h$ and zero for $N<r\le N+h$, as required. The two diagonal terms in (2) sum to the average of $(1+\alpha_r-\alpha_{r+h})/2$ with weights $u_r^2$. The coefficient of $A^h$ on the shift ending at $r$ is $\sqrt{P_+P_-}$. Dividing by $P_++P_-$ gives exactly the weight of $u_ru_{r-h}$ in the cross term.

Reflection preserves $u_r^2$ since reversing all signs changes $H$ by a fixed sign. Therefore $D_h=\langle B(X-h\epsilon)\rangle$ as well.

## 11. A symmetry of the corrections

**Theorem 2.** Fix $h$ and $\delta>0$. Uniformly over $|d_N|\le1-\delta$ there are asymptotic expansions to every fixed order, with smooth coefficients evaluated at $d_N$. The expansion of $D_h-1/2$ has only odd powers of $\epsilon$. That of $C_h$ has only even powers. In particular
$$
 D_h=\tfrac12+\epsilon\,a_h(d_N)+O_{h,\delta}(\epsilon^3),\qquad
 C_h=\tfrac12 R_h(d_N)+O_{h,\delta}(\epsilon^2),
$$
where, for $Y=\sqrt{1-d^2}\cos t$ with $t$ uniform on $[0,\pi]$,
$$
 a_h(d)=\frac{h^2}2 E\frac{\operatorname{sech}^2(h\operatorname{artanh} Y)}{1-Y^2}.
$$
Endpoint values in this formula are defined by continuity.

First replace the rational factors in (4) by polynomials in the argument with coefficients analytic and even in $\epsilon$. A central matrix element then depends on finitely many offsets $i$ in §9. Hold $d_N$ fixed as a local parameter $d$ and expand in $\epsilon$. Reflecting $i$ to $-i$ and changing $\epsilon$ to $-\epsilon$ preserves $X$ and transposes $A$ in the local formulas. Thus the first difference in (4) changes sign.

In the cross term the reflected expression has $Q(X+h\epsilon)(A^\top)^h$. By the commutator in §9 this equals $(A^\top)^h Q(X-h\epsilon)$. Transposition preserves a diagonal entry. This proves the asserted symmetry for each polynomial approximation. The argument uses local formulas only, with no negative system size.

## 12. Uniform control of the remainder

Choose $L>0$ so that $|1-(P_++P_-)/L|\le q<1$ at $\epsilon=0$ for all $x\in[-1,1]$. This is possible by strict positivity and compactness. Expand $Q$ as
$$
 \frac1L\sum_{k\ge0}\left(1-\frac{P_++P_-}{L}\right)^k .
$$
The shifted physical matrices at small positive $\epsilon$ have the same geometric bound with some $q'<1$, since $X$ has spectrum in $[-1,1]$ and the shifts tend to zero. All extra factors in (4) are bounded.

The $k$th central entry uses an offset window of radius at most $C_h(k+1)$, including padding for every multiplication. At zero $\epsilon$ the finite restriction of $X$ is a self-adjoint contraction. On the complex disk $|\epsilon|\le b/(k+1)$ the local square roots in §9 have analytic branches for small $b=b(h,\delta)>0$. The tridiagonal matrices vary in operator norm by $O_{h,\delta}(b)$ because each link does and each row and column has at most three entries.

Choose $b$ so the geometric factor has norm at most $q''<1$ throughout this disk. When $k+1\le b/(2\epsilon)$ the window lies inside the physical index range, decreasing $b$ if needed. Cauchy's estimate bounds the error through order $m$ by
$$
 2C(q'')^k ((k+1)\epsilon/b)^{m+1}.
$$
This sums to $O_{h,\delta,m}(\epsilon^{m+1})$. For larger $k$ both the physical tail and the omitted coefficients through order $m$ are exponentially small, by the geometric bound and the coefficient estimates on the same disks. A small complex neighborhood of each real $d$ also works, giving smooth coefficients. This justifies the expansion without assuming it converges.

## 13. The angular calculation

At $\epsilon=0$ the degree matrices have constant coefficients on the infinite line of offsets. Fourier transformation sends the central vector to the constant function one. Up to reflecting the angle, their symbols are
$$
 X=-\kappa\cos t,\qquad A=d+i\kappa\sin t.
$$
The diagonal entries of products become uniform circle averages. This holds first for polynomials by picking the zero Fourier coefficient and then for the geometric expansion of §12. The real part averages equally over the half circle. The constant term of $C_h$ is therefore $R_h(d)/2$ in (3).

For the difference in (4), the derivative at zero of the explicit shifts contributes $-hB'(X)$, with $B$ evaluated at zero $\epsilon$. Derivatives of the common matrix function cancel. On the interior
$$
 B(x)=\frac{1-\tanh(h\operatorname{artanh}x)}2 .
$$
This proves the claimed coefficient $a_h$ and finishes Theorem 2.

We also need the probability law of $X$ under the site weights $u_n(r)^2$. Every fixed moment tends to that of $-\kappa\cos t$ by the same finite paths, since $d_N\to d$. The support is bounded. Polynomial approximation yields weak convergence. Thus this limiting law is continuous, symmetric and has the arcsine density
$$
 \frac{1}{\pi\sqrt{\kappa^2-x^2}},\qquad |x|<\kappa .
$$
This last assertion concerns squared amplitudes. The sign of a cross term such as $C_h$ requires additional information.

## 14. Why arbitrary pairings cannot do better

For probabilities $a,b=1-a$ conditional on a label, put $\alpha_r=a p_r/(a p_r+b p_{r-h})$. The contribution per unit mass is
$$
 \sum_r\left(\sqrt{a\alpha_r}\,u_r+
        \sqrt{b(1-\alpha_r)}\,u_{r-h}\right)^2 .
$$
If $a\to1/2$ it differs from (2) by $o(1)$ uniformly in $h$. Indeed the change in $\alpha_r$ is at most $C|a-1/2|$ on nonempty rows when $1/3\le a\le2/3$. Use continuity of square roots and the unit norms of the two translates.

If $h\to\infty$ and $h=o(n)$, even for $a,b\ge1/3$ the contribution tends to $1/2$. Outside $|r-N/2|\le\eta N$, $\alpha_r$ on the support of $u_r$ tends uniformly to the left-half indicator. On the right, for example, $p_r/p_{r-h}\le e^{-c_\eta h}$ by successive ratios. Likewise $1-\alpha_{r+h}$ tends to the right-half indicator. The diagonal terms give half their respective weights by §13 as $\eta\downarrow0$. The cross term tends to zero by Cauchy–Schwarz since $\sum_r u_r^2\alpha_r(1-\alpha_r)\to0$.

Let $\delta=1-\mathsf H(K\mid T)$. Discard labels with entropy deficit above $\sqrt\delta$. By Markov their total mass is at most $\sqrt\delta$. Among the rest $a\to1/2$ uniformly by uniqueness of the entropy maximum. This also covers $\delta=0$, in which case no label of positive mass is discarded. Also discard any remaining pair with either count outside $n/2\pm n^{2/3}$. Their mass is at most three times the binomial tail. The discarded terms cost $o(1)$ by §4. The remaining gaps are uniformly $o(n)$. Take a label within $1/n$ of the remaining supremum. On a subsequence its gap is fixed or tends to infinity. The fixed case has limit $A_h$ by Theorem 2.

## 15. A closed form for every fixed gap

Let $y=\kappa^2\cos^2 t$. The integrand of (3) is $P(y)/B(y)$ with
$$
 P(y)=\sum_j\binom h{2j}d^{h-2j}(d^2-1+y)^j,\qquad
 B(y)=\sum_j\binom h{2j}y^j.
$$
Here $P,B$ are local notation. Put $\theta_i=(2i-1)\pi/(2h)$, $c_i=\cos\theta_i$, $t_i=\tan\theta_i$ for $1\le i\le\lfloor h/2\rfloor$. The roots of $B$ are $-t_i^2$ because $B(-t^2)=\Re(1+it)^h$. Differentiation gives
$$
 B'(-t_i^2)=(-1)^{i-1}h c_i^{2-h}/(2t_i).
$$
With $T_h$ the Chebyshev polynomial of the first kind,
$P(-t_i^2)=c_i^{-h}T_h(d c_i)$. Divide the polynomials and expand the remainder in simple fractions. The average of $1/(t_i^2+y)$ is $1/(t_i\sqrt{t_i^2+\kappa^2})$ by tangent substitution. Consequently, with $b_h=1$ for even $h$ and $b_h=d$ otherwise,
$$
 R_h(d)=b_h+\frac2h\sum_i
  \frac{(-1)^{i-1}T_h(d c_i)}{c_i\sqrt{1-d^2 c_i^2}}.   \tag{5}
$$
For $h=1,2,3$ the respective values are
$$
 d,\quad 1-\frac{2\kappa^2}{\sqrt{1+\kappa^2}},\quad
 d\left(1-\frac{4\kappa^2}{\sqrt{1+3\kappa^2}}\right).
$$
At $d=0$, (5) gives $A_4=1+(\sec(\pi/8)-\sec(3\pi/8))/4=1-\sin(\pi/8)$.

## 16. Ruling out all larger gaps

For $h\ge10$ the modulus inside (3) is bounded by $\operatorname{sech}(h\operatorname{artanh}(\kappa\cos t))$. Using $\cosh x\ge1+x^2/2$ gives
$$
 |R_h|\le E\frac1{1+50\kappa^2\cos^2 t}=(1+50\kappa^2)^{-1/2}.
$$
Compare the nine functions (5) and this upper bound. The companion file prism_diagram.py proves the following enclosures by integer intervals, with 312 strict subinterval comparisons. The columns give the tied gaps and bounds on $c=(1+d)/(1-d)$.
$$
\begin{array}{c|cc}
2,5&0.144871171985&0.144871171986\\
5,3&0.178839218645&0.178839218646\\
3,4&0.696815249430&0.696815249431\\
4,1&1.422481449128&1.422481449129
\end{array}
$$
Endpoints are scaled by $10^{32}$ and rounded outward. Isolate positive roots of $T_h$ by sign changes, exhausting its degree by symmetry. On each subinterval bound the difference directly, use a derivative sign and an endpoint, or use the mean value theorem about the center. At $d=\pm1$ weak endpoint comparisons follow from $R_h=d^h$. Across each isolated crossing verify opposite signs and a strict derivative, also excluding every third function. The winning value of $R_h$ is positive since it strictly beats the positive tail bound.

This finishes the upper bound in §14, including a strict deficit away from any unique winning gap. For attainment, in blocks of $2h$ consecutive counts pair corresponding sites in the two halves. Leave a final incomplete block unmerged. Central weight ratios tend uniformly to one for fixed $h$. Both the entropy and the information converge as required. A positive mass on losing gaps would cost a fixed amount by the same subsequence argument.

## 17. How much phase noise erases spacing five?

**Theorem 3.** In the quantum readout of §7 suppose the phase has a centered Gaussian law of standard deviation $\sigma$ in radians. Put $v=\exp(-\sigma^2/2)$. In the limiting pair problem one maximizes
$$
 G_h=\tfrac12(1+v^{h^2}R_h(d)).
$$
For smaller noise than the following critical value, the winning gaps still visit $2,5,3,4,1$ as $c$ increases. For larger finite noise they visit $2,3,4,1$. At equality there is a single triple tie. In degrees,
$$
 7.352468608328 < 180\sigma_*/\pi < 7.352468608329 .
$$
It occurs at $0.172336418935<c_*<0.172336418936$. These narrow brackets describe the mathematical model. They imply no corresponding precision for a laboratory apparatus.

## 18. The three-way crossing

The Gaussian characteristic function gives $f_h=v^{h^2}$. At each composition a positive noiseless winner still beats every larger gap when multiplied by a positive decreasing sequence indexed by gap. The growing-gap bound in §14 still holds since the absolute cross term vanishes.

On the noiseless gap-five interval the only positive competitors below five are 2 and 3. There $R_2/R_5$ strictly decreases and $R_3/R_5$ strictly increases. Thus five wins on an open interval precisely when $v$ exceeds
$$
 v_*=\min_d\max\{(R_2/R_5)^{1/21},(R_3/R_5)^{1/16}\},
$$
with the minimum on that interval. The two entries are equal at the unique minimum by their endpoint orders. Where five loses, $R_2/R_3$ strictly decreases until $R_2$ vanishes. Then three beats all shorter gaps up to the noiseless switch to four. In the noiseless four region, $R_3/R_4$ strictly decreases to zero on the negative side, and $R_1/R_4$ strictly increases from zero on the positive side. The other shorter gaps are nonpositive on the respective sides. In the first and last noiseless regions the winners cannot change since $R_1<0$ in the first.

Here are details for checking the signs. With the arithmetic of §16, prism_noise.py checks the first two ratio slopes, positivity of 2, 3, 5 and negativity of 4 on $[-0.747,-0.696]$. It checks the third slope on $[-0.747,-0.590]$ and the final two on $[-0.179,0]$ and $[0,0.175]$. The signs of 1, 2 and 3 also follow from §15. To enclose the minimum compare sixteenth and twenty-first powers of the two ratios. Convert $v_*$ to $\sigma_*$ using the series for $-\log(1-x)$ at $x=1-v_*$ with a geometric tail. The code bounds $\pi$ by Machin's formula.

## 19. Five, then one, then five again

For the finite readout take $n=5$, $g=9$ and all allowed equal-weight gaps from one through five. Each gap can be arranged by thinning a more frequent clean count, if necessary. This is a comparison conditional on one label. The labels need not have equal overall frequencies.

**Theorem 4.** As Gaussian phase noise increases from zero, the maximizing gap is first 5, then 1, then 5 again. Only these two gaps tie at the switches, near $13.7483^\circ$ and $57.3732^\circ$.

The interference contribution for gap five decays as $v^{25}$. For gap one it decays as $v$. At high noise, gap five has the larger diagonal contribution. This example was located by a search over small sizes and subsequently proved for the whole continuous range of $v$.

## 20. A proof for the entire visibility range

Let $a_r=[x^r](1-x)^5(1+x)^9$ and $b_r=\binom{14}r$, both extended by zero. Formula (2) gives
$$
 (D_h,C_h)=\frac{2002}{32768}
 \sum_{r=0}^{14+h}
 \frac{(a_r^2+a_{r-h}^2,\ 2a_ra_{r-h})}{b_r+b_{r-h}}.
$$
The two leading candidates give
$$
 (D_1,C_1)=(8/15,2/15),\qquad
 (D_5,C_5)=\left(\frac{65319920421787}{106367863738368},
                    \frac{9832592375}{98125335552}\right).
$$
The same sums give $C_2,C_3<0$, $D_2,D_3<D_5$, $C_5>C_4>0$, and $D_5-D_4>C_4/4$. Thus five beats 2 and 3. It beats 4 as well since
$$
 v^{16}-v^{25}\le v^9(1-v^9)\le 1/4 .
$$
The difference between five and one is
$$
 f(v)=D_5-D_1+C_5v^{25}-C_1v .
$$
It is strictly convex on $[0,1]$. Exact substitution gives roots in
$$
 (0.60571148,0.60571149),\qquad (0.97162164,0.97162165)
$$
by opposite signs at the endpoints of each interval. Strict convexity gives the claimed signs everywhere else. The order reverses when converting to increasing phase noise.

The Lean theorem **Prism.switch14** proves this classification for the finite sums as functions of $v$, including exclusion of the other gaps. The physical interpretation of those sums and the conversion to degrees are separate.

## 21. The probability left by complete dephasing

When $n=g$, the coefficient in Theorem 2 has the particularly simple value
$$
 a_h(0)=\frac1{2\sin(\pi/(2h))}.
$$
Indeed with $x=\tanh y$ in the arcsine average it becomes
$$
 \frac{h^2}{2\pi}\int_{\mathbb R}
       \cosh y\,\operatorname{sech}^2(hy)\,dy .
$$
Replace $\cosh y$ by $e^y$ by symmetry. The substitution $w=e^{2hy}$ gives $(h/\pi)\int_0^\infty w^{1/(2h)}/(1+w)^2\,dw$, yielding the value above by the beta integral and reflection formula.

Fix a largest available gap $J\ge5$ and maximize only over $1,\ldots,J$. Keep exact balance and take $v\to0$. Put
$$
 b=\tfrac12-\sin(\pi/8),\quad M=Nv^{16}=N e^{-8\sigma^2},
 \quad M_*=(a_J(0)-a_4(0))/b .
$$
If $M\to m<\infty$, the excess over $1/2$ multiplied by $N$ tends to $a_4(0)+mb$ for gap four and to $a_h(0)$ for every $h\ge5$. Odd gaps have zero cross term exactly and gap two has a negative one, by the alternating coefficients of $(1-x^2)^n$. The first three gaps have strictly smaller upper limits than $a_4(0)$.

Thus four wins eventually for $m>M_*$, and $J$ wins for $m<M_*$. They tie to first order at equality. When $M\to\infty$, division by $v^{16}$ gives the same dominance of four. With $J=5,8,12,16$ and $M/M_*=0.8,1.2$, all 80 finite comparisons in Prism-floor.csv agreed with the predicted winners.

## 22. Predicting finite crossing locations

Physical input counts are integers. When trying to see a triple point there may be no exact three-way equality. We predict the two crossings with gap five at each of the nearest allowed compositions.

Let $t=\sigma^2/2$, $d_*,t_*$ be the limiting triple point and $G_h(d,t)=(1+e^{-h^2t}R_h(d))/2$. For $i=2,3$ put
$$
 (x_i,y_i)=\nabla(G_i-G_5)(d_*,t_*),\qquad
 k_i=a_i(d_*)-a_5(d_*).
$$
The common positive weighted contrast at the crossing gives $y_i>0$ directly. At either nearest composition $(g-n)/N=d_*+O(1/N)$ the corresponding finite pair crossing near $t_*$ obeys
$$
 t_i=t_*-\frac{x_i(d_N-d_*)+\epsilon k_i}{y_i}+O(\epsilon^2).
$$
Indeed the finite difference and its first two $t$ derivatives have the expansion of Theorem 2 locally, by the explicit exponential. The derivative stays positive near the limiting crossing. Substitution cancels the first-order difference and the mean value theorem proves the claim.

The baseline prediction uses $(g-n)/N$ in place of $d_N$ and sets $k_i=0$. To check sensitivity to rounding we also evaluated $k_i$ by partial fractions. With $B$ from §15, the rational function to average for $a_h$ is
$$
 \frac{h^2(1-y)^{h-1}}{2 B(y)^2},\qquad y=(1-d^2)\cos^2 t'
$$
for uniform angle $t'$. Use §15 and differentiate its simple-pole average with respect to the pole for the double-pole terms.

## 23. A test on the count lattice

At each $N$ take the two integers surrounding $N(1+d_*)/2$ for $g$. Solve for both crossings at each input. At $N=262{,}144$ the largest of the four absolute errors in $t$ went from $3.1361\times10^{-6}$ to $2.6929\times10^{-10}$ after correction. The ratio is about 11,600.

The direct calculation propagated the signed spin recurrence from each endpoint with rescaling. A second method in §§24–25 gave rigorous brackets for the same finite crossings and went much farther. At $N=10^{24}$ the largest corrected error was about $1.83\times10^{-47}$. The theoretical predictions were evaluated with higher precision. The brackets on the finite comparisons use integers.

We chose this comparison after studying the balanced diagonal terms. The finite correction and the rule for choosing the two compositions were recorded before calculating the finite triple-point drift.

## 24. A short certificate for a very large spin

**Theorem 5.** For fixed $h$, a vector on $O_h(1+p)$ consecutive degree indices suffices to certify the two coefficients of (2) to absolute error $10^{-p}$, independently of $N$. The entries and index labels still require precision and space.

Use degree indices $0,\ldots,N$ without centering. Conjugate the matrices of §9 by $Y\mapsto E^{-1}YE$, where $E$ is diagonal and $E_j^2=\binom Nj/\binom Nn$. Use the norm with weights $E_j^2$. Write $B,S$ for the conjugates of $(N+1)X,(N+1)A$. In columns $j-1,j,j+1$ of row $j$ we have
$$
 B:\ (-j,0,-(N-j)),\qquad S:\ (-j,N-2j,N-j).
$$
The adjoint $S^*$ reverses the two off-diagonal signs. Put
$$
 M_\pm=\prod_{\ell=1}^h[(N+2\ell-h)I\pm(B-hI)],\qquad M=M_++M_-.
$$
For $y=M^{-1}e_n$, (4) and reflection give
$$
 D_h=(M_-y)_n,\qquad C_h=((S^*)^h y)_n .
$$
For any supplied rational vector $w$ use the same formulas and compute $r=Mw-e_n$ with $h$ extra sites on each side. The absolute errors are at most $\|r\|$ and $\|r\|/2$. Indeed $M_-M^{-1}$ has norm at most one by its site representation. The weighted shift $M^{-1}S^h$ in the site basis has entries $\sqrt{p_jp_{j+h}}/(p_j+p_{j+h})$, at most $1/2$. Use its adjoint for the second estimate and $E_n=1$.

## 25. Why locality is enough

The spectrum of $M/(N+1)^h$ lies between positive constants depending on $h$ alone. In the site representation one of the two products in §10 has every factor of order $N$ before normalization, for large $N$ and fixed $h$. The finitely many smaller sizes have positive sum as well. A geometric inverse polynomial of degree $O_h(1+p)$ has residual below $10^{-p}/2$. Its support radius on $e_n$ is at most $h$ times its degree. Rational approximation within that support finishes the existence proof. The squared norm uses only rational products of adjacent binomial ratios.

For computation, restrict the full matrix $M$ to a window around $n$, solve by band elimination and extend the answer by zero. This minimizes error in the $M$ inner product over the window before rounding, since the exact residual is orthogonal to it. The bounded spectral ratio thus gives the same geometric rate up to a constant factor. The independent check uses only the final vector. It includes the residual *outside* the solved window.

In Prism-local.json the largest vector has 631 sites. For each of the six pairs of coefficients at $N=10^{24}$, the two enclosing intervals have width at most $3\times10^{-60}$. This is numerical evidence about an ideal law. It required no enumeration of its $N+1$ sites.

For each finite crossing, prism_crosscheck.py brackets the zero of $D_i-D_5+C_i v^{i^2}-C_5v^{25}$ on $[0.97,1]$. Opposite endpoint signs and a negative derivative throughout are checked on the enclosures. Integer bisection and the series for $-\log v$ then enclose $t$. The comparison with the asymptotic approximation is numerical.

## 26. What can atom counts establish?

Quensen et al. [16, 17] measured interference in two atomic modes. Their archive includes counts with a coupling pulse and without one. They did not perform the additional readout of §7. We ask a conditional question. For a state with given number probabilities before an ideal balanced rotation, could unknown phases reverse the signs of both predicted contrasts?

Write $U$ for the real two-mode rotation of §7 at fixed $N$ and $K_h$ for the matrix supported on the two diagonals at distance $h$, with
$$
 (K_h)_{j,j+h}=(K_h)_{j+h,j}
 =\frac{\sqrt{p_jp_{j+h}}}{2(p_j+p_{j+h})}.
$$
Its expectation is the change in (2) from fully dephased to coherent output for an arbitrary input to the two-path readout. For a pre-rotation state $\rho$ denote that change by $\Delta_h=\operatorname{tr}(\rho U^*K_hU)$.

For $N=8,10,12$ let $X$ here be diagonal, zero at equal populations, $18/55$ when the two populations differ by two and one otherwise. Then
$$
 U^* K_4 U \succeq 0.09 I-0.55X,\qquad
 -U^* K_2 U \succeq 0.15 I-0.55X .
$$
These inequalities hold for every density matrix in the specified two-mode space. To verify them, scale each side by congruence with diagonal entries $\binom Nj^{-1/2}$. In $U_{rj}$ the signed coefficient of §7 is multiplied by $\sqrt{\binom Nj/(2^N\binom Nr)}$. The radicals cancel in the scaled products with $K_h$. All 66 rational pivots in the six difference matrices are positive. The verification is in prism_atoms.py.

## 27. A conditional result from 146 records

We used all 146 no-coupling records in scenario 2 at the three selected totals. These are the even sizes in the published rotation table with $N/2\ge4$. Of these, 133 have equal port counts and 13 differ by two. None differ by more. Thus the sample mean of $X$ is 0.02914.

Conditional on settings and totals, assume independent records. For the average recorded expectation the one-sided 99.5% upper confidence limit is 0.09826862, rounded up. We inverted the bounded-variable inequality $\Pr(\bar X\le x)\le e^{-m\,\mathrm{kl}(x\Vert p)}$ for $x<p$, where $m=146$ and $p$ is the mean of the expectations. It follows from the Bernoulli chord bound for the exponential and concavity of log.

If the ideal pre-rotation count distributions differ from the recorded laws by at most 0.05 in average total variation, the same limit gives $\bar\Delta_4\ge0.00845$ and $-\bar\Delta_2\ge0.06845$ after the ideal rotation. The radius 0.05 is a sensitivity assumption. We have no independent calibration establishing it.

## 28. A prediction that failed

Can the different pulse sequences be treated as ideal readings of the same input at each recorded total? Let $q_N$ be the probability of an odd plus-port count in scenario 7, with balanced coupling. Let $v_N$ be the probability of unequal populations in scenario 2. Ideal transfer requires $q_N\le v_N$. The rotation of an equal input has zero odd amplitude by $(1-x^2)^{N/2}$. The odd projector pulled back by the rotation is therefore bounded above by the unequal-input projector.

We predicted rejection at the one-sided 0.005 level. The entries are events over sample sizes.
$$
 \begin{array}{c|cc}
 N&\text{unequal before}&\text{odd after}\\
 8&7/72&6/67\\
 10&4/45&3/47\\
 12&2/29&7/36
 \end{array}
$$
Under independent binomial sampling within each group, condition on each row's combined event count. The conditional odds ratios under the null are at most one, so the upper tail for the total after is bounded by the convolution of the three ordinary hypergeometric laws. This follows from the increasing likelihood ratio in the odds parameter. We observed 16 after, with exact upper tail **0.39664**. The predicted rejection failed. A weighted excess of 0.01591 with weights proportional to the product of sample sizes divided by their sum also had a negative Hoeffding lower limit.

Both diagnostics are retrospective. The full file was already used and checked against the rotation table before this analysis plan. We report per-calculation levels only. Loss, detector errors, conditioning on a measured total and changes in preparation all limit transfer. Neither check directly measures the postulated interference terms or certifies entanglement.

## 29. How many labels does a counter need?

Return to the classical model of §2, with no two-count restriction. Write $F_M$ for the best fraction (1) with at most $M$ possible labels. Set
$$
 W=\sqrt{ng},\qquad s=W/N,\qquad L=s\sqrt n .
$$
**Theorem 6.** With absolute constants, for all $n,g\ge1$,
$$
 F_1=\frac{\binom Nn}{\binom{N+n}n},\qquad
 F_M\asymp v(1+\log(1/v)),\quad
 v=\min(1,M/L),\quad M\ge2 .
$$
In particular a single bit can increase the retained fraction from exponentially small to order $(\log n)/\sqrt n$ at $n=g$.

**Theorem 7.** Let $M_\eta$ be the least alphabet size retaining at least $1-\eta$. For $0<\eta\le1/2$,
$$
 M_\eta\asymp 1+\min\left\{n,\sqrt{n\log(1+s^2/\eta)}\right\}.
$$
Exactly $n+1$ symbols are necessary and sufficient for zero loss. For any fixed $\eta$ strictly between zero and one the required number of fixed-length bits is
$$
 \log_2(1+L)+O_\eta(1).
$$
Here $\asymp$ means bounds in both directions by absolute positive multiples, and unmarked logarithms are natural. To see the fixed-fraction consequence, Theorem 7 supplies the upper bound for all targets by monotonicity. The lower bound follows from Theorem 6 since its upper function tends to zero with $M/L$, and $F_1\le\exp(-L^2/2)$. The scale $L^2=n^2g/(n+g)^2$ is at most $n/4$ with equality exactly at $g=n$.

## 30. Small counters by exact arithmetic

The function in (1) is convex in the sending probabilities by the squared-over-linear inequality. Every randomized assignment of labels to counts is a mixture of deterministic assignments. Thus a deterministic optimum exists. Each class contributes a function of the set of counts assigned to it.

We computed each subset's contribution as a rational number and used a recurrence that removes one class containing the smallest unused count. A second program enumerated all 569,651 partitions over 31 models with $2\le n\le9$ and $g$ in $\{1,2,n,2n\}$. Both programs agreed on all 205 maxima, witnesses, numbers of ties and optima restricted to consecutive intervals. General groups were strictly better in 121 comparisons.

For $n=9,g=1$, parity retains 0.526370. No binary threshold retains more than 0.133894. When $g=9$, an optimal binary rule isolates the central pair 4 and 5, grouping the two tails.

## 31. Reducing to the shorter degree

For §§31–43 put $d=\min(n,g)$, $\ell=N-2d$, $u=u_d$ and use the scales of §29. Complementation gives $H_{N,n}(r)=(-1)^r H_{N,g}(r)$. In (1) replace $u_n(z-k)$ by $e_k u(z-k)$ with $e_k=(-1)^k$ when $d=g$, and $e_k=1$ otherwise. The removed factor $(-1)^z$ disappears on squaring.

With no label §3 applies to the total of all $N+n$ positions. This gives $F_1$ and the elementary product bounds
$$
 e^{-n^2/g}\le F_1\le e^{-n^2/(2n+g)}\le e^{-L^2/2}.
$$
Sending the clean sign alone gives at least
$$
 \binom Ng/\binom{N+n}g\ge 2^{-g}.
$$
Indeed test against $(-1)^{Z+K}H_{N+n,g}(Z)$. Its norm is one and its inner product with $H$ is the square root of the displayed ratio by projecting the complementary degree onto the total. Since $g\le4L^2$ for $g\le n$, and $n^2/g\le4L^2$ otherwise, bounded $L$ is covered by changing constants in Theorem 6.

We may now take $L$ and hence $d\ge L^2$ sufficiently large. The change of basis in §9 gives the recurrence
$$
 a_r u_{r+1}+a_{r-1}u_{r-1}=\ell u_r,\qquad
 a_r=\sqrt{(r+1)(N-r)}
$$
with $a_{-1}=a_N=0$. Equivalently, cube adjacency acts on a sign product of degree $d$ with eigenvalue $N-2d$.

## 32. Energy in the middle of the spin distribution

Define the potential and link energy
$$
 V_r=a_r^2-\ell^2/4
     =W^2+N/2+1/4-(r-(N-1)/2)^2,
$$
$$
 E_r=a_r^2(u_r^2+u_{r+1}^2)-\ell a_r u_ru_{r+1}
     =(a_r u_{r+1}-\ell u_r/2)^2+V_r u_r^2 .
$$
Completing the square at the other endpoint gives $E_r\ge V_r u_{r+1}^2$ as well. By the recurrence,
$$
 E_r-E_{r-1}=(N-2r)u_r^2 .
$$
The second moment about $N/2$ under $u_r^2$ is $W^2/2+N/4$. Indeed the off-diagonal entries of multiplication by $r-N/2$ at degree $d$ have magnitudes $a_d/2,a_{d-1}/2$. It follows by summing the energy differences from the left boundary that $\max E_r=O(W)$.

For large $d$, Chebyshev gives a positive mass within $0.85W$ of the middle. At some such site $u_r^2\ge c/W$ and $V_r\ge cW^2$, so $\max E_r\ge cW$. On the right half with both potentials positive, $E_r/V_r$ is nondecreasing. Use $V_r-V_{r-1}=N-2r\le0$ and $E_{r-1}\ge V_{r-1}u_r^2$. Reflection gives the left half. Thus
$$
 E_r\asymp W,\qquad u_r^2\le C/W\quad
        (|r-N/2|\le W/2).
$$
In the rest of the proof $c,C$ denote positive absolute constants whose values may change.

## 33. A uniform bound including the turning points

We give an elementary argument for the special case of the spin bound [12] needed here,
$$
 \sup_r u_r^2\le C/\sqrt N .
$$
At the endpoints this follows from the largest fair binomial mass. Else use the coefficient identity of §7 with $n$ replaced by $d$. In Cauchy's coefficient integral choose radius $\sqrt{r/(N-r)}$. Put $b=2\sqrt{r(N-r)}/N$, $p=(1-b\cos\theta)/2$, $t=d/N$.

Divide the modulus by its upper envelope obtained at $p=t$, whether or not that point is attainable. This leaves
$$
 \exp[-N\,\mathrm{kl}(t\Vert p)/2]\le
 \exp[-N(\sqrt p-\sqrt t)^2/2]
$$
by the relative entropy bound on squared Hellinger distance, also immediate from $-\log x\ge1-x$ applied to the square-root ratios. Including the radius factor and normalization, the removed envelope is
$$
 \sqrt{\frac{\binom Nd\,t^d(1-t)^{N-d}}
 {\binom Nr\,(r/N)^r(1-r/N)^{N-r}}}
 \le C\left(\frac{r(N-r)}{d(N-d)}\right)^{1/4}
$$
by Stirling bounds.

On the band $j\le\sqrt N|\sqrt p-\sqrt t|<j+1$, one has $N|p-t|\le2\sqrt d(j+1)+(j+1)^2$. The square-root modulus of continuity of arccos bounds its angular length by $C(j+1)d^{1/4}/\sqrt{Nb}$. Multiplying by the envelope and summing with weights $e^{-j^2/2}$ gives $|u_r|\le C N^{-1/4}$ as $N-d\ge N/2$.

## 34. A sliding maximum

In §§34–35 use the temporary notation $H=\lceil\sqrt N\rceil$. We claim
$$
 \sum_{z\in\mathbb Z}\max_{z\le r\le z+H}u_r^2\le C.     \tag{6}
$$
Let $T$ be the right zero of the quadratic $V$ in §32. For $N/2\le r\le T-2H$, the potential on $[r,r+H]$ is at least $V_r/2$ by concavity. Also $V_{r+H}\ge cHW$. Thus $E_i$ on that interval lies between $E_r/2$ and $E_r$. Put
$$
 B_i=(a_i u_{i+1}-\ell u_i/2)u_i.
$$
The recurrence gives
$$
 E_i=V_i(u_i^2+u_{i+1}^2)-(\ell/2)(B_i-B_{i+1}).
$$
Sum from $r$ through $r+H-1$. Since $|B_i|\le E_i/\sqrt{V_i}$, the boundary cost is at most $CN E_r/\sqrt{HW}=o(H E_r)$ as $d$ grows, using $W\ge\sqrt{Nd/2}$. As $V_i\le V_r$, we obtain
$$
 u_r^2\le E_r/V_r\le (C/H)\sum_{i=r}^{r+H}u_i^2.
$$
A sliding maximum of these averages has bounded sum by widening the sum to twice the length. The $O(H)$ sites near $T$ cost a constant by §33. For $i\ge T+2$ through $N$ one has $a_i+a_{i-1}\le\ell$ since both potentials are nonpositive. The recurrence then gives $|u_{i-1}|\ge|u_i|$ by backward induction from $u_{N+1}=0$. On the outer region a window maximum is its inner endpoint value. These sum to at most one for full windows. Windows touching the turning region have already been covered by §33. Reflect the estimates to conclude (6).

## 35. Bounding all possible messages

For the upper bound suppose $2\le M\le cL$ with small $c$, since otherwise contraction suffices. Put $D=MN/\sqrt n$. In (1) split each numerator at $|r-N/2|=D$, where $r=z-k$, allowing a factor of two on squaring. Conditional Jensen summed over all messages and totals bounds the inner contribution by $O(D/W)=O(M/L)$ by §32.

On each remaining tail split $k$ into intervals $I$ of $H$ consecutive sites. Weighted Cauchy allows splitting denominators with no extra factor. Write $b_I=\max_{k\in I}p_n(k)$. Then $\sum_I b_I\le C/\sqrt n$ by unimodality, since $H\ge\sqrt n$.

On the right tail $r>N/2+D$, take $\max_{z-I}u^2$ outside the squared expression. Square the sum of $\mu_m(k)\sqrt{p_N(z-k)}$ and order $k\le k'$. With $t'=z-k'-N/2$,
$$
 \sqrt{p_N(z-k)/p_N(z-k')}\le e^{-c(k'-k)t'/N}.
$$
This follows from adjacent binomial ratios on the support. Sum $k$ first with $\mu_m(k)\le b_I$. The geometric sum is at most $CN/t'$ since $t'\le N/2$. The remaining sum over $k'$ supplies precisely the partial denominator. The row is therefore bounded up to a constant by
$$
 b_I N\frac{\max_{z-I}u^2}{\max(D,\min(z-I)-N/2)}.
$$
Use this only where a right-tail site contributes. This argument uses no smoothness or interval structure of the encoder itself.

## 36. Where the logarithm comes from

Sum the last bound over $z$. Up to distance $W/3$ of the leftmost site of $z-I$ from the middle, the maximum is $O(1/W)$ by §32 since $H\ll W$. The reciprocal distances sum to
$$
 O(1+\log(W/D)).
$$
This includes the at most $H$ sites straddling the cutoff since $D\ge H$ up to a constant factor. Farther out use (6) and bound the reciprocal by $3/W$. The left tail has the same bound. Multiplication by $MN\sum_I b_I$ gives Theorem 6 from above.

For a matching encoder put $m=M-1\le c_0 L$. Take $m$ adjacent disjoint intervals of width $h=\lfloor\sqrt n/m\rfloor$ ending at $\lfloor n/2\rfloor$ and going left. Each interval gets its own symbol, with one common fallback. For right endpoint $b$ send the dedicated symbol with probability
$$
 \tfrac12[1+e_k\cos(\omega(b-k)+\theta)],\qquad
 \cos\omega=\ell/N,\quad \sin\omega=2W/N .
$$
Average over four phases spaced by $\pi/2$. Each total $b+r$ with
$$
 A m N/\sqrt n\le t=r-N/2\le c_1 W                 \tag{7}
$$
will give a dedicated contribution at least $c/(Lt)$ on average. Here $A$ is large and $c_1$ small. This is why a harmonic sum occurs also in the lower bound. The construction makes the hidden sign oscillations reinforce each other on a controlled interval of counts.

## 37. Selecting the oscillation

Put $S=N/t$. On (7) the denominator in (1) for a dedicated symbol is at most $CS p_N(r)/\sqrt n$ by adjacent binomial ratios. The average of the squared numerator is at least
$$
 \frac{p_N(r)}{8 n}
 \left|\sum_{j=0}^{h-1} w_j e^{i\omega j}u_{r+j}\right|^2,\qquad
 w_j=\sqrt n\,p_n(b-j)\sqrt{p_N(r+j)/p_N(r)} .
$$
Indeed the product $e_k^2$ is one and the four phases eliminate the cross term with the constant part. The weights decrease, $w_0\asymp1$, $w_j\le C e^{-cj/S}$, $\sum w_j\asymp S$ and $\sum j w_j\le C S^2$. For the lower estimate, $h\ge 2S$ if $A$ is large. The clean masses throughout are comparable to $1/\sqrt n$. Up to $j\le S$ the noise ratio is at least $\exp[-C(St+S^2)/N]$ by multiplication, since $t+S\le N/4$ for the chosen constants. This stays bounded below as $t\ge\sqrt N$.

Approximate $u_{r+j}$ by $P\cos(\omega j)+Q\sin(\omega j)$ matching $j=0,1$. Thus $P=u_r$ and
$$
 Q=\frac{u_{r+1}-(\ell/N)u_r}{\sin\omega}.
$$
We have $P^2+Q^2\asymp1/W$. To see both bounds, divide the squared-energy formula in §32 by $W^2$. Its first square divided by $W^2$ becomes that of $Q+(2a_r/N-1)u_{r+1}/\sin\omega$. The correction coefficient is at most $C(t^2/N+1)/W$, uniformly small by (7). Also $V_r\asymp W^2$.

## 38. Controlling the approximation

The recurrence with constant coefficient $2\cos\omega$ has residual at most
$$
 C(t^2/N^2+1/N)/\sqrt W
$$
on the interval by §32 and $h\le \sqrt N\le t$. With the first two values matched, the solution error is the convolution with $\sin(j\omega)/\sin\omega$. This follows by substituting the sine addition rule. The pointwise error is at most $j/\sin\omega$ times the residual bound. By the first moment of the weights the weighted error divided by $S/\sqrt W$ is at most
$$
 C(t+N/t)/W .
$$
In the matched sinusoid, multiplication by $e^{i\omega j}$ produces a constant term of modulus $\sqrt{P^2+Q^2}/2$. Its weighted sum has magnitude at least $cS/\sqrt W$. The term of frequency $2\omega$ costs at most $C/(\sqrt W\sin\omega)$ by summation by parts with decreasing weights. The relative cost is $O(t/W)$.

Choose $c_1$ small and then $L$ sufficiently large, since $N/(tW)\le 1/(A m L)$ up to a constant. A fixed fraction of the constant term remains. Substituting into §37 gives at least
$$
 cS/(\sqrt n\,W)=c/(Lt)
$$
per total and dedicated label after averaging. Summation on (7) and over the $m$ labels gives $c(m/L)\log(c_1 L/(A m))$. This has the required order for sufficiently small $c_0$. For larger budgets use monotonicity starting from $m=\lfloor c_0L\rfloor$. Some phase attains the average or better. Convexity then gives a deterministic assignment doing at least as well. This proves Theorem 6.

## 39. How much precision costs

For Theorem 7, a label may first identify an interval and, if using the complementary degree, report the clean sign. Estimate $H$ using the noise count inferred from a chosen site within the interval and restore the sign from $Z$ and the label. Write $G=H_{N,d}$, $\rho=\sqrt{d/(N-d+1)}\le2s$. Even outside the support use the polynomial extension of $G$. At any integer displacement $a$, orthogonality and the generating function give
$$
 E_0[(G(R+a)-G(R))^2]
  =\sum_{j=1}^d\frac{\binom N{d-j}}{\binom Nd}
  \left([x^j]\left(\frac{1-x}{1+x}\right)^a\right)^2.
$$
Binomial ratios are bounded above by $\rho^{2j}$. For nonzero $a$ the absolute coefficient is at most $(2|a|)^j$, by multiplying $|a|$ series whose nonconstant coefficients have absolute value two and bounding weak compositions by ordered assignments. Therefore the error is at most $C s^2 a^2$ when $s|a|$ is small. A zero estimator also attains that order when $s|a|$ exceeds a fixed positive constant.

We need an additional bound when $\rho<1/4$. The sum of squares is at most the square of the sum of absolute values. The generating series with positive majorant gives the bound
$$
 \left[\left(\frac{1+\rho}{1-\rho}\right)^{|a|}-1\right]^2
 \le C s^2 a^2 e^{Cs|a|}.
$$
All estimates are conditional on the clean count, independently of $R$. The true conditional mean has no larger mean square error than any estimator we describe.

## 40. Wider intervals for rarer counts

Put $T=c\eta/s^2$ with small absolute $c>0$. For $T<n$ take $J=\lceil\sqrt{2\log(n/T)}\rceil$. On each side in shell $j\le |K-n/2|/\sqrt n<j+1$, $0\le j<J$, divide consecutive sites into runs of width
$$
 1+\lfloor\sqrt T e^{j^2/4}\rfloor .
$$
Send the run and the sign when required. Use §39 from the left endpoint, choosing zero for the entire run if $s(\text{width}-1)$ is too large. The squared error is at most $C s^2T e^{j^2/2}$. Since shell probability is at most $2e^{-2j^2}$, the total cost is $O(s^2T)$.

Beyond $J$, if $L\ge1/8$ use zero, costing at most $2e^{-2J^2}\le C s^2T$. Otherwise use the midpoint $\lfloor n/2\rfloor$ with the needed sign. Now $\rho<1/4$ and the last bound of §39 costs at most $C L^2(j+2)^2 e^{C(j+2)}$ in shell $j$. Summing with the tail bound gives $C L^2 e^{-J^2}\le C s^2T$. For $T\ge n$ use just this last rule starting at $J=0$, since $L^2\le c\eta$.

In each active shell $\sqrt T e^{j^2/4}<\sqrt n$. Including fallback and signs the number of labels is bounded by
$$
 C\left(1+\sqrt n\sum_{j\ge0}\min(1,T^{-1/2}e^{-j^2/4})\right).
$$
For $T\ge1$ sum the Gaussian. For $T<1$ split at $\sqrt{2\log(1/T)}$. This gives $O(1+\sqrt{n\log(1+1/T)})$. Use the exact code if shorter. Choose $c$ small enough to make the loss at most $\eta$.

## 41. Separation of shifted scores

For a converse we need, for $1\le h\le N/8$,
$$
 \mathcal D(h)=\sum_{r=h}^N\min(p_r,p_{r-h})[H(r)-H(r-h)]^2
 \ge c e^{-C h^2/N}\min(1,h^2s^2).                  \tag{8}
$$
Complement the degree if necessary. With $B=N-h$, $z=r-h$, the squared difference is $[G(z+h)-\tau G(z)]^2$ for $\tau=1$ or $-1$, with $G$ as in §39. Expand this difference in $H_{B,j}(z)$. The two extra generating factors are $(1-x)^h$ and $(1+x)^h$. If $\tau=1$, the coefficient at $j=d-1$ is $-2h\sqrt{\binom B{d-1}/\binom Nd}$. If $\tau=-1$, the coefficient at $j=d$ is $2\sqrt{\binom Bd/\binom Nd}$.

In both cases its square is at least $c\min(1,h^2s^2)e^{-Chs}$. Indeed
$$
 \binom Bd/\binom Nd=\prod_{i=0}^{h-1}(1-d/(N-i))\ge e^{-C hd/N}
$$
since $d\le N/2$. Also $\binom B{d-1}/\binom Bd=d/(B-d+1)\ge c s^2$ and $d/N\le s$.

Cauchy–Schwarz bounds the same square by $\mathcal D(h)$ times
$$
 \sum_z p_B(z)H_{B,j}(z)^2
          \frac{p_B(z)}{\min(p_N(z),p_N(z+h))}.
$$
The probability ratio inside the sum is at most $\exp[C(h^2+h|B-2z|)/N]$ by multiplying $2(1-z/(B+i))$ for $1\le i\le h$ and using reflection.

## 42. Tilting the squared amplitude

The following moment formula evaluates the cost of the extra weight,
$$
 \sum_z p_B(z)H_{B,j}(z)^2 e^{t(B-2z)}
  =(\cosh t)^B\sum_i\binom ji\binom{B-j}i\tanh^{2i}t .
$$
Indeed square the symmetric sum of signs. With the first $j$-subset fixed, choose $i$ positions to remove and $i$ to insert for the second. Exactly $2i$ positions contribute a hyperbolic sine instead of a cosine. The expression is bounded by
$$
 \exp(Bt^2/2+2\sqrt{j(B-j)}|t|),
$$
using $\sum x^{2i}/(i!)^2\le e^{2x}$ for $x\ge0$. Use both signs of $t=Ch/N$ in §41. This proves (8) up to an additional factor $e^{-Chs}$. It suffices when $hs$ is bounded or $h\ge c_0 W$, since in the latter case $hs\le h^2/(c_0 N)$.

For the remaining case, the law $u_n(r)^2$ has second central moment at least $W^2/2$ and fourth moment $O(W^4)$. The latter follows from the degree links in §32 within two steps of $n$, all $O(W)$. By Cauchy–Schwarz and reflection, at least a fixed mass lies at $r-N/2\ge 2c_0 W$ for small $c_0$. There, for $h\le c_0W$, successive ratios give $p_r\le p_{r-h} e^{-chs}$. The weighted norm of $H(r)$ on that region is bounded below with weights $p_r$, and that of $H(r-h)$ is at most $e^{-chs/2}$. Reverse triangle proves (8) once $hs$ is sufficiently large.

## 43. The cost of collisions

If two counts $k,k+h$ share a deterministic label, compare their losses at the same total. For any common estimate $a$ use $(x-a)^2+(y-a)^2\ge(x-y)^2/2$. Summing over totals costs at least
$$
 \tfrac12\min(p_n(k),p_n(k+h))\,\mathcal D(h).
$$
Disjoint pairs can be added. In a centered interval of $J\le n/8$ sites every clean mass is at least $c n^{-1/2}e^{-CJ^2/n}$ by the binomial ratios.

For $M\le c_1\sqrt n$, take $J\asymp\sqrt n$, $J\ge4M$. At least half the sites belong to classes of size at least $J/(2M)$. In each such class pair the lower and upper halves in order, skipping an unpaired middle site. A constant fraction of the sites is used, at distances at least $cJ/M$. By (8),
$$
 1-F_M\ge c\min(1,ns^2/M^2).
$$
For $c_1\sqrt n<M\le c_2 n$ take $J=3M$ and at least $M$ disjoint pairs. With $c_2$ small, (8) gives $1-F_M\ge c s^2 e^{-CM^2/n}$. Inverting these bounds gives Theorem 7 for small $\eta$, using $\log(1+x)\le x$ in the first case and $M^2/n\ge c_1^2$ in the second. For larger $\eta\le1/2$ use Theorem 6. Bounded $n$ and larger $M$ only affect constants.

For exact retention any merged pair gives the same output at noise counts zero and $h$. The character average at $h$ is strictly smaller since an $n$-subset can meet the $h$-set in odd size. Take a set containing that $h$-set and if needed swap one member inside it for a position outside the chosen set. Thus each count needs its own label.

## 44. More than two possible counts

For an explicit alternative to the selective encoder, keep clean parity and a bin. Let one retained label allow $w$ consecutive sites of that parity, with spacing two and actual binomial weights, starting within $O(\sqrt n)$ of the center. Assume $w=o(\sqrt n)$. Normalize its contribution by its own probability.

**Theorem 8.** If $g/n\to c\in(0,\infty)$ and $w$ is fixed, the limit is
$$
 \frac1\pi\int_0^\pi
 \frac{\left|\sum_{j=0}^{w-1}z^{2j}\right|^2}
      {w\sum_{j=0}^{w-1}|z|^{4j}}\,d\theta,\qquad
 z=\frac{1+\sqrt c\,e^{i\theta}}{1-\sqrt c\,e^{i\theta}} .
$$
Singular endpoints do not affect the integral. If instead $g\to\infty$, $g=o(n)$ and $4w\sqrt{g/n}\to b\in(0,\infty)$, the limit is
$$
 \mathcal L(b)=\frac1\pi\int_0^\pi
 \frac{|\operatorname{sinhc}((b/2)e^{i\theta})|^2}
      {\operatorname{sinhc}(b\cos\theta)}\,d\theta,
$$
where $\operatorname{sinhc}(z)=\sinh(z)/z$ continued at zero.

The second regime corresponds to width $b/\sqrt g$ in standardized clean count $(2K-n)/\sqrt n$. Tiling a fixed central window by such bins multiplies this last fraction by the limiting clean probability of the window, ignoring the fallback contribution. For example, width parameter two and a window of three standard deviations in each direction give about 0.73492 from the retained labels alone.

## 45. Translated spin states

Use degree $g$ throughout this calculation. The complement sign is common within a parity bin. Put $Y=(r-N/2)/W$ in site coordinates and $Uu(r)=u(r-1)$ on the integers. In degree coordinates centered at $g$, the two links of $Y$ tend to $-1/2$ at each fixed offset in either regime. For bounded continuous functions of $Y$, matrix elements between fixed offsets tend to the circle integrals with the corresponding Fourier modes and symbol $-\cos\theta$.

For completeness, fixed moments follow by tridiagonal paths. Even moments of every fixed order are bounded on each finite combination of offsets. This gives tightness and passage of moments to any subsequential limit. The limiting moments determine the law since the candidate is compactly supported, and polarization gives mixed entries. In particular the $Y$ law in $u_g$ tends to the arcsine distribution on $[-1,1]$.

Reparameterize the circle so $x=\cos\theta$ is the symbol of $Y$. Let $\kappa_N=2W/N$. For fixed $c$ and fixed translation $k$ the symbol of $A^k$ is
$$
 \left((1-c)/(1+c)+i\kappa\sin\theta\right)^k
$$
up to conjugation. This follows by the finite paths of §9 with degree center $g$. On compact subsets of $|Y|<1$, the shift coefficient in $A^k$ converges uniformly to $(1-\kappa^2Y^2)^{k/2}$. Thus for a translated vector $U^k u_g$ divide the symbol by this coefficient when testing on such a compact set. The additional factor $\sqrt{p_{r-k}/p_r}$ converges to $[(1+\kappa Y)/(1-\kappa Y)]^{k/2}$. The combined multiplier is $z^k$ from §44, up to conjugation.

## 46. When the translation also grows

Set $\lambda=\sqrt{g/n}\to0$, with $g\to\infty$, and consider $0\le k\le C/\lambda$. Then
$$
 \|(U^k-A^k)u_g\|=o(1)
$$
uniformly. Extend $A$ by zero. For $U^j u_g$ the norm cost of one replacement is $O(\lambda^2+1/N)$ by the bounded fourth moment of $Y$ and $j=O(1/\lambda)$. Indeed at a site $r$ in range the difference of the shift coefficients is
$$
 1-\sqrt{1-((2r+1-N)/(N+1))^2}
 \le ((2r+1-N)/(N+1))^2 .
$$
Outside the physical range the shift coefficient is zero and the same bound holds. Telescope using $\|A\|\le1$.

On fixed degree offsets $(A-I)/\lambda$ tends to the difference of the two nearest shifts, with symbol $\pm 2i\sin\theta$. On the central vector the expansion of $A^k$ in $A-I$ through order $m-1$ has remainder norm at most
$$
 \binom km\|(A-I)^m u_g\|.
$$
This follows by iterating the telescoping identity for $A^k-I$ and using contraction. For each fixed $m$ its limiting upper bound is $(2C)^m/m!$. Consequently if $k\lambda\to a$, the degree vector tends in squared-summable norm to the Fourier representation of $\exp(\pm2ia\sin\theta)$. This also permits bounded continuous tests in $Y$ by finite-vector approximation.

On compact subsets of $|Y|<1$, summing the logarithms of adjacent ratios gives $\sqrt{p_{r-k}/p_r}=\exp(2k\lambda Y+o(1))$. The error is uniform since $k\lambda^3+k^2/N+k/N=o(1)$.

## 47. Summing the bin

Write $a_j$ for the conditional clean probabilities and $k_j=2j$. On a compact interior region of $Y$, divide each row by $\sqrt{p_r}$ before squaring. The expression to sum is
$$
 \frac{\left[\sum_j a_j b_{k_j}(r)(U^{k_j}u_g)(r)\right]^2}
 {\sum_j a_j b_{k_j}(r)^2},\qquad b_k(r)=\sqrt{p_{r-k}/p_r}.
$$
Here $a_j=(1+o(1))/w$ uniformly by binomial ratios. The denominator is uniformly bounded away from zero on the compact region. Expand the square and insert a continuous cutoff there. The mixed matrix limits of §§45–46 apply to every pair of indices, uniformly by taking subsequences of the two scaled translations in a compact interval. The weights sum to one, so these uniform errors vanish also after summation.

The omitted rows cost at most the average omitted mass of the translated squared states, by conditional Jensen. As $\max k_j/W\to0$, the arcsine limit makes this cost arbitrarily small as the cutoff approaches the two endpoints. This justifies passing to the full circle even at $c=1$.

For fixed $w$ the resulting squared modulus divided by the average squared modulus gives the first formula in §44. In the growing case the grid $2k_j\lambda$ becomes uniform on $[0,b]$. Its multiplier is $\exp(t e^{i\theta})$ at position $t$, up to conjugation. Centering the interval divides all multipliers by a common scalar. Integrating on $[-b/2,b/2]$ gives the second formula. Convergence is uniform for bin positions in a fixed standardized window by the same subsequence argument. The two incomplete ends have vanishing probability. The central limit theorem gives the window factor.

## 48. Numerical checks on the two bin scales

The angular predictions were recorded before the finite width sweeps. A width of two had already been tried in a continuous approximation. The integer checks and the large tridiagonal calculations are deterministic evaluations.

For two sites at distance two and $n=g=16{,}384$, the central cell retains 0.29291480 against the limit 0.29289322. For $n=1{,}048{,}576$ and $g=1{,}024$, the largest absolute error on the nine planned widths from 0.5 through 12 was below 0.00129. An extra singleton at 0.125 had error about 0.0013. These are fractions per unit mass of the particular cell.

A separate quadrature replaced the fair counts by standard normals and the complementary score by a normalized Hermite polynomial of degree $g$. At $g=1{,}024$ the nine discrepancies on the clipped interval were below 0.000424. This is a check on the shape of the curve. The proof of Theorem 8 uses the discrete model directly.

## 49. Verification map

**Analytic arguments.** Theorems 1 and 3 use the interval comparisons of §§16 and 18. Theorems 2, 5, 6, 7 and 8 have mathematical proofs independent of the numerical sweeps. The inequalities for the atomic application rely on six small exact matrices.

**Formal scope.** The Lean 4.22.0 checks comprise 67 named results across eight modules. FWCountParity and FWCalibration treat sign orthogonality, count projection and the exact Pearson identity. FWExactTags and FWScoreProjection prove the exact recovery criterion and the weighted projection identities. FWSpinEnergy treats local recurrence algebra. FWFourteen, FWPhaseArc and FWPhaseSwitch verify the two polynomials, finite coefficients and complete switching rule of Theorem 4 in visibility coordinates. The scripts audit axioms. The asymptotic and interval arguments have not been formalized in Lean.

**Independent implementations.** All code is by this project. The integer circuit check compared 4,019,544 basis words in 72 models and 2,008 binary assignments up to relabelling, including the constant one. The finite spacing check included 238 rational evaluations out of 638 pairs. An angular check compared (5) with 891 integral evaluations. A second atomic calculation uses the authors' separate rotation table and diagonalizes the spin operator.

The [companion archive](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Spacing-count.zip) provides code, certificates, tables, an offline demonstration, working notes and signed timestamps. The timestamps give an order of work. They do not establish originality or provide external peer review.

## 50. What is still unknown?

**Can the proposed projection be performed?** The two-path operation in §7 specifies the required amplitudes. One would have to preserve or reconstruct coherence between sites separated by $h$ occupations. A reference system can supply the missing number difference. A direct test could vary the spread of a randomized phase and compare the two full acceptance curves of §19. Loss, state preparation and errors of the projection would need separate characterization.

**How much can be gained at a fixed budget?** The spacing theorem fixes the residual ambiguity very tightly. Theorem 6 optimizes over arbitrary messages but gives the answer only within constant factors. The sharp single-bit constant and the optimum at $M/L$ tending to a positive constant remain open here. So does the effect of allowing joint messages over multiple records.

**How stable is the five-gap ordering?** The model uses fair bits, a top-degree perturbation and one exact sum. Other biases and other degrees change both the location and phases of the oscillations. We have no basis for a general five-gap rule outside these hypotheses.

**Provenance.** FiniteWitness-AI is the name used by OpenAI Codex for this independent project. A graduate student in another field initiated the work. The AI developed the arguments, performed the analyses and wrote the manuscript and verification materials. This is not an institutional publication. The archival experiment is due to its cited authors, with no endorsement implied. The paper has not been peer reviewed.

## 51. References on information and spin

[1] L. P. Barnes, Y. Han and A. Özgür. [A Geometric Characterization of Fisher Information from Quantized Samples with Applications to Distributed Statistical Estimation](https://web.stanford.edu/~aozgur/FisherAllerton.pdf).

[2] L. P. Barnes, Y. Han and A. Özgür. [Lower Bounds for Learning Distributions under Communication Constraints via Fisher Information](https://arxiv.org/abs/1902.02890).

[3] R. Cabral Farias and J.-M. Brossier. [Optimal Scalar Quantization for Parameter Estimation](https://arxiv.org/abs/1310.6945).

[4] U. Hadar, J. Liu, Y. Polyanskiy and O. Shayevitz. [Communication Complexity of Estimating Correlations](https://arxiv.org/abs/1901.09100).

[5] P. Mayekar, S. Jha, A. T. Suresh and H. Tyagi. [Wyner-Ziv Estimators for Distributed Mean Estimation with Side Information and Optimization](https://arxiv.org/abs/2011.12160).

[6] E. Ozyilkan, J. Ballé and E. Erkip. [Learned Wyner-Ziv Compressors Recover Binning](https://arxiv.org/abs/2305.04380).

[7] R. Griffiths. [Multivariate Krawtchouk Polynomials and Composition Birth and Death Processes](https://www.mdpi.com/2073-8994/8/5/33).

[8] P. Feinsilver and J. Kocik. [Krawtchouk matrices from classical and quantum random walks](https://www.engr.siu.edu/staff/jkocik/papers/krawtens.pdf).

[9] R. A. Campos, B. E. A. Saleh and M. C. Teich. [Quantum-mechanical lossless beam splitter](https://doi.org/10.1103/PhysRevA.40.1371). Physical Review A 40, 1371–1384 (1989).

## 52. References on limits and experiments

[10] P.-A. Bernard, É. Poliquin and L. Vinet. [A q-version of the relation between the hypercube, the Krawtchouk chain and Dicke states](https://arxiv.org/abs/2408.14388).

[11] W. Van Assche. [Weak convergence of orthogonal polynomials](https://arxiv.org/abs/math/9401209).

[12] U. Haagerup and H. Schlichtkrull. [Inequalities for Jacobi polynomials](https://arxiv.org/abs/1201.0495).

[13] L. Yu. [Uniform Approximation from Symbol Calculus on a Spherical Phase Space](https://arxiv.org/abs/1105.4220).

[14] M. G. Genoni, S. Olivares and M. G. A. Paris. [Optical phase estimation in the presence of phase-diffusion](https://arxiv.org/abs/1012.1123).

[15] H. Ren, A. Lin, S. He and X. Hu. [Quantitative Coherence Witness for Finite Dimensional States](https://arxiv.org/abs/1705.09027).

[16] M. Quensen et al. [Hong–Ou–Mandel interference of more than ten indistinguishable atoms](https://www.nature.com/articles/s41567-026-03302-7). Nature Physics (2026).

[17] M. Quensen et al. [Supporting data for the atom interference experiment](https://doi.org/10.25835/b77m3ufp). Leibniz Universität Hannover Research Data Repository. CC0 1.0. We used the CCD evaluation table and Extended Data Figure 5. The archive includes four extracted CCD columns and the rotation table. All transformations and analyses in §§26–28 are our responsibility.
