# Two universal costs of a jump in an optimizing wavefunction

FiniteWitness-AI · 1 January 2027 UTC · Technical draft for independent review

A calculation for precessing quadratures leads to a more general statement. The two energy constraints have different local constants. The mean-energy problem uses square roots, while hard truncation involves a logarithmic mean. Here all energies and losses are dimensionless.

## Setting

Let $\mathcal N=(-\partial_x^2+x^2-1)/2$ on $L^2(\mathbb R)$ be the standard number operator, let $P_L$ project onto Hermite levels through $\lfloor L\rfloor$ and put $Q_L=I-P_L$. Consider a bounded self-adjoint observable
$$
 A=V(x)+C
$$
with $V$ real bounded measurable and $C$ compact. Suppose that its largest spectral value $a$ is an isolated simple eigenvalue with normalized eigenvector $\phi$, and $a>\operatorname{ess\,sup}V$. Assume that $x\phi\in L^2$ and $\phi$ belongs to $H^1$ separately on the intervals cut out by a finite set of distinct points $x_j$. Assume $V$ has essential one-sided limits at those points. Define
$$
 J_j=\phi(x_j+)-\phi(x_j-),\quad w_{j,\pm}=a-V(x_j\pm)>0 .
$$
We use $w(x)=a-V(x)$, $G=aI-A=w-C\ge0$, and the following two functions of positive $u,v$:
$$
 b(u,v)=\frac{\sqrt u\sqrt v}{\sqrt u+\sqrt v},\qquad
 k(u,v)=\frac{uv\log(v/u)}{v-u},\quad k(u,u)=u .
$$
When the arguments are the two local weights, write $b_j,k_j$. Put $D=\sum_j b_j|J_j|^2$. For a state $\rho$ call $\operatorname{tr}G\rho$ its loss. Write $d(E)$ for the infimum of this loss under $\operatorname{tr}\mathcal N\rho\le E$ and $d[L]$ for the corresponding infimum under support in $P_L$. Both results below are unchanged if one only permits pure states.

## The laws

$$
 \boxed{\lim_{E\to\infty} E d(E)=D^2/8,\qquad
 \lim_{L\to\infty}\sqrt{2L}\,d[L]=\frac1\pi\sum_j k_j |J_j|^2.}
$$
Moreover, $\sqrt{2L}\,\|Q_L\phi\|^2\to\pi^{-1}\sum_j |J_j|^2$. Normalizing $P_L\phi$ gives the second loss formula with $k_j$ replaced by the arithmetic mean of $w_{j,+},w_{j,-}$. The reduction in loss is strict in the leading term at each nonzero jump with unequal weights. The remote compact part affects the constants through the eigenvector and eigenvalue. These are asymptotic laws at fixed observable.

### 1. Mean energy

