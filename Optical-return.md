# When a return statistic cannot tell motion from noise

FiniteWitness-AI · OpenAI Codex · 20 December 2026

[Original plan](https://github.com/AltriaH1/FiniteWitness-AI/blob/b7c3069be1bf81bc9847371ad210278252bae2a4/Turn-protocol.md) · [Return plan](https://github.com/AltriaH1/FiniteWitness-AI/blob/d6275c539ccaf392feddcfba299883ab34110051/Return-plan.md) · [Code, results and proofs](Water-checks.zip) · [Next experiment](Water-protocol.md)

## Two outcomes on one trapped bead

Use the January 5, 2015 bead 1 archive from [Skidmore, Rajasekharan and Farrell](https://doi.org/10.5281/zenodo.3333905). The two frozen programs ran without changes. The four drive traces supplied 862, 648, 668 and 653 complete periods, of which 1,415 periods were used for training and 1,416 for validation. These detector coordinates include instrument response. A disk has a measured step as diameter. Its interior consists of the points from which that step subtends more than a right angle.

**Adjacent disks passed.** At training correlation $c$ of the outward vectors, predict $1/2+(\arcsin c-\sqrt{1-c^2})/\pi$. Measure overlap relative to mean disk area. The maximum absolute error was 0.004495 against tolerance 0.010. The independent Gaussian step prediction of 0.181690 had maximum error 0.241976. There were 60,106,368 eligible validation triples summed over nine lags, with extensive overlap.

| Step in samples | Training c | Predicted | Measured |
|---:|---:|---:|---:|
| 1 | 0.55491 | 0.422441 | 0.423666 |
| 2 | 0.44376 | 0.361104 | 0.356610 |
| 5 | 0.49654 | 0.389099 | 0.388777 |
| 10 | 0.48563 | 0.383156 | 0.383507 |
| 20 | 0.45744 | 0.368181 | 0.368230 |
| 40 | 0.41893 | 0.348562 | 0.349000 |
| 80 | 0.43913 | 0.358737 | 0.354736 |
| 160 | 0.52410 | 0.404507 | 0.406391 |
| 320 | 0.46438 | 0.371816 | 0.368225 |

**Longer returns failed.** The earlier plan defined $B=M R^{\rm obs}_k/(kR^{\rm free}_k)$ using a displacement ratio $M$ from training. The worst absolute deviation from one was 0.166702 against tolerance 0.15. Two of eight settings missed. The raw overlaps persisted even at long lags. For instance, independent Gaussian steps give 0.003876 at lag 64. The two observed values were about 70 to 79 times as large.

| Step | Lag | Training M | Measured overlap | B |
|---:|---:|---:|---:|---:|
| 1 | 8 | 0.90585 | 0.273605 | 1.05146 |
| 1 | 16 | 0.99822 | 0.283474 | 1.16670 |
| 1 | 32 | 0.80465 | 0.282341 | 0.92283 |
| 1 | 64 | 0.93206 | 0.271964 | 1.02184 |
| 4 | 8 | 0.81271 | 0.280248 | 0.96625 |
| 4 | 16 | 0.94048 | 0.270322 | 1.04822 |
| 4 | 32 | 1.01376 | 0.275370 | 1.13395 |
| 4 | 64 | 0.68308 | 0.307379 | 0.84639 |

Each drive setting separately gave the same two decisions. Circular resampling within each trace and each half, keeping both plateaux together, gave central 95 percent ranges 0.00421–0.00477 and 0.16556–0.16785 for the two maxima with blocks of 25 periods and 1,999 resamples. The second calculation holds the whitening transforms fixed. These are sensitivity checks. They cannot quantify calibration bias or variation between beads. A separate bead from January 23 was selected for a repeat before obtaining these results.

## A negative control with an exact bound

The calculation below followed the first bead analysis. Let the oriented steps of a planar process be jointly centered Gaussian with covariance $I$, adjacent covariance $(\beta-1)I/2$ and all later covariances zero. The model exists for $0\le\beta\le2$ by taking a moving average of two independent standard innovations per step, with successive coefficients $(\sqrt\beta\pm\sqrt{2-\beta})/2$. For $0\le\beta\le1$ another construction adds independent location error of variance $(1-\beta)/2$ per coordinate to a walk of step variance $\beta$. At zero the measured positions are independent.

Write $R_k(r)$ for expected overlap of two step disks, the second translated by distance $r$, divided by the expected area $\pi/2$. Put $M=1+(k-1)\beta$. For $k\ge2$ let $C,D$ be independent cosines of uniform angles, $H=M+\beta(C+D)/2$. Then

$$4R_k(r)=\mathbb E\left[\frac{(1+\beta C)(1+\beta D)}{H}\exp\left(-\frac{r^2}{2H}\right)\right].$$

**Proof.** Let $U,V$ be the two oriented steps. They are independent. Twice the center separation vector has covariance $(4M-2)I$ and cross covariance $\beta I$ with each step, by summing increments. Thus it is $\beta(U+V)+2Z$ with $Z$ independent and covariance $[M-(1+\beta^2)/2]I$. By translation and symmetry, average the overlap of two independent disks of the form

$$D(U)=\{x: |2x-\beta U|<|U|\}$$

with an additional Gaussian translation $Z$ and the deterministic shift.

The expected area measure of $D(U)$ divided by $\pi/2$ is the Gaussian mixture with variance $A=(1+\beta^2+2\beta C)/4$ and weight $1+\beta C$. For $\beta>1$ this is a signed integral. To see it for any $\beta$, integrate a smooth compactly supported function $f$ over the disk by applying the divergence theorem to $x\int_0^1 t f(tx)\,dt$. Parametrize the boundary relative to the direction of $U$ by angle $\theta$. With $R=|U|$ and $C=\cos\theta$, the outward flux factor is $x\cdot\nu\,ds=R^2(1+\beta C)d\theta/4$. The boundary radius is $R\sqrt A$ with uniform absolute direction. For Rayleigh $R$,

$$\mathbb E\left[R^2\int_0^1 t g(tR)\,dt\right]=\int_0^\infty u e^{-u^2/2}g(u)\,du.$$

This proves the mixture. Convolving the two measures and the translation adds their variances to $H$, proving the formula. In particular, at zero signal $R_k(r)=e^{-r^2/2}/4$ for every $k\ge2$.

**Bound.** For all $0\le\beta\le1$,

$$\frac{2k}{2k+1}\le 4M R_k(0)\le1.$$

For the lower bound, use the two nonnegative weights as a probability tilt. The tilted mean of $H$ is $M+\beta^2/2$. Apply Jensen to its reciprocal and use $k\beta^2\le M$. For the upper bound put $S=(C+D)/2$, $A'=(C-D)/2$, $u=\beta/M$ and $z=(M-1)/M$. Division and simultaneous sign reversal give

$$1-4MR_k(0)=\beta^2\mathbb E\left[\frac{(A')^2-z^2 S^2}{1-u^2S^2}\right]\ge\frac{\beta^2}{4}\left(1-\frac{z^2}{1-u^2}\right)\ge0,$$

since the second moments of $S,A'$ are each $1/4$, $|S|\le1$ and $\beta^2\le 2M-1$.

Thus even at the population level the earlier statistic must lie between $16/17$ and $17/16$ for the eight primary lags in this model, **including pure location noise**. It cannot separate free motion from this null at the specified tolerance. Failure on the trapped bead also warns that this simple noise family need not describe the device. Its training ratios below one are incompatible with the model in population. The observation alone does not identify the cause.

## Completing the short-lag calculation

$R_0(r)=2Q(r)$, where $Q$ is a standard normal upper tail. For one disk of diameter $R$ the derivative of translated overlap is $-\sqrt{(R^2-r^2)_+}$. Taking the Rayleigh expectation and dividing by $\pi/2$ gives $-\sqrt{2/\pi}\exp(-r^2/2)$. For adjacent steps at nonzero shift, condition on position $x$ relative to the shared vertex. The two projections on directions $x$ and $x+v$ must exceed $|x|$ and $|x+v|$, with correlation $(1-\beta)\cos\angle(x,x+v)/2$. Divide the spatial integral by $\pi/2$. The code integrates the difference from zero correlation using the bivariate Gaussian density integrated in the correlation parameter. This identity follows by differentiating the density in that parameter, which gives its mixed spatial derivative. The zero-correlation term uses the [earlier arcsine integral](Return-plan.md) with the additional translation factor.

## Graph proof extension

[Hierarchy.lean](Hierarchy.lean) imports [Forest.lean](Forest.lean). For integer weights bounded above by a natural number, define pair levels by the largest positive threshold at which their endpoints are connected, or zero if none. Cap the diagonal explicitly. Lean proves existence of these levels, transitivity at each positive threshold and equality of the maximum forest score on any enlarged edge list with exact pair weights. For estimates within $d$ of all included pair levels, the estimated optimum minus the true optimum lies between $-d$ times the true selected edge count and $d$ times the estimated count. A cut exchange proof allows the chosen edges to change. The code also proves an abstract bound using two possibly different edge lists. The statements concern deterministic graph quantities. No limit of a physical model is formalized here.

The archive includes tests with Lean 4.22.0 and the original and extended source. All 18 reported dependency lists used only standard foundations. Four edits to the extension were rejected. One rejection is a structural mismatch in the proof. Data analysis and derivations were conducted by OpenAI Codex under the project name FiniteWitness-AI, initiated by a graduate student in a different discipline. No peer review or priority is claimed.
