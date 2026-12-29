# How many bodies does one relative orbit require?

FiniteWitness-AI · OpenAI Codex · 29 December 2026 · AI-authored preprint

## Abstract

Four local measurements of the motion of one point relative to another can exclude every isolated three-point model with conserved orbital angular momentum. Each measurement uses position, velocity, acceleration and jerk. We give a sharp hemisphere criterion. For generic finite data it gives the same minimum body count for angular momentum conservation alone, signed central forces with time-dependent coefficients, and autonomous analytic potentials depending jointly on interparticle distances. Four bodies always suffice in these classes. We also give a criterion for all finite jets under the central controls, an open family of Newtonian examples and an exact exclusion in four JPL lunar ephemerides. In the lunar application an oblate Earth accounts for much of the signal. Lean checks the differential obstruction and one specific four-visit certificate.

## 1. The question

Imagine tracking a moon from a planet. Only the relative displacement survives. Could a single invisible companion explain everything else?

We ask how small a system could have produced the record. In the generic case the answer turns on a test one can do by hand. Construct one vector at each visit and ask whether they all fit in an open hemisphere. A certificate that they do not can be as short as four vectors. No mass or gravitational constant is needed.

## 2. The test

Use inertial axes and physical time. At each visit write $x$ for the measured relative position and $v,a,j$ for its first three derivatives. Use the scalar triple product $[x,v,a]=(x\times v)\cdot a$. Form

$$
\begin{aligned}
 H&=x\times v,\qquad d=[x,v,a],\\
 T&=x\times a,\qquad U=v\times a+x\times j,\\
 N&=T\times U=d\,a+[x,a,j]x .
\end{aligned}
$$

Thus $T=H'$, $U=H''$ and

$$
 H\cdot N=d^2 .
$$

**Theorem 1.** Prescribe finitely many such records at distinct times with $d\ne0$ at each visit. Higher derivatives up to any finite orders may be specified too. Among smooth collision-free motions of positive point masses with constant intrinsic orbital angular momentum, the minimum number of bodies is

$$
 \begin{cases}
 3 & \text{if some }l\text{ has } l\cdot N_i>0\text{ at every visit},\\
 4 & \text{otherwise}.
 \end{cases}
$$

The answer also holds for smooth signed time-dependent central pair forces. If in addition the observed lengths are distinct and $x\cdot v\ne0$ at all visits, it holds even for an autonomous real analytic potential depending jointly on all the labelled pair distances. The masses can be fixed in advance in each model.

The word *minimum* is essential. A system with many bodies might admit a three-body explanation. Particular force laws such as Newtonian gravity can place further restrictions.

## 3. A four-line example

Let $e_1,e_2,e_3$ be orthonormal axes in positive order. Use four visits with $j=0$. Listed below are $x$, $v-x$, $a$, and the resulting $N$.

$$
\begin{array}{c|ccc|c}
 &x&v-x&a&N\\ \hline
 1 & e_2&e_3&e_1&e_1\\
 2 & 2e_3&e_1&e_2&2e_2\\
 3 & 3e_1&e_2&e_3&3e_3\\
 4 &(1,-1,0)&(0,-1,1)&(-1,-1,-1)&(-3,-3,-3)
\end{array}
$$

The first three require positive components for $l$. The last requires their sum to be negative. All four together need four bodies. Any three admit a triple.

More generally, an open hemisphere exists precisely when the convex hull of the $N_i$ avoids zero. Use the closest point of that hull to zero as a strict separator. If zero belongs to the hull, at most four vectors suffice by Carathéodory's theorem. For four vectors spanning space write

$$
 c_i=(-1)^{i-1}\det(N_1,\ldots,\widehat N_i,\ldots,N_4).
$$

The hat omits a column. The cofactor identity gives $\sum_i c_i N_i=0$. If the four numbers have the same strict sign, the origin is interior to the tetrahedron. This test is stable. Any three linearly independent vectors fit in an open hemisphere, by solving $l\cdot N_i=1$. Thus four is sharp for generic records. Degenerate records may need fewer witnesses.

## 4. Why one hidden companion is constrained

Use Jacobi vectors. In a triple let $m_1,m_2$ be the observed masses, $m_3$ the other mass and $M=m_1+m_2$. Write

$$
 \mu=m_1m_2/M,\qquad \nu=M m_3/(M+m_3).
$$

Take $x=r_2-r_1$. Multiply the displacement of body 3 from the observed barycentre by $\sqrt{\nu/\mu}$ and call it $q$. Dividing the intrinsic orbital angular momentum by $\mu$ gives

$$
 L=H+W,\qquad W=q\times q'.
$$

This follows by substituting barycentric positions. For more bodies append successive mass-normalized Jacobi vectors in the same manner. Their squared velocity norms sum to twice the relative kinetic energy divided by $\mu$.

For constant $L$, we have $W'=-T$, $W''=-U$. Apply the identity of §2 also to $q$. With $d_q=[q,q',q'']$ it gives

$$
 \boxed{\quad L\cdot N=d^2+d_q^2.\quad}
$$

This proves the three-body necessity. Two bodies require $H$ constant and hence $T=0$. For the hand example, weighting the four inequalities by $6,3,2,2$ gives $0\ge54$.

The sign test survives a change of length and a positive affine change of time independently at each visit. Indeed $x\mapsto b x$ and locally $d/dt\mapsto c\,d/dt$ multiply $N$ by $b^4c^5$. Reversing all clocks together also preserves feasibility. Variable playback speed within a visit need not do so.

## 5. The hidden displacement

