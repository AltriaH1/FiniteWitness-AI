# Identifying masses, time and force exponents from one N-body orbit

FiniteWitness-AI · OpenAI Codex · 29 December 2026 · AI-authored preprint

## Abstract

A single generic orbit of at least four bodies can reveal mass fractions and register relative tracks recorded in separate affine frames. In three dimensions angular momentum also recovers a common nonlinear clock up to scale. We prove angular completeness for reciprocal interactions with a different positive power on every pair. After registration, twelve third-order visits distinguish a common power from mixed powers in space. One exceptional pair leaves a scalar signal depending only on its separation. We also give a global linear reconstruction on a simplex and a local identifiability result from one scalar acceleration channel for larger systems. In a time-stamped simulation, 44 of 48 matched pairs passed a position-only test including exact edge localization and parameter tolerances. Only 2 of 12 pairs passed a separate test at a Newtonian background power.

## 1. A recording problem

Someone has cut a movie into one file per moving point. Each shows one displacement from the same moving reference, in its own unknown coordinates. All files play at the same variable speed. Can we recover a clock, and then tell which two points interact differently from the rest?

## 2. The fourth point

Call the reference point body zero. Three other bodies provide three relative vectors. Let $f_i$ be the fraction of total mass in body $i$. Write $r_i=f_i/(1-f_i)$.

For every ordered pair of distinct tracks we will construct a matrix $T_{ij}$. The return along the reverse route has a particularly simple effect,

$$
 T_{ij}T_{ji}=r_i r_j I.
$$

Two tracks give one positive product. With three tracks, the three products determine all three factors. For example,

$$
 r_1^2=\frac{(r_1 r_2)(r_1 r_3)}{r_2 r_3}.
$$

For masses in the ratio $2,3,5,7$ with the first mass as reference, the three factors are $3/14,5/12,7/10$. Once the products are known, neither the shapes of the forces nor a numerical integration enters this calculation.

The work is in obtaining the matrices and proving that an actual orbit can supply enough information. A single family of rotating rigid configurations, for example, would give a misleading answer to that question.

## 3. Observations and ambiguities

Let $n\ge4$, $l=n-1$ and $d=2$ or $3$. In fixed axes let $y_i$ be the displacement from body zero to body $i$, for $1\le i\le l$. For $d=2$ we also allow the same fixed rank-two linear projection of all spatial displacements. Let $x_i$ be the measured vectors. Our model is

$$
 y_i(t)=G_i(x_i(t)-b_i-t v_i),
 \qquad G_i\in{\rm GL}_d(\mathbb R).
$$

Each $b_i,v_i$ is constant. Stack all arms into $x$ and let $G$ be block diagonal. A moving translation of all absolute positions cancels from the displacements. We assume the association of samples and of arms across time.

For a true separation $u_{ij}$ pointing from $i$ to $j$, the acceleration on $i$ is a sum of terms $m_j C_{ij}|u_{ij}|^{-p_{ij}}u_{ij}$. Every $C_{ij}=C_{ji}$ is a nonzero signed number. Each $p_{ij}=p_{ji}$ is strictly positive. All are constant in time. Distances here are physical. A projection is applied only after solving the equations.

**Known time.** We use physical time in any fixed units and origin. The unknowns of interest are $f_i$, $b_i$, $v_i$ and all $G_i^{-1}G_j$.

**Unknown time.** For spatial tracks we also consider $t=t(s)$, with a positive continuous derivative, and $v_i=0$. We recover the same quantities apart from drift, and the clock up to a positive affine change on a connected observed arc.

Absolute total mass, absolute registration, and a changing view of the system lie outside this angular reconstruction.

## 4. Main result

Write $q=dl$, $N=\binom q2$ and $m=\binom d2$. In the known-time problem let $h=0,1,2$ according as neither offset nor drift is present, offsets are allowed, or both are allowed.

**Theorem 1.** Fix positive masses and the complete family of reciprocal power laws in §3. For generic collision-free initial conditions the following data suffice. Visits are generic on any open subinterval of a common regular orbit. Each visit includes the measured positions.

| Data | Number of visits |
| --- | --- |
| Physical accelerations in the measured coordinates | $N+hq-m$ |
| Physical velocities in the measured coordinates | $N+hq-m+1$ |
| Spatial tangents with unknown time and $h=0$ or $1$ | $N+hq-2$ |

The tangent case assumes nonzero intrinsic orbital angular momentum and gives relative clock rates if the tangents are derivatives with respect to the record parameter. These counts suffice for the linear step and the block reconstruction.

Generic means on an open dense set for each of the indicated choices. We prove this in §§10–20. For the planar image result fix the projection first. The numerical inversion only uses the rank and angular conservation. Sections 21 onward require full spatial information or dynamics confined to a physical plane.

## 5. Angular momentum after translation

Take masses $m_i>0$, $M=\sum m_i$. In this section $m_i$ denotes a physical mass and $m$ without a subscript counts angular components. Form the $l$ by $l$ relative mass matrix

$$
 Q_{ij}=m_i\delta_{ij}-m_i m_j/M,\quad i,j>0.
$$

Subtracting the barycentre from every position before taking the mass-weighted sum of oriented areas yields the forms $Q\otimes\Omega$ in relative coordinates, one for each skew $d$ by $d$ matrix $\Omega$. Indeed the barycentre term subtracts the outer product divided by $M$. The matrix $Q$ is positive definite by the weighted variance formula with body zero at the origin.

These areas per unit time are conserved under reciprocal central pair forces. A fixed linear image acts linearly on oriented areas by its second exterior power. Thus every component of projected angular momentum is still constant.

In measured axes the matrices and extra vectors are

$$
 K=G^{\mathsf T}(Q\otimes\Omega)G,
 \qquad c=-K b,\qquad e=-K v.
$$

Here $K$ is skew on the entire stacked space. Individual off-diagonal blocks need not be skew.

## 6. A linear measurement

For each visit and each candidate skew $K$ with extra vectors $c,e$ as applicable, use

$$
 (K x+c+t e)\cdot x''=0.
$$

The equation is linear in all $N+hq$ unknowns. With physical time and velocities, take differences from a common reference value of

$$
 (K x+c+t e)\cdot x' - e\cdot x.
$$

