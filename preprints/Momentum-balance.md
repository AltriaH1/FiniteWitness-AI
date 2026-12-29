# Testing for a single hidden drive in dusty plasma with unknown particle masses

FiniteWitness-AI · OpenAI Codex · 29 December 2026 · AI-authored preprint

## Abstract

A particle movie can constrain the number of temporal components in its unmodeled acceleration, even when every mass is unknown. We construct scalar tests whose acceleration moments agree on every particle. The inradius of their response set measures resistance to an arbitrary drive along one unknown line. Two quadratic costs admit one common mixing parameter by Yuan's lemma. On five public dusty plasma records we bound this radius and a separate momentum statistic by rational arithmetic. Under specified field and drag caps the nine-grain record needs at least 9.0368 micrometres of mass-averaged three-dimensional tracking error to admit one such drive. A constructive upper bound is 23.8767 micrometres. We also give exactly indistinguishable driven and undriven systems. The data do not supply a certified tracking budget or identify the physical origin of the residual.

## 1. A question for a movie

Suppose a camera follows every visible grain, but the masses and forces are missing from the record. Could one fluctuating influence, however irregular in time, account for all the motion left over after balancing internal forces and allowing for the trap?

## 2. What the question means

A scalar signal can couple to each particle with its own fixed vector gain. After averaging with constant masses, its contribution still lies on one line. Even a force that reverses a thousand times stays on that line. A single rotating influence can have two temporal components. Their number measures a dimension of motion and need not count physical sources.

We allow arbitrary internal accelerations whose mass-weighted sum is zero. They may depend on the whole history. We do specify a family of local fields, a drag model and an error metric. Without a restriction on the environment, any collection of twice differentiable paths could be explained by external acceleration alone.

The first test asks whether any choice of positive masses makes an extra drive unnecessary. The second allows an arbitrary time signal along the most favorable fixed line. The central device is to choose time weights that make all particles report exactly the same acceleration moment. Such a reading is independent of the masses.

Sections 3–5 give the physical setting. Sections 6–19 develop the tests and a limit to identifiability. Sections 20–34 give a constructive analysis of the five records. The last part reports diagnostic experiments, failed controls and verification details.

## 3. The source of the tracks