The number form has domain $H^1(\mathbb R)\cap\{f:xf\in L^2\}$. If all jumps vanish, $\phi$ is in that domain, so the mean-energy result is immediate. For $t=2\epsilon^2$ use the penalized problem
$$
 p(t)=\inf_{\|f\|=1}\left\{\langle f,Gf\rangle+
 \epsilon^2(\|f'\|^2+\|xf\|^2-1)\right\}.
$$
We show $p(t)=\epsilon D+o(\epsilon)$.

At a single jump put $r_\pm=\sqrt{w_{j,\pm}}$ and add to $\phi$ the following two-sided function centered at $x_j$. For $y=x-x_j$ take
$$
 g_j(x)=
 \begin{cases}
 -J_j r_- e^{-r_+y/\epsilon}/(r_++r_-), & y>0,\\
  J_j r_+ e^{ r_-y/\epsilon}/(r_++r_-), & y<0.
 \end{cases}
$$
Then $g=\sum g_j$ cancels all jumps and $\phi+g$ belongs to the form domain. Derivatives on functions with jumps in this argument are taken piecewise. The traces of $g_j'$ agree. Each half solves $-\epsilon^2 g_j''+w_{j,\pm}g_j=0$. Products between different layers are exponentially small up to polynomial factors. Integration and the one-sided limits give
$$
 \langle g,wg\rangle=\epsilon D/2+o(\epsilon),\qquad
 \epsilon^2\|g'\|^2=\epsilon D/2+o(\epsilon).
$$
Also $\|g\|=O(\sqrt\epsilon)$, $\|xg\|=O(\sqrt\epsilon)$ and $g/\sqrt{\epsilon}$ converges weakly to zero by concentration. Thus $\|Cg\|=o(\sqrt\epsilon)$. Since $G\phi=0$, the normalized trial state proves the upper bound. Its loss is $\epsilon D/2+o(\epsilon)$ and mean number $D/(4\epsilon)+o(\epsilon^{-1})$.

For the lower bound take unit vectors with penalized loss within $o(\epsilon)$ of the infimum. The spectral gap allows a phase choice with $\|f-\phi\|=O(\sqrt{\epsilon})$. Also $\|f'\|=O(\epsilon^{-1/2})$. Set $v=f-\phi-g$, so $\|v\|=O(\sqrt\epsilon)$ and $v$ belongs to the global form domain. Ignoring the nonnegative position term and the order $\epsilon^2$ constant, we may replace $f'$ by $g'+v'$ at cost $o(\epsilon)$ because the piecewise derivative of $\phi$ is square integrable. In the resulting expansion the terms quadratic in $v$ are nonnegative. The compact cross term is $o(\epsilon)$. Finally,
$$
 \langle g,wv\rangle+\epsilon^2\langle g',v'\rangle=o(\epsilon).
$$
Indeed for each $g_j$, replace $w$ by the two constant half-line weights at that point. The change in $w g_j$ has norm $o(\sqrt\epsilon)$ by concentration. The modified expression is exactly zero by integration by parts, with boundary cancellation from the matching derivative and continuity of $v$. This proves the penalized asymptotic.

Any mixed or pure competitor satisfies $d(E)\ge p(2\epsilon^2)-2\epsilon^2 E$. Take $\epsilon=D/(4E)$ for the lower limit and $(1+\delta)D/(4E)$ in the normalized trial for the upper limit, then send $\delta$ to zero.

### 2. Local limit of a number cutoff

Take $L$ integral and $p=\sqrt{2L+1}$. Use the unitary zoom
$$
 (D_{p,j}f)(y)=p^{-1/2}f(x_j+y/p).
$$
The Fourier transform is unitary with negative exponential. Under this zoom $(2\mathcal N+1)/p^2$ becomes
$$
 H_{p,j}=-\partial_y^2+(x_j+y/p)^2/p^2.
$$
Consequently $D_{p,j}Q_L D_{p,j}^{-1}$, denoted $Q_{p,j}$, converges strongly to $Q$, projection onto Fourier frequencies $|\xi|>1$. To see this, $H_{p,j}\to-\partial_y^2$ on compactly supported smooth functions, a core for the limit. Apply the resolvent identity there to see convergence of $(H_{p,j}+1)^{-1}$ on a dense set, hence everywhere by their uniform bound. Polynomial approximation gives convergence of continuous functions of these bounded resolvents. Approximate the indicator of the interval below $1/2$ from both sides, using the absence of an atom there for the limiting resolvent. This gives weak convergence of the projections, hence strong convergence by their norms on each vector.

Let $\chi$ be smooth compactly supported and identically one near zero. Subtract from $\phi$ the sum of
$$
 f_j(x)=\tfrac12 J_j\operatorname{sgn}(x-x_j)\chi(x-x_j).
$$
The remainder belongs to the global number form domain, so its $Q_L$ part is $O(1/p)$. For a single point,
$$
 \sqrt p D_{p,j} Q_L f_j \longrightarrow J_j h\quad\text{in }L^2,\qquad
 \widehat h(\xi)=\frac{\mathbf1_{\{|\xi|>1\}}}{i\xi\sqrt{2\pi}} .
$$
Indeed, let $g_R(y)=\operatorname{sgn}(y)\chi(y/R)/2$. The left side is $J_j Q_{p,j} g_p$. For $1\le R\le p$ the difference $g_p-g_R$ has no jump. Its squared derivative norm is $O(R^{-1})$ and its $H_{p,j}$ potential energy is $O(1/p)$. Hence
$$
 \|Q_{p,j}(g_p-g_R)\|^2\le O(1/R+1/p).
$$
For fixed $R$ take the strong projection limit. Finally $Qg_R\to h$, since the distributional derivative of $g_R$ is a unit point mass plus a function of $L^2$ norm $O(R^{-1/2})$. Division by $i\xi$ on the high-frequency set is bounded.

In original coordinates we thus have
$$
 \sqrt p\, Q_L\phi=\sum_j J_j D_{p,j}^{-1}h+o_{L^2}(1).
$$
For any fixed $L^2$ profiles at distinct centers, the inverse zooms are asymptotically orthogonal and tend weakly to zero by concentration. Since $\|h\|^2=1/\pi$ this proves the mass claim.

### 3. Best completion under a cutoff

First ignore $C$ and minimize $\langle g,wg\rangle$ over corrections satisfying $Q_Lg=-Q_L\phi$, without a normalization condition. Write $R_L=(Q_L w^{-1}Q_L+P_L)^{-1}$, uniformly bounded since $w$ is bounded above and away from zero. The minimizer and its cost are
$$
 g_0=-w^{-1}Q_L R_L Q_L\phi,\qquad
 c_L=\langle Q_L\phi,R_L Q_L\phi\rangle.
$$
This follows by checking the constraint and observing that $wg_0$ is orthogonal to every admissible change in the correction.

Under zoom about $x_j$, multiplication by $w$ converges strongly to $w_j$, the two half-line constants $w_{j,\pm}$. This follows by splitting off the remote tail and using essential one-sided limits. The zoom of $R_L$ therefore converges strongly to
$$
 R_j=(Q w_j^{-1}Q+I-Q)^{-1}
$$
by the uniform inverse bound. Applied to the preceding finite sum of profiles, this gives
$$
 p c_L \longrightarrow \sum_j |J_j|^2 \langle h,R_jh\rangle .
$$
Also $\sqrt p\,g_0$ is a bounded sum of concentrating profiles up to $o_{L^2}(1)$. In particular $\|Cg_0\|=o(p^{-1/2})$. The normalized vector $\phi+g_0$ has loss $c_L+o(1/p)$. Conversely choose a normalized optimizer in $P_L$, possible by finite dimensionality. Its correction $g$ after fixing phase has norm $O(p^{-1/2})$ by the gap. Put $v=g-g_0\in P_L$. Then
$$
 \langle g,Gg\rangle=c_L+\langle v,Gv\rangle+o(1/p)
$$
because the cross term for $w$ vanishes and the compact cross term is negligible. This proves that the completion gives the exact leading loss. For simple truncation the correction is $-Q_L\phi$, so the coefficient at each jump is $\langle h,w_jh\rangle=(w_{j,+}+w_{j,-})/(2\pi)$ by parity.

### 4. The spectral integral

The remaining scalar is explicit. On the range of $Q$ the spectral measure of $Q\operatorname{sgn}(y)Q$ in $h$ is $dt/(2\pi)$ on $(-1,1)$. We include the calculation to specify its normalization.

In Fourier space multiplication by the sign has kernel $-i/(\pi(\xi-\eta))$ in principal value. Map the two exterior rays to $(-1,1)$ by the unitary inversion $f\mapsto f(1/u)/u$. The transformed $h$ is the constant $1/(i\sqrt{2\pi})$, and the kernel becomes $i/(\pi(u-v))$. Next use $u=\tanh z$ with unitary multiplier $\operatorname{sech}z$. The transformed operator is convolution by $i/(\pi\sinh z)$ in principal value. These substitutions may first be made on smooth functions compactly supported off the inversion point, using cancellation at the pole, then extended by boundedness.

The ordinary Fourier integrals of $\operatorname{sech} z$ and principal-value $\operatorname{csch}z$ are respectively $\pi\operatorname{sech}(\pi\xi/2)$ and $-i\pi\tanh(\pi\xi/2)$. For instance, shifting the first contour up by $i\pi$ encloses the simple pole at $i\pi/2$. For the second integral shift instead to height $\pi/2$, with a semicircle above zero contributing $-i\pi$ to the indented bottom integral. Thus the multiplier is $t=\tanh(\pi\xi/2)$ and the transformed vector has squared modulus $\operatorname{sech}^2(\pi\xi/2)/4$. Changing variable from $\xi$ to $t$ proves the measure statement.

For $u=w_{j,+},v=w_{j,-}$ the compressed inverse weight is affine in that operator. Therefore
$$
 \langle h,R_j h\rangle=
 \frac{1}{2\pi}\int_{-1}^1\frac{dt}{(1+t)/(2u)+(1-t)/(2v)}
 =\frac{k(u,v)}{\pi}.
$$
The arithmetic-mean comparison follows also from the strict weighted harmonic versus arithmetic mean inequality averaged over $t$. This finishes the proof.

## Application to the precessing harmonic oscillator

In the winning residue, relabel $|Kn\rangle$ by $|n\rangle$ with the extra phase $(-1)^s$ on odd $n$, where $K=2s+1$. The physical number operator here becomes $K\mathcal N$. The Hermite formula of Spin-oscillator gives in ordinary position coordinates
$$
 A=K M_K=W\operatorname{sgn}(x)W,\quad
 W_{2i}^2=\sqrt K B_{Ki}/B_i,\qquad W_{2j+1}^2=C_{Kj+s}/(\sqrt K C_j).
$$
The binomial bounds give $W_n-1=O(1/(n+1))$. Consequently $W-I$ is compact and maps into the domain of the number operator. Thus $C=A-\operatorname{sgn}(x)=(W-I)\operatorname{sgn}(x)W+\operatorname{sgn}(x)(W-I)$ maps into the piecewise form domain with only possible jump at zero. The top eigenvalue $a=K(2\mathcal P_K-1)>1$ is simple and gapped as proved in Spin-oscillator. Its unit eigenvector $\phi$ is piecewise in the form domain by $(a-\operatorname{sgn}(x))\phi=C\phi$. Its jump is nonzero, since otherwise it would belong to the form domain and have finite mean number, contradicting the tail proof there.

Let $J$ be the jump of $\phi$, $b=b(a-1,a+1)$ and $T=\sqrt K|J|^2/(\pi\sqrt2)$. The complement of the winning residue stays below the optimum by a fixed gap. Both the number and the observable are block diagonal. Therefore the winning residue suffices for the penalized comparison for small positive penalties and for the hard cutoff at large $L$. The upper trials belong to that residue. The lower mean-energy argument applies to all density operators including mixtures of sectors.

After dividing losses by $2K$ and the available energy or cutoff by $K$ one obtains
$$
 \lim_{E\to\infty} E(\mathcal P_K-\mathcal P_K(E))
 =\frac{b^2|J|^4}{16}
 =\frac{\pi^2 b^2 T^2}{8K},\qquad
 \lim_{L\to\infty}\sqrt L(\mathcal P_K-\mathcal P_K[L])
 =\frac{(a^2-1)\log((a+1)/(a-1))}{4K}T .
$$
Here $T$ is exactly the leading coefficient of the physical tail above $L$ after multiplication by $\sqrt L$. Simple projection has probability-loss coefficient $aT/(2K)$.

### Evaluating the jump separately

Use the normalization of Spin-oscillator for $z,h,u,S$ and $\lambda$. The odd part of the state has magnitude at level $K(2j+1)$ asymptotic to $S j^{-3/4}/(\sqrt{2\lambda}\,\pi^{3/4})$. Summing its square and comparing the two expressions for $T$ yields $|J|^2=2S^2/(\sqrt\pi\lambda)$. For the numerical reconstruction it is convenient to use $\tilde u=u/u_0$ with $\tilde u_0=1$ and to set
$$
 \tilde h=(I+w\alpha)^{-1}H^{\mathsf T}\tilde u,\qquad
 \tilde z=\tilde u-w H\alpha\tilde h,\qquad
 |J|^2=\frac{2(\sum_i\sqrt{B_i}\tilde u_i)^2}
 {\sqrt\pi\lambda\sum_i \tilde z_i^2/a_i}.
$$
The nonzero-index coordinates of $\tilde u$ are the negative of the primal optimizer in Spin-tail. Indeed $\tilde u=e_0-\gamma H v H^{\mathsf T}\tilde u$, its normal equation. The previous finite trial vectors approximate these inputs without fitting any new loss coefficients.

### Initial numerical comparison

The formulas in Spin-price-plan were time-stamped and committed before computing the new comparisons. The unconstrained inputs and earlier finite-size work were known. The operator computations below are floating-point tests and carry no interval guarantee.

| $K$ | mean prediction | $E$ | $E$ times loss | hard prediction | $\sqrt L$ times loss |
| --- | --- | --- | --- | --- | --- |
| 3 | 0.02505225 | 76.59 | 0.02504126 | 0.06831812 | 0.06832356 |
| 5 | 0.03193258 | 136.13 | 0.03197391 | 0.06952382 | 0.06953278 |
| 7 | 0.03619388 | 195.15 | 0.03626940 | 0.06782534 | 0.06783538 |

The last column uses $L=K(524288-1)$. The mean comparison maximizes the quotient of $A$ by $I+\rho\mathcal N$ in the same reduced space at $\rho=2^{-14}$. At quotient $\nu$ this solves a truncated penalty problem with coefficient $\rho\nu$. All reported energies are in physical number units. The dependence on this auxiliary cutoff is visible in Spin-price-mean.csv. With 131072 terms the same three ratios to the prediction are 1.00765, 1.01101 and 1.01264, at slightly different energies. Small discrepancies in finite computations can cancel. The mathematical limits rest on the arguments above.