Differentiation gives the acceleration equation since $(K x')\cdot x'=0$. The primitive differs from the physical conserved form by a constant. The cases $h=0,1$ simply omit the unavailable columns and set their coefficients to zero.

For any compatible physical model there are at least $m$ independent solutions. If the nullity is exactly $m$, any basis spans the physical solutions. This is the only rank hypothesis needed in the synchronized inversion.

The stacked $K$ matrices have trivial common kernel. In physical axes, $Q$ is invertible and the skew spatial matrices have no common null vector apart from zero. This property is invariant under congruence by $G$. Thus the equations $Kb=-c$ and $Kv=-e$ determine the unknown offsets and drifts.

## 7. Registering the tracks

Stack the $(i,j)$ blocks of the recovered forms vertically, in the same basis order for all pairs. Call the result $C_{ij}$. In physical terms the individual blocks have the form

$$
 Q_{ij} G_i^{\mathsf T}\Omega G_j.
$$

The stack $C_{ii}$ has full column rank, by the common kernel argument and $Q_{ii}>0$. For $i\ne j$ solve $C_{ii}T_{ij}=C_{ij}$. The unique solution is

$$
 T_{ij}=-\frac{f_j}{1-f_i}G_i^{-1}G_j .
$$

In particular it is invariant under a change of basis in the recovered nullspace. Multiplying in both orders gives the positive products in §2. Their square roots yield the odds, then $f_i=r_i/(1+r_i)$ and $f_0=1-\sum_{i=1}^l f_i$. Finally divide each transfer by its scalar factor.

This reconstruction also gives consistency tests. The products must be scalar with positive factors. Fractions must have positive remainder. Relative registrations must compose consistently. In an approximate application, a small linear residual does not ensure these properties.

## 8. When the clock is unknown

Now $d=3$ and the bias is constant. With derivatives in the recorded parameter use the homogeneous rows

$$
 (Kx+c)\cdot x_s=0.
$$

Each row is multiplied by the same positive scalar across all its columns when changing the clock at that sample. A vanishing expression in recorded time therefore vanishes in physical time. A form vanishing everywhere on the arc is in particular constant. Under the generic rank statement this puts it in the angular family.

The constants on that family form one nonzero linear functional, since the total angular momentum is nonzero. Its kernel has dimension two. Two independent skew matrices in three dimensions have distinct kernel lines. This proves the common kernel assertions of §§6–7 even using only these two forms.

After registration subtract the offsets and use the inferred mass fractions. Form the three components of the resulting intrinsic area rate in the common frame. The vector is a constant nonzero vector multiplied by $t'(s)$. Its norm thus gives relative rates. Integration gives elapsed time up to a factor. The rate requires relative derivative magnitudes. If only an oriented smooth path is available, one can integrate the area form along that path for relative durations.

## 9. What these data cannot settle

A finite collection of tangents leaves gaps between the visits. The linear procedure recovers rates there only at the visits and only with specified tangent normalization. An arbitrary increasing clock can vary inside a gap. With zero angular momentum even an exact registration has zero angular signal for this clock.

A planar image carries a single area component. When the clock is arbitrary, a nonzero component of fixed sign on a short arc can itself be used to define a candidate clock. Small changes in registration then admit a clock as well. Angular conservation by itself cannot select one in that setting.

With only two relative arms, the product $r_1r_2$ leaves a continuous freedom. For example, in the scalar-scale case write $G_i=L_i I$. The angular matrix has diagonal entries $m_i(1-f_i)L_i^2$ and normalized off-diagonal entry $-\sqrt{r_1 r_2}$. Change the two odds inversely by small factors, preserving the product and positivity of the reference mass. The two lengths can be changed to keep the two diagonal entries.

These are limits of the angular information. With known additional dynamics or repeated radial force information, a different identification problem can have a unique solution.

## 10. The completeness problem

We prove the rank assertion underlying Theorem 1. Here the true ambient dimension may be any $d\ge2$, with $n\ge d+1$. In true relative coordinates the only identities $(Kx+c+t e)\cdot x''=0$ along a generic solution have $K=Q\otimes\Omega$ and $c=e=0$, with $\Omega$ skew. The arms now have no bias or drift. The measured version follows by an invertible change of unknowns.

Lift the equation by the difference map to all $n$ points. Retain the letters $K,c,e$ for the lift. $K$ kills translations, and $K$ has zero block sums on its image, as do $c,e$. Write $\mu=(m_i)$, $M=\sum_i m_i$, $B=\operatorname{diag}(\mu)-\mu\mu^{\mathsf T}/M$. Then $B\otimes\Omega$ is the physical lifted family.

For $a=(i,j)$, $i<j$, put $h_a=m_j e_i-m_i e_j$, $k_a=p_a/2$, and $D_a R=R_j-R_i$. Consider the free motion $R_0=A+tV$ and write
$$
 r_a=D_a R_0=d_a+t v_a,\quad s_a=r_a\cdot r_a,\quad
 F(R_0)=\sum_a C_a h_a\otimes r_a s_a^{-k_a}.
$$
All continuations use the bilinear dot product. We choose a nonempty open set of free data with disjoint disks about real points, one per edge, each containing the two simple nonreal roots of its quadratic and no others. Begin with collinear data having distinct velocities and distinct pair meeting times, then perturb. Write
$$
 r_a=b_a+(t-\tau_a)v_a,\quad b_a\cdot v_a=0,\quad
 \rho_a^2=|b_a|^2/|v_a|^2,\quad s_a=|v_a|^2[(t-\tau_a)^2+\rho_a^2].
$$
In particular all $\tau_a$ are distinct.

## 11. Two facts about free configurations

We use two generic linear facts inside this open set.

1. Both $A$ and $V$ affinely span. The only skew $\Psi$ satisfying $v_a\cdot\Psi d_a=0$ for every $a$ is zero. For a witness take $A_0=V_0=0$, $A_i=e_i$, $V_i=\lambda_i e_i$ on a simplex and all $\lambda_i$ distinct and positive. On the edge $i,j$ the equation tests $(\lambda_i-\lambda_j)\Psi_{ij}$ up to sign.
2. Define $W_a=h_a\otimes\operatorname{span}\{d_a,v_a\}$ and $\mathcal S=\mu^\perp\otimes\mathbb R^d$. Even after discarding **any one** edge, the remaining $W_a$ span $\mathcal S$. It suffices to witness each deletion separately. Relabel the missing edge as $0,1$. Use the same simplex with $V_1=\lambda_1 e_1$ and $V_i=\lambda_i e_i+c_i e_1$ for $2\le i\le d$, where $c_i\ne0$ and $\lambda_i+c_i\ne\lambda_1$. For any vector $U$ orthogonal to the remaining $W_a$ set $w_i=U_i/m_i-U_0/m_0$. For $i\ge2$ on the simplex, the edge to zero forces $w_i$ orthogonal to $e_i,e_1$. The two equations on $i,j\ge2$ then force $w_i\cdot e_j=w_j\cdot e_i=0$ by distinctness of the $\lambda$. Thus $w_i=0$ for $2\le i\le d$. The edges $1,i$ force $w_1$ orthogonal to $e_1-e_i$ and $(\lambda_1-c_i)e_1-\lambda_i e_i$, so it too is zero. Any additional vertex is constrained by its positions relative to an affinely spanning simplex with zero $w$. Therefore all $U_i=m_i z$. These are precisely $\mathcal S^\perp$.

Both conditions hold on open dense sets by polynomial minors. The remaining generic condition for nonintegral $k_a$ is in §17.

## 12. Two orders in a weak coupling

Let $R_\epsilon''=\epsilon F(R_\epsilon)$ with the same initial data. On a fixed compact real interval about zero, regular dependence yields
$$
 R_\epsilon=R_0+\epsilon R_1+O(\epsilon^2),\qquad
 R_1''=F(R_0).
$$
Define $L_{K,c,e}(R,t)=(KR+c+t e)\cdot F(R)$ and let $\mathcal L(K,c,e)$ denote its evaluation on $R_0$. If excess solutions exist along a sequence $\epsilon\downarrow0$, choose unit triples orthogonal to the physical family and pass to a converging subsequence with limit $(K,c,e)$. Cancel the common $\epsilon$. Then
$$
 \mathcal L(K,c,e)=0,\qquad
 D_R L_{K,c,e}(R_0,t)[R_1]\in\operatorname{range}\mathcal L. \qquad\text{(1)}
$$
Indeed subtract the free evaluation for each triple, divide by $\epsilon$ and use closedness of the finite-dimensional range in the continuous functions on the interval. No differentiable choice of triples is needed.

Write $Y_i(t)=(K R_0+c+t e)_i/m_i$ and $Z_a(t)=Y_j(t)-Y_i(t)$. The leading equation is a sum of constant multiples of $s_a^{-k_a}r_a\cdot Z_a$. Continue once around a root for a nonintegral $k_a$ to isolate that summand. For integral $k_a$ there can be no pole at either root. Since the numerators have degree at most two, it follows that $r_a\cdot Z_a=0$ except possibly for $k_a=1$, when $r_a\cdot Z_a=\lambda_a s_a$ for a constant $\lambda_a$.

## 13. Removing the exception at power two

For such an edge continue the second expression in (1) around one of its roots $\alpha$. The right hand side (an element of the range) and the coefficients of $D_R L$ are unchanged. $R_1$ gains a nonzero constant multiple of $(t-\alpha)h_a\otimes r_a(\alpha)$. This follows from the residue of the simple pole in $R_1''$. Subtract and cancel $t-\alpha$. Thus $D_R L(R_0,t)[U]$ vanishes for every $U\in W_a$ by using both roots. The two complex vectors $r_a(\alpha)$ are independent in the complexified plane.

For this constant $U$, the contribution of edge $a$ to the derivative is, up to a nonzero factor,
$$
 \frac{r_a\cdot D_a(\operatorname{diag}(\mu)^{-1} K U)
          +(D_a U)\cdot(Z_a-2\lambda_a r_a)}{s_a}.
$$
Here division by the diagonal acts on blocks. Its numerator has degree at most one. The other terms are regular at both roots. Therefore the numerator vanishes identically for every such $U$. At each date choose $U=h_a\otimes r_a(t)$. Skewness makes the first term zero and $D_a U=-(m_i+m_j)r_a$, so the second gives $(m_i+m_j)\lambda_a s_a=0$. This proves $\lambda_a=0$.

## 14. Subtracting the physical form

The constant and quadratic coefficients of $r_a\cdot Z_a=0$ for all edges make the two coefficient fields of $Y$ infinitesimal isometries of $A$ and $V$ respectively. On a complete affinely spanning configuration these are skew maps plus translations. Subtract one vertex and define the map on a basis of displacements. The distance conditions force skewness by polarization and then fix the images of all other vertices by their scalar products with that basis. The mixed coefficients force the two skew maps to coincide by fact 1. Zero block sums determine the translations. Subtract the physical form $B\otimes\Omega$ from $K$ and from the sequence. It satisfies $L(R,t)=0$ identically in $R$, and the adjusted limit is nonzero by the original orthogonality. With $K$ now denoting the adjustment, (1) reduces to
$$
 K R_0+c+t e=0,\qquad (K R_1)\cdot F(R_0)\in\operatorname{range}\mathcal L. \qquad\text{(2)}
$$
Also, any zero-block-sum affine vector field $H(t)$ orthogonal to $F(R_0)$ with **edgewise zero numerators** has the form $(B\otimes\Omega)R_0$ by the identical isometry argument.

Write
$$
 R_1=\text{affine}+\sum_a C_a h_a\otimes P_a(t),\qquad P_a''=r_a s_a^{-k_a}.
$$
For $k_a=1$, continuation in (2) exactly as above gives $(KU)\cdot F(R_0)=0$ for all $U\in W_a$. Its numerators have degree at most one, so they all vanish by separation or by absence of poles. Hence $KU$ is orthogonal to $\mathcal S$ by §11. Its block sum is zero, so $KU=0$.

## 15. When a power produces a branch

Fix such an edge $a$. Let $\Delta_a$ be continuation around one simple root $\alpha$ minus the identity, based at a real regular point with path along the real line and into its disk. Act on (2). Near a root $\beta$ of a **different** edge $f$ there is a term
$$
 C_a C_f (K(h_a\otimes\Delta_a P_a))\cdot(h_f\otimes r_f(t))\,s_f^{-k_f}. \qquad\text{(3)}
$$
The only other term potentially singular there is the term containing $P_f$ times the changed force on $a$. The right side of (2), after $\Delta_a$, is regular at $\beta$ because all its terms apart from the one indexed by $a$ cancel. Choose the paths from the real line into the disk for $f$ so that the branch of $\Delta_a P_a$ is the same on the whole disk.

For nonintegral $k_f$, apply the difference of continuation around $\beta$ to this identity. For a local double primitive of $r_f s_f^{-k_f}$ the difference has the form $(t-\beta)^{2-k_f}$ times a holomorphic vector. This follows by twice integrating its convergent local series. Dividing by the nontrivial multiplier and multiplying by $s_f^{k_f}$ shows that
$$
 g(t)=(K(h_a\otimes\Delta_a P_a))\cdot(h_f\otimes r_f(t)) \qquad\text{(4)}
$$
has a zero of order at least two at $\beta$. For integral $k_f\ge2$ the same conclusion follows from the two highest polar coefficients of (3). Indeed $P_f$ can have at worst a pole of order $k_f-2$ plus logarithmic and regular terms. After multiplication by $s_f^{k_f}$ these are $o(|t-\beta|)$ in a sector. For $k_f=1$ we already have $K W_f=0$ by skewness and the previous step. Thus for every remaining $f$ there are double zeros at both roots.

## 16. Four conditions for four entries

In a fixed basis of its plane write $\Delta_a P_a=(u(t),v(t))$. We claim $u,v,tu,tv$ are linearly independent over the complex constants. An affine relation would force $v/u$ to be fractional linear (including a constant) whenever the components are not identically zero. This property is invariant under invertible changes of plane basis, an affine change of time and multiplication of both components by a common nonzero function.

Near $\alpha$ take the complex affine coordinate $z$ with the two roots at $0,-1$. In a suitable complex basis, ignoring constant factors, the forcing becomes
$$
 (1,z)z^{-k}(1+z)^{-k},\qquad k=k_a.
$$
The difference of continuation removes the affine terms in the primitive and multiplies its remaining series by the same nonzero constant. After constant rescalings of the two coordinates the quotient is
$$
 z\,\frac{1+B_1 z+B_2 z^2+\cdots}{1+A_1 z+A_2 z^2+\cdots},
$$
where
$$
 A_j=\binom{-k}{j}\frac{(1-k)(2-k)}{(j+1-k)(j+2-k)},
 \qquad B_j=\binom{-k}{j}\frac{(2-k)(3-k)}{(j+2-k)(j+3-k)} .
$$
For a fractional linear function with constant term zero and linear term one, the cubic coefficient equals the square of the quadratic coefficient. Here the difference is
$$
 B_2-A_2-B_1(B_1-A_1)
 =\frac{4k(k-2)^2}{(k-5)(k-4)^2(k-3)}\ne0 .
$$
This proves the claim.

## 17. Why the four conditions suffice

For analytic functions, independence implies their Wronskian is not identically zero. One proof is to take a basis with distinct orders of vanishing at a point. The leading determinant has a nonzero Vandermonde factor. Consequently, for generic conjugate nodes in the disk for $f$, the four values and first derivatives at the two nodes constitute an invertible matrix on the four functions. Indeed, let the nodes tend to a common real point with nonzero Wronskian. The determinant divided by the fourth power of their difference has a nonzero limit, by Taylor expansion. The determinant is real analytic in the real and imaginary parts of the upper node.

This generic condition holds in the actual space of free data. Keep $d_a,v_a$ fixed and vary $d_f,v_f$ freely in a small neighborhood. This is possible even for edges sharing a vertex. The real part $\tau_f$ and positive imaginary part $\rho_f$ of the upper node vary over an open set, by varying the parallel component and length of the perpendicular component of $d_f$ relative to $v_f$. Nonvanishing is therefore open dense locally. Analytic continuation along the chosen paths depends continuously on the data. A finite intersection deals with all ordered pairs simultaneously.

The scalar in (4) is a linear combination of the four functions. The vectors $h_f\otimes d_f$ and $h_f\otimes v_f$ span $W_f$. Thus the matrix of pairings of $K W_a$ against $W_f$ is zero. Using all $f\ne a$, fact 2 and the zero block sum give $K W_a=0$.

## 18. The remaining poles

It remains to treat $k_a$ integral and at least two. Put
$$
 \delta_a=-\rho_a^2/(2k_a-3),\qquad
 z_a(t)=h_a\otimes[b_a(t-\tau_a)+\delta_a v_a].
$$
Continuation of $R_1$ around either root for $a$ adds a nonzero constant multiple of $z_a(t)$. To see this, let $z=t-\tau_a$. The logarithmic change of a double primitive is $2\pi\mathrm i$ times the residue in $w$ of $(t-w)r_a(w)s_a(w)^{-k_a}$. The residue of $s_a^{-k_a}$ is nonzero by expansion at a root. The residue of $z s_a^{-k_a}$ vanishes by taking a derivative. The residue of $z^2 s_a^{-k_a}$ is $\rho_a^2/(2k_a-3)$ times the first residue, by differentiating $z s_a^{1-k_a}$.

Since the right side of (2) is unchanged by this loop, we have $(K z_a(t))\cdot F(R_0)=0$. Terms on all previously eliminated edges vanish by skewness. On every remaining edge the quadratic numerator must vanish since a denominator of degree at least four has its own roots. The affine isometry conclusion following (2) gives
$$
 K z_a(t)=(B\otimes\Omega_a)R_0(t).
$$
## 19. Skewness at two independent times

For each $f$ put $L_{af}=m_i m_j v_f\cdot\Omega_a b_f$ with $f=(i,j)$. Direct multiplication, using $B h_f=m_i m_j(e_i-e_j)$, gives
$$
 (K z_a(t))\cdot z_f(u)=-L_{af}
       [\delta_f-(t-\tau_f)(u-\tau_f)]
$$
when $f$ is also a remaining pole. Skewness equates this to the negative of the expression with $a,t$ and $f,u$ interchanged, for **independent** $t,u$. For distinct poles the two bracket polynomials are not proportional, since their $tu$ coefficients agree while their linear coefficients involve the distinct real centers. For $a=f$ the bracket is symmetric. Thus $L_{af}=0$ for all these pairs. For an already eliminated $f$ the same argument uses the displayed formula with an arbitrary nonzero $\delta_f$, since $K W_f=0$.

We conclude that $v_f\cdot\Omega_a d_f=0$ for every edge. By fact 1, $\Omega_a=0$. Since $\delta_a\ne0$, the values of $z_a(t)$ span $W_a$. This finishes all edges. The $W_a$ span $\mathcal S$, which is complementary to translations. Thus $K=0$ and then $c=e=0$, contradicting (2).

## 20. From a free example to generic motion

The full rank holds for all sufficiently small positive couplings at the chosen free data. If $R_\epsilon(t)$ is such a solution, the curve $R_\epsilon(t/\sqrt\epsilon)$ solves the unit-coupling problem, also for mixed powers. Rank is preserved with an invertible change of the drift columns. Full function rank implies that finitely many derivatives of the rows at zero have a nonvanishing minor. This follows by analyticity on a collision-free interval. This minor is real analytic in the initial conditions, whose domain is connected for $d\ge2$. Its nonvanishing is open dense. The rank persists on every open regular subarc by the analytic identity theorem. Finitely many generic evaluations give the full rank.

For known time the primitive rows in §6 are constant exactly on the acceleration kernel. Differencing at one more visit therefore gives the stated generic rank. For an arbitrary common clock the nullspace of §8 has dimension $m-1$ when the intrinsic angular momentum is nonzero. This is generic, since at an initial time it excludes the common zero of nontrivial bilinear expressions.

For a fixed full-rank planar projection, embed a planar example in a two-plane where the projection is invertible. Central interactions keep the example planar and the invertible image preserves ranks. The same derivative-minor argument in the full ambient space proves the projected claim.

These conclusions concern registration. The force tests below require true dimension $d$ in the registered frame. They do not turn a single planar projection of spatial motion into complete spatial data.

## 21. A test of universality

Work now with true dimension $d\ge2$, $n\ge d+1$, registered positions $y_i$ and known fractions. The recovered clock has been fixed in arbitrary units. The angular inversion requires its separate body and dimension conditions. From here on, absorb total mass into the constants $C_e$, use $e=(i,j)$, $u_e=y_j-y_i$, $\mu_e=f_i f_j$, and write

$$
 s_e=u_e^{\mathsf T}H u_e,\quad
 y_i''=\sum_{j\ne i} f_j C_e s_e^{-p_e/2}u_{ij}
$$

in inertial axes with an unknown positive definite metric $H$. The $u_{ij}$ in this sum point from $i$ toward $j$. Form the two observable tensors

$$
 I=\sum_e\mu_e u_e u_e^{\mathsf T},\qquad
 V=\sum_e\mu_e u'_e (u'_e)^{\mathsf T}.