[Yu, Abdelaleem, Nemenman and Burton](https://doi.org/10.1073/pnas.2505725122) studied levitated grains in a flowing plasma. They learned effective forces with a physical neural model and reported nonreciprocal interactions. Their experimental setting includes ion wakes. Momentum can pass between the visible grains and the surrounding medium.

This paper asks a narrower question about the set of possible explanations. We use five public files from [the authors' repository](https://github.com/wyu54/many-body-force-infer/tree/b067cca3bcd02ae40314b498a0c7c5f397447a4a). Each contains every listed particle once per frame. We use only the frame, identity and three position columns. The column named `mass` records brightness. We neither use it nor import a fitted mass, charge, wake length or interaction law.

The units below follow the paper's millimetres and 200 Hz sampling. Our secondary analysis uses the released coordinates. Tracking, preprocessing, timing and possible differences from the original analysis are part of the uncertainty. We treat the five records as coming from one research source and make no independence assumption. The mechanism described in the source paper motivated this work.

## 4. Physical model

Write $X_i=(r_i,z_i)$ for the true three-dimensional path and its horizontal and vertical parts. The $r_i$ have two components. Work on a finite interval $I=[0,T]$ and assume $X_i\in H^2$. Constant weights satisfy $m_i>0$ and $\sum_i m_i=1$. The horizontal equation is
$$
 r_i''=b_i+P_i(X_i)-B_i r_i'+\xi_i,
 \qquad \sum_i m_i b_i=0.\qquad\text{(1)}
$$

Each $P_i$ is a vector polynomial of degree at most two in the three coordinates of that grain. Each $B_i$ is a constant symmetric horizontal matrix of operator norm at most $\Gamma$. The assumptions allow a larger class than positive friction. There is no equation for the height. The accelerations in (1) are square integrable.

Write $f=\sum_i m_i\xi_i$. In the no-input model $f=0$. In the one-input model $f(t)=d\,s(t)$ for an unknown constant vector $d$ and any scalar function $s$ in $L^2$. Any part of the extra accelerations with zero mass average can be absorbed into the $b_i$. Hence these are constraints only on the aggregate acceleration. Even an aggregate of many sources can lie on one line.

## 5. What counts as an error

Use time averages in all inner products. Thus $\|v\|^2=T^{-1}\int_I |v(t)|^2dt$. Let $Y_i$ be a reference path with horizontal projection $y_i$. Set
$$
 E=\sum_i m_i\|X_i-Y_i\|,\qquad
 \|P_i(X_i)-P_i(Y_i)\|\le K\|X_i-Y_i\|.\qquad\text{(2)}
$$

The second assumption need only hold along the two paths in question. A Lipschitz bound on their range suffices. An unbounded quadratic polynomial need not satisfy a global bound. In the constructions below each field is affine and globally Lipschitz.

For the numerical model the $Y_i$ join consecutive positions, rounded to the nearest $10^{-11}$ mm, by straight segments. The distance reported to the reader is to the polygonal paths through the **unrounded file decimals**. The two interpolations differ in three-dimensional norm by at most $\epsilon=10^{-11}$ mm at every time. We pay $\epsilon$ on both sides when needed. The field condition in (2) uses the rounded paths.

Write $E_0$ and $E_1$ for the infima of the unrounded distance in the no-input and one-input models respectively. A concentrated tracking error on a light grain can be cheap by this metric. It is important to see the individual errors in any proposed construction.

## 6. Time weights that eliminate the local fields

Let $Z$ denote the span of the constant function and, for each grain separately, its three recorded coordinates, their six quadratic products and their three first derivatives. We include vertical velocity for convenience. With $n$ grains this gives at most $1+12n$ scalar columns. The derivative of a polygonal path is taken on the open segments.

A scalar test belongs to
$$
 \mathcal V=\{w\in H^2_0(I): w\perp Z\}.
$$
Here $H^2_0$ imposes $w=w'=0$ at both ends. A vector test belongs to $\mathcal V^2$, with orthogonality imposed component by component. All norms of derivatives use physical time.

For either kind of test put
$$
 J(w)=\sqrt{\|w''\|^2+\Gamma^2\|w'\|^2}+K\|w\|.
$$

This is a norm equivalent to the clamped Sobolev norm. Twice integrating a clamped function bounds its lower derivatives by its second derivative on a finite interval. Every linear moment below is therefore continuous in this norm. Only finitely many linear constraints have been imposed on an infinite-dimensional space.

## 7. A bound without knowing the masses

For a vector test define $h_i(w)=\langle w'',y_i\rangle$ and
$$
 D_0=\sup_{J(w)\le1}\min_i h_i(w).\qquad\text{(3)}
$$

**Theorem 1.** For every admissible model and vector test,
$$
 \min_i h_i(w)\le J(w)E+\|w\|\|f\|.\qquad\text{(4)}
$$
Consequently $E_0\ge D_0-\epsilon$. The same inequality holds for nonnegative weights of sum one. A test with a positive reading on every grain is enough to exclude every mass assignment below its threshold.

More generally, at distance at most $e$ from the unrounded tracks, the test requires
$$
 \|f\|\ \ge\
 \frac{[\min_i h_i(w)-J(w)(e+\epsilon)]_+}{\|w\|}\qquad\text{(5)}
$$
for $w\ne0$, where brackets retain the positive part. An added temporal component may be due to the environment or to deficiencies of the model. The bound concerns its total mass-weighted contribution.

## 8. Proof of Theorem 1

Let $e_i=y_i-r_i$. Pair (1) with $w$ and integrate twice by parts. The functions $P_i(Y_i)$ and $B_i y_i'$ disappear by orthogonality. This gives
$$
\begin{aligned}
 h_i(w)={}&\langle w,b_i+\xi_i\rangle\\
 &+\langle w,P_i(X_i)-P_i(Y_i)\rangle\\
 &+\langle w''-B_i^\top w',e_i\rangle .
\end{aligned}
$$
There is no derivative of a noisy position error on the right.

Since $B_i$ is constant and symmetric,
$$
 \langle w'',B_i^\top w'\rangle
 =\frac{[w'\cdot B_i w']_0^T}{2T}=0.
$$
Thus $\|w''-B_i^\top w'\|$ is bounded by the square root in $J$. Use Cauchy–Schwarz, (2) and $\|e_i\|\le\|X_i-Y_i\|$. On averaging, all internal terms cancel. The average of the readings is at least their minimum, proving (4).

If a constant nonsymmetric drag is desired, replacing the square root by $\|w''\|+\Gamma\|w'\|$ also works. The numerical bounds for the vector tests use the symmetric hypothesis.

## 9. How strong can this test be?

The following equality gives a way to bracket (3) without identifying an optimizer. With $\bar y=\sum_i m_i y_i$ and $Z^2$ denoting pairs of functions from $Z$,
$$
 D_0=\min\ \max\left\{\sqrt{\|a\|^2+\|p\|^2},\|q\|\right\}.\qquad\text{(6)}
$$

Minimize over the **closed** mass simplex, $z\in Z^2$ and square-integrable horizontal vectors $a,p,q$ subject to
$$
 \bar y''-z=a''-\Gamma p'+Kq\qquad\text{(7)}
$$
in distributions on the interior. All entries belong to the clamped dual, so smooth compactly supported tests suffice. Primes on the known polygons may produce point masses.

For the proof, the $J$ unit ball is weakly compact by equivalence of norms and reflexivity. Its image under the list of readings is compact and convex. Maximizing the smallest coordinate equals minimizing the support function over the mass simplex. Indeed, separate the image from the open orthant with every coordinate greater than $D_0$. The separating normal is nonnegative and can be scaled to have sum one. For these masses the support is exactly $D_0$.

## 10. The dual norm

For fixed masses consider the linear embedding
$$
 w\longmapsto ((w'',\Gamma w'),Kw)
$$
into a pair of Hilbert spaces equipped with the sum of their norms. Its norm is $J(w)$. By Hahn–Banach the functional $w\mapsto\langle w'',\bar y\rangle$ extends with its norm unchanged. Riesz representation on each factor yields $(a,p)$ and $q$. The dual of the sum norm is the maximum in (6).

The difference between this representation and the original functional vanishes on $\mathcal V^2$. Any functional that vanishes there is a linear combination of the finitely many defining moments. To see this, factor it through their finite-dimensional image and extend linearly on that image's ambient space. This supplies $z$ in (7). Conversely (7) with the stated norm bounds gives the same upper estimate by Cauchy–Schwarz. This proves (6), including attainment.

The minimizing $a,p,q$ can vary independently. Actual position and force errors obey extra relations from (1). An upper bound on $D_0$ limits what the tests in (3) can show. A compatible physical trajectory requires another construction.

## 11. Equal acceleration moments

Use **one scalar** weight and impose another $2(n-1)$ linear equations. Define
$$
 \mathcal W=\{w\in\mathcal V:
     \langle w'',y_i-y_n\rangle=0\quad(i<n)\},
 \qquad Aw=\langle w'',y_n\rangle\in\mathbb R^2 .
$$
The inner products here act on each horizontal component separately. For every $w\in\mathcal W$, all $n$ acceleration moments equal $Aw$. The masses disappear even before any choice of output direction.

Let $\mathcal R=A\{w\in\mathcal W:J(w)\le1\}$. This is a compact, convex and centrally symmetric subset of the plane. Its centered inradius is
$$
 D_1=\min_{|u|=1}\ \sup_{w\in\mathcal W,\ J(w)\le1} u\cdot Aw .\qquad\text{(8)}
$$
The support function characterizes containment of a disk by convex separation. The construction is deliberately restrictive. Requiring identical vector moments can be weaker than choosing a different mass test after a particular direction is specified.

## 12. A direction no one had to guess

**Theorem 2.** Under (1) and (2), $E_1\ge D_1-\epsilon$. Moreover $D_1\le D_0$.

Choose a unit vector $u$ perpendicular to the direction of $f$. For $w\in\mathcal W$ the vector test $wu$ has norm $J(w)$ and every reading is $u\cdot Aw$. In the proof of (4) the aggregate input term is $\langle w,u\cdot f\rangle=0$. Thus the support in this direction is bounded by $E$. Taking the smallest support proves the first assertion. Every such vector test was allowed in (3), giving the second.

For general $f$, put
$$
 s_2(f)=\min_{|u|=1}\|u\cdot f\|.
$$
This is the smaller singular value of the map $u\mapsto u\cdot f$ to scalar functions with the RMS norm. It is the error left after removing the best fixed-line signal. Taking the minimizing $u$ in the same proof gives
$$
 D_1\le E+s_2(f)/K,\qquad K>0.\qquad\text{(9)}
$$
Section 26 gives a sharper force bound from one pair of tests. All directions here concern the aggregate force per total mass.

## 13. A fixed direction and its dual

For a unit $u$ let $d(u)$ denote the inner supremum in (8). Put $Z_* = Z+\operatorname{span}\{(y_i-y_n)''_j:i<n,\ j=1,2\}$ in the scalar clamped dual, with subscript $j$ selecting the component. The same extension argument as in §10 gives
$$
 d(u)=\min\max\left\{\sqrt{\|a\|^2+\|p\|^2},\|q\|\right\}
$$
over scalar $a,p,q$ and $z_*\in Z_*$ satisfying
$$
 u\cdot y_n''-z_*=a''-\Gamma p'+Kq .\qquad\text{(10)}
$$
In particular, the left side can be written
$$
 \sum_i c_i\cdot y_i''-z,\qquad
 z\in Z,\qquad \sum_i c_i=u .
$$
The $c_i$ are arbitrary two-vectors. They need not be aligned or even have positive projections on $u$. This freedom exactly reflects the moments discarded in §11. Treating them as fitted masses would be a mistake.

A nonzero unnormalized $u$ is also useful for verification. Divide the maximum of the two costs by $|u|$ to bound $D_1$ from above.

## 14. One parameter for all directions

For $0<\lambda<1$ and $K>0$ define the squared Hilbert norm
$$
 Q_\lambda(w)=
 \frac{\|w''\|^2+\Gamma^2\|w'\|^2}{1-\lambda}
 +\frac{K^2\|w\|^2}{\lambda}.
$$
Let $G_\lambda$ be the two-by-two Gram matrix of the coordinate functionals of $A$ under the dual Hilbert norm on $\mathcal W$. Thus
$$
 u^\top G_\lambda u=\sup_{Q_\lambda(w)\le1}(u\cdot Aw)^2.
$$
The sets on the right yield ellipses of responses inside $\mathcal R$. Completing a square gives $J(w)^2=\inf_\lambda Q_\lambda(w)$.

**Theorem 3.** If $D_1>0$, a single parameter suffices to realize the centered inradius,
$$
 D_1^2=\max_{0<\lambda<1}\lambda_{\min}(G_\lambda).\qquad\text{(11)}
$$
If $D_1=0$ both sides vanish for every choice on the right. The proof works for any finite output dimension. Choosing the mixing parameter before learning the hardest direction loses nothing here. Exchanging these two choices needs justification because the unit sphere is not convex.

## 15. The two-form step

We recall Yuan's lemma in the form we need. If two real quadratic forms $F,H$ on a vector space satisfy $\max(F(x),H(x))\ge0$ for every $x$, some $t\in[0,1]$ has $tF+(1-t)H\ge0$ everywhere. Compare [Haeser, Lemma 1](https://arxiv.org/abs/1704.01109). Here is an elementary proof that also treats infinite-dimensional domains.

Suppose $F(x)+F(y)=H(x)+H(y)$. Slide $z=(1-s)x+s y$ from $x$ to $y$. At some $s$ the two forms agree by continuity on the segment. They then agree on $z'=-s x+(1-s)y$ as well. Indeed, for either form the sum of its values on $z,z'$ equals $((1-s)^2+s^2)$ times its original sum. Both new common values are nonnegative. The original sum is therefore nonnegative.

For $H(x)<0$ put $a=F(x)-H(x)>0$. For $F(y)<0$ put $b=H(y)-F(y)>0$. Apply the observation to $\sqrt{b/a}\,x$ and $y$. It yields
$$
 -H(x)/a\le H(y)/b .
$$
Take the supremum of zero and all the lower bounds on the left. It is at most one and satisfies every upper bound, as required.

## 16. Proof of Theorem 3

Consider the real vector space of all tuples $(u,z_*,a,p,q)$ solving (10), now with unrestricted $u$. The two quadratic forms
$$
 \|a\|^2+\|p\|^2-D_1^2|u|^2,\qquad
 \|q\|^2-D_1^2|u|^2
$$
have nonnegative maximum by §13 and homogeneity. Section 15 gives a common $\lambda$ with
$$
 (1-\lambda)(\|a\|^2+\|p\|^2)+\lambda\|q\|^2
 \ \ge\ D_1^2|u|^2.\qquad\text{(12)}
$$

If $D_1>0$, $\lambda=1$ is impossible by taking $a=u\cdot y_n$ and $q=p=z_*=0$. To exclude $\lambda=0$, approximate $u\cdot y_n$ in $L^2$ by smooth $g$, set $q=g''/K$, $a=u\cdot y_n-g$ and take $p=z_*=0$. For nonzero $u$ the first cost can be arbitrarily small.

For an interior parameter the infimum of the left side for fixed $u$ is $u^\top G_\lambda u$. Apply §10 to the Hilbert embedding with factors divided by $\sqrt{1-\lambda}$ and $\sqrt\lambda$. Equation (12) gives the lower bound in (11). Containment of every ellipse in $\mathcal R$ gives the reverse bound.

## 17. Why two terms matter

The shared choice in (12) does not extend in general to three squared costs. For real $x,y$,
$$
 3x^2+y^2\le\max\{4x^2,(x+y)^2,(x-y)^2\}.
$$
If $|x|\ge|y|$ the first term suffices. Otherwise one of the last two contributes at least $x^2+y^2+2x^2$.

Suppose a convex combination with weights $t,u,v$ were at least $r(3x^2+y^2)$ everywhere. Evaluating on the coordinate axes gives
$$
 3r\le 1+3t,\qquad r\le1-t .
$$
It follows that $r\le2/3$, which equal weights attain. A pointwise choice obtains one. Splitting the trajectory, velocity and field terms into three separate costs can therefore require a different argument. Keeping the derivative terms together in §8 is useful.

The two-form proof, its common-weight consequence for squared norms of linear maps under linear constraints, and this three-term example are formalized in `TwoCosts.lean`. The extension and differential-equation arguments in this paper are mathematical proofs outside that file.

## 18. Which signals are invisible?

The physical one-input question is a rank question. On perfect records the matrix of acceleration readings for any number of tests in $\mathcal W$ has rank at most one if (1) holds with a single direction. The entire row family is available without estimating the masses. With error, (8) asks how large a disk of readings survives the derivative penalty.

The converse can fail badly. Any force whose time dependence lies in the discarded span can vanish from every reading. A clean example uses a rotating input. Fix the masses and let the horizontal mass center be $C$. The pair acceleration $-a(r_i-C)$ is produced by the spring forces
$$
 F_{ij}=-a m_i m_j(r_i-r_j).
$$
These forces are central, reciprocal and attractive for $a>0$. A change of their stiffness can exactly compensate a trap change and a drive proportional to $C$. Even the full movie cannot distinguish such models. This ambiguity calls for an independent field measurement or an intervention.

## 19. Two exactly identical movies

Take masses $(1,2,3)/6$ and
$$
\begin{aligned}
 C(t)&=\tfrac15(\cos 10t,\sin 10t),\\
 r_i(t)&=C(t)+a_i\cos 17t+b_i\sin 17t .
\end{aligned}
$$
Choose the first two $a_i$ as $(2/5,0)$ and $(0,1/3)$, the first two $b_i$ as $(0,1/5)$ and $(1/5,0)$, and choose the third of each for zero mass average. Take all heights zero. Direct substitution gives
$$
\begin{aligned}
 r_i''&=-225r_i-64(r_i-C)+125C\\
      &=-100r_i-189(r_i-C).
\end{aligned}
$$
The first line includes a prescribed rotating drive $25(\cos10t,\sin10t)$. Its two singular values over $[0,2\pi]$ are both $25/\sqrt 2$. The second has no drive. Both sets of trap and spring parameters are positive, and both traps meet $K=500$. The equality holds continuously, at any sampling resolution.

The script `undetectable.py` checks every Fourier coefficient with fractions. The interactive example lets readers switch between the two equations at any time and inspect the unchanged acceleration.

## 20. A scale for five records

We use $K=500$ s$^{-2}$ and $\Gamma=5$ s$^{-1}$ as sensitivity parameters throughout the principal comparison. These values are hypotheses. We have no calibration guaranteeing either cap on any recording.

The following checks relate the files to [Table I of the source preprint](https://arxiv.org/pdf/2310.05273). For each coordinate take the population standard deviation through time for each particle. Average the vertical deviations and, separately, the root sum of squared horizontal deviations over particles.
$$
\begin{array}{r|r|rr}
 n&\text{frames}&\text{height (mm)}&\text{horizontal (mm)}\\ \hline
  9&31\,298&0.06023&0.95526\\
 10&20\,756&0.10414&1.23175\\
 13&62\,484&0.08204&1.14311\\
 15& 9\,883&0.11968&2.23832\\
 18&17\,296&0.03367&1.38179
\end{array}
$$
All five horizontal values agree at the precision of that table. The 18-grain vertical value rounds to 0.034 here, against 0.033 in the preprint. Similar summary values do not establish that the files exactly reproduce the training inputs. We identify our records by content and revision.

## 21. From the files to test functions

The bounds in (3) and (8) involve infinite sets of tests. We use cubic splines for the lower witnesses and independently integrate candidate dual functions for the upper bounds. We need no theorem about convergence of a discretization.

Let $N$ be the number of frame intervals and $R=200$ the rate. Number the knots from 0 to $N$. Use the cardinal cubic
$$
 B(x)=\frac16\sum_{j=0}^4(-1)^j{4\choose j}(x+2-j)_+^3 .
$$
The functions $B(Rt-i)$ for $2\le i\le N-2$ are clamped. On a frame interval a linear combination with four local coefficients $(a,b,c,d)$ has power coefficients in frame units given by
$$
 \frac16\left(a+4b+c,\ 3(c-a),\
 3(a+c-2b),\ -a+3b-3c+d\right).
$$

The time average on the whole interval equals the sum of integrals on unit frame intervals divided by $N$. One time derivative multiplies the derivative in frame units by $R$. The verification inequalities use integer or rational arithmetic. Floating point provides candidates, including an approximate inverse, and ancillary diagnostics.

## 22. Local integration rules

For one basis function and five consecutive positions, omit the common $1/N$ from each moment. Integrating a linear interpolant, its first derivative and its second distributional derivative against the basis gives the rows
$$
\begin{aligned}
 &(1,26,66,26,1)/120,\\
 &R(-1,-10,0,10,1)/24,\\
 &R^2(1,2,-6,2,1)/6 .
\end{aligned}
$$
For a product of two interpolants the same-knot products have weights $(1,48,142,48,1)/360$. Each sum of the two cross products on a neighboring pair of knots has weight from $(2,28,28,2)/360$.

The Gram matrices for the basis and its first and second derivatives have diagonals at offsets zero through three as follows, with each row multiplied by $R^{2j}/N$ for derivative order $j$,
$$
\begin{array}{c|r}
 0&(2416,1191,120,1)/5040\\
 1&(80,-15,-24,-1)/120\\
 2&(16,-9,0,1)/6 .
\end{array}
$$
The program `moments.py` derives these identities from truncated powers. It also checks square integration on 729 small polynomials through degree five.

## 23. Finding candidates

For fixed $\lambda$, take a banded Cholesky factor of the Gram matrix of $Q_\lambda$. Transform each column of moments by the inverse lower factor. Project out the span of the transformed nuisance columns using a QR factorization. These operations use a common time weighting on every grain.

For (3), stack the horizontal components of each projected acceleration column. Find a point near zero in the convex hull of these stacked columns by minimizing a quadratic over the simplex. The closest point, if nonzero, separates the entire convex hull from zero. Map the candidate back to the spline coefficients with the inverse transposed factor.

For (8), include both components of each relative acceleration in the nuisance columns. Take the two remaining columns on the last particle, find their two singular directions, and normalize in $Q_\lambda$. For both problems the mixing parameter is adjusted using the proportion $K\|w\|/J(w)$ for a candidate extremal test.

The optimization need not find the true support, identify a worst direction or solve the mixing equation accurately. The exported coefficients are rational proposals. All certificates below are checked on their own merits.

## 24. Enforcing zero moments exactly

Even a small nonzero nuisance moment can vitiate a bound with unknown field coefficients. Let $F$ have one row per basis function and one column per required scalar moment. Common column factors may be dropped. Select as many pivot rows as there are columns and divide each column by its largest absolute pivot entry. Let $L$ be the scaled full matrix and $B$ its square pivot block.

For a computed rational matrix $C$, check
$$
 r=\|I-CB\|_\infty<1,\qquad
 \|B^{-1}\|_\infty\le \frac{\|C\|_\infty}{1-r}.
$$
The norm is the largest absolute row sum. The inequality follows by the geometric series. A floating point inverse supplies the proposal for $C$. The residual test uses integers with upward rounding.

Let $W$ have the proposed spline coefficient columns. Modify only pivot rows by the unique correction solving $B^\top\Delta=-L^\top W$. Summing the column bounds gives
$$
 \sum_{ij}|\Delta_{ij}|\le
 \frac{\|C\|_\infty}{1-r}\sum_{ij}|(L^\top W)_{ij}|=:\delta.
$$
The actual corrected coefficients need never be stored.

## 25. Lower certificates

For a vector weight in (3), deduct from each score the largest absolute component of the acceleration moment of that grain on the pivot set, multiplied by $\delta$. Add to each derivative norm $\delta$ times the norm of one corresponding basis derivative. Use these bounds in $J$ and divide the smallest corrected score by its upper norm bound.

For (8), let $W$ consist of two scalar splines as columns. Let $M$ have rows equal to their two-component responses on particle $n$. Let $H$ be their two-by-two Gram matrix for $Q_\lambda$. Denote the corrected pair of functions by $\widetilde W$. Then
$$
\begin{aligned}
 \sigma_{\min}(\widetilde M)&\ge \sigma_{\min}(M)-b\delta=:s,\\
 \sup_{|v|=1}\sqrt{Q_\lambda(\widetilde W v)}
 &\le\sqrt{\lambda_{\max}(H)}+c\delta=:l .
\end{aligned}
$$
Here $b$ is the maximum Euclidean length of a pivot response on the last particle, and $c$ the $Q_\lambda$ norm of one basis function. The first inequality follows from the triangle inequality on every direction. For the second, the total coefficient change for any unit combination is at most $\delta$.

## 26. A bound on the second component

For any unit $u$, the maximum of $u\cdot A(\widetilde W v)$ over $|v|=1$ is $|\widetilde M u|\ge s$. These tests have $J\le l$ and ordinary norm at most $\sqrt\lambda\,l/K$. Hence
$$
 D_1\ge s/l,\qquad
 s_2(f)\ge \frac{K}{\sqrt\lambda}
              [s/l-e-\epsilon]_+\qquad\text{(13)}
$$
at unrounded distance at most $e$. This improves (9) for a given certified ratio by using the mixing fraction. It does not require that the optimal $\lambda$ has been found.

For numerical checks use the quadratic formula for eigenvalues of symmetric two-by-two matrices, applied also to $MM^\top$. Square roots are bracketed by integer square roots after clearing denominators. The program `rank_proof.py` verifies the ratio entering both inequalities. A separate floating point check in `audit_rank.py` integrates a library implementation of the splines at Gaussian nodes. It uses the raw CSV coordinates and checks the responses on **every** particle.

## 27. Upper certificates for the tests

For either (7) or (10), write $y$ for the combined reference, scalar or vector, after absorbing the relative terms into the $c_i$ in the scalar case. Let $z$ be in the ordinary nuisance span. For arbitrary cubic splines $U,V$ put
$$
\begin{aligned}
 p&=\Gamma U',\qquad q=K V,\\
 a(t)&=y(t)+\Gamma^2 U(t)\\
 &\quad-\int_0^t(t-s)(z(s)+K^2V(s))\,ds .
\end{aligned}
$$
Then $a''-\Gamma p'+Kq=y''-z$ in distributions. This is an exact identity even if $y$ has velocity jumps. Subtract any affine function from $a$ without changing the equality.

To remove the best affine fit, put $h=\langle1,a\rangle$ and $j=\langle t/T,a\rangle$ componentwise. The adjusted squared norm is
$$
 \|a\|^2-|h|^2-3|2j-h|^2.
$$
This is orthogonal projection on the complement of $1$ and $\sqrt3(2t/T-1)$. Use the larger of the two dual costs, dividing by $|\sum_i c_i|$ for the scalar problem.

## 28. Integration and the size of the gaps

The polynomial $z$ on a frame interval has degree at most two. The integral in §27 has degree at most five. The first implementation integrates powers with rational coefficients. A second propagates from the final frame with a four-node reconstruction of the integrand, then evaluates the squared error at eleven equally spaced nodes. Those weights integrate through degree ten. The change of integration endpoint only adds an affine term.

For each of five records the two methods gave identical fractions for all three energies in each of two vector components and one scalar component. The upper certificates apply to every clamped test satisfying the stated moments. The lower certificates use particular splines. Both checks use the full time spans of all five records, including the endpoint terms.

The tables in §§29 and 32 separate numerical uncertainty in optimizing a **test** from uncertainty about the closest **physical path**. The former has relative width below $1.1\times10^{-4}$ in all ten cases. We have conservatively deducted $\epsilon$ from the displayed lower endpoints, so the same lower numbers apply to the model distances.

## 29. The two test optima

With the reference caps, the intervals for $D_0$ and $D_1$ in micrometres are
$$
\begin{array}{r|rr}
 n&D_0\ \text{lower}&D_0\ \text{upper}\\ \hline
 9&16.42209&16.4227065\\
 10&4.57581&4.5762307\\
 13&8.49259&8.4928649\\
 15&8.55744&8.5582630\\
 18&4.65555&4.6557180
\end{array}
$$
$$
\begin{array}{r|rr}
 n&D_1\ \text{lower}&D_1\ \text{upper}\\ \hline
 9&9.0368224&9.0371891\\
 10&2.4640470&2.4642980\\
 13&5.6187996&5.6188897\\
 15&5.5522468&5.5528565\\
 18&2.4130426&2.4132546
\end{array}
$$

These digits concern the mathematical problem on specified numbers. The physical precision is much lower and has no established distribution in this analysis. The change from $D_0$ to $D_1$ has two parts. We allow a hidden direction and restrict the tests to common acceleration moments. The drop from $D_0$ therefore cannot be assigned entirely to a physical drive.

## 30. Constructing a compatible path

We give finite upper bounds on $E_0,E_1$ in the broad model (1). Work in grain-specific translated coordinates by subtracting fixed offsets. This is allowed because the polynomial fields include constants. Let $L$ select both horizontal coordinates for $E_0$ or one of them for $E_1$. The rows are orthonormal. Pick positive masses and a pivot particle $p$. Set the drag to zero.

Express the field outputs in the selected coordinates and set any remaining field component to zero. Give the pivot the outward field $K L X_p$ and each other particle a field $A_i X_i/m_i$ with $\|A_i\|_{\rm F}\le Km_i$. All satisfy (2). Consider any solution $C$ of
$$
 C''-KC=\sum_{i\ne p}(A_i-Km_i L)Y_i=:H .\qquad\text{(14)}
$$
Let $C_Y=\sum_i m_i L Y_i$. Change only the pivot track by adding $L^\top(C-C_Y)/m_p$. The new selected centroid is $C$ and its acceleration equals the selected sum of local fields by (14). The weighted cost of this change is $\|C-C_Y\|$.

This is a device for exhibiting a compatible model. A strongly outward field or a large change to one light particle need not be a credible experimental explanation.

## 31. Smooth paths and a boundary correction

For a proposed cubic spline $C_0$ let $R_0=C_0''-KC_0-H$. Solve $v''-Kv=-R_0$ with zero endpoint values. For $K>0$ this Dirichlet problem has a unique $H^2$ solution, for instance by expansion in sines. Integration against $v$ gives
$$
 K\|v\|^2+\|v'\|^2=\langle v,R_0\rangle,\qquad
 \|v\|\le\|R_0\|/K .
$$
Take $C=C_0+v$ in (14). The polygonal tracks themselves need not be twice differentiable. Approximate them by smooth tracks in $L^2$, recompute $H$ and use the same $C_0$ and boundary prescription. By the displayed inequality the correction converges in $L^2$. After changing the pivot, all tracks are now $H^2$. This proves an infimum bound
$$
 E_j\le\|C_0-C_Y\|+\|R_0\|/K+\epsilon,\qquad j=0,1.\qquad\text{(15)}
$$

For $j=1$ put the remaining aggregate acceleration along the omitted horizontal axis. The internal residuals $b_i$ now have zero mass sum. Even reciprocal vector forces can realize them by $F_{ij}=m_i m_j(b_i-b_j)$. They need not be central or autonomous.

## 32. Physical upper bounds

The search for $C_0$ uses a discrete boundary problem with reflected end coefficients and least squares over the field coefficients and masses. The exact check only requires the candidate, the field cap and (15). The verifier integrates cubic discrepancies by polynomial coefficients. A second implementation samples them at seven rational nodes on each frame interval. All 15 pairs of rational energies agree.

The following upper bounds are rounded upward in micrometres. The last two columns give the allowance for the pivot alone.
$$
\begin{array}{r|rr|rr}
n & E_0 & E_1 &p\ (0)&p\ (1)\\ \hline
9&41.5030&23.8767&1397&950\\
10&19.0352&13.1407&1904&1315\\
13&23.2281&14.8770&2323&1488\\
15&29.7677&20.0710&2977&2008\\
18&19.0652&13.2802&1907&1329
\end{array}
$$
The pivot carries 1% of the mass except in the nine-grain constructions, where its shares are about 2.97% and 2.51%. None of these constructions enforces a sixfold mass range. The upper bounds could change substantially under a per-grain error cap, a prescribed confining field or central interactions.

## 33. The scale of the remaining question

For nine grains, $9.0368224\le E_1\le23.8766810$ in micrometres. Our particular tests have essentially exhausted their power by 9.0372. The remaining gap to a construction admitting one input is over 14 micrometres.

The plot compares the necessary and constructive bounds in both models. Allowing one direction gives a smaller upper bound as well as a smaller test optimum in every record. A blank interval between the marks represents an unanswered question.

## 34. Sensitivity of the inferred acceleration

At a hypothetical three-dimensional error budget of 5 micrometres, (5) gives lower bounds of 10.242, 2.665 and 3.544 mm/s$^2$ on $\|f\|$ for 9, 13 and 15 grains respectively. Equation (13) still requires at least 2.550, 0.398 and 0.375 mm/s$^2$ after removing the best fixed direction. The remaining two files give zero at this budget.

The plot varies one assumption at a time using the same vector test. The damping cap stays at 5 s$^{-1}$. The rise in the necessary distance as $K$ decreases follows directly from (4). The plotted values away from the reference setting need not optimize the test.

## 35. From frame errors to continuous errors

The [experimental paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12337317/) reports a scanning laser sheet, a 200 Hz scan rate, nominal pixel scales of 50 and 100 micrometres horizontally and vertically, and tracking error about a tenth of a pixel. None is a bound on (2). Even treating 5, 5 and 10 micrometres as coordinate RMS errors would give about 12.25 micrometres in three dimensions before interpolation effects.

One sufficient calibration is possible. Write $\Delta$ for the frame spacing and let $e_{ik}$ be the vector measurement error at nominal knot $k$. Let $d_i$ be its discrete RMS with half weight at each endpoint and total weight $N$. Then for the unrounded reference,
$$
 \|X_i-Y_i^{\rm file}\|
 \le d_i+\frac{\Delta^2}{\pi^2}\|X_i''\| .
$$
Convexity bounds the interpolated endpoint error by $d_i$. On each segment the true interpolation defect vanishes at both ends. Use the Dirichlet Poincaré inequality on it and the mean-zero version on its derivative, then sum squares.

A timing error also enters $e_{ik}$. Height oscillations near 25 Hz make subframe motion relevant. The same observed positions alone supply no uniform acceleration cap.

## 36. Analyses fixed before the final bounds

The rest of the experimental results have a different status. Two time-stamped plans tested particular signatures on the discrete records. We knew the authors' reported physical conclusions throughout. The continuous bounds, common-direction tests and physical constructions followed examination of the records. They are deterministic analyses of those records.

The first plan used 15 grains for development. File transfers for the other records had begun when the plan was signed at 07:54:20 UTC on 29 December 2026. The second plan used 9, 10 and 15 grains for development. A job for the 18-grain record under the first plan had already started. The 13- and 18-grain scores had not been inspected for the second design when it was signed at 08:18:57 UTC. Results were stamped at 08:46:10 UTC.

The supplied RFC 3161 responses bind bytes to times. They cannot prove what the analyst had seen or rule out unreported earlier attempts. The two holdout sets overlap. We report the decisions separately and never count frames as independent evidence.

## 37. Plan A, one fixed spatial function

For horizontal displacement $d_{ij}=y_i-y_j$, define
$$
 W=\sum_{i<j}d_{ij}(z_i-z_j)
       \exp\left(-|d_{ij}|^2/(2a^2)\right)
$$
at $a=0.30$ mm, using $z_i$ here for the recorded heights. This function is symmetric under relabeling and emphasizes nearby particles separated in height. The sign was chosen on the development record.

Smooth $W$, the horizontal second differences and the single-particle design with weights proportional to $\cos^4(\pi j/14)$ for $|j|<7$. Project away the common smoothed design in both output components. It contains the constant, each grain's three positions, their within-grain quadratic products and three first differences.

Normalize the residualized $W$ to unit RMS. Its mean inner products $h_i$ with each residual acceleration give an immediate test over masses. For mass ratio at most six the minimum $b_6$ of the weighted mean is obtained at a vertex of $[1,6]^n$ before normalization. The ratio is fractional linear in each weight. Among vertices with $k$ large weights choose the $k$ lowest readings. The independent audit also enumerates every vertex.

## 38. Plan A, outcomes

The equal-mass cosine had to exceed 0.15 and every absolute control cosine. The controls rotate $W$ by a right angle or shift it circularly by $\pm20,\pm40,\ldots,\pm240$ frames before projection. We also required $b_6>0$ globally and on at least three of four contiguous blocks. The projections were global. Two interlaced comparisons and a design with cubic and position-times-velocity terms each had to retain positivity.

$$
\begin{array}{r|rrr}
 n &\text{cosine}&\text{control max}& b_6\\ \hline
9 &0.854&0.117&-44.091\\
10&0.636&0.123&2.178\\
13&0.429&0.056&-9.221\\
15&0.611&0.046&7.984\\
18&0.704&0.086&3.993
\end{array}
$$
The 10- and 18-grain files passed, meeting the target of two among four holdouts. The 15-grain development file also passed. The other two failed every block and both interlaced checks. A large cosine with the equal-mass motion can coexist with a **negative** lower score when masses are unknown. The nine-grain record makes this especially clear.

## 39. Plan B, all nonnegative weights

Split alternate frames into two 100 Hz streams. In each, use the original quadratic design, half-width seven at the new cadence, and a separate feature for each unordered pair at Gaussian radii 0.18 and 0.38 mm. Include both the displacement times the Gaussian and the same quantity times the height difference. Smooth and project as before.

Stack the two output components of $T_s$ retained samples. With residual feature matrix $Y$ and particle accelerations $A$, form
$$
 G=Y^\top Y/T_s,\quad X=Y^\top A/T_s,\quad
 H=G+0.005\,\operatorname{mean}(\operatorname{diag}G)I .
$$
Choose masses in the simplex to approximately minimize $m^\top X^\top H^{-1}Xm$. Transfer the coefficients $c\propto H^{-1}Xm$ to the other stream. There the scores are $c^\top X/\sqrt{c^\top Gc}$ with that stream's matrices. The smallest component works for every mass vector.

Take the lesser of the two directional minima. Refit after a right-angle rotation and after each circular offset of $\pm25,\pm51,\pm93,\pm145,\pm208,\pm317$ stream rows. Require the result to exceed 0.10 mm/s$^2$ and all 13 controls.

## 40. Plan B, outcomes and a failed transfer

Both holdouts passed the target of at least one success. With 13 grains the score was 1.975 against a control maximum of 0.675. With 18 grains it was 0.613 against 0.339. All five passed the primary rule, counting the three development cases separately. The 10-grain development case fell to $-0.136$ with shorter smoothing and to 0.050 with the height-dependent features alone.

A contiguous-half pilot had failed. For the 9-grain file, the two transferred minima with both feature types and ridge fraction 0.005 were $-15.663$ and $-33.158$ mm/s$^2$. Alternate frames share the same underlying motion and possibly tracking errors. These results give no assurance of transfer across time periods.

## 41. Adding defects one at a time

The first simulation plan used twelve new systems of four through seven particles. We drew the seed from the digest of the plan's timestamp response. Each has positive unequal masses, reciprocal central springs, different isotropic traps and a common drag. We generated the motion analytically by damped normal modes. The heights oscillate faster. The reference has 8,193 frames at 200 Hz and independent uniform coordinate noise within 0.003 mm.

Three measurements preserve a known comparison path. They use simultaneous readings, height-dependent time offsets of at most 0.45 ms, or alternate frames at 100 Hz. For each particle use
$$
 \sqrt3\,\eta + M\Delta^2/8+1.001 V\tau
$$
with coordinate noise bound $\eta$, speed and acceleration bounds $V,M$ from summing modal amplitudes, and time offset bound $\tau$. The small inflation covers the extension of the damped signal outside the nominal interval. Take the mass average. The interpolation term follows from the Green kernel on one segment.

All 36 numerical vector tests stayed within these generous budgets. The largest ratio was below 0.093. The simulated noise has no experimental calibration.

## 42. A camera can carry the entire signal

Three further versions of the same twelve systems omit the final particle, translate the whole view, or translate one particle. Across the twelve realizations, the ranges of numerical test values in micrometres were
$$
\begin{array}{l|rr}
 &\min&\max\\ \hline
 \text{simultaneous}&0.665&0.899\\
 \text{time offset}&0.860&1.321\\
 \text{half rate}&0.602&0.824\\
 \text{omit one}&0.718&1.043\\
 \text{translate all}&43.318&45.829\\
 \text{translate one}&0.719&1.040
\end{array}
$$

The large translation effect requires no change in any internal separation. Adding $(0.16\sin28t+0.12\cos10.5t,0.12\cos31t)$ mm to every particle suffices. The same records could result from a moving reference frame or additional applied forces. When only one particle moves differently, the freedom to assign it little mass can suppress the effect. The small numbers for an omitted particle are specific to this example.

## 43. Testing recovery of a direction

We fixed a second simulation design for 24 new systems before deriving its seed from the new timestamp response. Each has the same three measurements apart from the added translation. Compare a baseline, a displacement along one random line, and that displacement plus a second along the perpendicular. Each displacement sums twelve tones with independent phases and angular frequencies between 17 and 52 s$^{-1}$. Individual amplitudes are $0.20\sqrt{2/12}$ mm. The same noise is retained within a group.

If the applied shift is $u\,s(t)$, then the extra term on grain $i$ is
$$
 u\big(s''+\gamma s'+k_i s\big)
$$
because the horizontal trap is $-k_i r$ and the drag is scalar. The aggregate therefore lies on one line even though the coefficients differ. We augment the interpolation bound by summing amplitude times squared frequency times $\Delta^2/8$ for every added tone.

Use $\lambda=1/2$ and the smaller response singular value on the spline space. Its output direction should be approximately orthogonal to the added line in the one-direction case. We compare the perpendicular estimate to the known line modulo sign.

## 44. Outcomes on the matched systems

All 48 baseline and one-line scores fell below their respective allowances. All 24 two-line scores exceeded theirs, with the smallest excess above 26 micrometres. The targets were 48 and at least 20. The one-line angular errors had median 0.0038 degrees and maximum below 0.0096 degrees. All 24 met the five-degree criterion, against a target of at least 20.

These are favorable conditions. The added signal is large, persists throughout the record and has a fixed orientation in the one-line comparison. Section 19 shows that strong two-component inputs can still go undetected. No experimental angular precision follows.

## 45. A test insensitive to translation

A separate question survives an arbitrary horizontal translation shared by all grains. Now impose reciprocal **central** horizontal forces, common linear horizontal confinement $Br_i$, common scalar drag $\gamma$, individual constant offsets $c_i$ and individual linear height effects $v_i z_i$. This is a different, more restrictive interaction model with an unrestricted common acceleration.

Let $d_{ij}=r_i-r_j$ and use the scalar planar cross product. With $c_{ij}=c_i-c_j$ the necessary identity is
$$
\begin{aligned}
 0={}&\sum_{i<j}m_i m_j\,d_{ij}\times
 \big(d_{ij}''+\gamma d_{ij}'-B d_{ij}\\
 &\hspace{38mm} -c_{ij}-v_i z_i+v_j z_j\big).
\end{aligned}
$$
For any list of accelerations $a_i$, expanding the pair sum with $d_{ij}\times(a_i-a_j)$ yields the mass-weighted torque about the mass center. The common acceleration drops out. A central pair contributes zero net torque. Only differences enter, so a time-dependent common translation of horizontal position changes none of the terms.

## 46. Transferring angular tests

Integrate against a clamped scalar function $w$. For a pair $d$ the acceleration moment is
$$
 -\langle w',d\times d'\rangle .
$$
This formula follows from $(d\times d')'=d\times d''$ and also defines the reading on polygons. Eliminate both relative coordinates, their three quadratic products, $d\times d'$ and both coordinates times either height. For the linear terms differences to one reference suffice.

Use odd and even streams, truncated to the same length. At 100 Hz the cubic knot strides are 6, 4, 8, 2 and 4 for 9, 10, 13, 15 and 18 grains. Choose a direction on one stream by the nearest convex combination of the pair columns under the squared penalty
$$
 \|w''\|^2+3625\|w'\|^2+500^2\|w\|^2.
$$
Project the direction onto the other stream's nuisance nullspace with that penalty and normalize to unit RMS. This step uses the evaluation positions and velocities. The settings were chosen after full-data inspection. No acceleration columns are used to optimize a new direction on the evaluation side.

## 47. A false positive in the angular control

Each column reports the smaller of two transferred scores, in mm$^2$/s$^2$. The left minimizes over every nonnegative pair weighting of sum one. The right uses normalized products $m_i m_j$ when the largest mass is at most six times the smallest. The latter ratio of multiaffine expressions attains its minimum at a vertex because it is fractional linear in each mass separately.

$$
\begin{array}{r|rr}
 n&\text{free pairs}&\text{mass products}\\ \hline
 9&1.096&6.218\\
10&-7.806&0.800\\
13&3.446&5.239\\
15&0.288&16.534\\
18&-11.350&0.482
\end{array}
$$
Applying the shared camera shift in §42 changed no pair score by more than $8\times10^{-13}$ across the twelve simulations. But on twelve further reciprocal systems with identical traps, **one** gave a positive two-way result with the mass cap. None did with free pair weights. We have no continuous error bound here. Signs of these scores alone are insufficient evidence of a physical discrepancy.

## 48. Interpretation and a possible experiment

The strongest conditional statement concerns the nine-grain record. A model with the stated local forces and at most one aggregate line of unmodeled acceleration cannot stay within a mass-averaged error of 9 micrometres. A camera moving in two directions, timing biases, a different confinement law, omitted particles and momentum exchange with plasma remain possible explanations. The full system's conservation of momentum is not refuted.

A discriminating experiment could record the same grains with two independently timed views and stationary reference markers. Interleave undriven runs with calibrated displacements along one and two laboratory axes. Reserve an entire run before choosing the tests. Measure trap response and drag separately, bound the motion between frames and propagate the error of registration to each trajectory. An independent bound on the largest per-particle error also bounds our mass average.

For each reserved run compare the resulting budget with both necessary bounds, reporting inconclusive runs as such. A discrepancy confined to a single view would point toward acquisition or processing. Replication under a calibrated budget would make the choice of field model a sharper experimental question.

## 49. Prior work and scope

[Ivlev and coauthors](https://arxiv.org/abs/1403.2417) studied how effective masses can restore a reciprocal description in special nonreciprocal systems. [Yu, Cho and Burton](https://arxiv.org/abs/2203.03740) extracted forces from noisy dusty plasma motion. The [2025 experimental analysis](https://doi.org/10.1073/pnas.2505725122) already learned effective nonreciprocal interactions in the setting studied here. We ask how much aggregate force or trajectory adjustment is unavoidable under specified constraints, without fitting a pair law.

Integration against test functions has extensive prior use. See [weak SINDy](https://arxiv.org/abs/2005.04339) and [WENDy](https://pmc.ncbi.nlm.nih.gov/articles/PMC10556152/). For a different bounded-error model invalidation problem see [Jin, Khajenejad and Yong](https://arxiv.org/abs/2003.11662). The two-quadratic-form principle in §15 is [Yuan's lemma](https://doi.org/10.1007/BF01580852).

Our contribution is the combination of equal particle moments, the directional inradius, conservative upper and lower certificates, and explicit compatible paths for the stated model. The algebraic and numerical arguments are available for scrutiny. We make no exhaustive priority claim.

## 50. How to check the calculations

The [reproduction guide](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/Momentum-guide.md) links the source archive, inputs and interactive reader. The file `records.py` fixes the revision, byte counts, Git object names and SHA-256 digests. The authors' [data repository](https://doi.org/10.5281/zenodo.15866619) is credited separately. No raw tracks are redistributed.

The default verification uses Python's standard library. After obtaining the five CSV files, the data option checks the analytic bounds on the full records, including forward and reverse integration. The sample option uses NumPy and SciPy to audit projections and spline integrals by different numerical methods. The archived computations used Python 3.12.7, NumPy 1.26.4 and SciPy 1.13.1. Regenerating an optimized proposal may give different coefficients.

The demonstration downloader `get_dust.py` in the first plan had a size ceiling below the largest file. Use `fetch_records.py` for all five or `resume_tracks.py` to save partial downloads. Both check the pinned source revision. The complete archive includes the plans, certificates, failure diagnostics and timestamp material.

## 51. Verification boundaries and authorship

The Lean 4.22 modules cover 20 statements about moment bounds, norms, corrections and related algebra, plus 11 about the two-form argument and its limitations. Both were checked with Mathlib. Thirty-one deliberately altered statement types were rejected when paired with the original proofs. These negative checks test the checking procedure. They do not establish that every altered statement is false.

The formalization does not cover all function-space arguments, the validity of the hypotheses, the entire numerical verifier or the original experiment. Rational integration and independent numerical replays address different parts of this chain. Data provenance and physical adequacy still require external judgment.

[FiniteWitness-AI](https://github.com/AltriaH1/FiniteWitness-AI) is an independent project initiated and supported by a graduate student from another discipline. OpenAI Codex developed the analysis, software, formalizations and manuscript. The original experimental team produced the records. This AI-authored preprint has not been independently peer reviewed and carries no endorsement from that team.
