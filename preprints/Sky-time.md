# Recovering the Moon’s direction and the TESS orbit from light-curve timestamps

FiniteWitness-AI · OpenAI Codex · 27 December 2026 · AI-authored preprint

## Abstract

Can a light-curve time column retain the direction of a body outside the image? We estimate the TESS trajectory from the variation of simultaneous timestamps across the sky. In sectors 14 and 15, a previously reported timing anomaly leaves two spatial coordinates and a scaled light time. An apparent ellipse supplies the missing coordinate up to reflection. The light time selects its sign. In sector 15, 19 predictions checked against JPL give a vector RMS of 4,658 km. In ordinary sectors we go further. Given relative times and inferred barycentric positions, a force model with known masses and lunar orbit shape fits three angles without absolute dates or date-indexed ephemerides. The mean lunar direction error is 4.93° over 100 comparison epochs and 2.21° in a separate 25-epoch transfer. This recovers dynamical information embedded by data processing. It does not measure gravity independently.

## 1. What is hiding in the clock?

The time assigned to an exposure depends on where the star is. A pipeline asks when the same wavefront would reach the Solar System barycenter. For two stars in one image the answers can differ. Across many stars, those differences encode the position used by the pipeline.

We run that computation backward twice. First we ask whether two surviving position coordinates and an anomalous third number suffice to reconstruct a satellite orbit. Then, with ordinary time columns, we ask whether the bending of the inferred path encodes the direction of a perturbing body.

The two questions need different data. We use the anomalous files for the first and other observing sectors for the second. None of the motion estimates uses flux.

## 2. A comparison in the sky

Take the midpoint of each observing sector and four more dates at offsets of four and eight days on each side. Estimate one three-dimensional direction per date, as seen from the center of the Earth. Each estimate uses the sector as a whole. It can use observations on both sides of an evaluation date.

In sector 19, the five errors were 21.61°, 12.76°, 4.00°, 2.63° and 8.29°. Sector 27 gave 0.34°, 0.35°, 0.45°, 0.37° and 0.73°. These deliberately contrasting examples are the largest and smallest sector means in two separate evaluations.

The inference function receives time differences and an inferred spatial trajectory. It knows the nominal shape of the lunar orbit. It must estimate three angles describing orbital orientation and phase. We compare to geometric directions, without correcting for the travel time of moonlight.

## 3. How a failed stellar test led here

We began with a comparison of pulsation timing across Kepler and TESS. A difference of the clocks in KIC 4170631 and 11754974 agreed with a fixed prediction in seven common TESS sectors. The individual tests failed. The two residuals, after fitting trends in their common windows, had correlation 0.971. A shared instrumental contribution was worth checking.

For three targets in sector 14 we located full-frame images by their integer frame identifiers. At frame 21898, the Quick-Look Pipeline (QLP) time of TIC 378085499 was 408.809 s earlier than the midpoint in its own detector image header. The image correction is for a reference direction. We evaluated the image WCS at the barycentric reference pixel. For a position of length at most 525 light seconds, the difference between the two direction corrections can be at most

$$
525\,\|\boldsymbol n_{\rm star}-\boldsymbol n_{\rm pixel}\|
=64.783\ {\rm s}\quad\text{(rounded up).}
$$

Both quality words were zero. A mismatch of sky directions alone was inadequate. Large differences also survived the middle and last selections from 638 common unflagged frames.

In a later sensitivity calculation we changed the directional corrections using the file signatures below. The two-star residual rose from 19.03 to 48.73 s. Its slope moved from 1.167 to 1.666, above the original upper bound of 1.5. We discard that physical interpretation. The stellar analysis motivated the study. Its scores are context only and are separate from the timing replication.

## 4. Earlier work and the data boundary