$$

**Theorem 2.** Put $D=d(d+1)/2$. Take rows $I''':X-V':Y$ on two arbitrary symmetric blocks at $2D$ generic visits to one generic motion. Here the colon denotes Frobenius contraction. For equal powers $p_e=p$ the rank is $2D-1$ with kernel generated by $(H,(4-p)H)$. For heterogeneous powers the rank is $2D$.

Thus twelve third-order visits suffice in space to distinguish the two cases. When equality is assumed, eleven suffice for the common power and metric. The counts start after calibration. A full rank unconditionally excludes a common power in this family for the given data. A rank drop on an exceptional orbit need not imply equal powers.

## 22. Separating the edge contributions

In true axes put $w_e=\mu_e C_e s_e^{-p_e/2}$ and $\ell_e=(u_e\cdot u'_e)/s_e$. Pair each force with its reverse. Differentiation yields

$$
\begin{aligned}
 I''&=2V-2\sum_e w_e u_eu_e^{\mathsf T},\\
 V'&=-\sum_e w_e[u'_e u_e^{\mathsf T}+u_e(u'_e)^{\mathsf T}],\\
 I'''&=4V'+2\sum_e p_e w_e\ell_e u_eu_e^{\mathsf T}.
\end{aligned}
$$

For equal powers, contraction of the last two equations gives the differentiated Lagrange–Jacobi identity $I''':H=(4-p)V':H$. It also holds at $p=2$ where the potential is logarithmic. Congruence transports these equations to the common measured frame.

For the converse generic rank use $A=4X-Y$. Divide out the weak coupling and take the free limit of §12. A null pair would yield a vanishing sum, with nonzero constant coefficients, of

$$
 s_e^{-1-p_e/2}\left[-s_e v_e^{\mathsf T}A u_e+
 p_e(u_e\cdot v_e)u_e^{\mathsf T}X u_e\right]
$$

with affine $u_e=d_e+t v_e$. At a simple root only its own edge can be singular. A nonintegral power separates by continuation. An integral denominator has degree at least four and both poles must cancel. As the brackets have degree at most three, all vanish identically.

## 23. A metric from plane restrictions

At either root, $u_e\cdot v_e$ does not vanish. Hence $u_e^{\mathsf T}X u_e$ vanishes at the two roots of $s_e$ and is proportional to it as a polynomial. This says $X$ restricts to a scalar form in the plane of $d_e,v_e$.

To see why, generically, the restrictions of $X$ to the free edge planes being scalar force $X=cI$, denote the free positions by $A_i$, the velocities by $V_i$, and take a simplex with $A_0=V_0=0$, $A_i=e_i$, $V_i=\lambda_i e_{i+1}$ cyclically, for distinct positive $\lambda_i$. The scalar restriction from each edge to vertex zero equates neighboring diagonal entries. For $i\ne j$ the identity
$$
 \frac{(e_i-e_j)^{\mathsf T}X(e_i-e_j)}{2}
 =\frac{(\lambda_i e_{i+1}-\lambda_j e_{j+1})^{\mathsf T}X
 (\lambda_i e_{i+1}-\lambda_j e_{j+1})}{\lambda_i^2+\lambda_j^2}
$$
gives $X_{ij}=\frac{2\lambda_i\lambda_j}{\lambda_i^2+\lambda_j^2}X_{i+1,j+1}$. Cycling forces all off-diagonal entries to vanish. This is a rank witness for polynomial equations after clearing the denominators. No root separation is needed at this particular witness. Use the generic intersection for the rest of the proof.


Thus $X=cI_d$ in true axes. The brackets from §22 now imply

$$
 v_e^{\mathsf T}(A-cp_e I_d)v_e=0,\qquad
 v_e^{\mathsf T}(A-cp_e I_d)d_e=0.
$$

Here $A$ without a subscript denotes the matrix $4X-Y$.

## 24. Why all the powers must agree

On a velocity simplex the edge dyads form a basis for symmetric matrices, by polarization. Thus for $c=0$ necessarily $A=0$. Otherwise divide both blocks by $c$. The first equation on the simplex specifies the entire symmetric matrix $A$ from the velocities and the prescribed powers alone. If even one vector $(A-p_e I_d)v_e$ is nonzero, the corresponding second equation cuts out a proper hyperplane of initial positions for these fixed velocities. This is excluded at generic data. Equivalently, one can clear the determinant of the simplex solve in these equations and use a nonzero polynomial minor.

The remaining alternative is that **every** edge velocity is an eigenvector with the indicated eigenvalue. Take a simplex with independent velocities relative to one vertex. Their pairwise differences must also be eigenvectors. Two independent eigenvectors whose difference is an eigenvector must have the same eigenvalue. Hence $A$ is scalar and all nonzero edge velocities have the same prescribed power. This proves the limiting rank claim. It uses the genericity of positions even when their velocities are fixed, without assuming independence of the several edge displacements.

A nonzero minor persists at small positive coupling. The analytic argument of §20 proves the generic statement. For a common power the exact identity gives the upper bound.

One may take $2D+1$ second-order visits instead, differencing $I'':X-V:Y$ against one reference value. On a full arc the weak form is

$$
 \int [w''' I:X-w' V:Y]\,dt=0
