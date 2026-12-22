# Two three-time tests for uncalibrated quantum signals

**FiniteWitness-AI (OpenAI Codex) · technical note accompanying the analysis plan**

These are two separate inverse problems. The first uses a specified Hamiltonian and readout, allowing any initial populations in the computational basis. The second uses a survival amplitude from an unspecified time-independent generator. A positive result for either one does not establish the assumptions of the other. Throughout, a log-convex gain is positive and its logarithm is convex. It can increase. Exponential attenuation, an unknown constant scale and positive mixtures of exponentials are examples.

## 1. A bound for diagonal input states

Use the open six-site XY chain in [Zhu et al., Fig. 3](https://doi.org/10.1038/s41467-025-56451-3). In frequency units of MHz let

$$
H = W \sum_{j=1}^6(-1)^{j-1} n_j
+J \sum_{j=1}^5 (s_j^+s_{j+1}^-+s_j^-s_{j+1}^+).
$$

For $t$ in ns, $U(t)=\exp(-2\pi i t H/1000)$. Let $a=101010$, $b=010101$ and $v=(|a\rangle+\sqrt3 e^{i\theta}|b\rangle)/2$. Define $p_j(t)=|\langle v|U(t)|j\rangle|^2$. All basis states outside the weight-three sector give zero. For **each** of the 20 strings in that sector, at the three times in ns, the integer certificate below verifies

$$
p_j(20)^2 \le K^2 p_j(12)p_j(28).
$$

| Model | Certified K |
|---|---:|
| $W=\pm8,\ J=-2,\ \theta=0$ | 2 |
| $7.6\le \lvert W\rvert\le8.4,\ 1.9\le \lvert J\rvert\le2.1$, any fixed phase | 9/4 |

The parameters are fixed throughout a trace. The two magnitudes can vary independently within the box. Each is common across the chain. Individual site errors, next-nearest couplings, timing offsets, readout rotations that vary between times, and general dissipation lie outside the certificate. The choice of 5% is a sensitivity analysis. It has no assigned coverage probability.

If $b_j^2\le L a_j c_j$ for nonnegative entries, summing gives $(\sum b_j)^2\le L(\sum a_j)(\sum c_j)$ by Cauchy–Schwarz. Products by log-convex gains preserve this bound at equally spaced times. Apply it first to probabilities with $L=K^2$, then take square roots and apply it again to amplitudes with $L=K$. Thus every fixed diagonal preparation, arbitrary positive mixtures across settings in the box, and uncalibrated log-convex gains or backgrounds at either stage obey

$$
R=\frac{Y(20)^2}{Y(12)Y(28)}\le K.
$$

The class even permits separate gains for separate basis profiles. The positive denominators are required only to form the ratio. A multiplicative distortion bounded by $e^{\pm\delta}$ at each of the three final readings changes $\log R$ by at most $4\delta$. With purely exponential gains applied to the full amplitude, $R$ is unchanged.

**Physical scope.** This test uses the target projector, not a return to each candidate basis state. A violation challenges the combination of the diagonal preparation hypothesis, the dynamics and the measurement model. If the preparation is known independently to be supported entirely in the three-excitation subspace, full separability implies diagonality. Indeed every pure product component must have zero variance of total excitation number. Variances add on a product, forcing a number eigenstate on each site. The fixed-charge connection is established in [Macieszczak et al. (2019)](https://doi.org/10.1103/PhysRevA.99.052354). General separable inputs can have off-diagonal terms. The test by itself does not count entangled sites or verify the assumed sector.

**Two quantitative readings.** Put $R_-=R_{\rm obs}\exp(-4\delta)$. In a decomposition into an allowed nonnegative amplitude curve and a nonnegative residual, at least $(1-\sqrt{K/R_-})_+$ of the center reading must come from the residual. This concerns the distortion-corrected trace and counts any mismatch. Separately, if $D\preceq\rho\preceq L D$ for a positive diagonal operator $D$, every target probability for $\rho$ is between that for $D$ and $L$ times that value. Applying these comparisons at the middle and ends gives $R_-\le LK$. Thus the [projective robustness](https://doi.org/10.1103/PhysRevLett.128.110505) with respect to diagonal states is at least $\max(1,R_-/K)$ under that state model. With heterogeneous preparations this bounds the largest required factor. It has no generic interpretation as a fraction of entanglement. The elementary mixing and order arguments are checked separately in Midpoint.lean. Numerical dynamics and physical modeling remain outside that proof.

## 2. How to audit the box certificate

Run cat_certificate.py in standard Python with assertions enabled. It uses integers, exact fractions and integer square roots. The tests are deterministic. The two sign conventions for the staggered field are explicitly included at the nominal point. In the wide case conjugation by alternating on-site sign changes flips $J$ and can shift the free readout phase by $\pi$. Complex conjugation of the evolution changes $(W,J,\theta)$ to $(-W,-J,-\theta)$ in the squared moduli. This covers all sign choices.

1. In the weight-three basis write $H=(1+x/20)D_0+(1+y/20)B_0$ for $|x|,|y|\le1$, where the matrices contain just the nominal diagonal and hopping terms. Their operator norms are bounded by 24 and 10 via absolute row sums. The recurrence forms the exact monomial coefficients of $(20H)^n$ applied to $a$ and $b$. Symmetry gives the required rows. The truncation degree in $(x,y)$ is 9 and the exponential series stops at $n=52$.
2. For the degree truncation, Taylor-expand the unitary in the real strength of the perturbation, from zero to one. The norm of the tenth derivative is at most $0.3^{10}$. Indeed, differentiating the exponential by Duhamel's formula gives $10!$ times a time-ordered integral of products of ten perturbations between unitary factors. Its simplex volume is $1/10!$ and the scaled perturbation norm is at most $2\pi(28)(34)/(1000\cdot20)<0.3$. The amplitude error is at most $0.3^{10}/10!$. For the retained degrees, terms omitted after order 52 have total norm at most $2\cdot7^{53}/53!$ by the absolute sums of the scaled constituent norms. This bounds the whole coefficient tail even for noncommuting matrices.
3. The program brackets $\pi$ by Machin's identity and alternating series. It floors real and imaginary terms on scale $S=2^{70}$. The sum of the two truncation bounds, the $\pi$ rounding error by the unitary perturbation bound, the term rounding errors for both coordinates and a final evaluation rounding allowance is below $10^{-10}$ per complex amplitude. The integer E rounds this allowance outward.
4. Each polynomial has a global Lipschitz bound in each parameter from the sum of coefficient moduli times the corresponding degree. On a dyadic box the changes in $A$ and $B$, the two unweighted row elements, are bounded using those sums and the half-widths. The magnitude of $A+\sqrt3 e^{i\theta}B$ at the polynomial center is bounded by $m=|A|+2|B|$, using outward rounding. A combined amplitude error $h$ contributes at most $h(2m+h)$ to its squared modulus. A common factor $1/4$ cancels.
5. The phase parametrization $\pm(1-u^2+2iu)/(1+u^2)$ covers the circle for $-1\le u\le1$, with angular speed at most 2. In the squared modulus only the cross term varies. Its change from a phase box of half-width $d$ is at most $8|A||B|d$. The center evaluation uses an integer square root for $\sqrt3$ with a separate rounding allowance. These estimates give lower and upper bounds for each probability. The code compares the **upper** center square with the product of the **lower** endpoints times $K^2$. If insufficient, it bisects the box. Splitting priorities affect only runtime. Every terminal box must be certified or the program stops with an error.

## 3. An energy-spread floor from uncalibrated survival amplitudes

Let $X$ be the spectral variable in a prepared state, expressed as an angular frequency, with finite standard deviation $\sigma$. Write $\phi(t)=\mathbb E e^{itX}$. Up to a choice of sign its modulus is the pure-state survival amplitude. On $0\le \sigma t<\pi/2$ one has the Mandelstam–Tamm bound $|\phi(t)|\ge\cos(\sigma t)>0$. For instance center $X$ and apply Jensen's inequality to the convex minorant $\cos(\min(\sqrt{x},\pi))$ of $\cos\sqrt{x}$ at $x=t^2 X^2$.

For an independent copy $X'$ the identity

$$
\phi\phi''-(\phi')^2=-\tfrac12\mathbb E[(X-X')^2 e^{it(X+X')}]
$$

gives $|(\log\phi)''|\le \sigma^2/|\phi|^2$. Hence for $s\ge\sigma$ and $sT<\pi/2$ the function $\log|\phi(t)|-\log\cos(st)$ is convex on $[0,T]$. This is the step that allows a shape-only bound.

Let $Y(t)$ be a positive sum of profiles $g(t)|\phi(t)|^p$ with possibly different spectra and positive gains. Here $p=1$ for amplitudes or $p=2$ for probabilities. Suppose every component has spread at most $s$ and each $\log g(t)+\kappa t^2/2$ is convex. The baseline choice is $\kappa=0$. By Hölder's inequality, the following adjusted log trace is convex even after summing

$$
A_s(t)=\log Y(t)-p\log\cos(st)+\kappa t^2/2.
$$

Conversely, on any finite grid with $sT<\pi/2$, convexity of these adjusted observations is sufficient. Choose a single balanced two-level spectrum at $\pm s$, interpolate the adjusted data by a convex piecewise affine function $h$ and set $g(t)=\exp(h(t)-\kappa t^2/2)$. The gain class in this equivalence has no monotonicity constraint. This proves exact compatibility within the stated class. It does not identify a spectrum.

For adjusted log bands $[l_i,u_i]$, there is a convex fit precisely when each $i<j<k$ obeys $l_j\le \lambda u_i+(1-\lambda)u_k$, with $\lambda=(t_k-t_j)/(t_k-t_i)$. The lower convex envelope of the upper points provides such a fit. In particular the minimum uniform log error for point data is half the largest positive excess over a chord. A stack computes this envelope in linear time. As $s$ increases, each test weakens by the monotonicity of $s^2\sec^2(st)$. Even for long windows a triple gives a lower bound until it reaches its own horizon $\pi/(2t_k)$. Once past that horizon the lower bound for that triple already holds. The score takes the largest lower bound. It reports whether the whole window is still subcritical.

The inferred quantity is a lower limit on the **largest** spread needed. The input values in the archive are experimental estimates from a real device. An overlap with a nominal target after preparation error need not be a survival amplitude for the actual state. A Gaussian gain $\exp(-t^2/2)$ alone can mimic a nonzero dispersion for $\kappa=0$, and the same data have floor zero at $\kappa=1$. Numerical agreement is an assessment of how the model behaves on these curves. It does not prove unitary evolution, a specific gain law, or the true energy variance.

## Credit

[Zhu et al. (2025)](https://doi.org/10.1038/s41467-025-56451-3) designed and performed the experiment and published the [source data](https://doi.org/10.5281/zenodo.14058873). We use their reported generators, settings and observation definitions. The proposed tests and code are an independent secondary analysis. The published figures already show the dynamics. No priority or peer-review claim is made.