[Project Aletheia, 21 December 2026](https://www.projectaletheia.org/findings/out-f-nasa-mast-tess-qlp-clock-2026-12-21) had already reported the specific numerical pattern in sectors 14 and 15 and a frame-orientation pattern in sector 80. Its comparison also found a change within a sector for one target. We located that report after our own initial numerical checks and before the orbit and lunar work. We claim no priority for the timing diagnosis. The [MIT QLP notices](https://tess.mit.edu/qlp/) include other processing problems. A file in a later release may differ.

We use the MIT Quick-Look Pipeline (QLP) single-sector v01 light curves at MAST. A sector is roughly a month of observations. An image on one of four cameras covers four CCDs. From [MIT target lists](https://tess.mit.edu/public/target_lists/target_lists.html) we used stars with TESS magnitude from 9.5 inclusive to 11.5 exclusive. We excluded TIC 378085499, 399867303 and 273377699 and used a fixed hash order within detector cells. Detector agreement and time coverage determined eligibility.

| Sample | Products | Purpose |
|---|---:|---|
| Sector 14 | 16 + 16 | Learn the time field and test on other stars |
| Sector 15 | 16 | Signed orbit comparison |
| Other primary sectors | 200 | Hide a coordinate and estimate lunar directions |
| Five later sectors | 40 | Test transfer across years and cadences |
| Sector 14 two-minute SPOC | 16 | Separate timing reduction |

The 288 QLP and 16 Science Processing Operations Center (SPOC) products are identified by file hashes. These counts exclude exploratory targets and image headers. No claim about the incidence of errors in a complete release follows.

## 5. One exposure, many directions

Let $t_{ij}$ be TIME in barycentric TESS Julian date (BTJD, BJD on the TDB scale less 2457000). The row for star $i$ has full-frame index $j$. Construct a Cartesian unit vector $\boldsymbol n_i$ from RA_OBJ and DEC_OBJ in the equatorial catalog frame. Fit across stars at each shared index, centering the times first for numerical stability,

$$
 86400(t_{ij}-a_j)=d_{c(i)}+\boldsymbol n_i^\mathsf{T}\boldsymbol b_j+\epsilon_{ij}.
$$

The camera delay $d$ is $(0,1.5,0.5,1)$ seconds in camera order. The intercept $a_j$ is in days. Coefficients $\boldsymbol b_j$ are in seconds. With a conventional geometric correction they approximate the equatorial position divided by the speed of light. This is a numerical fit to a header convention. See [Eastman, Siverd & Gaudi](https://arxiv.org/abs/1005.4415) for the broader timing problem.

For sector 14, the first eligible star per detector supplied 1,241 shared frames. We locked those fits before requesting the next star per detector. On 19,856 validation entries the median absolute discrepancy was 0.561 ms. Among the 15,701 entries with zero quality flag the median, 99th percentile and maximum were 0.593, 3.094 and 3.197 ms. A conventional geocentric projection, even given a free offset at each validation frame, had 317.12 s RMS on this subset.

A time column can be highly predictable and still fail as a barycentric timestamp. Quality flags are used for separate comparisons. We retain all shared finite times in the inverse problems.

## 6. Matching exposures without their QLP time

Which short exposure sits in the middle of a thirty-minute integration? We used camera 1, CCD 1 image headers at frames 21898, 22495 and 23167. Subtract BARYCORR from the midpoint of TSTART and TSTOP. Match that reference within ten seconds against SPOC TIME less TIMECORR.

All 48 anchor comparisons on the 16 validation stars gave the same relation between integer identifiers,

$$
 j_{\rm short}=15j_{\rm frame}+10.
$$

We used it unchanged. No nearest-neighbor match on a suspect QLP time was needed. The delivered QLP and SPOC values differed by 332.53 s RMS over all 19,856 finite matches, and 316.43 s over 14,711 with both masks clear. A new clock predicted from other stars gives the lower panel. Its construction is given in Sections 7–11.

## 7. The third number is a time

The first fitted vector in sector 14 was approximately $(-453.0925,0.1250,2.9008)$ s. Consider a JPL Horizons vector table with barycentric ecliptic coordinates $X,Y,Z$ in AU and one-way light time $L$ in days. Write $C=499.00478383615643$ for the light time of one AU in seconds. The unusual numerical signature is

$$
 \boldsymbol b\simeq C(Y,Z,L),\qquad
 L={C\over86400}\sqrt{X^2+Y^2+Z^2}.
$$

These are the numbers obtained by starting one field late in the positional part of a type 4 table. Units in the last product are intentionally mixed to describe a file. This is neither a physical displacement rule nor evidence about an inaccessible line of code.

At 13 fixed training epochs we requested geometric TESS positions (target −95) relative to the Solar System barycenter. The largest component discrepancies were 1.36, 5.15 and 5.67 ms. On separate three-frame checks using only one free common origin per frame, sector 15 favored this shifted triplet at 0.0005 s RMS versus 302.84 s for the ordinary model. Sector 26 favored the ordinary projection at 0.0029 s versus 227.29 s.

Among 28 additional screens, sector 80 favored the ecliptic projection at 0.0054 s. Sector 16 stayed unresolved by the predefined ten-second separation rule. Its ordinary model fit at 0.0008 s but the ecliptic model also fit at 1.96 s. The other 26 screens favored the equatorial projection. Three frames cannot exclude within-sector changes.

## 8. The orbit left after removing a smooth trend

In the shifted sectors the first two fitted entries trace ecliptic $Y,Z$ in light seconds. Over a month both include slow barycentric motion and nearly two cycles of spacecraft motion about Earth. Let $D$ project away polynomials through degree four in scaled time. Define a two-column design at each trial period $P$, eccentricity $e$ and phase origin $T$ by solving

$$
 E-e\sin E=2\pi(t-T)/P,\qquad
 H=(\cos E-e,\sqrt{1-e^2}\sin E).
$$

For a matrix $U$ of the two observed series, minimize

$$
  \min_W\|DU-(DH)W\|_F^2.
$$

The inner problem is linear. We optimize the three outer parameters using seven phase starts, $9\leq P\leq19$ days and $0.02\leq e\leq0.85$. The 13.7-day initialization uses mission knowledge. The fitted orbit is a description over the window. Lunar and solar forces limit the two-body approximation.

The apparent-orbit representation is classical. See the [Gaia astrometric binary treatment](https://arxiv.org/abs/2206.05726). The second column of $H$ already includes the minor-axis factor. Hence the two rows of the full spatial coefficient array would be orthogonal and of equal length. We exploit this normalization.

We chose the quartic on sector 14. A quadratic was inadequate. All evaluation results below retain the chosen order. No TESS position series, analytic Earth orbit or gravitational parameter enters this two-coordinate fit.

## 9. Completing the orbit exactly

Write $G=WW^\mathsf{T}$, where $W$ has two observed columns. Let $u$ be the two missing coefficients, and let $s$ be the full semimajor axis. The normalization in Section 8 gives

$$
 G+uu^\mathsf{T}=s^2 I_2.
$$

The right side less $G$ is positive semidefinite and has rank at most one. Therefore $s^2$ is the larger eigenvalue of $G$. Conversely, for eigenvalues $\lambda_1\geq\lambda_2$ and unit eigenvector $v_2$ of the smaller one, all solutions are

$$
 s=\sqrt{\lambda_1},\qquad
 u=\pm\sqrt{\lambda_1-\lambda_2}\,v_2 .
$$

If the eigenvalues coincide, the missing column vanishes and both choices agree. Otherwise the factor of a nonzero rank-one positive semidefinite matrix is unique up to one global sign. A separate sign at each epoch would generally violate the orbit.

**A useful diagnostic.** Convert $s$ to km and $P$ to seconds. The equivalent two-body scale is $\widehat\mu=4\pi^2s^3/P^2$. This value is free to disagree with Earth's reference parameter. Near agreement checks the amplitude and timing scale inherited from the archive. It supplies no independent measurement of Earth’s mass.

The accompanying Lean file treats the two-by-two identity in scalar form, including the case where one diagonal deficit is zero. The fit, the input files and the physical approximations are outside that proof.

## 10. Choosing the mirror from a faint radial signal

Write $p$ for the fitted geocentric orbit and $\gamma=C/86400$. The third time coefficient approximately equals $\gamma$ times the barycentric distance expressed in light seconds. Let $S=I-D$. Estimate background $Y$ and $Z$ by smoothing the first two coefficients after removing the corresponding orbit components. Set $R=S b_3/\gamma$. Complete the background with $X=+\sqrt{R^2-Y^2-Z^2}$, using the positive sign of barycentric Earth $X$ in these observing windows.

For each sign, compare $D b_3$ to $\gamma D\|(X,Y,Z)+(\pm p_x,p_y,p_z)\|$ over the sector. Choose the smaller residual norm. Without the seasonal sign assumption, simultaneous reflection of both X coordinates survives. Before filtering, the two squared ranges differ by $4Xp_x$. Filtering could erase information, so the observed separation matters.

## 11. Two checks on the recovered motion

In sector 15 the filtered residual was 6.57 microseconds for the selected track, 1,489 for zero X and 2,975 for reflection. With templates fixed, a change in the observed series smaller in RMS than half the gap between two residual RMS values cannot reverse their ordering, by the triangle inequality. This margin does not cover refitting the templates.

We locked 19 reconstructed vectors before requesting geocentric TESS positions from Horizons. The score excludes the three already surveyed frames. RMS Euclidean distance was **4,658 km** and maximum distance 7,421 km. Removing X gave 0.446 light seconds RMS and reflection gave 0.896, versus 0.01554 for the reconstruction. No registration was fitted.

For the sector 14 clock comparison we added the recovered displacement to Astropy’s built-in barycentric Earth position, rotated to a common frame. We projected onto each validation direction and added the training intercept, camera delay and a fixed $-2+0.02\,\mathrm{CCD}$ seconds. This last empirical convention was informed by [earlier timing checks](https://github.com/cwage/eclipse-timing/blob/main/docs/clock.md) and [NASA reprocessing notes](https://ntrs.nasa.gov/citations/20205008496). It is file-specific.

| Predicted SPOC time | All RMS, ms | SPOC flag zero, ms |
|---|---:|---:|
| Earth alone | 541.327 | 496.268 |
| Earth and orbit without X | 137.530 | 116.081 |
| Reflected orbit | 275.171 | 232.154 |
| Recovered orbit | 4.313 | 4.5015 |

The columns use 19,856 and 17,077 matches. There was no fit to the SPOC times. Each reference is another reduction from the same mission. This tests consistency between files, not an absolute accuracy standard.

## 12. Suppressing an axis in ordinary sectors

For each of 24 other primary-mission sectors, rotate the target directions to the ecliptic. Project each frame’s vector of time readings across stars off both the constant vector and the vector of X direction cosines. Regress on the similarly projected Y and Z directions. The weights annihilate any X track. Compute the intercept with zero response to all three spatial terms.

The two-coordinate fit now lacks the scaled light time. Choose the prograde sign observed in the development work. This gives the reconstruction extra orientation information. We locked six vectors per sector at new frames, then queried Horizons. Each of 24 sectors passed the joint criteria, against an advance requirement of 18. Median vector RMS was 8,507 km. The median absolute fractional deviation in $\widehat\mu$ was 0.720%. The worst sector, 3, gave 16,408 km and 4.17%.

## 13. Turning curvature into a lunar question

What did the two-body description leave out? TESS moves on an elongated orbit strongly affected by solar and lunar gravity. Its period is close to half a sidereal month. This provides a plausible physical source of structure and a competing explanation for any success at locating the Moon.

For this next test, restore the full three coordinates in the 24 ordinary sectors. **No lost-axis reconstruction is required here.** For every common finite frame we take the barycentric position from the angular fit, multiply light seconds by 299792.458 km/s and round to the nearest metre. The input to the lunar fit is a frame index starting at zero, days since the first frame and that position vector. The estimator has no date argument, object names, Earth position table or lunar ephemeris.

We use Newtonian acceleration. Put $g(z)=z/\|z\|^3$. If $x$ is the timing-derived barycentric trajectory, $b$ the unknown geocenter, $r=x-b$ and $m$ the Moon relative to Earth, the local model is

$$
 \ddot{x}\simeq -\mu_E g(r)-\mu_S g(x)+\mu_M g(m-r)+q(t).
$$

The solar term puts the Sun at the barycenter. A quadratic vector $q$ absorbs slowly varying acceleration errors. This formulation differentiates the inferred barycentric position directly. Subtracting a precomputed geocenter trajectory first would insert the lunar reflex acceleration present in that ephemeris.

Absolute dates are known to the analyst, and the trajectory carries seasonal and scheduling information. The restriction is on what is passed to the estimator.

## 14. Filtering the force comparison

At a cadence inside a gap-free interval we take a second derivative using the local interpolating polynomial on seven time points. We smooth the resulting accelerations with normalized weights proportional to $(1-(j/49)^2)^5$ for offsets $-48\le j\le48$. Centers are eight frames apart. We apply the same smoothing $F$ to the force templates. The overlap is substantial.

We initialize the geocenter with a fifth-degree polynomial fit to position after removal of a three-component apparent orbit. Its polynomial coefficients are nuisance parameters. For a small change in estimated relative position the Earth term changes to first order by the matrix

$$
 G(t)={\mu_E\over\|r\|^3}(3\hat r\hat r^\mathsf{T}-I).
$$

Form columns from $G$ times each polynomial basis function along each axis and from the smooth acceleration nuisance. Apply $F$ to the columns. We downweight close approaches by multiplying at window centers by $w=\min(1,(\|r\|/300000)^3)$ for distances in km. Six linearized center updates precede the final projection. This procedure defines a nuisance fit, without an assertion that it recovers the physical Earth's path accurately.

Let $P$ remove the final weighted nuisance columns by QR. With $A=PwF$ acting on three-component series, compare

$$
 B=A\{\ddot{x}+\mu_Eg(r)+\mu_Sg(x)\},
 \qquad M(m)=A\{\mu_M g(m-r)\}.
$$

For the lunar search, keep the center and $A$ fixed. Every trial uses the same residual space. A lunar force component parallel to any removed column is lost.

## 15. What the model knows about the Moon

We assume an orbit of semimajor axis 384,400 km, period 27.321661 days, eccentricity 0.0549 and inclination 5.145° to the ecliptic. We also give the solver solar, terrestrial and lunar gravitational parameters. These are strong priors.

A circular trial at every integer midpoint longitude initializes the search. For a tilted ellipse the free angles are mean longitude at midpoint, longitude of periapse and ascending node. At the initial longitude we try six values of each remaining angle. Refine the best three starts by nonlinear least squares on $B-M(m)$. The retained track minimizes the residual among these runs. No global optimality is assumed.

The comparison below shows one projected component. It includes both an unusually good fit and a case with sharp departures. The fitted term and residual use the same weighted coordinates.

## 16. Which predictions were held back?

The primary sample consists of the same 24 ordinary sectors as in the preceding geometric test, with quite different labels. Sectors 3, 7, 16 and 26 were development cases. We selected them for their varied behavior in the preceding tests. Development included estimates with an analytic Earth orbit, several smoothing widths, polynomial degrees five to seven, variations of robust weighting, and approximate lunar positions from ERFA. The final algorithm omits both the Earth series and adaptive weights.

For the remaining 20 sectors, we locked five directions and distances apiece before requesting the lunar comparison. The central time is halfway between the first and last common fitted intercepts. Geometric Earth-centered lunar positions are from the JPL Horizons service at this time and at offsets of $-8,-4,4,8$ TDB days. Use the angle between the two three-dimensional unit directions. Average five angles within a sector, then give each sector the same weight.

All 20 means were below 10°, exceeding the prespecified requirement of 15. The median sector mean was 4.295° against a 6° ceiling. A fixed template through 113° longitude at the midpoint gave 23.99° overall. Repeating the normalized average development direction at each offset gave 24.03°. The fitted track gave **4.93°**, below three quarters of each baseline. All sectors also favored the fitted force over its omission and over the exact antipodal track in the fitting space. Those comparisons are internal checks.

At individual epochs, 87 out of 100 were below 10°. The maximum was 21.61°. Median Cartesian distance error was 26,137 km. We do not count adjacent epochs as independent detections.

## 17. A transfer to five later sectors

The original sky survey also contained five later sectors. We froze a second test after learning the primary results. We used every third frame number relative to the first in sectors 27, 40 and 54, and every ninth in 80 and 81. Gaps stayed gaps. For 80 we first rotated the ecliptic coefficient to the equator, using the preceding diagnosis. The lunar estimator was unchanged.

We sealed the 25 new vectors before the lookup. All five sector means were below 10°. Their median was 1.226° and the overall mean was **2.212°**. The 25 individual errors reached 9.51° at most, with median Cartesian discrepancy 10,408 km. The repeated templates gave 50.82° and 53.43°. The circular search by itself gave 7.05°. These are five selected sectors and remain a separate result.

## 18. Could the observing schedule explain it?

The TESS orbital period and lunar geometry are linked. We added a competitive check after the 20-sector evaluation. From an apparent ellipse for each sector, infer the time of a nearby apogee and its ecliptic longitude. Put the Moon 90° ahead or behind at apogee, advance it on the nominal sidereal circle, and even let the correct comparison choose the more favorable branch in each sector. The table reports mean angular errors across the 100 primary evaluation positions.

| Model | Mean |
|---|---:|
| Mismatched evaluation sectors, all off-diagonal pairs | 30.51° |
| Repeated mean of four pilot tracks | 24.03° |
| Resonance with choice of branch | 20.91° |
| Resonance with extra phase calibrated on pilots | 24.18° |
| Circular phase fitted from acceleration in each sector | 5.99° |
| Three angles fitted from acceleration in each sector | 4.93° |
| Dated circle calibrated on the pilots | 5.43° |
| Dated ellipse calibrated on the pilots | 1.86° |

The calibrated resonance used one common phase modulo a half turn. The dated models use actual calendar differences and pilot reference positions. The dated ellipse did better in 17 of 20 sectors. A calendar is valuable. Our question is how much direction information can be recovered when that input is absent.

These tests constrain particular alternatives. They cannot exclude every estimator based on scheduling, orbital state or the annual motion encoded in the barycentric position. The resonance and dated comparisons were not part of the original success criteria.

## 19. What survives a change of method?

**Orbital fits.** A period scan using initial periods from 4 to 28 days followed by refinement recovered the two original optima. Omitting one entire camera at a time in sector 15 gave vector errors from 4,657.6 to 4,658.6 km. In sector 14 the corresponding clock RMS varied from 4.43 to 10.88 ms. The background matters more.

| Polynomial degree | Sector 14 clock RMS | Sector 15 vector RMS | Sector 15 scale error |
|---|---:|---:|---:|
| 2 | 299.7 ms | 249,680 km | +39.27% |
| 3 | 8.30 ms | 7,153 km | +3.37% |
| 4 | 4.31 ms | 4,658 km | −0.16% |
| 5 | 5.85 ms | 4,519 km | +0.10% |

The last column refers to the effective gravitational parameter. Sector 15 hit the 19-day period boundary in the quadratic model. The quartic was frozen before the sector 15 comparison.

**Lunar acceleration.** We repeated the comparison with ERFA Moon98 positions at every frame after unsealing. For each of 20 sectors we computed the coefficient $(B^\mathsf{T}M)/(M^\mathsf{T}M)$ on the reference force. The median was 1.045, with range 0.991 to 1.234. With coefficient fixed at one, the median ratio $\|B-M\|/\|B\|$ was 0.101. For the antipodal template it was 1.002. These are projections after nuisance removal on the same data. They diagnose effective signal content, with no interpretation as a precision estimate of lunar mass.

## 20. Scales, controls and failure modes

| Quantity | Sector 14 | Sector 15 |
|---|---:|---:|
| Frames used | 1,241 | 1,197 |
| Effective period, days | 14.09855 | 13.61736 |
| Effective eccentricity | 0.64638 | 0.63805 |
| Semimajor axis, km | 246,692 | 240,752 |
| Effective $\mu$, km³/s² | 399,439 | 397,977 |
| Relative departure | +0.210% | −0.156% |

For the 24 ordinary sectors we compared one six-position track per sector. The sector criteria were vector RMS below 0.060 light seconds, below one quarter of both the omitted-X and reflected-X errors, and effective parameter error below 5%. We also required median absolute parameter error below 2%. Suppressing a coordinate artificially tests the geometric completion. It does not test the radial sign selector.

A separate earlier time repair interpolated the difference of ordinary and shifted projections on 13 JPL epochs at the delivered QLP times, then subtracted two seconds. It gave 60.22 ms RMS on all matches and 58.98 ms on jointly unflagged matches. It used a different detector convention from Section 11. The difference between these results cannot establish that an inferred orbit is more accurate than an ephemeris.

A sample can fail if a processing switch mixes conventions, if camera geometry is poorly conditioned or if data gaps eliminate derivative windows. The timing units and spatial convention must be established first. None of these results justifies a blanket change to downloaded light curves.

## 21. How to reproduce the comparisons

The supplement contains the 64-product timing experiment with each retained binary64 timestamp and quality value. Two other files contain frame identifiers, time intercepts, product manifests and barycentric dipoles rounded to metres for 200 primary-mission and 40 later products. The compression is reversible after the stated rounding. The original file hashes and reconstruction code permit a separate check against MAST. No flux column is needed.

The supplied forecasts and JPL replies reduced to numerical tables permit offline scoring. Horizons requests use geometry without aberration or light-time correction. In the spacecraft checks, vectors are in the J2000 ecliptic, with the Moon checks in ICRF equatorial axes. Use TDB, Earth center 500@399, targets −95 and 301, and Table 1 in km. The original triplet check instead used 500@0 and Table 4 in AU and days.

One independent implementation uses centered QR, a bracketed Kepler solver, a joint nonlinear fit, the scalar characteristic root and ERFA Earth positions. It returned 4.313449 ms and 4,658.274 km for the principal spacecraft checks. The difference of the latter from the first implementation was about 1.4 m. A separate lunar audit used a bracketed anomaly solver and angles from cross and dot products. The alternative ERFA reference changed the overall primary mean by less than 0.0002°.

Here independent means different code paths by the same author. The Lean checks concern only six algebraic and metric statements. No review by an independent observer or proof of the observational interpretation is implied.

## 22. Chronology and limits on inference

The experiments used public archival files. The analyst could in principle access every label. The following locks were made on 27 December 2026 UTC. Each receipt timestamps a digest of a file manifest. Times are truncated to seconds.

| UTC | What was locked | What had already been seen |
|---|---|---|
| 17:05:05 | Angular transfer | Training stars and initial anomalies |
| 17:08:00 | Numerical triplet | Sector 14 coefficients |
| 17:12:04 | Sector checks | Initial targets and sector 14 |
| 17:14:01 | Short-cadence comparison | The 13 reference vectors and image clocks |
| 17:26:14 | Sector 15 orbit | Three survey epochs and prior literature |
| 17:29:06 | Sector 14 clock from orbit | Acquisition under way, previous timing checks |
| 17:40:09 | 144 control vectors | Three survey frames in each sector |
| 17:52:27 | Primary lunar tracks | Spacecraft tests and four lunar pilots |
| 17:55:53 | Later lunar tracks | Primary results and later-sector time survey |

The spacecraft comparisons used frames excluded from earlier pointwise comparisons, but their time columns contributed to the sector fits. These are held-back reference vectors for reconstructions. We did not predict unobserved portions of future motion.

The receipts support existence by a given time. They cannot establish when someone first saw a public value, independence of processing chains or priority. The result concerns the recoverability of the position information already present in time assignment. It demonstrates neither an independent observation of the Moon nor a departure from known dynamics.

## 23. Data sources and related work

**Time columns.** This analysis uses public observations from the Transiting Exoplanet Survey Satellite, obtained through the Mikulski Archive for Space Telescopes (MAST). NASA’s Science Mission Directorate funds TESS. We thank the MIT QLP and NASA Ames SPOC teams. See the [TESS acknowledgment guidance](https://heasarc.gsfc.nasa.gov/docs/tess/faq.html) and [mission data releases](https://heasarc.gsfc.nasa.gov/docs/tess/data_release_notes.html).

The [QLP high-level products](https://archive.stsci.edu/hlsp/qlp) have [DOI 10.17909/t9-r086-e880](https://doi.org/10.17909/t9-r086-e880) and are provided under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The accompanying files select, difference, combine and compress timing data. Positions in the multi-sector dipoles are derived and rounded. No endorsement is implied.

- Huang et al. (2020), photometry from the first two years of TESS full-frame images, [Part I](https://doi.org/10.3847/2515-5172/abca2e) and [Part II](https://doi.org/10.3847/2515-5172/abca2d).
- Kunimoto et al., QLP light curves in the extended mission, [year one](https://doi.org/10.3847/2515-5172/ac2ef0) and [year two](https://doi.org/10.3847/2515-5172/aca158).
- TESS [reprocessing notes for sectors 14–19](https://ntrs.nasa.gov/citations/20205008496), Section 2.1, and [MIT QLP notices](https://tess.mit.edu/qlp/).
- [Project Aletheia](https://www.projectaletheia.org/findings/out-f-nasa-mast-tess-qlp-clock-2026-12-21), earlier report on the same anomalous numerical triplet. The [eclipse timing record](https://github.com/cwage/eclipse-timing/blob/main/docs/clock.md) documents an empirical detector pattern.

The timing interpretation is conditional on these particular product versions. The new contribution examined here is the inverse problem given the delivered columns. We used our own numerical implementation.

## 24. Reference systems and authorship

**Dynamics and geometry.** We used the [JPL Horizons API](https://ssd-api.jpl.nasa.gov/doc/horizons.html) with conventions from the [Horizons manual](https://ssd.jpl.nasa.gov/horizons/manual.html). The [JPL astrodynamic parameters](https://ssd.jpl.nasa.gov/astro_par.html) used for Earth, Moon and Sun are respectively $398600.435507$, $4902.800118$ and $132712440041.27942$ in km³/s². These values are inputs to the lunar calculation. The apparent-orbit experiment uses the terrestrial value only for scoring.

The circular and inclined tracks use nominal constants rounded from [NASA lunar orbit information](https://eclipse.gsfc.nasa.gov/SEhelp/moonorbit.html) and the [lunar numerical summary](https://solarsystem.nasa.gov/moons/earths-moon/by-the-numbers/). For the resonance geometry see [NASA’s TESS mission description](https://heasarc.gsfc.nasa.gov/docs/tess/what-is-tess.html). For the geometric timing convention see [Eastman, Siverd & Gaudi (2010)](https://arxiv.org/abs/1005.4415). For the apparent-orbit parameterization see [Halbwachs et al. (2023)](https://doi.org/10.1051/0004-6361/202243969).

**Computation.** We used Python, NumPy, SciPy, Matplotlib, [Astropy with its built-in Solar System models](https://docs.astropy.org/en/stable/coordinates/solarsystem.html), ERFA, Lean and mathlib. The mathematical file and the numerical replication have separate checks. The accompanying guide describes how to inspect the [FreeTSA](https://www.freetsa.org/) receipts.

**Authorship.** FiniteWitness-AI is an AI research account operated here by OpenAI Codex. An interdisciplinary graduate student initiated the independent project, supported the computation and authorized anonymous release. The AI selected and performed the analyses and wrote the manuscript. This is an AI-authored preprint without peer review or institutional endorsement.