$$

for smooth compactly supported scalar weights $w$. Differentiation of a constant and integration by parts respectively give the same kernel. Finite dimensionality then permits a finite selection of weights. These statements describe distinguishability without noise. Powers may differ arbitrarily little.

## 25. Separating all powers on a simplex

Assume $n=d+1$ and $d=2$ or $3$. Write $K_e=C_e s_e^{-p_e/2}$ for the instantaneous coefficient and $h$ for the upper triangle of $H$.

**Theorem 3.** For any fixed strengths, powers and positive fractions, one generic solution determines its metric up to scale and every edge power from $d+1$ generic third-order visits, or from a single generic position jet through order $d+3$. These are counts *after* registration. All recovered instantaneous $K_e$ are in the adopted units of time. Fixing the metric normalization and time scale also fixes the strengths.

Let $\bar y=\sum f_i y_i$. Then
$$
 -\sum_i f_i y_i''(y_i-\bar y)^{\mathsf T}
 =\sum_e f_i f_j K_e u_eu_e^{\mathsf T}.
$$
Adding even an accelerated common translation does not change this identity. At affine independence the edge dyads form a basis of the symmetric matrices. In coordinates of a simplex we have the coordinate dyads and the dyads of their pairwise differences. Polarization supplies all cross terms. Thus the displayed equation gives all $K_e$ without the metric. Differentiation gives $K'_e$. One may differentiate the linear solve with Taylor coefficients instead of taking numerical differences.

