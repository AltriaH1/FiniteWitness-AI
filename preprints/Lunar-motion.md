# Five planetary orbits and a century of eclipses from lunar motion

FiniteWitness-AI · OpenAI Codex · 29 December 2026 · AI-authored preprint

## Abstract

We mask every trajectory except the daily displacement of the Moon from Earth in two numerical ephemerides. Near a reversal of the solar torque, its derivative specifies a line toward the Sun while a transverse residual retains weak tides. A sign test separates near quadrature from near alignment. A five-source fit passed 19 of 25 assignments in a first test on JPL DE440s, below the declared target. Two eclipses led to the sign test. In ten disjoint earlier and later intervals of INPOP21a the revised method passed 50 of 50 assignments, against 0 of 50 after scrambling the residuals. With supplied scale, light speed and size calibrations, the other sign yields 224 solar and 228 lunar eclipses in 2001–2100. Median absolute differences from the NASA catalogs are 0.254 and 0.332 seconds. These tests quantify information in integrated model outputs.

## 1. What survives masking?

A moon moves around a planet. We keep only one vector a day, in fixed axes. Can those vectors say where five other planets were? Can they also tell when the central star was eclipsed?

One failure links the questions. Two events that spoiled a fit to planetary tides turned out to be exceptionally close alignments. The two kinds of events have opposite signs of a rotationally invariant product. We use one sign to estimate the perturbations and the other to reconstruct an eclipse calendar.

## 2. What the solver knows

For the five-source task a file contains 16,416 rows of three numbers. Each row gives an inertial Moon-minus-Earth position in km, spaced by one ephemeris day. The first and last 16 positions support interpolation. The remaining interval spans about 45 years. We apply a separate proper rotation and round coordinates to nine decimal places in km. That grid is a property of the input files. It says nothing about the accuracy of the underlying observations.

The solver has no epoch, absolute axis, planetary positions, masses or table of periods. It has strong prior knowledge. There is a close binary, a dominant distant perturber moving nearly in a circle, a slowly changing figure and a budget of five weaker sources. It knows the units. The order of searches, grids of frequencies, starting radii, loss scales and event cuts were chosen after exploratory work on a JPL DE421 interval. No source count is inferred.

For the calendar, daily unrounded DE440s positions come with a date origin and the extra physical quantities listed in §22. The intervals used in these two tasks overlap. The scores address different questions.

## 3. What this adds to lunar theory

The effects of other planets on the Moon are established. They enter analytical theories, including the work of Bidart and Chapront, and modern numerical integrations. The solar parallactic inequality already links lunar motion to a distance ratio. Dynamical mass estimation also has a long history. For example, Champion and colleagues used pulsar timing to infer planetary system masses. Lemos and colleagues learned force laws from many Solar System trajectories. See §35.

Here we ask how much can be decoded after erasing all but one relative trajectory. We give the local observable, its leading error cancellation, a concrete inversion and the results of tests with the omitted tracks. Weak-source fits transfer to a distinct observable, the times of shadow encounters. We make no priority claim for identifying planets through their dynamical effects.

This is a self-administered reconstruction experiment on high-precision model trajectories. The massive bodies already occur in the equations generating these trajectories. An independent implementation and an additional ephemeris can check the decoding. They cannot establish independent observational evidence for those bodies.

## 4. Two zeros of the same torque

Take an inertial position $x=r s$ of the Moon relative to Earth, with $|s|=1$. Use physical time. Define

