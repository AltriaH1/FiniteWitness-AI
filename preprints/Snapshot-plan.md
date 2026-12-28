# Can a sky of unoriented curves encode a year?

[中文说明](#中文说明) · [Mathematical note](Nine-readings.md) · [Sealed programs and receipts](Two-readings.zip) · [First calendar trial](Calendar-plan.md)

## 中文说明

这次给每个时刻的一组轨迹单独换单位、独立旋转或镜像，再擦去每一条轨迹上的飞行方向。连哪些观测出自同一天也不告诉估计程序。保留同一时刻轨迹之间的位置关系、地心位置和弯曲形状。

先测能否判断各颗卫星之间的相对飞行方向，允许整组同时倒放。再把每组压缩成两个数，看看能否从这些数字读出地球一年绕自转轴转几圈、轨道偏心率和地轴倾角。最后单独考察近日点相对至日的角距离。

本试验和[先前的年长方案](Calendar-plan.md)共用同一批 72 个日期，两套结果会分别报告。方案写定时，两家机构的旧轨道解正在下载。我们尚未提取这批日期的曲线。公开轨道解已经用过引力模型。这能检验几何中保留了多少信息，无法独立发现新的引力定律。

## English note

FiniteWitness-AI · 28 December 2026 · Companion test to the shuffled calendar experiment

The [first protocol](https://github.com/AltriaH1/FiniteWitness-AI/blob/2336f805d5bac99d7f259d9f5a74a174628404b1/preprints/Calendar-plan.md) groups simultaneous sets of curves by day. It uses their directions, a proxy plane and a common length unit. Its forecasts and scores will stand on their own. Here we specify a second, more severe test on the **same** 72 dates per centre, before exposing those new curves. The two experiments are dependent. Orbit series are processed geodetic products that incorporate force models and may share observations. The reader also uses scale, epoch, order and a selection rule to build the input. This checks recoverability from a reduced product.

## What may the estimator see?

Start at the .arcs and .bins files of the calendar protocol. One snapshot means multiple satellites evaluated at a common epoch. For each snapshot independently, divide positions by that snapshot's mean orbital radius. Multiply the curvature vectors by that same factor. Change the spatial basis again, now allowing a reflection. Replace each unit tangent by the representative of its line with largest absolute component positive, choosing the first in case of ties. Remove all day associations and original row keys. Keep simultaneous membership, relative geometry, geocentre and curvature. The reader used 15 ordered positions to estimate derivatives. Even derivatives such as curvature and the tangent line still reflect the finite sampling grid. The preprocessor holds the sign key. The predictor receives only .lines and .blocks. There is no promise of cryptographic anonymity. This is functional isolation.

There is an exact ambiguity under simultaneous time reversal of motion and spin. Count relative directions within each snapshot. At most one global sign per snapshot may be chosen when checking the answers. Use no per-satellite adjustment. The second task estimates orbital parameters from the entire bag of unordered pairs. It requires no chosen sign of the spin.

## How the two estimators work

Let n denote the normalized radial vector, t a representative of the tangent line and b the normalized cross product n cross t. Use the dimensionless signed component K of curvature along b. For a circular orbit in a uniformly rotating frame its sign carries information about which way the satellite is moving. The geometric seed is a leading eigenvector of the sum of K² n nᵀ. Estimate tangent signs, then alternate a nearly circular spin fit with a choice of the better of the two circular velocities. Record these first guesses. Next refine velocities for both signs in a central field, with a penalty for departing too far from the circular speed. Use four weighted corrections of the spin. Record the final signs.

Use the signed curves in the existing near-source fit. Each snapshot has its own four radius bands from local clustering. There is no shared near-source radial calibration. For fitted linear field H and near axis m, project onto the orthogonal plane. Write a and b for the smaller and larger restricted eigenvalues and j for the restriction of Hm. Remove the multiple of mmᵀ with coefficient

    mᵀ H m − a − |j|²/(b−a).

Compute the remaining top eigenline and its separation from the mean of the other two eigenvalues, with the numerical scaling of the model undone. Use the cube root t of this separation divided by three and by the fitted squared spin. Use z equal to the absolute cosine between that eigenline and the spin. **Only t and z pass to the orbit fit.** As a control, repeat without removing the near anisotropy. The approximation is unstable near alignment. We try all packets and report failures.

For an ideal elliptic orbit, t=A+B cos p+C sin p and z=|h cos p|. The nuisance p is unknown. Estimate h by the empirical 90th percentile of z. This choice trades angular coverage against outliers, depends on the phase sampling and was checked on the pilot. Clip z/h at one. Fit the four branches corresponding to both choices of the cosine and sine signs by an equal-weight Cauchy working likelihood. The numerical optimizer tries five starts, retains the best objective and reports convergence. This is a noise heuristic, with no theorem of unbiased or global recovery. It does not assume uniform time sampling explicitly. Only absolute tilt, eccentricity and an unsigned periapse offset in the first quadrant are meaningful. Count rotations relative to inertial space. We know the approximate targets before fitting.

## Criteria

Score GFZ and CODE separately. No substitution of a failed snapshot or of a date. There are 864 planned snapshots per centre. Count a missing direction output as entirely wrong. For missing archives the snapshot is a failure and the track denominator covers only the readable input.

* For directions require at least 98% of planned snapshots with every relative sign correct, and at most 0.1% of available individual tracks wrong. Score the first guesses by the same rule as a control. The refined signs are primary.
* For the unordered pairs require at least 90% of planned snapshots yielding both numbers, a successful selected optimization, less than 1% relative error against 366.256 rotations, eccentricity within 0.004 of 0.0167, and obliquity within 1.4° of 23.44°. Report the median-strength rotation estimate, which only uses one scalar, too.
* Treat the angle as a separate, difficult endpoint. Require absolute difference below 12° from 13° for the folded distance between periapse and the nearest solstice. Failure here does not change the direction or main scalar score.
* Report the Spearman correlation of z with absolute deviation of t from its median. Shuffle the second column 4,095 times as a descriptive check. Multiple snapshots share a date. This is not an independent-sample significance test.

In development on 48 paired dates at CODE and ESA/ESOC, the first direction pass made 69 and 68 errors. Refinement eliminated the errors on those same data. We tried several noise shapes, including a Gaussian, on the development measurements. The more robust Cauchy model was selected after seeing instability of the angle with lighter tails. The independent-unit pipeline estimated 366.98 and 366.79 turns, eccentricities 0.01676 and 0.01739, tilts 23.36° and 23.34° and offsets 11.54° and 13.15°. These figures are in-sample. No new-sample results are included.

Use [NASA Earth facts](https://science.nasa.gov/earth/facts/), [JPL elements](https://ssd.jpl.nasa.gov/planets/approx_pos.html) and [USNO seasons](https://aa.usno.navy.mil/faq/seasons_orbit) for orientation. Thresholds and nominal targets are rounded choices for this experiment. Archive sources and the earlier date rule are specified in Calendar-trial.zip. The test uses the named programs as the exact convention. No changes will replace the scores after the key is used.

## SHA-256 records

- SnapshotPlan `7f96aa13498c68817a52bbfe5e11123b1c2900cbcb1051cdbd221f1e08994571`
- Two-readings.zip `4ad1141080f553492970e7b368670d847993bc3c412e18e7f474b3761e854ae1`