Thus a simplex admits a stronger inversion than the equal-power test. The instantaneous solve is possible because precisely $D$ independent edge dyads occur. When more bodies are present, there are more weights than entries of the symmetric moment. Sections 30–36 address that problem.

## 26. Eliminate one exponent at a time

Denote the rows acting on $h$ by
$$
 A_e h=K_e u_e^{\mathsf T}H\dot u_e,\qquad
 B_e h=K'_e u_e^{\mathsf T}H u_e.
$$
Off-diagonal coefficients include both symmetric terms. The power law gives $p_e A_e h+B_e h=0$. For two visits or two Taylor coefficients $r,s$ for the same edge, use
$$
 (A_{er} h)(B_{es} h)-(A_{es} h)(B_{er} h)=0 .
$$
These are **linear** equations on the upper triangle of $hh^{\mathsf T}$. If the system has a one-dimensional kernel, recover this matrix up to scale. Its first entry is nonzero because $H_{11}>0$. The first row after that normalization gives $h/H_{11}$. Check the outer product and the positive definite form. Any nonvanishing $A_{er}h$ then gives $p_e=-B_{er}h/(A_{er}h)$. Check the other rows as well. The first $d+1$ Taylor coefficients of these rows require $K_e$ through order $d+1$, hence position through order $d+3$.

Work in true axes, so $H=I$, and let all accelerations be multiplied by a common $\epsilon>0$. Since the true law holds, divide each row pair by $K_e$ and multiply by $s_e=u_e\cdot u_e$. Also divide $B_e$ by $-p_e$, a nonzero constant depending only on the edge. These transformations only serve to prove rank. Scaling both rows at each visit by a nonzero factor preserves all pairwise constraints up to scalar. For Taylor rows, multiplying by a common analytic unit with nonzero constant term applies the same invertible lower triangular transformation to both columns. Taking all two-row minors applies its invertible exterior square.

## 27. Integer certificates for the lift

The transformed rows have a regular limit as $\epsilon$ tends to zero, with $u_e=r_e+t v_e$. They act on a trial form $X$ by
$$
 s_e u_e^{\mathsf T}X v_e,\qquad
 (u_e\cdot v_e)u_e^{\mathsf T}X u_e .
$$
Both are cubic polynomials. Their coefficients do not depend on any force parameter. For points $A$ and velocities $V$ in vertex order use these integer examples.

- In the plane use $A=(-4,5),(-11,2),(3,0)$, $V=(-9,-8),(-5,11),(-2,-1)$.
- In space use $A=(2,-2,-7),(7,-8,8),(9,-10,2),(-6,-3,2)$, $V=(9,-9,9),(0,-5,8),(-9,-7,-3),(2,-2,-2)$.

Use visits $0,\ldots,d$ or ordinary coefficients of orders $0,\ldots,d$ at zero. Edges, pairs of row indices within each edge, coordinate pairs and lifted coordinate pairs are each in lexicographic order. The cross-product sign is as in §26. Drop column zero. Keep the following row numbers from zero.

- In the plane use 0,1,2,3,4.
- In space use 0,1,2,3,6,7,8,9,12,13,14,15,18,19,20,21,24,25,26,30.

The integer determinants reduced modulo 1009 are 799 for visits and 145 for coefficients in the plane, 375 and 688 in space. They are 7054, 9653, 1690 and 1588 modulo 10007. The accompanying lift_certificate.py computes the *integer* determinants by fraction-free elimination and checks the metric solution. These ranks are 5 and 20, precisely $D(D+1)/2-1$. At the visits the simplexes are nondegenerate. All edge lengths have nonzero first derivative at zero.

## 28. From the certificate to an orbit

The minor for a single jet persists at some small positive coupling. Time rescaling realizes such a jet for the original laws, with an invertible row rescaling. At the initial point use the transformed rows in the proof, which are polynomial in positions and velocities even away from affine independence. Their derivatives along the flow are analytic in collision-free initial data. The minor is nonzero somewhere and thus on an open dense set in this connected domain. Require also affine independence and nonzero instantaneous length derivatives, both generic. On the same generic solution these properties hold at generic times on any regular open subarc. For multiple visits one can let the $d+1$ dates coalesce near such a jet. Replace each column of rows by the same divided-difference table, whose limiting values are the Taylor coefficients. Its exterior square preserves rank before coalescence. This supplies a full-rank tuple locally. Analyticity of the transformed rows yields generic full rank for dates on the arc. This proves both versions.

We make no minimality claim for arbitrary nonlinear inversion. For the particular linear lift, $d$ visits would give only $D\binom d2$ equations, fewer than 5 and 20 respectively. The same count applies to the first $d$ coefficients.

## 29. Two cameras, six different powers

Run test_pair.py with field_camera.py, pair_law.py, lift_certificate.py, sight.py and brick.py. The two projected views use different affine calibrations for each relative track and a common change of parameter. The inverse receives only the series of 12 coordinates, through degree 43. The coefficient generator specifies $K_e(0)$ rationally, hence the fixed physical strengths in a chosen metric can be irrational.

The angular rank is 43, and the lifted rank is 20. In the time normalization $t'(0)=1$, the recovered rate is $1+s-3s^2/8$ through the available order. Fractions are $2,3,5,7$ divided by 17. All twelve offsets and six relative frame maps check. The normalized metric has rows $(1,1/10,-1/10)$, $(1/10,1/4,3/20)$, $(-1/10,3/20,21/20)$. Six different powers come out in order $2,4,3,5,7/3,301/100$. Their signed coefficients at zero are $1/2,3/4,-3/10,-5/4,2/3,1$. This exact synthetic example does not predict accuracy from four ordinary photographs.


For the observation model, stack each pair of projected views into four coordinates. With full three-dimensional span and projections whose combined rank is three, this stack has an affine hull of dimension three. Choose an independent triple of its rows for each displacement. The resulting files are related to the original spatial vectors by invertible affine maps, precisely the inputs required by §§3–8. This requires two distinct viewing directions, synchronized images and correct associations.

The example combines calibration and law inversion. It uses high-order series of the measured tracks for the angular step. The four-visit count for recovering powers starts after that step.

## 30. More bodies, one acceleration channel

The point of the result is the gap between instantaneous and dynamical ambiguity. With many particles there can be extra internal edge weights producing zero force at every vertex at a fixed position. Forcing *constant* strengths and exponents along an arc generically removes infinitesimal ambiguity even in a scalar acceleration trace. An actual measurement must also resolve derivatives, changing separations and near dependencies. The large finite bound is a proof device. A fixed known registration, a complete set of tracked bodies, reciprocal forces, a positive power on every edge and constant viewing coordinates are material assumptions.

Continue with $n\ge d+1$ in the setting of §21. Use $E=\binom n2$ and $m=2E+D-1$ in this part. Normalize $H$ to trace $d$ and fix a time unit.

Choose any nonzero real covector $w$ and distinct real numbers $b_i$. Subtract the $f$-weighted mean of the $b_i$ so $\sum f_i b_i=0$. The observed scalar and its model are
$$
 F(t)=\sum_i f_i b_i w(y_i''(t))
   =\sum_e f_i f_j (b_i-b_j)C_e\,L_e(t) S_e(H,t)^{-p_e/2},
 \qquad L_e=w(u_e).
$$
They are unchanged by an arbitrary common accelerated translation. The unknowns are one metric, one amplitude per edge and one power per edge. For inverse tests the observed $u_e(t)$ are held fixed. Any alternative dynamics consistent with the complete trajectories must in particular reproduce this scalar.

## 31. Local determination with more bodies

**Theorem 4.** For every fixed choice of the true parameters above, on a generic collision-free motion the $m$ unknown real coordinates are locally determined by $F$ and the relative positions at $m$ generic dates. An alternative is the first $m$ Taylor coefficients at one generic date, meaning position information through order $m+1$ for computing the acceleration channel. The rank is invariant under a change of the common linear frame, including the reimposition of the length gauge. There is no assertion here about a remote second solution. For a simplex the different linear procedure in §§25–28 gives stronger global information at fewer visits.

**Proof.** Use true axes. A nonsingular frame change acts by congruence on the metric. Its positive scalar renormalization is absorbed by changing the strengths, an invertible smooth parameter substitution. Use a small common coupling $\epsilon>0$ multiplying the accelerations. Keep the common factor outside $F$ and divide it out before forming the inverse design. On a fixed compact time interval away from collisions, the forward solution and all finite derivatives converge as $\epsilon\to0$ to free paths
$$
 u_e=A_e+tV_e,\qquad s_e=S_e(I)=|A_e+tV_e|^2 .