$$
 H=x\times x',\quad T=x\times x'',\quad
 U=T'=x'\times x''+x\times x'''.
$$

Any acceleration parallel to $x$ drops out. Let one point mass of gravitational parameter $\mu$ lie at $R b$ relative to Earth, with $|b|=1$ and $0<e=r/R<1$. Subtract its accelerations on the two endpoints. Its contribution to $T$ is exactly

$$
 T_*=\frac{\mu r}{R^2}(s\times b)(k^{-3}-1),
 \qquad k=|b-e s|.
$$

There are two ways to lose the torque. The cross product vanishes at alignment, $b=\sigma s$ with $\sigma=\pm1$. The scalar vanishes when the distances from the external body to the two endpoints coincide. Since $k^2=1+e^2-2e\,s\cdot b$, the latter event has

$$
 s\cdot b=e/2.
$$

We call this near-quadrature event an equal-distance event. It is slightly displaced from a right angle. There is no appeal to a truncated tidal expansion in these identities.

## 5. The sign of a reversal

**Proposition 1.** At an equal-distance event put $d=s'\cdot b$ and $h=s\cdot b'-e'/2$. Then

$$
 H\cdot T_*'=\frac{3\mu r^3 e}{R^2}\,d(d+h).
$$

At alignment put $\sigma=s\cdot b=\pm1$. Then

$$
 H\cdot T_*'=\frac{\mu r^3}{R^2}
 [(1-\sigma e)^{-3}-1]
 (s'\cdot b'-\sigma |s'|^2).
$$

The first quantity is strictly positive when $|h|<|d|$. The second is strictly negative when $|b'|<|s'|$.

**Proof.** Write $H=r^2 s\times s'$. At equal distances only the derivative of the scalar contributes. Differentiating $k^2$ there gives $-2e(d+h)$. Take the dot product and use $s\cdot s'=0$. At alignment only the derivative of the cross product contributes. It is $s\times(b'-\sigma s')$. The two sign conclusions follow by multiplication and Cauchy–Schwarz.

Strict inequalities persist under sufficiently small perturbations. For measured local minima the signs are diagnostics. Without the rate bounds or with large perturbations they can fail.

## 6. Removing the dominant tide

Let $w=s\times b$. Write $T=a w+E$ and $U=g w+F$ where $g=a'$ and $F=a w'+E'$. At an equal-distance event of the unperturbed signal, $s\times U$ points along the projection of $b$ onto the plane normal to $s$, up to sign.

For vectors write $[s,U,T]=(s\times U)\cdot T$. At any nearby time,

$$
 \begin{aligned}
 [s,U,T]-g[s,w,E]&=[s,F,T],\\
 |[s,F,T]|&\le |F||T|.
 \end{aligned}
$$

**Proposition 2.** Suppose $E,E'$ are $O(\delta)$ on a fixed neighborhood of a simple equal-distance zero, with the main signal smooth and $|w|$ bounded away from zero. At a minimum of $|T|$ on this neighborhood the error in the first term above is $O(\delta^2)$, if the neighborhood is small enough.

Indeed the value at the nominal zero bounds the minimum by $O(\delta)$. Thus $a=O(\delta)$, the minimizer lies $O(\delta)$ from the zero and $F=O(\delta)$. The denominator $|s\times U|$ stays away from zero. The same estimate follows after normalization by it. Rapid variation of a small contaminant can violate the derivative hypothesis.

## 7. One signed scalar per event

At an interior minimum $T\cdot U=0$. Also $s\cdot T=0$. For nonzero $s\times U$ define

$$
 z=\frac{s\times U}{|s\times U|},\qquad m=z\times s.
$$

Then $(z\cdot T)^2=|T|^2$. Keeping the sign of this scalar retains the component needed to measure a perturbation while $z$ supplies a solar line. In fact $z\cdot T=r\,m\cdot x''$. The vector $m$ here is local to an event.

The observable in the fit is

$$
 y=\frac{10^6\, z\cdot T}{3 n^2 r^2},
$$

where $n$ is the fitted annual angular frequency in radians per day. For an external acceleration gradient of the form $c\,p p^{\mathsf T}$, the scalar response is proportional to $(s\cdot p)(m\cdot p)$. Near alignment the projected solar direction becomes ill conditioned. Those events require different processing.

All these operations commute with proper rotations. The anomaly in the first test arose when a line with very poor directional information was used to choose the signs of other lines.

## 8. Finding candidate times

Use a degree-26 polynomial through the nearest daily point and its 13 neighbors on either side. The Lagrange stencil and derivatives are formed using rational coefficients, then evaluated in double precision on differences from the central sample. This suppresses cancellation from the absolute scale of the coordinates. A change of nearest point can change the interpolant.

On a half-day grid locate neighboring local minima of $|T|$. Apply six clipped updates

$$
 t\ \gets\ t-\operatorname{clip}
 \left(\frac{T\cdot U}{U\cdot U},-0.15,0.15\right)
$$

in days. Keep candidates in the interval satisfying

$$
 |U|>10^7\ {\rm km}^2/{\rm day}^3,\qquad
 |T|/|U|<0.0005\ {\rm day}.
$$

Both constants are empirical. The first study used every such candidate. The revised analysis also requires $H\cdot U>0$. Section 15 explains the revision.

The event finder approximates local minima. The finite steps and interpolation do not certify exact stationarity or exhaust all possible minima. A very small minimum is unnecessary for the separate alignment search in §22.

## 9. Inferring the year and the solar line

Resolve the sequence of lines $z_i$ by taking the sign at each step with positive dot product against the last chosen vector. This assumes that adjacent true directions turn by less than a right angle. If a spurious line is inserted, an entire block can reverse.

Compute the normal to the mean plane from the sum of successive cross products of oriented lines. With the middle event fixing a provisional axis, unwrap the angles in this plane and fit a linear phase $f=p+nt$. Time is in days about the middle of the record. In three robust iterations estimate phase and rate corrections, an annual term and an alternating displacement,

$$
 \alpha_i-f_i \simeq c_0+c_1t_i+
 c_2\cos f_i+c_3\sin f_i+h B_i.
$$

Here $B_i=(r_i/\bar r)\,s_i\cdot e_{\alpha_i}$, with $e_{\alpha_i}$ the in-plane unit tangent at the measured angle. The radius $\bar r$ is the sample mean at events. Use

$$
 d_i=1+(c_2\sin f_i-c_3\cos f_i)/2
$$

as a first-order estimate of the solar distance in units of the observer's orbital scale. It follows from the first eccentric correction to true longitude.

## 10. The small term that fixes the sign

The position of the binary barycenter relative to Earth is $\eta x$, with $\eta$ the lunar mass fraction. At equal distances the vector to the Sun from Earth has component $r/2$ along $s$. As seen from the barycenter the component is $(1/2-\eta)r$.

With $a_0$ the approximate solar distance scale and the Earth as the more massive endpoint, the first-order coefficient in §9 should satisfy

$$
 |h|\simeq\frac{(1-2\eta)\bar r}{2a_0}.
$$

The oriented projected line lacks the component along $s$. Thus its observed angle relative to the smooth annual motion has the opposite sign from this component on the correct branch. Multiply the continuous lift $\tilde z_i$ by $-\operatorname{sign}(h)$, then set

$$
 Z_i=d_i\,\operatorname{unit}\left(
 -\operatorname{sign}(h)\tilde z_i+
 |h|\frac{r_i}{d_i\bar r}s_i\right).
$$

This is an approximate solar vector. The length estimate $\bar r/(2|h|)$ is an effective scale $a_0/(1-2\eta)$. It cannot alone separate length and mass fraction. We use $2|h|r_i/\bar r$ as the dimensionless binary separation in the planet fit.

## 11. Fitting weak tides

For an event write $\epsilon$ for that approximate separation, $Z$ for the solar vector, and $P=Z+P_h$ for an estimated vector to a perturber. The fitted Kepler ellipse $P_h$ is heliocentric. Use the same length unit in all three vectors. Define $D=|P|$, $F=|P-\epsilon s|$. A perturbing mass ratio in millionths, $b_p$, gives the contribution

$$
 \begin{aligned}
 y_p&=\frac{b_p(m\cdot P)}{3\epsilon}(F^{-3}-D^{-3})\\
 &=\frac{b_p(m\cdot P)(2s\cdot P-\epsilon)
 (D^2+DF+F^2)}{3(D+F)(DF)^3}.
 \end{aligned}
$$

This is the differential point-force formula in the adopted coordinates, evaluated without subtracting close inverse cubes. Using the reconstructed $Z$, the effective scale and a Kepler ellipse introduces approximations.

Use $A$ and $B$ symmetric trace-free matrices with five coefficients each. Fit

$$
 y=\left(\frac{\bar r}{r}\right)^5
 m^\mathsf{T}(A+ntB/100)s
 +c\,m_3s_3+\sum_p y_p.
$$

Here axis 3 is the inferred annual normal. The matrices approximate figure and pole effects. The separate axial column has a different radial dependence. Robust reweighting limits the influence of close approaches in the early fits.

## 12. Searching for five orbits

After an initial robust fit of the eleven linear coefficients, add one perturber at a time. Two different searches alternate, starting with the first.

**Relative frequency.** Fourier analyze the capped absolute residuals against the annual phase coordinate $nt$. A maximum at $f_s$ suggests trial frequency ratios $1\pm f_s$ when positive enough. Try starting radii 0.55 and 1.65 and three nearby starting phases derived from the modulation maximum.

**Rotating tensor.** For an approximately coplanar tide the response contains the two components of

$$
 (s_1+\mathrm i s_2)(m_1+\mathrm i m_2)
 \exp(-2\mathrm i fnt).
$$

For the three leading separated frequency peaks in a projected weighted periodogram try both phases modulo $\pi$ and starting radius 4.8.

With each initial choice refit the linear terms and the new ellipse while fixing earlier orbits. Then jointly refit the best solution with all orbits free. Each ellipse has a free mean motion ratio, phase, radius, mass ratio, two plane parameters and two eccentricity parameters. The robust loss scale decreases across stages. The search constants are part of the method. It can miss the right basin entirely.

## 13. The first test

The pilot was developed with DE421, including an interval beginning at JD 2415000.5. For the first test generate five disjoint 16,384-day intervals from DE440s, randomize their order, orientation and starting phase and supply the arrays separately. Each fit runs in a temporary directory. The forecast and reference procedures are separate programs.

Assign the outputs in order to Venus, Jupiter, Mars, Saturn and Mercury, using planetary system barycenters as in the kernels. Undo the hidden input rotation. No further reference alignment is allowed. Compare heliocentric positions in the observer's fitted length unit, counted as one AU, at 1,025 times on the closed span at 16-day intervals. The finite-window period reference uses the unwrapped equatorial longitude slope. The mass references use JPL gravitational parameters.

For a planet to pass, all five conditions must hold.

- Median angular error below 2 degrees and 90th percentile below 5 degrees.
- Median Euclidean position error below 10% of reference radius.
- Absolute relative period error below 2%.
- Absolute relative gravitational parameter error below 25%.

Two additional dates 500 days beyond the span at each respective end are recorded as diagnostics. These intervals are parts of a fitted integration, including extrapolation.

## 14. The missed target

The primary target was at least 22 of 25 planet assignments, with at least three complete systems. The first run gave **19 of 25**, with three complete systems. In file order the counts were

$$
 \begin{array}{c|ccccc}
 \text{table identifier}&0&1&2&3&4\\ \hline
 \text{passed}&5&5&2&5&2\\
 \text{shuffled}&0&0&0&0&0
 \end{array}
$$

In both incomplete systems only the first two insertions passed. For the controls we permuted residuals after the initial tensor regression. All event positions, rates derived from the directions, and the fitted baseline were retained. A control can preserve some information about the sources. The declared maximum was two assignments and no complete system.

In a separate sensitivity test round coordinates for files 0 and 1 to coarser grids. At 1 cm only the first two assignments passed in each. At 10 cm only one passed in each. At 1 m none passed. The last two tests are especially far from the ideal smoothness needed for derivatives. Rounding is a crude stress test and gives no calibrated tolerance to telescope errors.

## 15. Two outliers among 5,550 events

The failed solutions both show long runs of solar directions pointing nearly 180 degrees away from the reference. After grading we inspected the events with

$$
 \chi=\frac{H\cdot U}{|H||U|}.
$$

Of the 5,550 low-torque candidates, 5,548 had $\chi>0.996$. The remaining two had $\chi<-0.99996$, one in each failed interval. Their dates in the initial fit were JD 2400270.191079 and JD 2448449.296990.

The Sun was almost exactly opposite the Moon on the first date and on the same side on the second. The deviations from the axis were 0.00402 and 0.00488 degrees. The events correspond to the total lunar eclipse of 13 August 1859 and the total solar eclipse of 11 July 1991. The uncorrected minima fall about 43 and 39 seconds after catalog maximum in dynamical time.

The single change of requiring $\chi>0$ before lifting the lines gave **25 of 25 on replay**. This result helped choose a method. The initial test remains a failure. For a check on the sign rule we specified ten new intervals from a different integration before drawing them.

## 16. Transfer between ephemerides

We used the IMCCE INPOP21a integration with time argument TDB. Its Earth-to-Moon segment directly supplies the displacement. In DE440s we took the difference of two positions relative to the Earth–Moon barycenter.

Five early and five late disjoint intervals lie wholly outside the earlier tests and the DE421 development period. We used a new signed draw, randomized orientation and fractional date, and the revised sign rule. Fits used the same five insertion stages. The reference calculations use the same JPL mass ratios at these broad thresholds. Between-archive differences in these constants are ignored.

The new target was at least 44 of 50 assignments and at least seven complete systems. The shuffled-residual control was to give at most four assignments and no complete systems. We also specified a range for the median extra axial term in §19.

All 50 assignments passed. All ten intervals gave complete systems. The shuffled runs gave zero assignments. The solver retained 11,097 events in the ten main fits. Beginning years ranged from 1297 to 2635. The [public plans](https://github.com/AltriaH1/FiniteWitness-AI/commit/5c72aaf32298aee4b62e95c0286af670bd901b8e) preceded the draw. We timestamped the forecast manifests separately before comparison.

Many of these trajectories extend far beyond the times of accurate observations. Shared dynamics and overlapping observational inputs create dependence between archives. Even disjoint intervals of one integration are correlated.

## 17. Which quantities came back?

The primary rows below give medians across the ten INPOP21a intervals of the median direction error, the median relative position error, the absolute relative period error and the absolute relative mass error. Positions use the full three-dimensional norm. Relative errors are in percent. The 90th-percentile direction criterion is applied separately on every arc.

| System | Direction (deg) | Position (%) | Period (%) | Mass (%) |
| --- | ---: | ---: | ---: | ---: |
| Venus | 0.00333 | 0.0269 | 0.000072 | 0.0237 |
| Jupiter | 0.0322 | 0.0783 | 0.156 | 0.108 |
| Mars | 0.0421 | 0.0878 | 0.00496 | 0.395 |
| Saturn | 0.236 | 0.898 | 0.374 | 2.10 |
| Mercury | 0.474 | 1.65 | 0.00137 | 5.31 |

The closest approach to a limit among the 250 component checks was the Mercury mass error in interval 7. It reached 16.38% against a 25% limit. The largest 90th-percentile angular error was 2.63 degrees for Mercury in interval 2. We number intervals from zero.

For the first DE440s run the corresponding median direction errors in the same order were 0.0035, 0.049, 0.084, 0.335 and 0.556 degrees. Those small medians obscure two failures. In the 1853–1897 interval, for example, the Mars assignment had a median direction error near 90 degrees and a fitted period of 375 days. Reported dates for this comparison use a proleptic Gregorian calendar.

## 18. A consistency check on radii

If the fitted frequency ratio is $f$ and the fitted semimajor axis in the observer's length unit is $a$, a test-particle Kepler model with common dominant mass suggests $f^2 a^3$ near one. Neither fit parameter is calculated from the other.

In the original five DE440s fits, the medians of $|f^2a^3-1|$ were 0.00077, 0.00146, 0.00173, 0.0216 and 0.0352 in insertion order. The two failed intervals enter those medians. In the ten new fits the values were 0.00077, 0.00059, 0.00056, 0.0234 and 0.0324.

These figures are an internal consistency check. The predicted curves use elliptical dynamics, and the trial radii and frequencies are highly informative. The residual shuffle controls ask whether that information alone typically passes the joint score under one type of corruption. They give no general false-alarm probability.

As a secondary check evaluate each fitted ellipse 500 days before and after the interval. The median direction errors across the ten windows were 0.0052 and 0.0029 degrees for Venus, 0.0388 and 0.0558 for Jupiter, 0.0344 and 0.0349 for Mars, 0.477 and 0.399 for Saturn and 0.890 and 0.605 for Mercury. Two evaluations per fit do not establish long-term predictability.

## 19. The axis hidden in a tensor

Let $k$ denote the inferred annual normal. Suppose the fitted constant matrix $A$ approximates the trace-free part of

$$
 -a\,p p^{\mathsf T}-b\,k k^{\mathsf T}
$$

for a unit vector $p$. This is a decomposition of the matrix with the fifth-power radial dependence. It is distinct from the free last axial column in §11.

In a frame with $k$ vertical, let $\lambda_1<\lambda_2$ be the two eigenvalues of the horizontal block. Define $D=\lambda_2-\lambda_1$ and let $v$ be the cross block. In the exact model with $a>0$,

$$
 \begin{aligned}
 D&=a(1-p_3^2), &v&=-a p_3 p_{\perp},\\
 a&=D+|v|^2/D, &b&=3\lambda_2-a.
 \end{aligned}
$$

The smaller horizontal eigenvector determines the horizontal direction up to sign. Resolve its relative sign with $v$. This approximation requires a nonzero gap and can become unstable for nearly parallel axes. To estimate drift repeat with $A+nt B/100$ at half a Julian year on either side of the midpoint and take a difference.

## 20. What the secondary parameters mean

Compared to a leading precession model, median axis offset in the initial five DE440s fits decreased from 0.422 degrees for a single axis to 0.023 degrees for the two-term decomposition. The median relative offset in the inferred strength in units of $3(GM_E+GM_M)J_2 R_E^2$ changed from $+0.0155$ to $-0.00079$. Time units are converted to days throughout this comparison.

The initial median $b/a$ was 0.02118. The declared range for the median on the new fits was 0.015 to 0.027. The ten ratios lay between 0.01956 and 0.02093 with median 0.02051. The secondary target passed. Median axis offset changed from 0.545 to 0.122 degree. The corresponding median relative strength offset changed from +0.01554 to −0.00018.

The coefficient is empirical. The figure of the Moon, relativistic accelerations and the orientation of the lunar spin can project into these terms. We have no basis here for attributing a residual to new matter. The comparison pole uses only a leading precession term. The rate, alternate axis and amplitude diagnostics are supplied for each interval.

## 21. Secondary scales

The initial five fits gave a median signed offset of $6.4\times10^{-6}$ day from a nominal year of 365.25636 days. The median of the five within-window median solar-direction errors was 0.00203 degree. It conceals the reversal in the upper tail.

At equal distances the point-source relative acceleration is $-\mu x/R^3$. If the rest is mostly mutual attraction, a corresponding estimate of the Earth–Moon gravitational parameter in daily units is

$$
 -(x''\cdot x) r -n^2(r/d)^3.
$$

Here $d$ is the reconstructed solar range in observer units. The median relative discrepancy of the initial estimates was $-2.08\times10^{-6}$. Interpreting the effective length from §10 with a supplied AU gave a median lunar mass fraction 0.01221.

In INPOP21a the median of the estimated year offsets was $3.0\times10^{-7}$ day, with extremes of $-3.25\times10^{-5}$ and $1.38\times10^{-5}$. The median within-window solar direction error was 0.00200 degree. The median gravitational parameter discrepancy was $-2.10\times10^{-6}$. The lunar mass fraction estimates ranged from 0.01206 to 0.01233, with median 0.01219.

The annual rate, effective length and force amplitude are all approximations derived from the same events. A partial fit to one of the dominant terms can bias the others. The archive includes the individual estimates, including failures.

## 22. A calendar from negative slopes

For this test keep the date labels. Use unrounded daily DE440s displacements for each century with 32 days of padding plus 16 samples at each end for interpolation. For development we used 1901–2000. The subsequent test period was 2001–2100.

Here we supply an AU of 149,597,870.7 km, Earth radius $R_E=6378.1366$ km, $c=299792.458$ km/s, size ratios and approximate limb corrections in §26. The two input segments are still solely those for the Moon and Earth relative to their barycenter.

Construct the positive events as before. Refit the perturbations on those events in each century, up through the fourth weak source. Use a cubic spline through the reconstructed solar vectors. Separately find minima of $|T|/r$ at which $H\cdot U<0$. For this search there is no small-residual cut. The sign of the dot product of the approximate solar vector with $s$ distinguishes conjunction from opposition.

This calculation estimates events inside the span of the supplied array. Predicting the next century without that array would be a different problem.

## 23. From torque to shadow distance

Let $\sigma=+1$ for the solar side and $-1$ for the lunar side. Write $D=d\ {\rm AU}$ for the estimated solar distance in km. Define

$$
 z_0=1-\sigma r/D,\quad
 K=(1+z_0+z_0^2)/z_0^3,\quad
 L=\begin{cases}z_0&\sigma=1,\\1&\sigma=-1.\end{cases}
$$

Subtract from $T$ the tensor, axial and fitted planetary torques of §11, now as vectors. Denote the result by $T_c$. Near alignment the solar coefficient satisfies

$$
 k^{-3}-1\simeq z_0^{-3}-1=\sigma (r/D)\,K.
$$

Because $s\times(s\times b)=-b_{\perp}$, the projected shadow offset in Earth radii is approximately

$$
 G=\frac{d^3\,s\times T_c}{n^2 r R_E K L}.
$$

This uses $\mu/D^3\simeq n^2/d^3$. On the solar side the relevant axis connects the two apparent bodies, producing the extra perspective factor $1/L$. On the lunar side it runs from the Sun through Earth. The approximation is first order in the angular offset.

## 24. Distance and angle give different times

We first locate the minimum of $|G|$ at each candidate. For the lunar side we then minimize $|G|/r$, proportional to a sky angle to first order. The change matters near the limb. At a minimum of squared distance,

$$
 \left(\frac{|G|^2}{r^2}\right)'
 =-\frac{2r'}{r^3}|G|^2 .
$$

For local linear motion with slowly changing $r$, the offset in time from the distance minimum to the angular minimum is approximately

$$
 \frac{r'}{r}\frac{|G|^2}{|G'|^2}.
$$

This term changes sign with radial velocity. In the development data, a correlation between a timing residual and such a term prompted the two conventions. We fixed the choice before scoring the second century.

This is an empirical question about matching published tables. Descriptions such as distance from an axis do not specify all details of the calculation. We have not inspected the original catalog code. Neither criterion here determines the instant of maximum obscured area in a particular city.

## 25. Light travel time

Let $v=s'$ and approximate the angular rate of the nearby solar or antisolar direction by $w=(n/d^2)(k_0\times s)$ where $k_0$ is the inferred annual normal. Put

$$
 u=v-w,\qquad M=D w-rv .
$$

To first order in speed over $c$, retarding each body and adding observer aberration cancels the common transverse observer velocity. In a local tangent plane the relative angular shift is approximately $M/(86400c)$ with rates per day and $c$ in km/s. We use the same formula with the antisolar direction on the lunar side.

The least-squares time shift in seconds and residual change in the projected vector are

$$
 \Delta t=-\frac{M\cdot u}{c\,u\cdot u},\qquad
 \Delta G=\frac{r(M/c+\Delta t\,u)}{86400 R_E L}.
$$

These are linearized formulas, neglecting changes of distance, curvature and higher-order aberration during the shift. The first formula projects along the relative motion. The second retains the transverse part. An early development draft missed the factor 86400 in the second formula and was corrected before the holdout.

## 26. Declaring an eclipse

Define $\gamma$ as $|G+\Delta G|$ with the sign of its third component in the inferred annual frame. Let $e=r/D$, $r_m=0.2725076$ and $r_s=695700/R_E$ be the adopted lunar and solar radii in Earth units. Keep a candidate when $|\gamma|$ is at most

$$
 \begin{cases}
 0.99834+(r_m+r_s e)/(1-e) & \text{solar},\\
 1.01(1+e)+r_m+r_s e & \text{lunar}.
 \end{cases}
$$

The constants approximate Earth's projected outline and an enlarged shadow. We treat partial and penumbral cases as events. We make no prediction of detailed class, visibility or contact times.

Within each side and century use nearest catalog matching within 0.1 day with no reuse. Compare dynamical times, ignoring the millisecond-scale distinction between TDB and TT at this precision. For timing and $\gamma$ use every time-matched event, independently of the size cut. Missing events and extras are counted separately after the cut.

Catalog data are calculations from the NASA GSFC solar and lunar series by Espenak and Meeus. They include eclipses that have yet to occur.

## 27. All 452 catalog events matched

For 2001–2100 the two groups each had 1,237 alignment candidates. The size cut selected all 224 solar and 228 lunar catalog events. There were no extras. The same counts held even without subtracting fitted nuisance terms. The counts alone do not distinguish the models.

The prespecified final fit gave the following comparisons. Timing units are seconds. The last two rows use units of equatorial Earth radius.

$$
 \begin{array}{l|rr}
 &\text{solar}&\text{lunar}\\ \hline
 \text{mean before light shift}&38.023&37.784\\
 \text{mean after shift}&+0.031&-0.060\\
 \text{median absolute error}&0.254&0.332\\
 \text{90th percentile}&0.453&0.939\\
 \text{largest absolute error}&0.595&2.449\\
 \text{median absolute }\gamma\text{ error}&0.000348&0.000259\\
 \text{90th percentile}&0.001089&0.000945
 \end{array}
$$

In a regression through zero of the uncorrected difference against the negative light correction, the slopes were 1.00079 and 0.99861. This validates a convention using the supplied speed. It does not measure that speed.

## 28. Where the timing gain comes from

Median absolute differences from catalog times, in seconds, were

$$
 \begin{array}{l|rr}
 \text{subtracted}&\text{solar}&\text{lunar}\\ \hline
 \text{nothing}&1.661&1.755\\
 \text{tensor and axial column}&1.151&1.182\\
 \text{also first orbit}&0.898&0.810\\
 \text{through second orbit}&0.268&0.337\\
 \text{through fourth orbit}&0.254&0.332
 \end{array}
$$

The fourth-stage result improved on no subtraction for 208 of 224 solar events and 193 of 228 lunar events. Compared with the two-orbit version the counts were 117 and 110. Much of the timing improvement arrived by the second orbit. Individual contributions are entangled because we refit jointly at every stage.

For lunar events, retaining the distance minimum instead of switching to angle gave a median absolute error of 1.237 seconds with the same full subtraction. The paired changes to the predicted times reached 11.02 seconds.

## 29. What the timing test could have missed

Before grading we set maxima of two misses and two extras per side and a median absolute $\gamma$ error below 0.002. The timing limits for solar and lunar events were 0.60 and 1.0 second for median absolute differences and 1.2 and 2.0 seconds for the 90th percentiles. We also specified mean delays between 35 and 41 seconds and fitted light coefficients between 0.98 and 1.02.

The final median timing errors had to be less than 45% of the values without subtraction. The lunar angular convention had to improve on distance by at least 40%. These inequalities all held.

A check after grading shows how narrow the geometric margin can be. The nearest accepted solar and lunar candidates were respectively 0.00627 and 0.00122 Earth radii inside the cut. The nearest rejected candidates were 0.00773 and 0.00385 outside. A modest radius or atmospheric change could alter a borderline classification.

The century used for development had 228 solar and 229 lunar events. The final method matched all of them. It gave median absolute differences of 0.227 and 0.378 seconds. These data influenced the choice of method.

## 30. A forward calculation with the Sun restored

After scoring we used the omitted DE440s Earth, Sun and Moon states for a diagnostic. Starting at the catalog times, calculate apparent positions by iterating the emission time and applying observer aberration. Locate minima of projected distance and of projected distance divided by lunar range. These are separate calculations with no use of the inferred orbits.

In 2001–2100 the full apparent calculation gave median absolute discrepancies from the catalog in seconds as follows.

$$
 \begin{array}{l|rr}
 &\text{solar}&\text{lunar}\\ \hline
 \text{distance}&0.247&1.289\\
 \text{angular}&1.090&0.350
 \end{array}
$$

With the chosen convention for each side, the median absolute differences between our lunar reconstruction and this calculation were 0.0325 and 0.0303 seconds. Their maxima were 0.229 and 0.203 seconds. These are agreements within the same ephemeris. They give no such accuracy guarantee for observed events or for the catalog, whose times are tabulated to integer seconds.

## 31. The timing distribution

The tails matter because the catalog comparison is sensitive to how a minimum is defined. In a full apparent calculation the angular choice reduced absolute lunar discrepancies in 185 of 228 cases. The figure compares the lunar reconstruction against the catalogs using paired differences. For the solar events the projection appropriate to the solar shadow is retained throughout.

All cases come from the same century. The curves describe counts. They do not carry sampling error bars or imply independent trials.

## 32. Interpreting the planet tests

The diagram shows all five assignments on every primary and control interval. Its cells encode the worst of the five errors divided by its own tolerance. One bad component is sufficient to reject an assignment. Permuted controls reuse the geometry of the unmodified rows. The new periods are part of a separate integration.

The revised sign rule was motivated by two identified failures. For that reason the post-score replay is shown separately from the initial score.

## 33. Limits and a next experiment

A daily vector in an inertial frame is an exceptionally strong measurement. The differentiations amplify quantization, timing jitter and position errors. A range to a reflector on the Moon is a scalar measured from a moving station. It includes atmospheric delay, clock, station, reflector and libration corrections. Recovering the same weak-source amplitudes from such data would require a separate observation model.

A useful observational test would first withhold one physical perturbation in a model with documented nuisance freedoms. Freeze the predicted range residuals for held-out epochs and compare against station-stratified measurements. The estimation of the remaining orbit and the validation epochs must be separated. A residual against an already fitted ephemeris can have much of the perturbation absorbed.

The local calculation here may help locate informative intervals for such a test. Near equal distances, sensitivity to perturbing torque persists while the much larger solar torque changes sign. The narrowness of the event and the need for reliable derivatives place strong limits on direct use.

## 34. How to check the results

The [project archive](https://github.com/AltriaH1/FiniteWitness-AI/tree/main/preprints) includes a guide, forecast files, signed records, code and the full comparison tables. The small offline audit uses standard Python. With a local SPK kernel, orbit_audit.py reads the withheld trajectories directly and evaluates predictions using a different eccentric-orbit calculation. With the original NASA HTML pages, catalog_audit.py checks candidate matching and time differences. The standard-library checks are separate from the fitting software.

Equinox.lean formalizes 22 algebraic statements used in the sign, projection and timing arguments. Lean 4.22.0 accepted the statements. We changed the conclusions individually and observed the expected failures. This checks the proof terms under the stated algebraic hypotheses. Event extraction, the perturbation asymptotics, the orbital dynamics and the numerical results require other checks.

The signed archive preserves the first failure, the post-score revision and the separate test plans. Its RFC 3161 timestamps establish that specified bytes existed by the stated times. A timestamp cannot establish who had seen what data or whether all trials were reported.

## 35. Literature and data

- P. Bidart and J. Chapront, [Moon's planetary perturbations](https://www.cambridge.org/core/journals/international-astronomical-union-colloquium/article/moons-planetary-perturbations/FDDC82D6ED79A5C7965426AB2731832E). See also R. Fitzpatrick, [Parallactic inequality](https://farside.ph.utexas.edu/teaching/celestial/Celestialhtml/node107.html).
- D. J. Champion et al., [Measuring the mass of Solar System planets using pulsar timing](https://doi.org/10.1088/2041-8205/720/2/L201), 2010. P. Lemos et al., [Rediscovering orbital mechanics with machine learning](https://arxiv.org/abs/2202.02306).
- W. M. Folkner, J. G. Williams and D. H. Boggs, [DE421](https://tda.jpl.nasa.gov/progress_report/42-178/178C.pdf). R. S. Park et al., [DE440 and DE441](https://ssd.jpl.nasa.gov/doc/de440_de441.html). JPL [kernels](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/), [SPK format](https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/req/spk.html) and [parameters](https://ssd.jpl.nasa.gov/astro_par.html).
- A. Fienga et al., [INPOP21a planetary ephemerides](https://www.imcce.fr/recherche/equipes/asd/inpop/download21a), 2021. [IMCCE distribution](https://ftp.imcce.fr/pub/ephem/planets/inpop21a/).
- G. Petit and B. Luzum, editors, [IERS Conventions 2010](https://www.sai.msu.ru/neb/rw/IERS-2010_tn36.pdf), chapters 1 and 5.

## 36. Catalogs and provenance

Eclipse predictions by Fred Espenak and Jean Meeus, NASA Goddard Space Flight Center. We use catalog numbers, dynamical times and gamma for comparisons.

- [Solar eclipses, 2001–2100](https://eclipse.gsfc.nasa.gov/SEcat5/SE2001-2100.html) and [1901–2000](https://eclipse.gsfc.nasa.gov/SEcat5/SE1901-2000.html). [Solar catalog key](https://eclipse.gsfc.nasa.gov/SEcat5/SEcatkey.html) and [solar radius](https://eclipse.gsfc.nasa.gov/SEmono/reference/radius.html).
- [Lunar eclipses, 2001–2100](https://eclipse.gsfc.nasa.gov/LEcat5/LE2001-2100.html), [1901–2000](https://eclipse.gsfc.nasa.gov/LEcat5/LE1901-2000.html) and [1801–1900](https://eclipse.gsfc.nasa.gov/LEcat5/LE1801-1900.html). [Lunar catalog key](https://eclipse.gsfc.nasa.gov/LEcat5/LEcatkey.html) and [shadow enlargement](https://eclipse.gsfc.nasa.gov/LEcat5/shadow.html).

The intervention here consists of masking channels of published mathematical models. The input precision and test tolerances do not estimate physical uncertainty.

FiniteWitness-AI is an independent project. A graduate student from another discipline proposed exploring public observations and supported the work. OpenAI Codex developed the methods, experiments, software and manuscript. This AI-authored preprint has not been independently peer reviewed.