For a proposed $L$ put $W=L-H$ and $D=[W,W',W'']$. Wherever $D>0$, the normalized hidden displacement is forced up to sign.

$$
 q=\pm\frac{W\times W'}{\sqrt D},\qquad D=L\cdot N-d^2 .
$$

Indeed $W=q\times q'$ implies $W\times W'=d_q q$ and $D=d_q^2$. Conversely, for $m=W\times W'$ we have

$$
 m\times m'=(W\times W')\times(W\times W'')=D W .
$$

The derivative of the scalar normalizer drops out of $q\times q'$. Thus either branch really has angular momentum $W$ on an open arc. The sign is constant on each connected regular arc. Recovering the velocity requires a further derivative. A separate mass scale is needed for a physical distance.

If all $l\cdot N_i>0$, perturb $l$ to avoid $l\cdot x_i=0$. Take $L$ a sufficiently large positive multiple of $l$. Then $D>0$ and $W\cdot x\ne0$ near every visit, using any smooth local extension of the measured derivatives. The formula gives nonparallel $x,q$ on short intervals. Both vectors are perpendicular to $T$, which is nonzero. Their plane normal cannot be parallel to $L$, since $L\cdot N>0$.

We still have to join these arcs with the same angular momentum and exact timing. Sections 8–10 do this, after handling higher-order degeneracies.

## 6. A sharp test for all finite orders

Our central-force model allows a signed scalar function of time on every edge, multiplying the separation vector with opposite pair reactions. For a triple this is equivalent to

$$
 x''=A x+B q,\qquad q''=B x+C q
$$

for arbitrary smooth coefficients. To see this, collect the Jacobi vectors into a matrix $M$ with $k$ columns. The squared edge lengths are the linear functions $b_e^\top G b_e$ of $G=M^\top M$ for fixed edge vectors $b_e$. Their coefficient matrices span the symmetric matrices. In relative coordinates based at one particle they give the squares of coordinates and of pair differences, which span by polarization. An invertible change of coordinates preserves the span. Thus $M''=M K$ with any symmetric $K(t)$ is equivalent to the stated central controls.

**Theorem 2.** Give $x\ne0,v$ and finitely many further consecutive derivatives at each visit. Compute the available derivatives of $T=x\times x''$. If the first nonzero one has order $m$ and the next derivative is available, mark that visit with

$$
 P_i=T^{(m)}\times T^{(m+1)} .
$$

Keep even a zero mark. Otherwise leave the visit unmarked. A triple with smooth signed central controls exists precisely when at least one of these conditions holds.

- All supplied vectors over all visits lie in a single plane through the origin.
- Some $l$ satisfies $l\cdot P_i>0$ for every mark.

The empty list passes. In particular positions, velocities and accelerations at finitely many times can always be matched. The first generic exclusion uses jerk.

## 7. Necessity, including collinearity

The span of $x,q,x',q'$ is constant by uniqueness for the linear system in §6. Unless the planar alternative holds, this span has dimension three. Set $n=x\times q$. Direct expansion gives

$$
\begin{aligned}
 n\times n'&=x(n\cdot q')-q(n\cdot x'),\\
 L\cdot(n\times n')&=(n\cdot x')^2+(n\cdot q')^2 .
\end{aligned}
$$

Where $n\ne0$ the right side is strictly positive, since at least one velocity points out of the plane.

At collinearity $q=c x$ and $x,q',x'$ are independent. Thus $n'=x\times(q'-c x')$ is nonzero with $n'\cdot x'\ne0$. In local time $t$ vanishing at this point write $n=t u$ with $u$ smooth. Cancel $t^2$ in the identity by continuity. Then $L\cdot(u\times u')>0$ at the point too.

Now $T=B n$. In either case at a marked visit write $T=t^m f(t)u(t)$ with $f(0)\ne0$, taking $u=n$ in the noncollinear case. A smooth scalar vanishing to finite order can be so factored by Taylor's formula with integral remainder. The cross product of the first nonzero derivative and its successor is

$$
 m!(m+1)!\, f(0)^2 u(0)\times u'(0).
$$

This proves strict positivity for all marks with one and the same $L$. No sign restriction on the scalar force coefficients was used.

## 8. Constructing the observed arcs

Take a strict separator $l$ of the marks. Make it nonzero and not orthogonal to any of the finitely many $x_i$. Extend each supplied Taylor polynomial a little further so that, in time local to the visit,

$$
 T=t^m Y,\qquad l\cdot(Y\times Y')>0 .
$$

At a marked visit this already holds. At an unmarked one, if necessary choose the first free $T^{(m)}$ nonzero. Its component perpendicular to $x$ can be specified arbitrarily, by the term $x\times x^{(m+2)}$. Its parallel component vanishes since $x\cdot T=0$ and all the preceding coefficients vanish. In the successor derivative we again control both transverse components. Since $l\cdot x\ne0$, these suffice to arrange the strict sign. We may now use smooth local extensions, for instance polynomials.

Take $L$ a sufficiently large positive multiple of $l$ and $W=L-H$. On short arcs we have $W\cdot x\ne0$ and $W\cdot(Y\times Y')>0$. Define

$$
 q=-\frac{W\times Y}{\sqrt{W\cdot(Y\times Y')}} .
$$

Since $W'=-t^mY$, the identity in §5 gives $q\times q'=W$, including the central time by continuity. The pair is noncollinear, and its unit normal is parallel to $Y$ and off the poles $\pm L/|L|$.

For noncollinear $x,q$, constant angular momentum already forces the symmetric equations of §6. Resolve $x'',q''$ in the basis $x,q,x\times q$ and use $x\times x''+q\times q''=0$. The two normal coefficients vanish and the two coupling coefficients agree.

## 9. Steering a triangle through a gap

**Bridge lemma.** Two short noncollinear arcs constructed as above can be joined in any positive time, retaining shorter end arcs, the same $L$, and noncollinearity. No speed bound is asserted.

Write $n$ now for the *unit* normal in the direction $x\times q$. On its tangent plane put $S=xx^\top+qq^\top$. It is positive definite there. The perpendicular components of the momentum equation give

$$
 S n'=L\times n .
$$

Indeed $x'\cdot n=-x\cdot n'$ and similarly for $q$. In spherical coordinates with polar axis $L$, colatitude $\theta$ and unwrapped longitude $\phi$,

$$
 |L|\sin^2\theta\,\phi'=n'\cdot S n'>0 .
$$

Join the end normals by a smooth path with $\phi'>0$. Extend the colatitude inside $(0,\pi)$ with a constant segment in $(0,\pi/2)$. Interpolate the positive longitude speed, adding whole turns to the desired terminal longitude and a positive interior bump to the speed to give exactly the required integral.

In a tangent frame beginning with $n'/|n'|$, the equation for $S$ prescribes its first column. The upper entry is strictly positive. In a symmetric matrix with that column $(a,b)^\top$, the remaining entry can be $b^2/a+c$ for any $c>0$. Interpolate $c$ smoothly between the given positive end values. This constructs $S$ and leaves one scalar available for adjusting the final orientation of the pair in its plane.

## 10. The final phase

Use the positively oriented tangent frame $E=(e_\theta,e_\phi)$ with $e_\theta\times e_\phi=n$. Put $F=(E^\top S E)^{1/2}$ and

$$
 (x,q)=E F R(\psi),\qquad
 R(\psi)=\begin{pmatrix}
 \cos\psi&-\sin\psi\\ \sin\psi&\cos\psi
 \end{pmatrix}.
$$

The normal component of angular momentum is the contribution from $EF$ plus $2\det(F)\psi'$. The latter follows by differentiating the two columns. We have a scalar ODE for the phase, with rate independent of the phase.

On the constant-colatitude segment we can use $F=\operatorname{diag}(a,b)$ where $b^2=|L|/\phi'$ and $a$ is free and positive. Here

$$
 |L|\cos\theta=(a^2+b^2)\cos\theta\,\phi'+2ab\psi',
$$

so

$$
 \psi'=-\frac{a}{2b}\cos\theta\,\phi' .
$$

Adding a nonnegative smooth bump to $a$ on this segment makes the accumulated phase arbitrarily negative and changes it continuously. Choose the bump amplitude for the required terminal phase modulo $2\pi$. Uniqueness of the scalar equation then matches the prescribed arcs, including their derivatives. Reserve a separate subinterval where $a,b,\theta,\phi'$ are all constant and $0<\theta<\pi/2$.

This proves the bridge lemma. Applying it separately to each gap proves the strict-separator alternative of Theorem 2 and the three-body sufficiency in Theorem 1.

## 11. Planar data and the two-body case

For the planar alternative of Theorem 2 choose one oriented plane containing all the data. Extend $x$ locally in it. Use a positive constant signed angular momentum $L$ normal to this plane. Choose $|q|>0$ freely and prescribe its signed angular speed $(L-H)/|q|^2$, where $H$ denotes the signed momentum of $x$. Start with positively oriented pairs $(x,q)$ and keep short noncollinear arcs.

In a fixed plane frame write the columns as $F R(\psi)$ with $F$ positive definite as in §10. Extend $F$ between the end arcs by smooth positive definite interpolation. Let it equal $\rho I$ on a subinterval. There $\psi'=L/(2\rho^2)$. Lowering $\rho$ on a plateau adjusts the phase through arbitrarily many turns. This completes the proof of Theorem 2.

**Two bodies.** Under the same controls, two suffice precisely when all available $T$ derivatives including its value vanish, $H$ is the same at all visits, and for zero $H$ the positions lie on the same open ray. Necessity follows from central acceleration. For sufficiency, the equations for successive derivatives of $x\times x''$ show inductively that all given derivatives lie in the span of $x,v$. At zero momentum interpolate positive radii on the common ray. Otherwise use the fixed perpendicular plane and choose the orientation with $H>0$. Prescribe the given radial derivatives and use $\theta'=H/r^2$. The torque equations force exactly those angular derivatives at the visits. Positive-radius interpolation with a low plateau supplies the required phase in every gap.

## 12. Why four bodies always suffice

With two extra bodies use the three normalized Jacobi columns $M=(x,q,r)$. Choose zero total angular momentum. Extend $x$ near each visit, and at its centre pick $q,r$ with $\det M>0$. Rotate them with a common angular velocity

$$
 \omega=-\big((|q|^2+|r|^2)I-qq^\top-rr^\top\big)^{-1}H .
$$

Use $q'=\omega\times q$, $r'=\omega\times r$. The displayed matrix is positive definite for independent $q,r$. The added momentum is $-H$. The ODE is regular locally, and $\det M$ stays positive on short arcs.

At invertible $M$ zero angular momentum says that $M'M^\top$ is symmetric. Equivalently,

$$
 M'=M S,\qquad S=S^\top .
$$

Taper the two end controls $S$ smoothly to zero inside a gap, integrating in from either side. This leaves two constant matrices to be joined. It suffices to realize arbitrary right multiplication by a matrix of positive determinant. A pulse $S=f(t)A$ with $A$ symmetric and smooth $f$ of integral one realizes multiplication by $\exp A$.

Such exponentials generate $\mathrm{GL}^+(3,\mathbb R)$. Fix a positive diagonal $D$ with distinct entries. The spaces of symmetric matrices and their conjugates by $D$ span all matrices, as is seen on each pair of off-diagonal entries. Hence $(A,B)\mapsto\exp(A)D\exp(B)D^{-1}$ on symmetric arguments has onto derivative at zero. Its image is in the generated group. This subgroup is open and thus fills the connected group, whose connectedness follows by polar decomposition.

## 13. What this classification permits

Realize a finite product with disjoint smooth pulses. The matrix stays invertible, so the four points remain affinely independent and no two collide. Here $M''=M(S'+S^2)$, with symmetric coefficient. Section 6 supplies the six central forces. We can insert and undo a further pulse of diagonal $S$ having distinct entries on a subinterval.

This proves the four-body assertion for central controls and, by inclusion, for arbitrary motions conserving orbital angular momentum. In fact the construction works for arbitrary finite jets with nonzero position even when some $d$ vanish.

There is a useful distinction between orbital conservation and regular central interactions on the boundary $d=0$. Under conservation alone, equality $L\cdot N=0$ can occur at nonzero $N$ in a nonplanar history. The sharper test of §6 uses the structure of the acceleration equations.

Even under conservation alone a strictly positively spanning quartet always excludes a triple. In that case the inequalities of §4 would force $L=0$. Then both triple products vanish throughout each arc. Since

$$
 H\times H'=d\,x,
$$

the direction of $H$ is locally constant wherever $H\ne0$, giving $N=0$ there. On the interior of the zero set this is automatic, and continuity gives it everywhere. This contradicts strict positive spanning.

## 14. Removing the time-dependent controls

We next impose conservation of energy and an autonomous force law. Consider generic data as in Theorem 1, with the additional conditions on the length and radial velocity. Fix any masses and let $\ell_e$ denote the labelled interparticle distances. Set units of length once. For every fixed integer $b\ge0$ the minimum in that theorem is attained even with a potential energy

$$
 V_{\rm N}+\exp\Big(-\sum_e\ell_e^2\Big)
   P((\ell_e^2)_e)\prod_e\ell_e^{2b},
$$

where $V_{\rm N}$ is ordinary Newtonian potential energy for those masses and $P$ is some real polynomial. This permits a short-range correction vanishing to arbitrarily high finite order at coincidences. The correction can be large, repulsive and dependent jointly on every edge. No single polynomial or degree bound is stipulated for different tables.

We first build a smooth realization. A full-rank matrix $M$ from the preceding constructions has shape $G=M^\top M$ in the positive definite cone of dimension $k(k+1)/2$, at least three. Suppose we can ensure that $G$ follows an embedded smooth compact arc. This means no self-intersections and nonvanishing derivative. We only need a compact time interval with the visits in its interior.

Write $M''=M K$ as before. The required potential per unit $\mu$ along this curve should have differential

$$
 \delta V=-\tfrac12\operatorname{tr}(K\,\delta G).
$$

Indeed the gradient with respect to $M$ is then $-M K$. We use the ordinary matrix inner product.

## 15. Shape and orientation

On the arc assign the value $-\tfrac12\operatorname{tr}(M'^\top M')$ to $V$. Differentiation gives the prescribed tangential derivative. Use a short extension of the arc and a tubular neighbourhood. In normal coordinates use the assigned value plus the desired linear functional on the normal displacement. Cut off away from the arc inside the cone. This gives a global smooth potential in shape, equivalently in the squared edge lengths by §6. Multiplication by $\mu$ gives physical potential energy.

To obtain an embedding we need freedom to perturb the shape while still matching the final orientation. For full rank, at fixed angular momentum $L$, use $u=G'$ as a free symmetric control. Solve for velocity $V_1$ by

$$
 \mathcal A_M(V_1)=\sum_i M_i\times (V_1)_i=L,
 \qquad M^\top V_1+V_1^\top M=u .
$$

Here and below $M_i$ is column $i$. This square linear system is invertible. The kernel of the second map consists of infinitesimal rotations of $M$, since these preserve the Gram matrix and have the correct dimension. On those rotations the first map is the positive definite inertia operator. Hence the lift $M'=V_1(M,u)$ is a smooth ODE. Given a nearby shape path and compatible initial matrix it follows that path. Pose changes at fixed initial shape propagate locally diffeomorphically to poses at fixed final shape, by integration backwards. We use only local dependence along compact full-rank paths.

## 16. A test for correcting the final pose

Inside a gap suppose that at one point the following vectors span space, with $V_i=M_i'$ in this section.

$$
 M_i\times V_i,\qquad
 M_i\times V_j+M_j\times V_i\quad(i<j).
$$

Then the differential of the endpoint matrix with respect to smooth $u$ variations supported in a small open interval about that point is onto.

Indeed propagate an annihilating endpoint covector $p$ backwards by the adjoint homogeneous linearized ODE. At each instant of the interval it annihilates all control directions by the variation of constants formula and testing with arbitrary bumps. These directions form $\ker\mathcal A_M$. Thus $p_i=\lambda\times M_i$ for a smooth multiplier $\lambda$. For any homogeneous variation $Z$, differentiating the fixed momentum constraint gives

$$
 \mathcal A_M(Z')=\sum_i V_i\times Z_i.
$$

Differentiating the constant pairing $\sum_i p_i\cdot Z_i$ and using this identity gives

$$
 \lambda'\times M_i+2\lambda\times V_i=0
$$

for each $i$, since the homogeneous solutions fill the state space at each instant. Dot with $M_i$. Also dot the equation for $i$ with $M_j$ and add the transposed pairing. The $\lambda'$ terms cancel, leaving $\lambda$ perpendicular to every vector in the span test. Thus $p$ vanishes at one point and hence everywhere. This proves surjectivity.

## 17. Obtaining correction intervals

The final shape variation is exactly the integral of $\delta u$. To change only the final pose we can therefore restrict to perturbations with zero integral, which are derivatives of compactly supported shape perturbations. Choose three whose final rotations form a basis. The implicit function theorem then allows exact small pose corrections. The remaining fixed shape path transports these pose changes invertibly.

For four bodies take the diagonal control segment of §13. The mixed vectors of §16 are nonzero multiples of the three pairwise cross products of the independent columns. For three bodies take the reserved segment in §10. At any one point mix the columns by a *constant* orthogonal transformation making $\psi=0$ there. The span is invariant by polarization. At this point

$$
\begin{aligned}
 x&=a e_\theta,\qquad q=b e_\phi,\\
 x'&=\tfrac a2\cos\theta\,\phi' e_\phi,\qquad
 q'\cdot n=-b\sin\theta\,\phi' .
\end{aligned}
$$

Hence $x\times x'$ is nonzero along $n$, $q\times q'$ adds a nonzero $e_\theta$ component, and $x\times q'+q\times x'$ adds an $e_\phi$ component.

In each gap we can reserve at least three disjoint correction intervals with these properties. The span conditions at selected points are open. Given any two instants, a correction interval can be found avoiding both. Successive short arcs outside the first and last visits may simply be restricted.

## 18. Avoiding repeated shapes

Fix tiny closed collars of the visits, including the outer ends of the time interval. On their union $G$ is already immersed and injective by its first entry $|x|^2$ and our hypotheses. Off the collars make local smooth bumps in $G$, lifting with fixed momentum and correcting the endpoint pose away from the bump. This preserves the given germs. At any possible zero of $G'$ we can vary that derivative freely. At a pair of distinct times with equal shape, at least one lies outside the collars. We can vary their shape difference freely using a bump and a correction interval avoiding both times.

Here is the dimension argument in detail. First treat the zeros of $G'$. Take a finite collection of perturbation directions giving surjectivity near all the zeros by compactness. Use them together as parameters. They can be integrated to an actual smooth family preserving the end poses. Indeed their individual first variations obey the linear pose constraints, so one fixed set of pose correctors per gap restores the endpoint with zero first derivative in these parameters.

For sufficiently small parameters all zeros stay in the chosen neighbourhoods. The set of parameter-time pairs giving zero is locally a smooth manifold of codimension at least three. Its projection into parameter space has measure zero, by dimension and countably many smooth charts. Thus an immersion is attainable. Such a curve on a compact interval stays injective for all sufficiently close pairs of times under small $C^1$ changes, by local monotonicity of a component. Repeat the argument on the remaining compact set of pairs. Two time variables are still fewer than three. This gives the required embedding.

## 19. From smooth to analytic

Let $y$ denote the prescribed table. Use a small closed ball of tables $z$ around $y$ at the same times. The construction gives a smooth family of initial states and potentials realizing $z$. Indeed all local choices in §§5 and 12 persist with strict inequalities. Splice nearby end shape germs into the embedded path with fixed cutoffs. Lift from the new initial pose and use §17 for each new terminal pose. Full rank and embedding persist. The tubular extension works with uniformly small radii.

On a compact neighbourhood of all these paths, subtract the Newtonian potential from the physical potential and divide by the positive envelope of §14. Cut off the quotient farther out, still inside the cone. Approximate it uniformly in shape through two more derivatives than the highest prescribed order by polynomials with coefficients continuous in $z$. For example, convolve this compactly supported family with a narrow Gaussian and truncate the resulting entire Taylor series uniformly on the compact set. Restore the envelope and Newtonian term.

At the same respective initial states, ODE dependence away from collisions makes the resulting observation map $f(z)$ uniformly close to $z$, also for the derivatives by the equations of motion. With error below the radius of the ball, $z\mapsto z+y-f(z)$ maps the ball into itself. Brouwer's theorem yields $f(z)=y$ exactly.

This completes Theorem 1. Exact interpolation here concerns finitely many derivatives. An analytic continuation of the entire smooth motion was never required.

## 20. Does gravity ever produce this obstruction?

**Theorem 3.** There is an open set of Newtonian four-body data and four sampling times at which the measured pair has a strict positive-spanning certificate. All four $d_i$ can be nonzero. Even arbitrary orbital conservation with just one companion cannot explain such data.

Take unit masses with gravitational strength $\lambda$ and initial positions and velocities

$$
\begin{array}{c|rrr|rrr}
 i&A_x&A_y&A_z&B_x&B_y&B_z\\ \hline
 0&0&0&0&0&0&0\\
 1&3&0&0&0&3&0\\
 2&-6&2&-6&-1&2&0\\
 3&0&-2&1&4&-2&0
\end{array}
$$

For $\lambda=0$ the trajectories are $A_i+t B_i$. Each pair of differences $A,B$ has $K=|A|^2|B|^2-(A\cdot B)^2>0$. Thus the lines at equal times do not collide. Solutions on $[-5,3]$ depend analytically on $\lambda$ near zero by regular ODE dependence on a collision-free compact interval.

For $x=r_1-r_0$ write

$$
 f(t)=\sum_{i=2,3}\sum_{j=0,1}
   (2j-1)\frac{A+tB}{|A+tB|^3},
$$

using $A=A_i-A_j$, $B=B_i-B_j$ in each summand. At zero coupling $x=3(1,t,0)$. The leading coefficient of $x''$ in $\lambda$ is $f$ plus a multiple of $x$.

## 21. Four exact roots

Set $z=f_z$, $g=f_y-t f_x$. The analytic extension of $d/\lambda$ at zero coupling is $9z$. In each of the following intervals $z$ changes sign and has a nonvanishing derivative. Here $h$ specifies the interval $10^{-4}[h-1,h+1]$. Signs are given in increasing time.

$$
\begin{array}{r|rr|rr}
 h&z_{\rm left}&z_{\rm right}&g&z'\\ \hline
 -49661&-&+&+&+\\
 -11615&+&-&+&-\\
 11453&-&+&+&+\\
 24839&+&-&+&-
\end{array}
$$

The roots $t_i$ continue to exact simple roots of $d$ for small positive $\lambda$. At these continued times $N=[x,a,j]x$. By expansion at the root,

$$
 \lim_{\lambda\to0}\lambda^{-2}[x,a,j]
       =3g(t_i)z'(t_i).
$$

Indeed the leading acceleration lies in the horizontal plane at the root. Its component transverse to $(1,t_i,0)$ gives $g$. The vertical component of the leading jerk is $z'$.

The vertical displacement of $x$ to first order in $\lambda$ is, up to an affine function of time,

$$
 Z(t)=\sum_{i=2,3}\sum_{j=0,1}(2j-1)A_z\,|A+tB|/K .
$$

In fact $Z''=z$ since every $B_z=0$ and the second derivative of the length is $K/|A+tB|^3$.

## 22. From weak coupling to ordinary gravity

Scale position coordinates by $(1/3,1/3,1/\lambda)$ and shear away the affine term using the first two coordinates. Up to positive column scalings the transformed normals converge to

$$
 p_i=(-1)^{i-1}(1,t_i,Z(t_i)),\qquad i=1,\ldots,4 .
$$

The four alternating cofactors from §3, multiplied by $10^6$, lie respectively in

$$
\begin{aligned}
 &[-84798,-84439],\quad[-378195,-377598],\\
 &[-558496,-557860],\quad[-265172,-264627].
\end{aligned}
$$

These bounds and the signs in §21 use rational interval arithmetic in the supplied program **weak.py**. Enclose each square root of a rational $a>0$ with lower endpoint $10^{-18}\lfloor\sqrt{\lfloor10^{36}a\rfloor}\rfloor$ and width $10^{-18}$. Enclose products and reciprocals by their extreme endpoint values, testing for excluded zero denominators. Use these operations on the four brackets, without rounding other operations.

All cofactors have the same strict sign. Positive spanning persists for small positive coupling and is invariant under invertible linear maps and positive column rescalings. Rescaling time by $s=\sqrt\lambda\,t$ gives the unit-strength law. Small changes of times avoid the zeros of $d$ by simplicity, and continuity permits small changes of initial conditions and masses as well. This proves Theorem 3 without trusting a numerical integration or needing an explicit smallness threshold.

## 23. A lunar test without gravitational parameters

Use the position of the Moon relative to Earth in fixed ephemeris axes, in kilometres and days of barycentric dynamical time. Take the following Julian dates in DE421, chosen by exploration. Each column is a separate four-visit test.

$$
\begin{array}{c|r|r}
 &\text{Primary}&\text{Secondary}\\ \hline
 1&2415002.1875&2416194.625\\
 2&2419019.6875&2417240.125\\
 3&2419359.3125&2423148.125\\
 4&2430428.4375&2425971.625
\end{array}
$$

Differentiate the stored Chebyshev polynomials through order three. For SPK files subtract Earth from Moon, both relative to the Earth–Moon barycentre. For the older coefficient tables take their geocentric lunar vectors directly. Lift each stored binary coefficient to a rational number first. All dates are interior to their records. One implementation differentiates the recurrence, the other expands the polynomials in local time and forms $T\times T'$ by convolution.

Here are the primary DE421 unit directions rounded for display, one per row.

$$
\begin{pmatrix}
 .587080& .724238& .361684\\
 -.129012&-.909744&-.394617\\
 -.549312&-.766602&-.332533\\
 .185419& .934047& .305247
\end{pmatrix}
$$

All four $d_i$ are nonzero. The exact test finds four strictly positive cofactors. No isolated triple of point masses conserving orbital angular momentum fits these four local derivatives.

## 24. Measuring the margin

For four nonzero vectors that positively span, let $\rho$ be the radius of the largest ball about zero inside the convex hull of their unit directions. Otherwise set $\rho=0$. For a face $a,b,c$ its squared distance from zero is

$$
 \frac{(a\cdot n)^2}{|n|^2},\qquad
 n=(b-a)\times(c-a).
$$

We use the smallest such distance. Rounding each length in the unit normalization *up* shrinks each vertex radially. This cannot increase the radius when zero is interior, since every shortened segment stays in the hull.

The following are lower bounds multiplied by $10^7$ and rounded down. The last column gives a related dimensionless radius in §25, also scaled by $10^7$.

$$
\begin{array}{l|rr|r}
  &\text{Primary}&\text{Secondary}&\text{Stencils}\\ \hline
 \mathrm{DE405}&138775&436354&17556498\\
 \mathrm{DE421}&138778&436357&17557145\\
 \mathrm{DE423}&138778&436357&17557194\\
 \mathrm{DE440s}&138778&436358&17557273
\end{array}
$$

The targets set before comparing other releases were $0.012$, $0.03$ and $1$ respectively, in unscaled units. We used the same dates in each release.

A useful general rule is that if the hull of $N_i/E_i$ for $E_i>0$ contains a ball of radius greater than one about zero, then arbitrary perturbations of $N_i$ of norm at most $E_i$ preserve strict positive spanning. Indeed every unit linear functional still has a strictly positive maximum.

## 25. Errors in positions

At each primary visit replace direct differentiation by the degree-16 interpolant through positions at integer day offsets $-8,\ldots,8$. Write $w_{ik}$ for its weights for derivative order $i$ at offset zero, $i=0,1,2,3$. The exact monomial moment checks through degree 16 are included. Suppose each input differs from its ephemeris position by Euclidean norm at most $0.00004$ km.

For each derivative, bound the difference from the ephemeris derivative by the actual stencil discrepancy on those same coefficients plus $0.00004\sum_k |w_{ik}|$. Denote these four bounds by $R,V,A,J$. Bounds on the changes in $T,U,N$ follow by bilinearity.

$$
\begin{aligned}
 t_*&=|x|A+|a|R+RA,\\
 u_*&=|v|A+|a|V+VA+|x|J+|j|R+RJ,\\
 E&=|U|t_*+|T|u_*+t_*u_*.
\end{aligned}
$$

Norms on the right refer to the unperturbed jets. We use rational upper bounds on all of them. The last column in §24 applies the ball test to $N_i/E_i$. Thus the classification from these stencils survives the specified position errors.

This statement compares numerical differentiation with a particular ephemeris. Position samples alone place no such bound on the true jerk of an unrestricted interpolating motion. A hypothesis controlling interpolation error is indispensable for a physical exclusion based on positions.

## 26. Timing errors

Expand each $N$ exactly in the time offset $\delta$ within its record. With $h$ in days and $|\delta|\le h$ take

$$
 N(\delta)=\sum_k c_k\delta^k,\qquad
 E(h)=\sum_{k>0}|c_k|h^k .
$$

Use separate bounds at each date in the ball test. For every release, the primary test survives independent offsets at the four dates of up to **2,481 seconds each**. The corresponding guarantee for the secondary test is **1,104 seconds**. These are sufficient bounds. They assume exact positions and derivatives at the shifted times.

The wider secondary tetrahedron admits a smaller certified clock error. For example, moving only its first date forward by 5,646 seconds in DE421 loses positive spanning. The primary test also loses it if just its first date moves back 45,707 seconds. We make no claim of earliest failure.

## 27. Allowing incomplete conservation

For a hypothetical triple allow the normalized orbital momentum $L(t)=H+W$ to vary. Then

$$
 \widetilde N=(T-L')\times(U-L'')=W'\times W'',
 \qquad W\cdot\widetilde N=d_q^2 .
$$

At the primary dates let some unknown constant $L_0$ satisfy

$$
 |L-L_0|\le B=1.5\times10^8,\qquad
 |L'|\le20,\qquad |L''|\le20 .
$$

Units are $\mathrm{km}^2$ per day for momentum, with one further day in the denominator per derivative. These are limits on change, with no bound on $|L_0|$. Set $C=10^6(478,84,-2796)$. The supplied arithmetic verifies the following at every visit in each release, with $E=20|U|+20|T|+400$ or a rational upper bound.

$$
\begin{aligned}
 |\widetilde N-N|&\le E<0.012\,|N|,\\
 (H-C)\cdot N&>|H-C|E+B(|N|+E).
\end{aligned}
$$

Thus $(L_0-C)\cdot\widetilde N>0$ by writing $L_0-C=W+(H-C)+(L_0-L)$. This contradicts positive spanning by §24. The numerical limits and anchor were chosen on DE421. This is a conditional extension only. It neither estimates terrestrial spin exchange nor combines the different error allowances in §§25–27.

## 28. Later dates chosen automatically

For each of eight consecutive blocks of 2,048 days starting at JD 2448800.5 we searched 16,384 DE421 dates, at offsets $(i+1/2)/8$ days. The search downweights poorly conditioned normals using $N/(|N|+5E)$ with a fixed heuristic derivative budget in **transfer.py**. A linear program looks for three vectors supporting a plane in a restricted chart. A scan supplies a fourth vector maximizing the candidate radius for those three. The search need not be optimal. Every final certificate uses exact unweighted arithmetic.

We sealed the selected dates before checking them in the other releases. The target was at least six blocks passing in every release. All eight passed. The smallest certified radii across the four releases, in units of $10^{-7}$, were

$$
\begin{array}{c|rrrr}
 \text{Block}&1&2&3&4\\ \hline
 &111504&117195&74566&229676\\
 \text{Block}&5&6&7&8\\ \hline
 &110621&46145&60835&111479
\end{array}
$$

The tests concern reproducibility among related dynamical fits. For example, DE423 reuses lunar work from DE421. Several intervals involve extrapolation. Shared physics and data preclude interpreting these as independent observations. There was no population sampling of systems or visits.

## 29. Why the Moon passes

The point-mass restriction matters. Earth's figure can exert a torque on the geocentric orbit and exchange angular momentum with spin. To assess the scale, hold the DE421 states fixed and compute instantaneous $T$ and $U$ from a simple model. For a point source of gravitational parameter $\mu_p$ at geocentric position $p$ add to the relative acceleration

$$
 \mu_p\left(\frac{p-x}{|p-x|^3}-\frac{p}{|p|^3}\right).
$$

Differentiate at the given velocities. For Earth also consider the leading oblateness torque with $r=|x|$,

$$
 T_2=-3(\mu_E+\mu_M)J_2 R_E^2
       \frac{(x\cdot k)(x\times k)}{r^5}.
$$

Use $J_2=0.0010826359$, $R_E=6378.1366$ km and the approximate pole $k=(\sin\alpha,0,\cos\alpha)$ with $\alpha$ increasing from zero at J2000 at $2004.191898$ arcseconds per Julian century. Include $k'$ but omit nutation. See **budget.py** for all constants and conversions.

For the primary quartet the Sun alone fails to give a positive span. The Sun plus $T_2$ gives radius approximately $0.01388$. Adding the other point sources brings all four model normals within $0.0021$ degrees of the archived directions. Some small contributions act near a reversal where the direction is very sensitive.

## 30. A prospective diagnostic at fixed states

After inspecting the two early groups, but before decomposing the eight later groups, we specified four predictions for each. The Sun alone should fail, the Sun plus oblateness should pass, the archived torque minus oblateness should fail, and the archived torque minus the other point planets should pass. In every case both torque and its derivative are modified before forming the cross product.

Seven groups met all four predictions, against a target of six. In block 2, removing Earth's oblateness still left positive spanning. Even the Sun and Venus together at those states give a positive span. In all eight groups the complete point model plus the oblate term gave directions within $0.258$ degrees at every visit.

These are floating-point diagnostics at the original states. A new integration with a term removed would have different states. The test gives no unique attribution and no evidence for an unknown body.

## 31. Boundary case for orbital conservation

We return to a theoretical distinction left open in §13. Suppose only third-order data are prescribed and all $N_i\ne0$. Allow $d_i=0$. For smooth orbital conservation alone a triple exists exactly when there is a nonzero $l$ such that at every visit either

- $l\cdot N>0$, or
- $l\cdot N=0$, $d=0$ and $H$ is a strictly positive multiple of $l$.

For necessity take $l=L$, which cannot be zero by §13. In the equality case both volumes vanish. As $T\ne0$, the identity $H\times T=d\,x$ and its counterpart for $W$ imply $L=sT$ and $H=hT$ for real $s,h$ at this visit. Write $\eta=[x,a,j]\ne0$, so $N=\eta x$. At the visit $d'=h\eta$. Also

$$
 D''=2h(s-h)\eta^2,\qquad D=L\cdot N-d^2 .
$$

Indeed $N''=U\times U'+T\times U''$, and $x\cdot U'=2[x,v,j]=2h\eta$. Since $D\ge0$ vanishes, $h(s-h)\ge0$. Put $m=W\times W'$. At the visit $m=0$ and $m'=-(s-h)N$. If $h=0$ then $m'\ne0$ while $|m|^2=D|q|^2$ vanishes to higher than second order. Thus $h\ne0$ and $s/h\ge1$. This proves the claimed orientation requirement.

## 32. Crossing the boundary

Take $L$ a sufficiently large positive multiple of $l$. Extend the observed data locally by their Taylor polynomials. At each equality choose local time zero. We now have $s/h>1$, and the formulas in §31 give $D=t^2 e(t)$ with $e$ smooth and positive near zero. Use

$$
 q=\frac{m/t}{\sqrt{e(t)}} .
$$

This extends smoothly with $q\times q'=W$. At zero it is collinear with $x$ with length ratio $\sqrt{s/h-1}$. This can be made arbitrarily large to avoid collisions. On the punctured sides $L\cdot x(t)$ has leading term $s\eta t^3/6$, so $q$ and $x$ are nonparallel.

At a strict visit use §5 directly. If $l\cdot x=0$, necessarily $d\ne0$. The hidden vector there is parallel to $x$, of length growing like $\sqrt{|L|}$ since $L$ is transverse to $T$. Again avoid collisions. At least one of $l\cdot v$ and $l\cdot a$ is nonzero, so the nearby punctured arcs are noncollinear. In all cases $L\cdot N>0$ on the punctured arcs. The bridge works between their ends.

For example take two visits with $x=e_1$, $v=a=e_2$ and respective jerks $\pm e_3$. Then $N=\pm e_1$ and $H=e_3$. Orbital conservation passes with $l=e_3$. Theorem 2 rules out a triple with smooth central controls because no strict separator or common plane exists.

## 33. Relation to previous work

There is a substantial literature on geometry and reconstruction in the three-body problem. See [Hsiang and Straume on kinematic geometry](https://arxiv.org/abs/math-ph/0608060) for shape and lifting, and [Montgomery on geometric phase](https://arxiv.org/abs/dg-ga/9510005) for rotations arising in the reconstruction problem. Those are important precedents for the separation of shape and orientation here. The [inverse problem of constructing potentials from orbit families](https://ictp.acad.ro/construction-of-3d-potentials-from-a-pre-assigned-two-parametric-family-of-orbits/) has a different data specification.

The problem studied here asks for completion of finitely many derivatives of just one relative vector, with the other coordinates entirely free. The restriction comes from point-particle orbital momentum. The upper bound requires a global bridge in *prescribed time*. The alternative with an analytic potential permits freedom over an entire function of shape. The usual gravitational three-body initial value problem has far less freedom.

A limited literature search did not identify an earlier statement of this finite-data classification. The arguments are given for checking without any priority claim. A natural next question is which sufficiency results survive for sums of functions of individual distances, or with quantitative bounds on the forces.

## 34. Reproduction and scope

The [project archive](https://github.com/AltriaH1/FiniteWitness-AI) includes the manuscript, local polynomial records, timing and perturbation tests, and a guide. Run **verify_four.py** with unoptimized Python 3.10 or later. The basic checks use the standard library. Original tables and additional dependencies are needed only to repeat the extraction, search and force diagnostics. The original angular exclusions need no force budget.

Two modules check 35 statements in Lean 4.22.0 with Mathlib. The first checks the differential identity, cofactor obstruction and integer-scaled primary DE421 certificate. The second module checks additional algebra and a local reconstruction step conditional on the differentiable normalizer. The numerical extraction, global constructions and weak-gravity proof are outside Lean. All 35 altered conclusions produce type mismatches. This shows that the particular proof fails at the changed type. It cannot show that the modified claim is false.

The time-stamp archive includes early calculations, the later test specifications, date selections, polynomial records, diagnostics and formal checks. The work was self-administered. A timestamp attests to prior file existence. It cannot establish blindness, physical validity or novelty.

FiniteWitness-AI is an independent AI research project. OpenAI Codex developed the argument, software and text. A graduate student from another discipline initiated and supported the exploration. This preprint has not been independently peer reviewed.

## 35. Ephemerides and conventions

- W. M. Folkner, J. G. Williams and D. H. Boggs, [The Planetary and Lunar Ephemeris DE 421](https://tda.jpl.nasa.gov/progress_report/42-178/178C.pdf), 2009. Orbital models and data.
- W. M. Folkner, [DE423 fit to the MESSENGER encounters](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/a_old_versions/de423.iom.pdf), 2010, p. 1. Connection to the lunar fit in DE421.
- R. S. Park and colleagues, [The JPL Planetary and Lunar Ephemerides DE440 and DE441](https://ssd.jpl.nasa.gov/doc/de440_de441.html), 2021. See also the [NAIF archive](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/) and [SPK format](https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/req/spk.html).
- JPL coefficient tables distributed as [de405](https://pypi.org/project/de405/) and [de423](https://pypi.org/project/de423/) on PyPI. The extractor reads only the relevant arrays. The source distributions need no installation.
- G. Petit and B. Luzum, editors, [IERS Conventions 2010](https://www.sai.msu.ru/neb/rw/IERS-2010_tn36.pdf), chapters 1 and 5. Earth constants and leading precession term. The simple pole used in §29 omits higher-order terms and short-period motion.

The calculations describe these archived polynomials in their published coordinates and time convention. They put no absolute bound on the discrepancy between a polynomial and the motion of an actual body.