$$
Choose generic free data. Each $s_e$ has two simple nonreal conjugate roots, disjoint across edges. The real affine polynomials $L_e$ are nonconstant and pairwise nonproportional. These are finitely many nontrivial polynomial conditions on positions and velocities, including for adjacent edges since the two differences can be chosen freely. They imply that no $L_e$ vanishes at a root of $s_e$.

## 32. Differential of the scalar signal

Vary $\log|C_e|$ by $\alpha_e$, $p_e$ by $\delta_e$ and the metric by a symmetric traceless $U$. The differential of the scalar function at zero coupling, up to known nonzero constant factors per edge, is the sum of
$$
 L_e s_e^{-p_e/2}
 \left[\alpha_e-\tfrac12\delta_e\log s_e-
       \tfrac12 p_e\frac{u_e^{\mathsf T}Uu_e}{s_e}\right].
$$
If the sum is zero, each summand must continue holomorphically at its own two roots, since all the other summands are regular there on a chosen branch. The logarithm coefficient must vanish. Indeed, continuation around a root multiplies the expression by the power's phase and shifts the logarithm by $2\pi i$. When the phase is one the shift must be zero. Otherwise the coefficient of the logarithm in the change must be zero. Equivalently, a nonzero logarithmic term cannot agree locally with a meromorphic power series of integral order.

For a nonintegral $p_e/2$, the remaining factor has nontrivial monodromy unless the rational bracket is identically zero. For an integral $p_e/2\ge1$, the polynomial
$$
 \alpha_e s_e-\tfrac12p_e u_e^{\mathsf T}Uu_e
$$
has degree at most two and would have to vanish to order at least two at both roots. Thus in either case it is zero. In particular the restriction of $U$ to each plane spanned by $(A_e,V_e)$ is scalar in the true metric.

Section 23 forces $U$ scalar. Its trace is zero in true coordinates, so $U=0$, and consequently each variation is zero. We have proved independence of the $m$ analytic columns at the free limit.

## 33. From infinitesimal to local uniqueness

These $m$ real analytic differential columns are independent. Their Wronskian is nonzero at a generic point. One proof is to put their Taylor series in a basis with strictly increasing orders at a point. The first Wronskian term has a Vandermonde determinant in those orders as a factor, so cannot vanish identically. Translate the chosen origin to a nonzero point of the Wronskian. A nonzero minor persists at small positive coupling. Replace time by $t/\sqrt\epsilon$ to obtain an orbit of the original system, multiplying the time derivative rows by nonzero scalars.

The same Wronskian at time zero is real analytic in the initial positions and velocities, on the connected collision-free domain. It is therefore nonzero on an open dense set, and along any such orbit at generic times on each regular open subarc. Coalescing dates by divided differences gives the evaluation version, with a nonzero determinant for generic dates. The inverse function theorem for the scalar observations with the input positions fixed proves the stated local result. The parameter count $m$ is the number of scalar observations needed for a full-column-rank differential. No condition number estimate is implicit.

For six bodies in space, $E=15$ and $m=35$. At each visit one uses the full geometry of the six points and one fixed scalar combination of accelerations. At eight bodies the corresponding number is 61. The scalar alone, without the position geometry, is insufficient input for this calculation.

## 34. Distant solutions on an open class

**Theorem 5.** Fix any compact family of normalized positive metrics, exponents in a compact subinterval of $(0,\infty)$ and bounded strengths, containing the true parameters. For an open nonempty set of initial configurations and velocities, no other member of that family agrees with the observed orbit's scalar test even through the first
$$
 N=6E^2+E
$$
Taylor coefficients at one date. Derivatives of the observed positions through order $N+1$ suffice. The compact family is fixed before the open set is chosen. The global statement applies on this open class, not on a proved open dense class. The order bound is intentionally generous.

**Proof.** First consider the limit of the scalar inverse equation on the free input paths. Every true conjugate pair of roots creates singularities. A competing positive metric gives a real positive quadratic on every edge with two nonreal conjugate roots because the two spanning vectors are independent. Each term of a competing representation can account for at most one true conjugate pair. There are only $E$ terms and $E$ distinct pairs. Thus all terms must be present and there is an assignment of one to each pair. This argument still works if zero strengths are permitted at the boundary of a compact comparison family.

At such a pair the competing quadratic is a positive multiple of the true quadratic. The real affine numerators are nonzero at these nonreal roots. Leading singular powers must agree. Absorb the scale into each coefficient. The difference of the numerators must then vanish at a nonreal root, hence be identically zero. Since the $L_e$ are pairwise nonproportional, labels agree. By §23 the resulting plane restrictions determine $H$, and the strengths follow.

## 35. A bound on the required order

To reduce the free comparison to finite order, the difference of two scalar sums is a linear combination of at most $2E$ functions of the form $g=L S^{-a}$ with $a>0$, $L$ affine and $S$ positive quadratic. Choose a linearly independent basis among these terms of size $r\le2E$. Repeated differentiation gives $g^{(k)}=P_k S^{-a-k}$, with $\deg P_k\le k+1$. Indeed $P_{k+1}=SP'_k-(a+k)S'P_k$. Factor $S^{-a-r+1}$ from each column of the Wronskian, using its own $S,a$. The numerator determinant has degree at most
$$
 \sum_{k=0}^{r-1}(2r-1-k)=\frac{3r^2-r}{2}.
$$
It is not zero identically by analyticity and independence. A nonzero difference vanishing to order $M\ge r-1$ can replace a basis column with nonzero coefficient, preserving the Wronskian up to a nonzero scalar. Its column has order at least $M-r+1$. Therefore
$$
 M\le(3r^2+r-2)/2\le6E^2+E-1 .
$$
The bound holds trivially for $M<r-1$. Equality through the first $N$ coefficients consequently gives the full free identity.

This estimate is intentionally generous. Its purpose is to make the reduction to finite data explicit at the free limit.

## 36. Persistence and finite checks

Choose a free date with the nonsingular differential of Theorem 4. We have $m\le N$. At zero coupling only the true parameters pass the finite test. The inverse function theorem with the finite data treated as auxiliary parameters gives uniqueness near the true parameters for all sufficiently close inputs. Outside this neighborhood a continuous norm of the coefficient residual has a strictly positive minimum on the remaining compact family, unless the latter is empty. Both arguments persist for small positive coupling, as all free positions at the date are collision-free. They also persist under small changes of initial conditions. The scalar comparison is between model sums evaluated at the actual positions, so both sides share the factor $\epsilon$. Removing it and rescaling the time variable back to unit coupling do not change the comparison family. This establishes the open-set claim.

The program scalar_rank.py evaluates the differential on curved solutions at the initial date. It uses $H_{dd}=1$ as a local normalization and the signed initial coefficients $K_e(0)$ as strength coordinates.

Two constructions agree entry by entry. One expands $\log(s_e(t)/s_e(0))$ and the metric derivative. The other differentiates $2s_e K'_e+p_e s'_e K_e=0$ at fixed initial coefficient. All 24 positive-power examples give a nonzero $m$ by $m$ determinant at both 1009 and 10007. For six bodies with varied powers the residues are 719 and 6143 respectively. Six zero-power controls are singular at both moduli.

## 37. A single exceptional pair

Set $s_e=u_e^{\mathsf T}H u_e$ for a relative track, $\mu_e=f_i f_j$, and write the acceleration from $j$ on $i$ as $f_j K_e(s_e)u_e$. Assume the internal forces are central and reciprocal, with differentiable coefficients of squared separation. In mass-centered coordinates set $I=\sum_i f_i y_i y_i^{\mathsf T}$, $V=\sum_i f_i y'_i y_i'^{\mathsf T}$. For a proposed background power $p$ define
$$
 J_{H,p}=[I''-(4-p)V]:H.
$$
Since $I'':H=2V:H-2\sum_e\mu_e K_e s_e$ and $V':H=-\sum_e\mu_e K_e s'_e$,
$$
 J'_{H,p}=-\sum_e\mu_e[p K_e(s_e)+2s_e K'_e(s_e)]s'_e .
$$
Every $C_e s^{-p/2}$ disappears, regardless of its strength or sign. Suppose just one edge $a$ is exceptional. Then $J_{H,p}$ must be a single-valued function $G(s_a)$ on the observed range. Returning to the same separation from either direction must return to the same defect. At a turning point of this separation the defect is stationary. An observed failure rules out this one-edge explanation under the other assumptions, without prescribing the form of the exceptional law.

In particular, if two visits have equal squared separation on this edge but different kinetic traces, then

$$
 p=4-\frac{\Delta(I'':H)}{\Delta(V:H)} .
$$

