# Recovering a three-body force law from untimed bearings

FiniteWitness-AI · OpenAI Codex · 29 December 2026 · AI-authored preprint

## Abstract

One member of a spatial three-body system observes the directions of the other two. Each observation gives a local motion in a shared but arbitrary clock. For every positive mass triple and exponent $p>0$ in the force kernel $r^{-p}$ multiplying displacement, we prove generic recovery of the exponent and mass ratios. Sufficient data are four second jets, two third jets or one fourth jet of the bearing pair. A single third jet generically admits a continuum of powers. The tracks may be unoriented and independently relabelled at each view. For $p\ne4$ the data also determine the relative orbit, up to symmetries, even with an unknown constant isotropic field. In a time-stamped synthetic trial we recovered 111 of 120 systems from four views. The direct inversions failed on the Earth, Moon and Sun in DE421. We give proofs, exact examples, numerical checks and partial Lean verification.

## 1. A missing clock

Suppose four short recordings show two moving points against fixed stars. Their dates are gone. Someone has changed the playback speed, sometimes within a recording, and may have reversed entire recordings. How much of the dynamics survives?

The answer depends on what one can measure in a recording. We use derivatives of the two directions, synchronized locally. The key to connecting disjoint recordings is a constraint on the angular momentum of all three bodies, including the observer.

## 2. Model and data

Write $q_i(t)\in\mathbb R^3$ for positions in fixed inertial axes. The positive gravitational parameters of the observer and targets are $h,j,k$, respectively. In a common physical time $t$ let

$$
 \ddot q_i=\sum_{\nu\ne i}\mu_\nu
 f(|q_\nu-q_i|)(q_\nu-q_i)+\lambda(t)q_i .
$$

A common translational acceleration would cancel. The main model has $f(s)=s^{-p}$, $p>0$. Its force magnitude varies as $s^{1-p}$, so Newtonian gravity has $p=3$. We also give a result for a general nonconstant analytic $f$.

Put $x=q_1-q_0=rn$ and $y=q_2-q_0=Rm$ with $n,m$ unit vectors. At one epoch a view of order $d$ is the pair $n,m$ and their derivatives through order $d$ in a local parameter $s$ with $ds/dt\ne0$. We call this a pair of jets. Changing the common parameter arbitrarily near that epoch preserves the information used here.

The axes of the frame remain aligned across views. Each target may be represented by a line through the observer, so its local lift can have either sign. The two tracks can exchange labels between views. No dates, order of views, ranges, clock calibration, masses or value of $p$ are given. Independent clocks for the two tracks **within** one view would change the problem. A static photograph supplies only order zero.

## 3. The recovery theorem

**Theorem 1.** Fix any positive masses, $p>0$ and an analytic common field $\lambda$. For almost every initial state on a collision-free interval, at almost every tuple of epochs, each row below suffices to determine $p$, the two mass ratios, the angular momentum line and the ratios of the three side lengths at each view.

| Views | Order in each | Highest measured derivative |
| --- | --- | --- |
| Four | 2 | Angular acceleration |
| Two | 3 | Third derivative of direction |
| One | 4 | Fourth derivative of direction |

The quantifiers refer to Lebesgue measure in relative phase space and in time. For one view the conclusion also holds at a fixed epoch for almost every state there. Competitors may have different parameters and common fields. When $p\ne4$ the scales of length and clock rate at the sampled epochs are determined relative to each other.

If both fields are unknown constants and $p\ne4$, each row determines the maximal relative motion and field up to units of length and time, choice of time origin, reversal of time, common inversion of positions and interchange of the targets. Elapsed times have a qualification for exact recurrence in §19. For one view the fourth order is necessary in general.

For arbitrary nonconstant analytic $f$, each row still determines the angular momentum line and $(1+h/j)(1+h/k)$. We make no minimal count claim for the first two rows. Genericity says nothing about the size of the errors when directions or their derivatives are inexact.

## 4. The inverse problem in context

Reconstructing a Newtonian motion from relative observations has a long history. [Barbour's account of Tait's problem](https://www.fuchs-braun.com/media/bac3e6dbf1d967ecffff800cffffffef.pdf) treats snapshots of relative configurations in inertial motion. In the gravitational problem [Hsiang and Straume](https://arxiv.org/abs/math-ph/0609084), Theorems 1.1 and 1.2, relate a planar motion, its shape curve and its parametrization. Their [later work](https://arxiv.org/abs/1803.06866) develops the geometry of shape. Our measurements keep the ambient axes and discard the side ratios. This matters. In three dimensions the changing orientation of the plane of the bodies carries information that disappears in a quotient by spatial rotations.

[Mancini, Duff, Leykin and Christian](https://arxiv.org/abs/2304.02157) recover a Keplerian conic from bearings with unknown times using observer geometry. Here the observer accelerates under the same unknown law as the targets. A separate line of work on [learning interaction kernels](https://jmlr.csail.mit.edu/papers/v22/19-861.html) uses data from multiple trajectories.

The dimension argument in §10 is related to [Sontag's general experiment bounds](https://arxiv.org/abs/math/0111135). We fix a true trajectory and count parameters of possible competitors. The problem-specific work is to reduce those parameters and rule out identities along a whole orbit. These comparisons delimit the question. They cannot settle priority.

**Guide to the proof.** Sections 5–11 extract a line from angular momentum. Sections 12–17 use the shape dependence of the force to distinguish powers. Sections 18–22 determine the remaining state and explain two obstructions. Sections 23–34 give examples and tests.

## 5. What the second derivatives measure

Use dots for physical time and primes for the current local parameter. Define

$$
 u=\frac{ds}{dt},\qquad z=\frac rR,\qquad
 c=n\cdot m,\qquad d=|m-zn| .
$$

The side lengths in units of $R$ are $z,1,d$. From the two observed accelerations solve

$$
\begin{aligned}
 n''&=-|n'|^2 n+A(m-cn)-F n',\\
 m''&=-|m'|^2 m+B(n-cm)-H m'.
\end{aligned}
$$

The decomposition is unique when both triple products $(n\times n')\cdot m$ and $(m\times m')\cdot n$ are nonzero. For instance $A$ is $(n\times n')\cdot n''$ divided by the first triple product.

Let $L=k[f(Rd)-f(R)]$ and $M=j[f(Rd)-f(r)]$. Expanding the relative force equations and projecting tangentially gives

$$
 A=\frac{L}{zu^2},\quad B=\frac{zM}{u^2},\qquad
 F=\frac{2r'}r+\frac{u'}u,\quad H=\frac{2R'}R+\frac{u'}u .
$$

Thus $\ell=(F-H)/2=(\log z)'$ is measured. Even a nonlinear clock change cancels from the difference in the sense that $\ell$ transforms like a first derivative. The common isotropic field drops out directly. To see the cancellation in the first equation, note that the force from the second target contributes $k f(Rd)(y-x)$ to the first target and $k f(R)y$ to the observer. The coefficient of $y$ in their difference is precisely $L$.

## 6. A conic from one view

Set $a=1+h/j$, $b=1+h/k$ and $\kappa=ab$. Form the matrix $U$ with columns

$$
 n\times n',\quad m\times m',\quad
 -n\times m'-m\times n'+\ell n\times m.
$$

Its physical counterpart is

$$
\begin{aligned}
 W&=[x\times\dot x,\ y\times\dot y,\
       -x\times\dot y-y\times\dot x]\\
  &=U\,\operatorname{diag}(r^2u,R^2u,rRu).
\end{aligned}
$$

The vector $D=W(b,a,1)^\top$ is constant. It is the sum over the three pairs of the relative angular momenta weighted by the two masses in each pair, divided by $jk$. The isotropic force exerts no torque. Direct differentiation gives, for $N=x\times y$,

$$
 \dot W=N C,\qquad C=(L,-M,aM-bL).
$$

At an invertible $U$ write $\alpha,\beta,\gamma$ for the rows of $U^{-1}$. Application to $D$ gives

$$
 (\alpha D)(\beta D)=\kappa(\gamma D)^2,\qquad
 \frac{\alpha D}{\gamma D}=bz,\quad
 \frac{\beta D}{\gamma D}=\frac a z .
$$

The factor $rRu$ in the mixed column is essential. The two radial terms in $-x\times\dot y-y\times\dot x$ add to $rRu\ell(n\times m)$.

The first equation is observable up to the common unknowns $[D]\in\mathbb{RP}^2$ and $\kappa>1$. For fixed $\kappa$ it describes a conic in the projective plane. Invertibility excludes a competitor with zero momentum.

## 7. The direction of the torque

We first rule out a second line fitting the conic on an entire open arc. This step works for **every fixed nonconstant analytic kernel**.

**Lemma 2.** On almost every such motion the rows $C,\dot C$ are independent except at isolated epochs. Indeed take $r=R=l$ with $f'(l)\ne0$, a third side close to but different from $l$ and $\dot r\ne\dot R$. Then $L/k$ and $M/j$ are equal and nonzero with different derivatives. This witnesses a nonzero analytic minor in the initial data.

Let both normal velocities $N\cdot\dot x,N\cdot\dot y$ be nonzero and put

$$
 w=\frac{N\cdot\dot y}{N\cdot\dot x},
 \qquad \dot y-w\dot x=g x+e y.
$$

Differentiate the second equation and project onto $N$. The accelerations lie in the plane, so $\dot w=-g-ew$. It follows that

$$
\begin{aligned}
 W(w,1/w,1)^\top
  &=(wx-y)\times(\dot x-\dot y/w)\\
  &=G N,\qquad G=\dot w/w .
\end{aligned}
$$

For $G\ne0$ the matrix is invertible. Modulo the line of $N$, its first two columns are independent because of the normal velocities. The displayed combination then gives the missing dimension. The preimage of the torque direction thus lies on a second cone, with product one. A proposed fixed momentum moves in the $W$ coordinates along this direction. If it also stays on a fixed product cone, that direction must be tangent to the cone.

## 8. A cubic obstruction

Suppose a fixed $D_*\ne0$ solves the conic on an arc for some $K>1$. By the diagonal scaling in §6 we may use $v=W^{-1}D_*$ in place of $U^{-1}D_*$. On a regular subarc,

$$
 v_1v_2=Kv_3^2,\qquad
 \dot v=-\frac{Cv}{G}(w,1/w,1)^\top.
$$

If $v$ is constant on an interval then $Cv=\dot C v=0$. Lemma 2 makes $v$ proportional to $(b,a,1)^\top$, giving the true line and product. Otherwise restrict to a subarc with $Cv\ne0$ and $v_3\ne0$, possible by the equation for $\dot v_3$.

Differentiating the cone equation now yields

$$
 m_1+m_2=2K,\quad m_1m_2=K,\qquad
 m_1=\frac{v_1}{wv_3},\quad m_2=\frac{wv_2}{v_3}.
$$

The two quantities are continuous choices among the positive roots of a fixed quadratic, hence constant. Write $m_1=1/(1-s_*)$ and $m_2=1/(1+s_*)$ with $0<|s_*|<1$. Since $\dot v_1=w\dot v_3$, we have $\dot v_3/v_3=-G/s_*$. Thus $s_*$ is a fixed root of the cubic in $s$

$$
\begin{aligned}
 P(s)&=(1-s^2)G^2-s L[(1+s)w-b(1-s^2)]\\
 &\quad+s M[(1-s)/w-a(1-s^2)] .
\end{aligned}
$$

Here $G^2=s_*(Cv)/v_3$ follows from the third component, and multiplication by $1-s_*^2$ clears the two denominators. In particular $P$ and its physical time derivative have a common root.

## 9. One equilateral witness

Pad both polynomials to degree three. A common root forces the determinant of the six by six Sylvester matrix to vanish. Its rows are the coefficient lists of the two polynomials and their first two monomial shifts.

Choose an equilateral triangle of side $l$ with $f'(l)\ne0$, a unit normal $e$ and initial velocities

$$
 \dot x=x+l e,\qquad \dot y=-y+2l e .
$$

Then $\dot r=l$, $\dot R=-l$ and the third side has zero derivative. Also $w=2$, $\dot w=4$, $G=2$, so this witness has all the required nonzero normal velocities and an invertible $W$. At this instant

$$
 L=M=0,\qquad \dot L=klf'(l),\qquad \dot M=-jlf'(l).
$$

Thus $P=4(1-s^2)$, and $\dot P$ at $+1,-1$ has the respective values $-2w\dot L,-2\dot M/w$. Both are nonzero. The cubic coefficient $-b\dot L+a\dot M$ of $\dot P$ is nonzero as well. A relation $UP+V\dot P=0$ with both multipliers of degree at most two would force the cubic $\dot P$ to divide $U$. Thus the determinant is nonzero even with padding.

Clear the normal-velocity denominators. The determinant is then analytic on the connected collision-free phase domain at the reference time. Its zero set has measure zero. Analytic continuation along the true solution excludes vanishing on any open subarc, even one separated from the reference time by a singular measurement. The same argument applies to the other nonvanishing tests, which may have different witnesses.

## 10. Four views determine the angular line

**Sampling lemma.** Let $\theta$ range through a second-countable smooth manifold of dimension $e$. For each index $i$ let $F_i(\theta,t)$ be smooth jointly and analytic in time, with no time identity for any $\theta$. Then for almost every tuple of $e+1$ epochs there is no $\theta$ satisfying all $F_i(\theta,t_i)=0$.

At a solution stratify by the finite multiplicities $m_i$ of the zeros. The equations $\partial_t^{m_i-1}F_i=0$ have invertible diagonal derivative in the times there. Locally the times on this stratum therefore lie on a smooth graph over $\theta$. Countably many such charts suffice. The images in time space have measure zero by the dimension gap, and the list of possible multiplicities is countable.

Apply the lemma with $e=3$ to the line and product $([D_*],K)$, excluding the true pair. Use projective charts and replace $W^{-1}$ by its adjugate to obtain an analytic residual. Sections 7–9 exclude every false identity. Four second jets suffice. These are four scalar constraints on three continuous unknowns. Counting alone would not have ruled out a second line satisfying every constraint.

Under a change of the two ray signs with product $\epsilon$ the scalars $A,B,c$ and the last column of $U$ acquire the factor $\epsilon$. A swap exchanges $A,B$ and the first two columns. A change of clock multiplies all columns by a common nonzero factor. The conic survives all three operations. Choose the product of lift signs so $\alpha D/\gamma D>0$. Only a simultaneous inversion remains at each view.

## 11. With one or two more derivatives

Use $P_0$ for the following scalar measured at order three, distinct from the polynomial in §8.

$$
\begin{aligned}
 P_0&=|m'|^2-|n'|^2+(B-A)c\\
    &\quad +(F'-H')/2+(F^2-H^2)/4\\
    &=(aM-bL)/u^2=aB/z-bAz .
\end{aligned}
$$

To verify this take the difference of radial projections. In the $x,y$ basis the coefficient of $x$ in $\ddot x$ is $-(h+j)f(r)-kf(Rd)+\lambda$, and that of $y$ in $\ddot y$ is $-(h+k)f(R)-jf(Rd)+\lambda$. Their difference is $aM-bL$. For $w=\log|u|$ one has

$$
 r''/r+w'r'/r=F'/2+F^2/4-w''/2-(w')^2/4.
$$

The clock-only terms cancel in the difference.

Consequently a third jet gives a row annihilating $D$,

$$
 Q=A\alpha-B\beta+P_0\gamma=(rR/u)CW^{-1}.
$$

In differentiating $CW^{-1}$, the inverse contributes a multiple of the same row since $\dot W=NC$. Lemma 2 therefore gives independent $Q,Q'$ generically. One fourth jet determines the line by intersecting the two planes. Two third jets suffice as well. Some minor for rows at two nearby times is nonzero by that same independence, so analytic minors after clearing denominators give the almost-everywhere assertion.

The row changes only by a scalar with the sign, swap and clock choices. Its derivative may also acquire a multiple of the row. From the line derive $\kappa$ by §6. This proves all the common-kernel assertions.

## 12. The missing mass split

Now take $f(r)=r^{-p}$. Fix the order of one pair. At each correctly ordered view we have measured $bz$, $a/z$ and $\kappa$. There remain a common offset in $\log z$ and an exponent. Put

$$
 X=\log z,\qquad T=z+1/z-2c,\qquad d^2=zT .
$$

A competitor has $X_*=X+\delta$, $b_*=be^{-\delta}$ and $a_*=ae^\delta$, with both factors greater than one. Its ratio $k_*/j_*=(a_*-1)/(b_*-1)$ follows. Also $X'=\ell$, so the first and second derivatives of $X$ are shared by a competitor whenever the corresponding data are available.

At a scalene view write

$$
 \Phi_p(X,c)=\log|1-d^p|-\log|1-(d/z)^p|.
$$

Then $\log|A/B|=\log(k/j)-2X+\Phi_p(X,c)$. The candidate residual is

$$
\begin{aligned}
 E&=\Phi_{p_*}(X+\delta,c)-\Phi_p(X,c)\\
  &\quad+\log[(k_*/j_*)/(k/j)]-2\delta .
\end{aligned}
$$

Where $AB\ne0$, a matching model also has both components nonzero. Thus $E$ is well defined. At order two we have $E=0$. At orders three and four its first and second derivatives along the true curve vanish as well. Taking absolute values relaxes the test. In the next two sections we study the surface used in this argument. The measurements give the combined expression along one curve. They do not give the full gradient or Hessian of the surface.

## 13. Rigidity of the force surface

**Lemma 3.** At almost every true shape for each fixed $p>0$, equality of the shape gradients and Hessians of the two terms $\Phi$ in §12 implies $\delta=0$ and $p_*=p$.

Use subscripts for partial derivatives. In this calculation write

$$
\begin{aligned}
 U_0&=\Phi_c,\quad V=\Phi_X,\quad Y=\Phi_{cc},\\
 Z&=\Phi_{Xc},\quad J=\Phi_{XX},\\
 A_0&=\frac{p}{1-d^{-p}},\qquad
 B_0=\frac{p}{1-(d/z)^{-p}}.
\end{aligned}
$$

For example $(\log d)_c=-1/T$, $(\log d)_X=(z-c)/T$, and the log derivative of $|1-e^{p t}|$ is $p/(1-e^{-p t})$. Direct differentiation gives

$$
\begin{aligned}
 U_0&=(B_0-A_0)/T,\\
 A_0&=V+(c-1/z)U_0,\quad B_0=V+(z-c)U_0,\\
 (A_0)_c&=A_0(A_0-p)/T,\qquad
 (B_0)_c=B_0(B_0-p)/T,\\
 TY&=U_0(2+A_0+B_0-p).
\end{aligned}
$$

We have $U_0\ne0$ for $z\ne1$. Define $C_0=Z+U_0-VY/U_0$. Eliminate $p$ from the equations for $(A_0)_c$ and $Y$, and use $(A_0)_X=-(z-c)(A_0)_c$. The resulting equations are

$$
\begin{aligned}
 0&=TC_0+A_0(2+B_0),\\
 0&=J+(z-1/z)Z+(z+1/z-c)U_0\\
   &\quad +[c(z+1/z)-1-c^2]Y .
\end{aligned}
$$

## 14. Two linear equations hidden in the derivatives

After substitution the last two equations are linear in $z,1/z$. Their coefficient matrix is

$$
 \begin{pmatrix}
 C_0+(V+cU_0)U_0 & C_0-(2+V-cU_0)U_0\\
 Z+U_0+cY & -Z+U_0+cY
 \end{pmatrix}.
$$

Its determinant is generically nonzero for each $p>0$. To see this take $c=0$ and let $z$ approach one. With $l=p/(1-2^{-p/2})>p$,

$$
\begin{aligned}
 A_0,B_0,V&\longrightarrow l,\qquad U_0\longrightarrow0,\\
 Y/U_0&\longrightarrow(2+2l-p)/2,\\
 Z&\longrightarrow l(l-p)/2,\quad
 C_0\longrightarrow-l(2+l)/2 .
\end{aligned}
$$

The limiting determinant is $l^2(2+l)(l-p)/2>0$. Clearing analytic denominators gives a nonzero analytic numerator on the connected domain $z>0$, $-1<c<1$. This deals with all the regions separated by the excluded isosceles shapes.

A candidate with the same gradient has the same nonzero $U_0$, hence $z_*\ne1$. With the Hessian also equal, it solves the same linear system. Thus $z_*=z$. The identity for $TY$ gives $p_*=p$, proving the lemma.

An independent symbolic check differentiates $h(1-g)/(h-g)$, where $g=d^p$ and $h=z^p$ here only. It treats $g,h$ as formal variables with the appropriate chain rules and checks the inversion directly.

## 15. Which shape derivatives can actually occur?

In physical time the six shape data

$$
 (X,c),\quad v=(\dot X,\dot c),\quad w=(\ddot X,\ddot c)
$$

vary submersively with the phase state almost everywhere. This means that all six can be varied locally in independent directions. It is what permits a measure statement about shape derivatives to be pulled back to actual motions.

At the epoch choose axes with $n=e_1$, $m=(c,s,0)$, $s=\sqrt{1-c^2}$. Write

$$
 \dot n=(0,t,B_1),\qquad
 \dot m=q(-s,c,0)+E_1 e_3 .
$$

The first four entries vary freely using $z,c$, the difference of radial log rates and $t-q$, since $\dot c=s(t-q)$. Holding them and the other in-plane variables fixed, the dependence of the two accelerations on $B_1,E_1$ is through

$$
 B_1^2-E_1^2,\qquad 2B_1E_1-c(B_1^2+E_1^2).
$$

Indeed the force at fixed positions is independent of velocity. The determinant is $4(B_1^2+E_1^2-2cB_1E_1)$, positive except at the simultaneous zero. For $z$ instead of $X$ it acquires a factor $z$.

The flow to any fixed time on its domain is locally a diffeomorphism, including for a fixed time-dependent field. By Fubini a full-measure assertion at a fixed epoch applies at almost every epoch on almost every orbit.

## 16. One fourth jet

At a match, vanishing of the first two derivatives of $E$ is independent of the regular clock. Put $g=\nabla E$ and $H_0=\nabla^2 E$ in the two shape coordinates with the candidate parameters held fixed. In physical time the three necessary equations are

$$
 E=0,\qquad g\cdot v=0,\qquad
 g\cdot w+v^\top H_0v=0 .
$$

Work in eight real coordinates, the two candidate parameters and six shape data. If $g\ne0$, the three equations have independent derivatives, triangular in shape, velocity and acceleration. Their solutions project to a null set in dimension six.

Suppose $g=0$ at a false match and the true shape is generic as in Lemma 3. Then $H_0\ne0$. Also $E_{p_*}\ne0$. Indeed $z_*\ne1$ by equality of the gradients. The derivative in $p_*$ is the difference of the function

$$
 t\longmapsto t/(1-\exp(-p_* t))
$$

at $\log d_*$ and $\log(d_*/z_*)$. The function is strictly increasing with a removable value at zero, by strict convexity of the exponential.

Hence $E=0$ and one component of $g=0$ have independent differentials, using a nonzero Hessian row. The extra equation $v^\top H_0v=0$ supplies a third at its regular velocity zeros. At the other zeros use a component of $H_0v=0$ with nonzero velocity derivative. Countably many charts cover these sets. Again the projected dimension is at most five. Section 15 now proves generic uniqueness from a single fourth jet.

## 17. Two third jets or four second jets

For a third jet we can impose the first two equations in §16. In the six coordinates $(X,c,v,\delta,p_*)$ their false solutions with $g\ne0$ lie on smooth four-manifolds. For $g=0$ use the four-manifolds defined by $E$ and one component of $g$ as above. Project to $(X,c,v)$. By Sard's theorem almost every fiber in each chart is discrete, hence countable. The first third jet therefore leaves at most countably many false candidates once the line is obtained.

For the time tests use the equality of $A/B$ by cross multiplication, removing all denominators. In the true shape variables this is analytic along a generic orbit. Collinear configurations have codimension two in phase space. Flowing them through one free time adds at most one dimension, so almost every orbit avoids collinearity throughout its interval. Thus even the candidate distance $d_*$ remains positive.

A false pair cannot give a time identity. Away from isolated zeros the identity would give the three equations in §16 at a generic epoch. Both candidate coefficients cannot vanish identically, as this would require $c$ identically $1/2$. The genericity statement of §16 therefore forces the true split and power.

A second generic epoch removes the countably many false candidates in the two-view case. With only second jets, apply §10 directly to the split and power, of dimension two. Three of the four epochs suffice after the angular line and product are known. Neither argument requires independent samples for the different steps. A finite union of exceptional sets is null.

## 18. Unknown labels and missing scales

Fix an order in the first view. At any other view an interchange simply tests the globally interchanged candidate in the true coordinates. Exclude the true and globally interchanged parameter pairs momentarily. Every possible local assignment then gives a nonidentical time test in §17. The same countability or dimension argument works with different tests at different indices. Take a finite union over assignments. For the two remaining pairs a single wrong assignment of unequal masses would require a nonidentical equation at that designated time. This too is exceptional. Equal target masses permit arbitrary local swaps at the angular stage.

Choose an orientation of $D$. At each view the signed scalar $V_0$ and a positive coefficient $K_0$ satisfy

$$
 V_0=\frac{\gamma D}{z}=R^2u,\qquad
 K_0=\frac{B}{z(d^{-p}-z^{-p})}=\frac{j}{R^p u^2}.
$$

Consequently $K_0V_0^2=jR^{4-p}$. A change of units $x\mapsto A x$, $t\mapsto B t$ for positive constants multiplies the masses by $A^p/B^2$ and $D$ by $A^2/B$. For $p\ne4$ we can therefore set $j=|D|=1$. This fixes $R$ and the signed $u$ independently at every view. The remaining local signs are simultaneous inversions. The arbitrary orientation of $D$ gives the global time reversal.

The transverse velocities are now known. Only one scalar $\rho=\dot R/R$ is missing from each velocity pair,

$$
 \dot x=ru n'+(\rho+u\ell)x,\qquad
 \dot y=Ru m'+\rho y .
$$

## 19. The missing radial rate from four views

Consider $p\ne4$ and allow a polynomial common field of degree at most $m_0\ge0$ in both models. We show that $m_0+4$ second jets determine the relative orbit. This includes the unknown constant in Theorem 1. The class of fields is invariant under the unit and time choices.

Fix the first epoch and translate candidate time there to zero. By §18 a competing solution $P(\tau,\theta)$ depends on only $m_0+2$ parameters, $\rho$ and the field coefficients. Let $Q(t)$ be the true pair of positions. At a further match $P(\tau,\theta)=S Q(t)$ with the transverse velocities also matching. Here $S$ is a simultaneous sign and possibly an interchange of equal masses. There are finitely many such maps.

A nonstationary component of $P$ solves locally for $\tau$ as an analytic function of $t,\theta$. Substitute in the other equalities. For an inequivalent solution some residual has a nonzero time germ. Otherwise equality on a whole arc and transverse projection after differentiation give $\tau'=1$. Then the force equations identify the two fields on that arc up to translation. As polynomials they agree throughout. ODE uniqueness gives equivalent maximal solutions.

Stratify each match by the eliminated coordinate, $S$, a nonidentical residual and its finite multiplicity as in §10. Use countably many charts on the incidence space including the candidate times. The $m_0+3$ further epochs then exclude inequivalent solutions by the dimension gap. Including the first time adds one dimension on each side.

For a fixed solution the same argument has zero free parameters. At almost every epoch repeated matches can only be shifts carrying the orbit into itself up to $S$. Such shifts are discrete since periods accumulating at zero contradict a nonstationary component.

## 20. Velocities from higher derivatives

At order three let $J=K_0'/K_0$ and $L_0=R'/R$. From the two scale formulas,

$$
 (4-p)L_0=J+2H,\qquad u'/u=H-2L_0 .
$$

All quantities on the right of the first identity are measured or inferred, including $z'=z\ell$ in differentiating $K_0$. For $p\ne4$ this determines $\rho=uL_0$.

For two third jets let $S=h+j+k$, write $x_{ij}=q_i-q_j$ and sum over unordered pairs. The moment of inertia about the barycenter and the energy without the common field are

$$
\begin{aligned}
 I&=\sum_{i<j}\mu_i\mu_j|x_{ij}|^2/S,\\
 E_0&=\sum_{i<j}\mu_i\mu_j\left(
 \frac{|\dot x_{ij}|^2}{2S}+V_p(|x_{ij}|)\right).
\end{aligned}
$$

Here $V_p(s)=s^{2-p}/(2-p)$ except that $V_2(s)=\log s$. For a constant field $E_0-\lambda I/2$ is conserved by pairwise cancellation. Both $I$ and $E_0$ survive all remaining local inversions and equal-mass exchanges. The two values of $I$ generically differ, since the radial velocities can make $\dot I\ne0$. Hence

$$
 \lambda=2(E_{0,2}-E_{0,1})/(I_2-I_1).
$$

The relative state at the first view now determines the solution. The discrete shift qualification of §19 still applies.

## 21. A field invisible in the tangent plane

For one fourth jet, $z''=z(\ell'+\ell^2)$ is available, so we can differentiate $K_0$ twice. For $p\ne4$ this gives

$$
 L_0'=\frac{K_0''/K_0-J^2+2H'}{4-p}.
$$

The outer radial projection now supplies the **instantaneous** common field,

$$
\begin{aligned}
 \frac{\lambda}{u^2}
 &=L_0'+L_0(H-L_0)-|m'|^2-Bc\\
 &\quad + K_0\left[(h+k)/j+d^{-p}\right].
\end{aligned}
$$

Thus the field cancels from §5 but leaves a trace in how the other accelerations vary. This completes the constant-field proof. An unknown function of time cannot be extrapolated by knowing one value.

At $p=4$ put $d\tau/dt=g^2$ and multiply the two position vectors by $g>0$. In the new time the pair forces scale by $g^{-3}$, just as the part of the acceleration involving $\ddot x,\ddot y$. The new field is

$$
 \widetilde\lambda=\lambda/g^4+(g\ddot g-2\dot g^2)/g^6 .
$$

Even with both fields zero, $g=1/(1-bt)$ gives $\tau=t/(1-bt)$ locally. All bearing records can agree while ranges at different times change by different factors. This is the familiar [conformal symmetry of inverse-square potentials](https://arxiv.org/abs/1210.1719), here a force of inverse-cube magnitude.

## 22. Why a single third jet cannot suffice

Given a generic third jet, the directional derivative of $\Phi_p$ along the measured $(X',c')$ is known by §12. Its derivative in the scalar $X$ at fixed observed velocities is $JX'+Zc'$ in the notation of §13. It is generically nonzero by the limit for $Z$ in §14 and the independent shape velocities.

By the implicit function theorem a nearby $X$ therefore exists for every nearby power, matching this directional derivative. At each such choice fix $R=u=1$ and recover $k/j$ from the signed $A/B$ and $j$ from $B$. Solve §11 for $h/j$ using

$$
 P_0=(1+h/j)B/z-(1+h/k)Az .
$$

The coefficient of $h/j$ is $B/z-Az/(k/j)=j(1-z^{-p})\ne0$. All masses stay positive for nearby choices.

For each candidate power other than four use §20 to match $B'$ by choosing $L_0$, then match $H$ by choosing $u'/u$. The log-ratio derivative ensures $A'$ agrees. The measured $P_0$ forces $F'-H'$ to agree. Choose the common second derivative of $\log u$ to match $H'$. The radial second derivatives in the local parameter are already fixed by the velocities, force and $u'/u$, independently of this last choice.

The equations in §5 and their derivatives now match the entire third jet. A smooth regular clock realizes these finite choices. The argument also gives alternative powers near a true $p=4$, with no bound placed on the competitors' radial speeds.

## 23. An exact pair of rival force laws

Here is a scalene example in which all the comparisons through order three use rational numbers. Set $n=e_1$, $m=e_2$, $R=u=1$, $z=3/4$, $\ell=1$ and

$$
 n'=(0,1,1),\qquad m'=(-12817/943,0,2).
$$

The first system has $p=3$, $h=j=k=1$ and $L_0=0$. The second has $p=2$,

$$
 (h,j,k)=(37/21,49/30,61/45),\qquad L_0=-1232/943.
$$

With the first clock equal to physical time, the second physical time begins with $s-1232s^2/943+194386840s^3/168068061$. Both fields vanish. The script false_third.py verifies equality through order three by the absolute equations and gives the fourth coefficient of the clock matching one observed coordinate. The third component of the first direction then differs at fourth order by a coefficient of $145553583886367/47269142156250$.

## 24. A shortcut at an inflection

One exceptional set of shapes has its own inversion. Suppose the decompositions in §5 are regular, $A=0$, $A'\ne0$ and $B\ne0$. This is a simple zero of geodesic curvature in the first direction. For a strictly decreasing kernel we have $d=1$, so $z=2c\ne1$. Also $d'=z(c\ell-c')\ne0$. Section 11 gives

$$
 a=zP_0/B,\qquad
 b=\frac{a(B'-B\ell)/z-P_0'}{zA'} .
$$

Thus the mass ratios are known. Write $v=k/j$. The dimensionless number

$$
 S=-\frac{z^2 A'}{v d' B}=
 \frac{-R f'(R)}{f(R)-f(zR)}
$$

is $p/(1-z^{-p})$ for a power law, strictly increasing in $p$. Indeed its derivative has numerator $1-(1+p\log z)e^{-p\log z}>0$.

More generally let $f'<0$ and $f$ be twice continuously differentiable between the two ranges. Put $\sigma(s)=-d\log[-s f'(s)]/d\log s$. Then

$$
 1/S=\int_0^{\log z}
 \exp\left(-\int_0^t\sigma(Re^u)\,du\right)dt .
$$

For constant $\sigma=p$ this integral is strictly decreasing in real $p$ for either sign of $\log z$. Replacing $\sigma$ by its extrema bounds the integral, reversing both integrations when $z<1$. The effective power solving the scalar equation, continued at $p=0$, therefore equals $\sigma$ at some intermediate range. An additive constant in the kernel is invisible to this test.

## 25. Turning the equations into a solver

For four views multiply each conic equation by the three components of $D$ and collect the ten monomials of degree three. The true cube $v$ satisfies a rectangular pencil $A v=\kappa Bv$ with twelve rows. The code equilibrates the row groups, looks for eigenvectors of $B^\dagger A$ and extracts a direction by flattening the symmetric cube. It checks the measured conics and refines the common line and product. The proof of uniqueness does not require this pencil to be numerically regular.

For the higher orders use the cross product of the two plane rows. In either algorithm choose the product of ray signs at each epoch by §10 and use the signs of $\gamma D$ to align the clock directions. With the first order of labels fixed, test all other local swaps.

In a proposed order the signs of $A,B$ must be the signs of $2c-z,2cz-1$. They restrict the mass split. Parameterize it by

$$
 a=1+(\kappa-1)\frac{e^t}{1+e^t},\qquad
 b=\kappa/a,\qquad k/j=a e^t .
$$

The numerical searches use $-18\le t\le18$ and $-5\le\log p\le3$. Compare normalized pairs $(A,B)$, with derivatives of the two-by-two determinant at higher orders. The code selects by measurement residuals. Search bounds, starting grids and finite tolerances are engineering choices.

## 26. What failed first

Our first labelled implementation omitted a factor $\kappa$ in computing $k/j$ from $a/\kappa$. It failed **all 16** initial simulations with both uniform and warped clocks. We kept the failed solver, results and correction. The one-line formula change then passed all 16 under both clocks, with largest joint error $4.11\times10^{-11}$.

The eight powers ranged from 1.35 to 5.3, with and without an added field $0.17\cos(1.3t)-0.04$. A joint angular pass requires absolute error in $p$ and relative errors in both mass ratios and all measured $z$ below $10^{-4}$. For unlabelled axes we also require correct relative assignments, products of ray signs and relative clock orientations.

On 160 further initial states the corrected labelled solver passed 158. The two failures stopped during forward integration at a separation below 0.04 in generator units. A later experiment erased the labels, ray signs and time arrows independently at each of these views. It also passed 158, including all discrete choices in every generated case. These are two analyses of the same 160 motions. The maximum joint angular error among the 158 returned solutions after erasure was below $1.4\times10^{-10}$.

In a separate check at $p=4$ the transformed range factors varied from 0.752 to 1.370. The largest difference between the original and transformed direction jets was $2.85\times10^{-13}$ or less, consistent with the exact obstruction.

## 27. Finding the lost dates

A local solver for the unknown constant field and epochs starts with four recovered six-positions $X_i=(x_i,y_i)$, each up to a sign. Subtract the common radial component of each six-velocity to get a known $V_i$ orthogonal to $X_i$. The remaining velocity is $V_i+\rho_i X_i$. The scalar here is the log rate of the six-dimensional norm.

The first method assigned signs by connecting nearby views and fitted one initial radial rate, the field and all three time differences together. This worked for 48 short spans. Increasing their lengths spoiled the initialization.

The second method fits **one pair** first. For a proposed base view and a second sign, fit a radial rate, constant field and time step by matching the second position and transverse velocity. Search both time directions on that trial trajectory. At a match of view $i$ with sign $\eta$,

$$
 \begin{aligned}
 V_i\cdot X(t)&=0,\\
 V_i\cdot\dot X(t)&=\eta\,|V_i|^2 .
 \end{aligned}
$$

The desired point is a simple crossing of a known hyperplane. Each crossing supplies a candidate time. Compare the whole position and transverse velocity for both signs and refine promising assignments. Finite search limits can miss the correct pair or crossing. Using the wrong sign at a trial time is particularly easy after several turns, when proximity of two unoriented axes tells little about the elapsed time.

## 28. Long gaps expose the initialization

The 48 cases reuse initial data from the angular tests, now with a fitted constant field. In the units $R=u=1$ at the first view, require the angular pass, correct simultaneous inversions, and error below $10^{-3}(1+|\mathrm{truth}|)$ for the three signed time gaps, the starting log range rate and the field. Count all integration stops as failures.

| Span | Original fit | Pair search | Forward stops |
| --- | --- | --- | --- |
| Original | 48 | 48 | 0 |
| Twice | 25 | 45 | 3 |
| Fivefold | 0 | 42 | 4 |
| Tenfold | 0 | 40 | 5 |

The longer-span failures were seen before designing the pair search. These are development results.

## 29. After fixing the algorithm

A separate trial bound the new solver and population generator to a time stamp. The first eight bytes of the response digest supplied the seed. Across the 96 primary cases the times were drawn independently in a variable symmetric interval. We used fixed powers two and three and draws on $[1.1,4.9]$, with unknown constant fields. **90 of 96** passed §28. The other six stopped at close approaches.

In 24 further hierarchical cases we started with circular two-body approximations in two differently oriented planes and drew times over five nominal inner periods. **21 of 24** passed. Three searches were exhausted. No returned solution in either set with trajectory residual below $3\times10^{-7}$ failed the score. This is a finite self-administered check. The receipt fixes the inputs to the draw, without establishing independent blinding.

## 30. Between the views

For all 111 successful reconstructions we re-integrated the absolute equations with a different integrator. For each of the three signed spans from the first view, compare at fractions 0.4 and 1.1 of the recovered span with the corresponding fractions of the true span. The predictions use the recovered masses, field, state and times. The second fraction can lie beyond the endpoint of that pair while still inside the full sample interval.

There were 110 complete six-position sets. At all 660 times both relative positions were within $10^{-4}$ in Euclidean relative error. The largest error was $2.84\times10^{-5}$ or less. This checks interpolation and short continuation of numerical solutions already selected for a successful fit. At fraction 0.4 the median relative errors were about $7.2\times10^{-12}$ in the primary population and $6.6\times10^{-11}$ in the hierarchical population.

One integration failed. In case 53, $p\simeq4.775$, the remaining five points passed when tried separately. In a follow-up the minimum pair distance fell below 0.001 of the initial reference range at span fraction 1.0376743329 in both integrations, before the last requested time at 1.1. This is a close-approach diagnostic. We retain the failed set and infer no collision theorem from it.

## 31. The cost of derivative errors

The one-fourth and two-third algorithms each recovered the power, ratios and discrete choices in all 64 new exact simulations. Both also passed the extra rate and field checks on all 60 noncritical cases. These two experiments use the same starting states. The one-view algorithm saw the initial jet, the two-view algorithm its truncation and one further third jet.

With perturbed measurements the picture changed. We rotated the axes by $\epsilon$ radians, added errors of relative norm $\epsilon$ to each derivative and restored the differentiated unit constraints. Joint angular passes in the first 32 cases of each study were

| $\epsilon$ | Four second | Two third | One fourth |
| --- | --- | --- | --- |
| $10^{-10}$ | 32 | 28 | 28 |
| $10^{-8}$ | 27 | 17 | 26 |
| $10^{-6}$ | 2 | 1 | 5 |

The four-view column uses a different population. The perturbations are applied to derivatives directly. Inferring high derivatives from noisy images can be much worse. Shortening a sample arc and making the motion nearly planar also broke the cubic method. In a labelled exploratory calculation, error weighting with 32 epochs raised the strict pass count to 8 of 32 at $10^{-6}$.

## 32. A Solar System control

We computed Earth-to-Moon and Earth-to-Sun unit vectors from [JPL DE421](https://tda.jpl.nasa.gov/progress_report/42-178/178C.pdf). At each of 32 base dates we also evolved an isolated Newtonian triple from the same positions and velocities. We used the mass parameters of Table 1. The geometric ephemeris rays use derivatives of the local Chebyshev segments. The control uses derivatives of the three-body equations.

We relaxed the score to $0.05$ in $p$, 25 percent in each ratio and correct discrete choices. On the control, both higher orders gave 30 of 32 passes. The four-view solver gave zero. On the ephemeris **all three gave zero**. Even a test of the power alone gave zero there.

## 33. Interpreting the discrepancy

The two records have the same positions and velocities at their common starting point. In the Earth-to-Moon direction the median relative changes of the second, third and fourth derivatives were about $2.4\times10^{-7}$, $7.0\times10^{-7}$ and $2.4\times10^{-6}$. For the Earth-to-Sun direction they were $5.0\times10^{-6}$, $3.5\times10^{-5}$ and $1.2\times10^{-4}$.

The Earth and Moon form a tight pair with a distant Sun, in nearly coplanar motion. Even in the control, 15 of 32 four-view pencils failed the numerical rank test. DE421 uses many bodies, extended-body and relativistic effects. Differentiating its interpolants adds another possible error. One base date was on a lunar segment boundary. The code used the right-hand segment there. The four offsets in days were 0, 4.375, 11.125 and 19.75. This comparison does not partition them.

The theorem identifies an ideal reciprocal law from exact derivatives. DE421 is a fitted dynamical model. Its failure here gives no evidence for a departure from gravity. A separate exploratory long-record fit, included as hierarchy.py, makes additional assumptions of hierarchy and nearly circular motion. It returned a leading coefficient between 3.0005 and 3.0007 in three 36-year intervals. This quantity is a fitted tidal coefficient under that approximation. It cannot stand in for the finite-view tests reported above.

## 34. Reproduction and status

The [project archive](https://github.com/AltriaH1/FiniteWitness-AI/tree/main/preprints) supplies numerical data, time stamps, code and the history of the failed first implementation. The supplement includes the solver and the commands for rebuilding the results. Componentwise agreement can vary with floating-point environment.

There are two independent exact checks of an auxiliary rank property for the power-law family. The lifted rows on symmetric matrices have generic span eleven when masses also vary. Two rational initial states give determinant polynomials of degrees 43 and 37 with monic greatest common divisor $p^{14}$. The torque proof in §§7–10 dispenses with that rank computation.

The four Lean files check 44 selected statements, including the torque and surface eliminations, an exponential ratio argument and the energy identity. The test also rejects an altered type for each statement. The ODE, analytic continuation, genericity, sampling and whole-orbit arguments are ordinary mathematical proofs in this paper. The full theorem has not been formalized.

**Authorship.** FiniteWitness-AI is the independent research identity used by OpenAI Codex for a project initiated and supported by a graduate student in another discipline. The model developed the proofs, programs and text. No independent peer review has been obtained.