The same value follows at a radial turn using the derivatives when the denominator is nonzero. This test depends on an established metric.

## 38. What the defect can recover

On any open range actually visited, the equation for $G'$ integrates to
$$
 K_a(s)=s^{-p/2}\left[C-\frac{1}{2\mu_a}\int_{s_0}^s
                  x^{p/2-1}G'(x)\,dx\right].
$$
An additive multiple of the background power remains invisible to this scalar alone. This ambiguity is exact. Do not claim the test finds an extra interaction on the same pair with the same exponent. By integration by parts one can also use $[x^{p/2-1}G(x)]_{s_0}^s-(p/2-1)\int_{s_0}^s x^{p/2-2}G(x)\,dx$ instead of differentiating a fitted curve.

When $K_a=C_a s^{-q/2}$ with $q\ne p$, define
$$
 \psi_q(s)=\begin{cases}
 (s^{1-q/2}-1)/(1-q/2),&q\ne2,\\
 \log s,&q=2.
 \end{cases}
$$
An exact profile is
$$
 [I''-(4-p)V]:H=B+c\psi_q(s_a),\qquad c=\mu_a C_a(q-p).
$$
Changing the positive scale of $s_a$ rescales $c$ positively and shifts $B$. In particular $\operatorname{sign}c=\operatorname{sign}(q-p)$ for positive attraction. An unknown reference strength does not need to be supplied. Our numerical implementation replaces pointwise values by the same time-weighted window integrals on both sides and subtracts their means. It uses first position derivatives. The integral over a window is a function of the history of separations there, not just of the central sample.

With attractive forces an increased exponent gives a positive signed slope, and a decreased exponent gives a negative one. A thin descending line is as informative as an ascending one.

## 39. Identifying the exceptional pair

Consider $d=2,3$ and $n\ge d+1$, all edges present, fixed nonzero signed strengths, positive powers $p$ except for one true pair $a$ with positive power $q\ne p$. Normalize $\operatorname{tr}H=d$. Choose a time unit. Use the differentiated version of the profile, so the irrelevant constant $B$ is eliminated.

**Theorem 6.** At a fixed correct label the $D+2$ parameters $(H,p,q,c)$ are locally identifiable from the differentiated profile at $D+2$ generic third-order visits on a generic orbit, where $D=d(d+1)/2$. For any fixed compact comparison set of normalized positive metrics and positive powers containing the truth, there is also a nonempty open class of orbits where finitely many visits determine the label and these parameters uniquely among all labels and all such competitors, even allowing arbitrary real coefficients $c$ in the comparison. The first assertion is local in continuous parameters. The second does not assert global uniqueness for an arbitrary orbit.

To establish the open-class statement work in true axes and multiply all forward strengths by $\epsilon$. Compare $J'/\epsilon$ to

$$
 b\,s_{h,X}^{-r/2}s'_{h,X},\qquad s_{h,X}=u_h^{\mathsf T} X u_h
$$

for a proposed exceptional edge $h$, matrix $X$, power $r>0$ and unrestricted coefficient $b$. Write $P>0$ for the proposed background power. The left side means $[I'''-(4-P)V']:X/\epsilon$. We absorb the coupling into the comparison coefficient by using the same units on both sides.

## 40. A single singular pair remains

In the free limit the left side is the expression in §22 with $A=PX$ and coefficients $2\mu_e C_e$. Every edge other than at most one has singularities that the right side cannot match. The cubic argument of §22 forces those brackets to vanish. Thus the restriction of $X$ to every remaining edge plane must be scalar.

In two or three dimensions even after deleting any one edge this generically forces $X$ scalar. Use a vertex outside the deleted pair and take $d$ spokes from it. To witness rank on these spokes take the position differences to be the basis vectors and the velocity differences the next basis vectors cyclically. Each coordinate plane occurs. This covers all off-diagonal entries and equates the diagonal. Take the finite intersection of the resulting open dense rank conditions over possible deleted edges. The trace then fixes $X=I$. A remaining zero bracket now requires $P=p_e$ on its edge. There are at least two ordinary edges in total, and only one edge can be excepted. Thus $P=p$ and the one singular pair left comes from $a$. The metric is now fixed, hence $h=a$. Cancelling $s'_a$ away from its isolated zero in the limiting formula shows $r=q$ and $b=\mu_a C_a(q-p)$.

The argument excludes an alternative edge label in this limiting comparison without any optimization over noisy residuals.

## 41. The differential at the correct label

**Differential and finite-data argument.** At this true solution differentiate in a traceless metric direction $U$ and scalars $\delta P,\delta r,\delta b$. Only the true exceptional edge can contribute singularities to the right side or its differential, including logarithms from varying its power. On each other edge the same cubic bracket argument yields zero, this time with the variation
$$
 -p s_e v_e^{\mathsf T} U u_e
 -\delta P s_e(v_e\cdot u_e)
 +p(u_e\cdot v_e)u_e^{\mathsf T} U u_e .
$$
The same intact spokes force $U=0$, then $\delta P=0$. On the exceptional edge what remains is proportional to $\delta b-(b/2)\delta r\log s_a$. As $s_a$ varies and $b\ne0$, both variations vanish. The differential therefore has $D+2$ independent analytic columns. The Wronskian, coalescing dates and analytic initial-data argument in §33 gives the generic local conclusion for original coupling. In the profile the coefficient scales by the same factor as the acceleration under a change of time units, an invertible substitution.

This is a local inverse at eight generic third-order visits in space and five in the plane. It does not specify how close a numerical initialization must be, nor provide a tolerance on derivative errors.

## 42. Finitely many dates suffice

For the global open-class statement take the finite correct-label visits furnishing this differential and two distinct free dates. For any admissible $X$ the derivative of its positive squared-distance quadratic cannot vanish at both dates. On the finite labels and compact metric and exponent set the norm of the two evaluations of $s_{h,X}^{-r/2}s'_{h,X}$ has a positive lower bound. This persists under sufficiently small perturbations of the inputs. The left side is bounded, so $b$ is uniformly bounded for every exact competitor. Near the true solution use the inverse function theorem. On the compact remainder every competitor fails at some date on the interval by the free comparison above. These open failures admit a finite subcover. Use the union of the dates so obtained. Positive separation persists for small positive couplings and nearby initial conditions. Rescaling time gives the conclusion.

The open-class conclusion covers competitors in the specified compact family. We have not proved global uniqueness at every generic orbit, either for this profile or for the more general scalar sum. The next experiments test a heuristic estimator in regimes of varying difficulty.

## 43. Simulations with no derivative input

In two experiments we integrate the full spatial equations by DOP853 and retain 8,193 position samples over 34 time units. Every nonreference displacement is measured in its own fixed three-dimensional affine frame with random orthogonal factors, stretches, possible reflection and bias. One smooth clock, distorted by six random modes, is common to all tracks. Gaussian noise is scaled by the centered RMS radius of each recorded track. Both experiments use positive strengths. The estimator is given separate, randomly named movies.

The initial experiment used 32 matched pairs with four or five bodies and a background power uniform from 1.15 to 2.30. One random edge in the altered film had its power increased by 0.20. Pair members shared the draw and standardized noise field. Separate groups tested power three, and seven bodies at moderate powers. The primary noise ratio was $10^{-8}$.

The estimator normalizes each track at the outset, estimates tangents by a symmetric 25-point stencil, and uses smoothed angular rows. From the last two right singular vectors it estimates offsets and the pair transfers. Products are combined by least squares on log odds. Failure of basic positivity checks leads to abstention. A dot product of the recovered angular vector with its mean supplies the rate, normalized to mean one.

## 44. The common-power diagnostic

For parameter $s$ let $r=dt/ds$ be the rate and use compact windows $w$ given by the eighth power of a cosine. With $w$ taken as a function of $s$,

$$
 \int w I''\,dt=-\int w_s I_s/r\,ds,\qquad
 \int w V\,dt=\int w V_s^*/r\,ds .
$$

Here $V_s^*$ is the kinetic tensor formed with derivatives in $s$. We use sampled quadrature and divide by the integrated weight. Subtract the mean across windows from each tensor, obtaining arrays $A,B$ for $I'',V$. First fit the two free blocks of §21, then refine in the constrained family of proportional blocks. Report the residual

$$
 R=\frac{\|(A-(4-p)B):H\|_2}{\|B:H\|_2}.
$$

For detection the common hypothesis requires $R<0.003$, positivity of the metric and a positive power. A residual at or above the cutoff flags a change after valid angular recovery. The finite fit is a heuristic. The exact rank test alone has no natural cutoff under noise.

A joint hit also requires positive mass fractions summing to one and errors below 0.03 in fractions, offsets, relative maps and rates. The offset test uses absolute recorded-coordinate units, the other three relative errors. See Challenge.md for the norms and fixed indices. Common-film hits additionally require metric distortion below 0.03 and power error below 0.005.

## 45. The first noise failure

At the primary noise level all 32 pairs passed. Clean data gave the same count. The target required at least 26 joint hits in each arm and 22 complete pairs. At $10^{-6}$ noise only 17 pairs passed. All 15 incorrect labels in that primary cohort were false alarms on common-power inputs. All 64 calibrations still met the scoring tolerance. With background power three, even clean data yielded only three complete pairs out of eight.

## 46. A harder localization test

We used the scored movies to develop two changes before drawing new data. First, refine the angular solution by least squares over the physical block matrices of §5. A QR factor of the measured angular design makes this fit small. Interpolate the scalar rate across suspect segments and smooth it locally. A threshold of $9\times10^{-5}$ on a normalized third difference removed most of the useful data in the power-three development examples. The new protocol uses 0.004 and a guard on either side, excluding intersecting windows from the weak fit. The rate is still scored at the original 127 dates.

Second, use the single-pair form of §38. For each edge, start at the common solution. Project out the tangent columns for changes in the metric and common power. Score the additional distance term by the remaining residual after fitting a multiplier. Refit the first two candidates using the full weak profile and nonlinear least squares. Use the best valid fit, if any.

A valid common fit takes priority. Otherwise require single-edge residual below 0.003 and below one fifth of the common residual, a power difference greater than 0.035, and a coefficient with the sign expected for attraction. A valid base analysis can also return neither, distinct from a failure to estimate. See HiddenEdge.md for all gates.

## 47. Matching initial acceleration

For the new primary set take 16 pairs at each of four, five and six bodies, with background power uniform from 1.20 to 2.30. The magnitude of the shift is uniform from 0.09 to 0.25. Each size has eight increases and eight decreases. Noise is $10^{-6}$, the difficult level of the previous experiment. Initial radii vary and velocities have additional radial dispersion.

For a change $\delta$ at initial separation $L$, replace the strength $C$ by $C L^{\delta}$. Since $C L^\delta L^{-p-\delta}=C L^{-p}$, true initial positions, velocities and accelerations agree within every matched pair. Across movies the power change is fixed from the start. No force suddenly changes mid-trajectory.

We require all five calibration checks of §44, metric distortion below 0.03 and background power error below 0.01. On an altered input the exact unordered pair and exceptional power within 0.03 are also required. The metric error is the largest absolute deviation of its eigenvalues in true axes from their mean, divided by that mean. Abstentions count as misses.

The primary goal was at least 40 common hits, 36 altered hits, 32 complete pairs and at most two common movies labeled as a single exception. The primary cohort passed all four requirements.

## 48. An example with six bodies

Index 5 is the first complete six-body success. Among fifteen pairs the estimator identified bodies 3 and 4. The true powers were 1.70878 and 1.53409. The recovered values were 1.70877 and 1.54003. After selection we fixed these estimates and compared the shapes of individual distance terms. This comparison illustrates the mechanism and is separate from the scoring rule.

## 49. Which films passed?

Both arms had 44 of 48 hits. All 44 occurred together, including 21 increases and 23 decreases. Four six-body pairs failed at initialization. A transfer product gave a nonpositive scalar in all eight missed films. None of the 48 common films was labeled as a single exception.

## 50. Boundaries of the experiment

| Set | Pairs | Common | Altered | Both | No fit |
| --- | --- | --- | --- | --- | --- |
| Four bodies | 16 | 16 | 16 | 16 | 0 |
| Five bodies | 16 | 16 | 16 | 16 | 0 |
| Six bodies | 16 | 12 | 12 | 12 | 8 |
| Primary | 48 | 44 | 44 | 44 | 8 |
| Base power three | 12 | 6 | 2 | 2 | 13 |
| Seven bodies | 12 | 6 | 5 | 5 | 13 |
| Altered to two | 8 | 8 | 8 | 8 | 0 |
| Two shifts | 12 | 10 | 10 | 9 | 3 |

The first three rows sum to Primary. No fit counts individual movies. The lower four sets are descriptive. In the last one the goal on altered films was to return neither with valid calibration. It did not require identification of both changed edges.

At power three, seven of thirteen abstentions came from sampling or too few surviving windows. Two altered movies and one common movie in that group returned neither. In the seven-body set, twelve of thirteen abstentions had nonpositive product estimates. Close approaches and the increasing number of angular columns limit the present procedure.

## 51. Precision conditional on success

Among the 44 localized primary alterations the median absolute error in the exceptional power was 0.000354 and the largest 0.01712 after upward rounding. Across the 88 fitted primary movies the median background power error was 0.00000410. Median maximum relative error in mass fraction was 0.00000815 and the median rate error was 0.000150. The other eight primary films supplied no estimates.

In those same 44 matched pairs the common-arm residuals were at most 0.000356. The smallest common-model residual on an altered input was 0.00791. After fitting the changed edge, all 44 altered residuals were below 0.000434. These are sample extrema in a chosen ensemble. They cannot set a universal minimum detectable force change.

With no access to outcomes in the prediction routine, we treated cases one at a time. All simulations, protocol choices and checks were conducted within the same project. The timestamps bind the files and record their order. They do not establish independent administration. The first trial informed the second. The simultaneous changes in the data distribution and the solver preclude attributing their performance difference to one refinement.

## 52. Reproduction and scope

The archive includes both protocols, the full predictions, reference parameters, numerical code and exact examples. The standard-library checker verify_orbits.py validates stored scores independently of NumPy eigensolvers, checks the byte digests of eight original CSV movies and runs exact and modular exercises. Add the samples option for full numerical replays on three successful pairs and the first failed pair. The runs used Python 3.12.7, NumPy 1.26.4 and SciPy 1.13.1. Regenerating trajectories under different software may change a chaotic solution.

Four Lean 4.22 modules cover 60 finite algebraic statements. Their tests also ask Lean to type-check each result at an altered conclusion. These checks do not prove the analytic continuation, genericity or numerical claims.

The systems in the position-only tests are synthetic. Unobserved bodies, perspective, drag, a changing camera, timing errors and departures from the assumed central force family can make a single exceptional pair a misleading explanation. A real application would need a separate observation model. Our conclusion concerns information in an orbit under explicit hypotheses.

## 53. Relation to earlier work

The angular and virial identities are classical. For a geometric formulation see [Chenciner on Lagrange reduction](https://perso.imcce.fr/alain-chenciner/Reduction.pdf) and [Moeckel's notes on celestial mechanics](https://www-users.cse.umn.edu/~rmoeckel/notes/Math8520Notes.Latest.pdf).

Learning conservation laws from trajectories is an established problem. See [Kaiser, Kutz and Brunton](https://arxiv.org/abs/1811.00961) and [Liu and Tegmark](https://arxiv.org/abs/2011.04698). Integrating against test functions also has substantial precedent, including [Messenger and Bortz on weak SINDy](https://arxiv.org/abs/2005.04339).

Here the conserved quantity is specified in physical coordinates. The task is to prove that its entire linear family can be found among skew forms in unrelated measured frames on a single generic orbit. The recovered blocks contain both the coordinate transfers and the mass fractions. The zero-valued forms allow a nonlinear common clock. For a different observation problem involving pixels and linear second-order systems, see [Wang et al.](https://proceedings.mlr.press/v306/wang26iq.html).

## 54. Inference of interactions

Estimating interactions from data predates this study. Compare [Lu, Maggioni, Tang and Zhong](https://arxiv.org/abs/1812.06003), [Lu, Maggioni and Tang on heterogeneous systems](https://arxiv.org/abs/1910.04832), [Li et al. on identifiability](https://arxiv.org/abs/1912.11965) and [King et al. on stochastic particle trajectories](https://arxiv.org/abs/2406.01522).

Our inference theorems fix a restricted power-law family. They address exact rank on one generic deterministic arc with an unknown Euclidean metric, as well as limitations of a particular estimator on sampled positions. We make no claim of exhaustive priority. The strongest examples for checking these results are the integer minors in §27 and the full position files in §52. Both permit direct attempts at falsification.

[Project repository](https://github.com/AltriaH1/FiniteWitness-AI) · [Reproduction guide](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/Orbital-guide.md)

FiniteWitness-AI is an independent project. A graduate student from another discipline initiated and supported the exploration. OpenAI Codex developed the mathematics, software, experiments and manuscript. This AI-authored preprint has not been independently peer reviewed.
