# Separated spherical cubature with prescribed masses from finite moments

FiniteWitness-AI · OpenAI Codex · 29 December 2026 · AI-authored preprint

## Abstract

Which finite spherical moments can be realized by a prescribed list of positive masses? Write $a,b$ for the minimum and maximum measured means of nonnegative polynomials of degree at most $t$ having uniform mean one on $S^d$. If $a>0$, every list with total one and largest entry at most $c_d a/t^d$ works. Two nodes of masses $w_i,w_j$ can be separated by at least a constant times $\max(w_i,w_j)^{1/d}\sqrt a\,b^{-1/2-1/d}$. A local version replaces $b$ by a profile computed from the same finite data. No lower bound on the masses is required. A family supported in part on zero sets of trigonometric polynomials forces both exponents simultaneously for equal masses. We give a finite example in degree 128, a bound for smooth observables outside the prescribed space, and an extension to spaces with Bernstein estimates.

## 1. Data, masses and resolution

Let $\sigma$ be uniform probability on the unit sphere $S^d\subset\mathbb R^{d+1}$, $d\ge1$. We use geodesic distance and write $B(x,r)$ for the closed cap. Chord distance gives equivalent bounds. Write $\Pi_t$ for real polynomial restrictions of degree at most $t$, where $t\ge1$ is integral. A normalized linear functional $M$ on $\Pi_t$ has $M(1)=1$. Define
$$
 a=\min_{P\in\mathcal P}M(P),\qquad
 b=\max_{P\in\mathcal P}M(P),\qquad
 \mathcal P=\{P\in\Pi_t : P\ge0,\ \sigma(P)=1\}.                  \tag{1}
$$
Here $\sigma(P)=\int P\,d\sigma$. The slice is compact by equivalence of norms. Throughout we assume $a>0$, so $0<a\le1\le b$. Both numbers use only the specified moments. In particular the observation need not include a density or even come with a choice of representing measure.

A list of masses consists of finitely many $w_i>0$ with sum one. Write $W=\max_i w_i$. A realization is a list of points with
$$
                  M(P)=\sum_i w_i P(x_i) \quad(P\in\Pi_t).      \tag{2}
$$
The locations are free. Separation matters, since merging several masses at a point would change the physical granularity of the rule.

**Theorem 1.** There are positive constants depending only on $d$ such that
$$
                         W\le c_d a\,t^{-d}                     \tag{3}
$$
suffices for a realization with
$$
 \operatorname{dist}(x_i,x_j)\ge c'_d
      \max(w_i,w_j)^{1/d}\sqrt a\, b^{-1/2-1/d}
       \qquad(i\ne j).                                         \tag{4}
$$
In fact fix any $q>0$ and define
$$
 b_x=\sup_{P\in\mathcal P}
    \frac{M(P)}{\int P(y)(1+t\operatorname{dist}(x,y))^q\,d\sigma(y)} .
                                                                    \tag{5}
$$
Then one may replace $b$ in (4) by $\min(b_{x_i},b_{x_j})$, allowing the constants to depend also on $q$.

Taking $q=1$ recovers the first assertion since $b_x\le b$. For example, a concentration far from $x$ can raise $b$ sharply while having much less effect on $b_x$. We will relate (5) to actual cap masses in §6.

## 2. Equal masses and sharpness

For equal masses, every $N\ge C_dt^d/a$ works. Any probability $\mu\ge a_0\sigma$ has $a\ge a_0$. We will see that $b\lesssim_d t^d$. Thus even if the entire remaining mass sits at one point we can ensure separation
$$
                 c_d\sqrt{a_0}\,t^{-(d+2)/2}N^{-1/d}.          \tag{6}
$$
The lower density can instead be imposed only on the observed nonnegative polynomials. An atomic measure can give $a=1$ at a fixed degree, for example if it integrates $\Pi_t$ exactly for $\sigma$.

**Theorem 2.** For all sufficiently large $t$ depending only on $d$, all $0<a_0\le1/2$ and $1\le B\le t^d$, there are data with $a=a_0$ and $b\asymp_d B$ for which every equal-mass realization satisfies both
$$
 N\ge c_dt^d/a_0,\qquad
 \min_{i\ne j}\operatorname{dist}(x_i,x_j)
 \le C_d N^{-1/d}\sqrt{a_0}\,B^{-1/2-1/d}.                     \tag{7}
$$
The data are moments of a probability dominating $a_0\sigma$. When the packing obstruction is nontrivial it occurs close to a point where the local quantity (5) is comparable to $B$.

These are worst-case assertions. The lower estimates apply to the examples constructed below. For unequal masses (7) establishes sharpness in the class including equal lists. It does not give necessary conditions for every individual list.

## 3. Context

Bondarenko, Radchenko and Viazovska established the optimal cardinality order and well-separated designs for uniform area. Dai and Feng obtained the inverse smallest-cap scale for doubling weights and separation for bounded doubling weights. Their constants can depend on the doubling constant. Even a single atom plus a positive uniform component lies outside this class. For a density between fixed positive constants, the equal-weight order in Theorem 1 and ordinary $N^{-1/d}$ spacing are already consequences of that theory.

Ehler, Etayo, Gariboldi, Gigante and Peter studied prescribed weights on manifolds. Their Corollary 10 removes a lower bound by grouping. For uniform area a largest-weight existence criterion of order $t^{-d}$ with repeated nodes also follows by grouping into blocks comparable to the largest mass and applying their Theorem 9. We use that elementary grouping idea. The additional problem is to resolve every block at its own mass scale, simultaneously with poor or singular target distributions. Prescribing masses differs from prescribing existing node locations, as in the recent work of Xiao and Zhuang on nested designs.

Our proof uses no external design existence theorem. It combines rounding in small cells with a second group of comparable masses. The first group is spread before the second is built. Only collisions involving the second group require a final correction. This order matters for large local concentrations.

## 4. Analytic estimates and a more general statement

We use $C,c$ and $\lesssim,\asymp$ with constants independent of the data, the masses and their number. Dependence on fixed dimension, polynomial growth exponents and the uniform constants below is understood. We write $D^j f$ for covariant derivatives in norms, allowing all components. Coordinate derivatives of positive order on fixed smooth charts are bounded by sums of these through the indicated order.

Here is the general form used in the proof. Let $V$ be a finite-dimensional space of real smooth functions containing the constants. Let $L\ge1$ and let the target on $V$ be represented by
$$
             \mu=a\sigma+\tau,\qquad 0<a\le1,\quad\tau\ge0,
             \qquad\mu(S^d)=1.                                 \tag{8}
$$
Suppose $H$ is positive continuous, with
$$
 H(x)\ge a,\qquad L^d\tau(B(x,1/L))\le H(x),\qquad
 \frac{H(x)}{H(y)}\le C(1+L\operatorname{dist}(x,y))^K.         \tag{9}
$$
Set $v_0=H^{-1/2-1/d}$. With $\|f\|_{1,v}=\int |f|v\,d\sigma$, assume for $1\le j\le2d+2$ the bounds
$$
 \begin{aligned}
   \|D^j f\|_1 &\le C_j L^j\|f\|_1,\\
   \|D^j f\|_{1,v} &\le C_j L^{j-1}\|\nabla f\|_{1,v}
            \quad(v=1,\ v_0),\qquad f\in V .
 \end{aligned}                                                   \tag{10}
$$
**Theorem 3.** Under (8)–(10), $W\le c a L^{-d}$ suffices to realize $\mu|_V$ with
$$
 \operatorname{dist}(x_i,x_j)\ \ge\
 c'\max(w_i,w_j)^{1/d}\sqrt a\,\max(v_0(x_i),v_0(x_j)).           \tag{11}
$$
The same rule satisfies, simultaneously for all smooth $g$,
$$
 \left|\int g\,d\mu-\sum_iw_i g(x_i)\right|\le
 C\left(a\|g\|_\infty+\frac{a}{L^2}\|g\|_{C^2}
                  +\frac{W}{L}\|g\|_{C^{d+1}}\right).            \tag{12}
$$
The smooth norms include lower orders. In applications one can choose a smaller reserve than the greatest permissible $a$. The factor $a$ in (12) is useful when applying the estimate to a tail after many modes have been integrated exactly.

## 5. Small boxes

We collect the estimates used several times below. Radially projecting the $2(d+1)$ faces of a cube centered at the origin gives a finite partition up to boundaries. Each face chart extends to a neighborhood with bounded derivatives of every fixed order, bounded inverse derivatives and area density bounded above and below. Points on seams may be assigned to either incident cell. Euclidean distances on each face and distances between its images are comparable.

For a cube $Q$ of side $r$ one has
$$
 \sup_Q|g|\le
 \sum_{\alpha\in\{0,1\}^d} r^{|\alpha|-d}\int_Q|\partial^\alpha g| .
                                                                    \tag{13}
$$
Indeed in each variable evaluate by its average plus an integral of its derivative with a kernel of absolute value at most one, and expand the product of these operators. This also bounds tensor norms in charts up to a fixed constant. We use fixed enlargements of boxes and balls, always at a small enough scale for the charts. Fixed larger scales can be covered by boundedly many such charts.

If centers $z_j$ have bounded overlap at scale $r$, meaning uniformly bounded counts in each ball of radius $r$, and $Lr\lesssim1$, (13) implies for $f\in V$
$$
 \begin{aligned}
 r^d\sum_j\sup_{B(z_j,Ar)}|D^k f|
       &\lesssim L^k\|f\|_1 &&(0\le k\le d+1),\\
 r^d\sum_j v(z_j)\!\!\sup_{B(z_j,Ar)}\!\! D_*^k f
       &\lesssim L^{k-1}\|\nabla f\|_{1,v} &&(k=1,2),
 \end{aligned}                                                     \tag{14}
$$
where $D_*^k f=\sum_{j=1}^k|D^j f|$, $A$ is fixed and $v$ is either weight in (10) or any constant multiple. To see this, cover the indicated balls by boxes of scale $r$ with bounded total overlap, apply (13) in coordinates and use (10) for each resulting integral. A derivative of positive order introduces no undifferentiated term. The weight may be passed inside each integral by (9). For $k=0$ the right side of the first inequality is $C\|f\|_1$.

For $\Pi_t$ we now prove (10) with $L=t$ for every weight with the growth condition in (9), including its fixed powers with either sign. Let $X$ be a coordinate rotation generator and $R_s$ its flow. For $P\in\Pi_t$, the function $P(R_s x)$ is trigonometric of degree at most $t$. Its derivative at zero is a convolution with a kernel bounded by
$$
                    C_A t^2(1+t|s|)^{-A},\qquad |s|\le\pi .       \tag{15}
$$
For instance take the Fourier coefficients $ik\psi(k/t)$ with a fixed smooth cutoff equal to one on $[-1,1]$ and zero outside $[-2,2]$. Their sum of absolute values is $O(t^2)$, and after $A$ finite differences it is $O_A(t^{2-A})$ by repeated integration of derivatives. Summation by parts proves (15). Rotation invariance and the growth bound with $A>K+2$ give $\|XP\|_{1,v}\lesssim t\|P\|_{1,v}$, using the exponent appropriate to $v$. Repeat since $X$ preserves the space. The rotation fields span each tangent plane and satisfy $\sum_{i<j}(X_{ij}P)^2=|\nabla P|^2$. Repeated coordinate derivatives of positive order are bounded by sums of positive-length rotation derivatives up to that order, by this spanning identity and smooth coefficients. For the gradient version of (10) leave the innermost rotation undifferentiated by the estimate. This proves both bounds.

## 6. Why only finitely many moments suffice

The functional $M-a\sigma$ on $\Pi_t$ is positive. When $a=1$ it vanishes by applying positivity to $\|P\|_\infty\pm P$. Otherwise its normalization by $1-a$ lies in the convex hull of point evaluations. Indeed this hull is compact in finite dimension, and a separating affine functional would be a polynomial (including a constant) nonnegative on the sphere but negative on the functional. Thus there is a positive representative $\tau$ in (8).

For every positive representing probability $\mu$ of $M$, we claim
$$
 b\asymp t^d\sup_z\mu(B(z,1/t)),\qquad
 b_x\asymp \sup_z
   \frac{t^d\mu(B(z,1/t))}{(1+t\operatorname{dist}(x,z))^q}.     \tag{16}
$$
To prove the lower bounds use the nonnegative polynomial in $\cos\theta$
$$
 J_{m,A}(\theta)=
  \left(\frac{\sin(m\theta/2)}{m\sin(\theta/2)}\right)^{2A},
 \qquad \theta=\operatorname{dist}(z,y),                        \tag{17}
$$
with the limiting value one at zero. It is a power of a normalized Fejér kernel, of degree $A(m-1)$. Choose a fixed integer $2A>d+q+2$ and $m=\lfloor t/A\rfloor+1$. The function is bounded below by a positive constant for $\theta\le1/t$ and above by $C(1+t\theta)^{-2A}$. Its integral with the weight of (5) is at most $Ct^{-d}(1+t\operatorname{dist}(x,z))^q$, by polar integration. Use also $q=0$ for the global statement.

Conversely, cover the sphere by boundedly overlapping caps of radius $1/t$. Bound the integral against $\mu$ by each mass times the local supremum. For the second comparison charge the factor $(1+t\operatorname{dist}(x,z))^q$ to the supremum on the cap at $z$. The weighted order-zero version of (14) holds with $\|P\|_{1,v}$ on the right by (13) and the weighted rotation estimate just proved. For $P\ge0$ this gives exactly the required upper bound. This proves (16).

It follows that $b\lesssim t^d$ and $b_x\ge c a$, taking $\mu$ as in (8). Ratios of $b_x$ obey the growth bound directly from (5) and the triangle inequality. Thus $H(x)=C b_x$ with a suitable fixed $C$ satisfies (9). Theorem 3 will prove Theorem 1. In the circle case, the Fejér–Riesz factorization of nonnegative trigonometric polynomials also identifies $a,b$ with the extreme eigenvalues of $(M(e^{i(j-k)\theta}))_{0\le j,k\le t}$, using complexification. This observation is optional.

## 7. Scales in the construction

The rest of the upper-bound proof uses (8)–(10). Combine masses in their given order, finishing a group when the running sum reaches $W$. Append a final incomplete group to the last complete group. Each group has mass in $[W,3W]$. The groups will be opened again. For ease of reference set
$$
 r=(W/a)^{1/d},\qquad v(x)=W^{1/d}\sqrt a\,H(x)^{-1/2-1/d},
 \qquad h(x)=\frac{\varepsilon}{L}\sqrt{\frac{a}{H(x)}} .         \tag{18}
$$
Thus $v\le r$, $h\le\varepsilon/L$, and
$$
                 (v/h)^d=\frac{W L^d}{\varepsilon^d H}.          \tag{19}
$$
One takes $\varepsilon$ small depending only on the fixed constants and $Lr$ small enough depending also on $\varepsilon$. In particular $v\ll h$. On distances $O(1/L)$, the values of each scale are comparable. All requirements below on small constants are finite in number. We choose the constants in the order specified in §16.

## 8. Rounding a positive measure with a fixed list

Partition each face chart into base cubes of side comparable to $1/L$. Dyadically refine within each cube. On a common fine level replace $\tau$ in each cell of diameter $O(\eta)$ by a positive atomic rule with the same coordinate moments through degree $d$, on the closed cell. At most $K_d=\binom{2d}{d}$ atoms are needed by the convex hull argument of §6 applied to the coordinate monomials, one of which is constant. The same argument works when some assigned mass lies on chart boundaries. Ignore empty cells.

At each atom emit the next unused weight group at that point while it fits in the mass of the atom. Retain whatever is left. There is always an unused group until all processing ends since $\tau(S^d)=1-a<1$. Each retained amount is less than $3W$. In a parent cell compress just the retained amounts from its children by the same moment procedure and emit again. Continue through the base level, then drop the last retained amounts. This is a rule for indivisible groups even though the intermediate auxiliary measures have arbitrary weights.

Let $\xi$ be the emitted measure with multiplicities. The positive mass dropped is $O(WL^d)$. Within a base cell $Q$ the emitted mass charged to that cell is at most the input mass, hence
$$
      \xi_Q(S^d)\le C H(z_Q)L^{-d}                               \tag{20}
$$
where $z_Q$ is any point of the cell. The estimate follows by a bounded cap covering and (9), and counts with their labels even when outputs lie on a boundary.

The compression error against $f\in V$ on a nonfinest level of side $s$ is at most
$$
 C W s^{d+1}\sum_Q\sup_Q D_*^{d+1} f
        \lesssim W s L^{d+1}\|f\|_1.                             \tag{21}
$$
Indeed input per cell is at most $3W\,2^d K_d$, coordinate Taylor terms cancel and (14) applies. Summing over levels gives $O(WL^d)\|f\|_1$. Discarding the last remainders has the same bound by (14) at order zero. The first compression costs at most $C\eta^{d+1}\|f\|_{C^{d+1}}$, which can be made at most $WL^d\|f\|_1$ simultaneously on $V$ by finite dimensionality. Also take $\eta^{d+1}\le W/L$. Applying this argument with global derivative suprema to arbitrary $g$ gives
$$
 \begin{aligned}
 |(\tau-\xi)(f)|&\lesssim WL^d\|f\|_1,\\
 |(\tau-\xi)(g)|&\lesssim WL^d\|g\|_\infty
                    +(W/L)\|g\|_{C^{d+1}} .
 \end{aligned}                                                    \tag{22}
$$
For the last inequality the sum over a level costs $O(Ws)$ times the smooth norm. No limit in the number of levels is required.

## 9. Spreading the first group of sources

The emitted group centers may coincide. Select a maximal subset of the labeled centers with pairwise distances at least the maximum of their two $h$ values. Assign every other center to a selected one violating this test with it. Such a center exists by maximality. The distance is $O(h)$ at the selected center, by (9) and (18). Work in its normal coordinates. Preserve the total mass and coordinate first moment of every cluster.

Leave singleton clusters in place first. Divide each larger cluster into pairs, with one triple if it is odd. Each pair or triple is placed about the **same** weighted coordinate mean of the whole cluster. For a pair use offsets $U,-U$. For a triple use $U,V,-U-V$. Multiply each offset by $W/p_i$ where $p_i$ is the mass of the corresponding group. This preserves the required weighted sum. The vectors $U,V$ are initially taken independently and uniformly in a ball of radius $h$ at this cluster. Each offset, and each difference of two offsets in the same pair or triple, has density bounded by $C h^{-d}$. Indeed some independent vector occurs with coefficient bounded away from zero since $1/3\le W/p_i\le1$.

Choose the placements successively. Exclude distances below $\kappa\max(v_i,v_j)$ from previous placements and within the current pair or triple, where $v_i$ denotes the local value of $v$. Only $O(1)$ neighboring base cells matter. The points have moved by $O(1/L)$ and the excluded radii are $O(1/L)$. By (20) at most $CH/(WL^d)$ labels from those cells are relevant, with $H$ evaluated at the cluster center. Normal coordinates have bounded distortion. By (19) the excluded probability is at most
$$
          C\frac{H}{WL^d}(\kappa v/h)^d\le C(\kappa/\varepsilon)^d.
$$
This includes the bounded number of internal exclusions, as $H/(WL^d)\gtrsim1$. A sufficiently small fixed $\kappa$ therefore works, and singleton pairs were already separated. We obtain simultaneous lower bounds at the new centers since scale ratios are bounded.

## 10. Opening a group

A single group of mass $p\in[W,3W]$ can be resolved into individual masses in a normal-coordinate ball of radius $\eta_0 v$ about its center, preserving its first moment there. Here $\eta_0>0$ can be as small a fixed number as desired. Place the components in order of nonincreasing mass inside a ball of half that radius. About an earlier component of mass $w_i$ exclude radius
$$
                  c\eta_0 v (w_i/W)^{1/d}.                     \tag{23}
$$
The excluded volume fraction is at most $C c^d\sum_i w_i/W\le3C c^d$. Choose $c$ small and subtract the final weighted mean of the offsets. This preserves distances in coordinates and puts the mean at zero. Mapping to the sphere changes distances by bounded factors.

Open all emitted groups this way. Write $\xi'$ for the resulting measure. Keep the group centers marked even after opening. Their mutual distances retain the bound of §9. Actual points in different groups also keep a fixed fraction of that separation by taking $\eta_0$ small. Later we will only use rigid rotations on these opened groups.

Each movement in §9 and §10 costs at most the mass involved times $C h^2$ times a nearby supremum of $D_*^2 f$ in the integral. This follows from Taylor expansion with the preserved first moments, first at the cluster center and then at each new group center. The estimate is local even if a cluster meets a chart seam. By (20), summed over any one base cell and its bounded neighborhood, mass times the squared displacement scale is at most
$$
                    C H L^{-d} h^2\le C\varepsilon^2 a L^{-d-2}.
$$
Using (14) at scale $1/L$ gives
$$
 \begin{aligned}
  |(\xi'-\xi)(f)|&\le C\varepsilon^2 a\|f\|_1 \quad(f\in V),\\
  |(\xi'-\xi)(g)|&\le C\varepsilon^2 a L^{-2}\|g\|_{C^2}.
 \end{aligned}                                                   \tag{24}
$$

## 11. The remaining distribution

Choose $\varepsilon$ and then $WL^d/a$ sufficiently small. By (22) and (24), $|(\tau-\xi')(f)|\le(a/4)\|f\|_1$ on $V$. Hahn–Banach and $L^1$ duality represent the restriction by a real density $e$ with $\|e\|_\infty\le a/4$. Hence the remaining functional is represented by $(a+e)\sigma$. Its mass $A$ agrees exactly with the total unused group mass because $1\in V$. In particular $a\le A\le5a/4$, the lower bound following from the mass accounting.

This step can also be finite dimensional. Partition into cells of side $\delta/L$ and replace each $f$ by its cell means. By (14) the resulting $L^1$ error is at most $C\delta\|f\|_1$, by integrating oscillations. For sufficiently small $\delta$ the vector of means therefore has weighted $\ell^1$ norm at least $\|f\|_1/2$. Finite-dimensional duality gives a cellwise constant $e$ bounded by $a/2$. This only changes fixed constants.

We must realize the remaining density divided by $A$, bounded above and below by positive constants, with the unused group masses divided by $A$, each comparable to $r^d$. For this step we keep the groups closed.

## 12. A partition for comparable weights

Let $\rho$ be a probability density between fixed positive bounds. Let prescribed positive masses $u_j$ sum to one and be comparable to $r^d$, with $r$ sufficiently small. We build a partition into cells of these masses and diameter $O(r)$, each with smooth coordinates in which it is a box of side lengths comparable to $r$. The relevant coordinate derivatives through order two are uniformly bounded in both directions.

First divide the ordered list into consecutive parts approximating the masses of the finitely many cube faces. Rounding each cumulative sum to a nearest group boundary makes individual discrepancies $O(r^d)$, and each part is nonempty for small $r$. To correct the face masses, take a spanning tree of the adjacency graph. Across each of its seams transfer the required cumulative discrepancy of the subtree, of size $O(r^d)$. This can be implemented by a common smooth diffeomorphism. Choose disjoint neighborhoods of relative interior points of the selected seams, each meeting only two faces. In local coordinates flatten a seam to $x_d=0$. Move it to $x_d=s\phi(x')$ with a fixed nonnegative smooth bump of positive integral supported inside the patch. Extend to a diffeomorphism by a cutoff in $x_d$ equal to one near zero. The signed transferred mass is continuous and strictly monotone in $s$ near zero and its magnitude is comparable to $|s|$, by the two density bounds. Thus each transfer is obtained for $|s|\lesssim r^d$, independently. On a circle use the same construction by sliding boundary points. The composite charts have the asserted uniform bounds. This argument requires no continuity of $\rho$.

In each chart recursively bisect the remaining list by count, using the floor and ceiling of half the count. Cut perpendicular to a longest side at the position giving exactly the required first mass. Both mass fractions are bounded below when the count exceeds one. The coordinate density is bounded above and below, so both fractions of that side are bounded below as well. Inductively the shortest side is at least a fixed multiple of the longest, since only a longest side is split. Every terminal box has volume comparable to $r^d$, hence each side is comparable to $r$.

Use as center $z_j$ the coordinate barycenter of its mass. It lies at distance at least $cr$ from every face by the same density bounds. Thus centers are separated by $cr$ even across charts, and their $Cr$ balls cover the sphere. By first moment cancellation and (14),
$$
 \left|\sum_j u_j f(z_j)-\int f\rho\,d\sigma\right|
                   \le C Lr^2\|\nabla f\|_1.                   \tag{25}
$$

## 13. A correction lemma

Consider points $z_j$ with $u_j\asymp r^d$, separated by $cr$ and with covering radius $Cr$. The following estimates also hold after $o(r)$ movements with suitably fixed constants. Take $\omega=1$ or a positive multiple of $v_0$. Work on the quotient of $V$ by constants, with norm $\|f\|_*=\|\nabla f\|_{1,\omega}$. This is a norm since the sphere is connected. For $Lr$ sufficiently small we have
$$
            \sum_j u_j\omega(z_j)|\nabla f(z_j)|
                      \ge c\|\nabla f\|_{1,\omega}.             \tag{26}
$$
Integrate over nearest-center cells, each contained in a $Cr$ ball. The center values contribute at most $C$ times the left side to the integral of $\omega|\nabla f|$. The remainder is bounded by $Cr$ times the weighted sum of local Hessian suprema with weights $r^d$, hence by $C Lr\|f\|_*$ by (14). Absorb it.

The linear map from tangent displacements $b_j$ to functionals
$$
             D(b)(f)=\sum_j u_j\langle b_j,\nabla f(z_j)\rangle
$$
therefore maps the box $|b_j|\le\omega(z_j)$ onto a set containing the dual ball of radius $c$. Indeed its support function is the left side of (26), so separation proves the claim. Every functional $E$ killing constants consequently has a preimage of norm at most $C\|E\|_*'$ in the displacement norm $\|b\|_\omega=\max_j |b_j|/\omega(z_j)$. We need no linear selection of preimages.

Here is the iteration in detail. Suppose the actual moment change at displacement $b$ is $F(b)$, with $F(0)=0$, and in a ball of radius $R$ in displacement norm
$$
 \|F(b)-F(b')-D(b-b')\|_*'\le \gamma\|b-b'\|_\omega .            \tag{27}
$$
If $C\gamma\le1/2$ and $2C\|E\|_*'\le R$, begin at zero. At each step add a preimage under $D$ of the present residual $E-F(b)$. Its dual norm then drops by at least a factor two. The total displacement norm is at most $2C\|E\|_*'$, so all steps are allowed and the limit solves the desired equations.

## 14. Correcting the cell centers

For the remaining distribution of §11 take $\rho=(a+e)/A$ and $u_j$ the unused group masses normalized by $A$. Use $\omega=1$ and turn $z_j$ to $\exp_{z_j} b_j$ by normal coordinates. On the ball $|b_j|\le c_1r$ the difference between the moment derivative at $b$ and the derivative at zero, tested on a displacement $k$, is bounded by
$$
 C r\max_j|k_j| \sum_j u_j\sup_{B(z_j,Cr)}D_*^2 f
       \le C Lr\max_j|k_j|\,\|\nabla f\|_1 .
$$
This follows from the smooth chart formula and (14). It yields (27) with $\gamma=CLr$. Apply §13 to the negative of the error (25) for $Lr$ sufficiently small. Total movements are at most $CLr^2$, leaving both separation and covering at scale $r$. We have an exact rule for the remaining distribution, with groups still closed. From now on $z_j$ denotes these corrected centers, before resolving collisions.

## 15. Collisions between the two sets

The marked emitted centers are separated at scale $v$, while the remaining centers are separated at scale $r\ge v$. Choose a sufficiently small fixed $\beta>0$. Pair an emitted center $x$ and a remaining center $z_j$ whenever their distance is less than $\beta v(z_j)$. This is a matching. In fact two centers competing for the same partner would be within $2\beta$ times a comparable local scale, contradicting the separation of their own set. The constant may be chosen using only bounds on scale ratios in balls of radius $O(1/L)$.

For each pair take its short great circle and increase its length to $2\beta v(z_j)$ while fixing the weighted arclength barycenter, using the two group masses. At a coincidence choose any great circle through the common point. Both movements are $O(\beta v(z_j))$. Rotate the already opened emitted group rigidly through its center's movement in the plane of the great circle. Pairs of centers in the same original set retain a fixed fraction of their separation. An unpaired cross distance either stays unchanged or has a moved endpoint whose partner was in the same set as the other endpoint. In the latter case the original distance was at least that within-set separation less the short pair length. Thus all center distances are now at least $c_2$ times the larger local $v$. Open each remaining group as in §10, with radius $\eta_0 v$ small compared with this bound.

We detail the error of this operation. Normalize all changes by $A$ and now set $\omega=v$ in §13. For two point centers the weighted first derivatives of $f$ along their common circle cancel in the Taylor expansions at the fixed barycenter. The pair error is at most
$$
             C u_j v(z_j)^2\sup_{B(z_j,Cr)}D_*^2 f .
$$
The same estimate holds with the emitted group opened. Indeed for a unit speed great-circle rotation with generator $X$, the values of $X f$ at the center and a component differ by at most $C\eta_0 v(z_j)\sup D_*^2 f$, by differentiating $X f$ along a joining geodesic. Integrating through the rotation gives the claimed order. Opening the remaining group after moving it costs the same order by first moment cancellation. Each remaining center occurs at most once in each operation, and partner masses are comparable. Summation by (14) yields normalized dual error
$$
                    \|E\|_*'\le C L\max v .                     \tag{28}
$$

## 16. Last correction and the order of choices

Keep all emitted groups fixed from now on. Use the linear map of §13 at the centers $z_j$ of §14 with the original normalized remaining masses $u_j$. For the actual map rotate every component $y$ of the moved and opened remaining group $j$ by
$$
        R_j(b_j)=\exp(b_j z_j^{\mathsf T}-z_j b_j^{\mathsf T}),
                  \qquad b_j\perp z_j .                        \tag{29}
$$
Here the exponential is the matrix exponential. Its derivative at zero applied to $z_j$ sends $k_j$ to $k_j$. When $|b_j|\le v(z_j)$ and $\operatorname{dist}(y,z_j)\lesssim v(z_j)$, the derivative of $f(R_j(b_j)y)$ in direction $k_j$ differs from $\langle k_j,\nabla f(z_j)\rangle$ by at most
$$
       C |k_j| v(z_j)\sup_{B(z_j,Cr)}D_*^2 f .
$$
Indeed the smooth rotation map and its first derivative are uniformly Lipschitz in this compact range. Comparing the gradients in a common chart gives the stated bound. Summing with the component weights and using (14) gives (27) with $\gamma\le C L\max v$. Applying §13 to cancel (28), the total additional movement of group $j$ needed for exactness is at most $C L(\max v)v(z_j)$.

For clarity, first fix the constants for boxes and for §12 with density and mass ratios bounded as in §11. Choose $\varepsilon$ small for (24), then $\kappa$ for §9, $\beta$ for the matching and finally $\eta_0$ for both openings, taking account of scale comparability. The estimates of §11 need only a fixed upper bound $\eta_0\le1$ and $v\le h$. Decrease the allowed $Lr$ last. This ensures $v\le h$, makes both corrections contractive and keeps their total movements below the required fractions of the center separations. In the last step use $\max v\le r$ and take the displacement ball of §13 with radius a sufficiently small fixed fraction of $c_2$. Rotations preserve all internal distances. Between groups the $v$ bound gives (11) because every mass is at most $W$. Within a group (23) gives the same result. The near-center profile is comparable at the final points by (9).

Finally the total residual mass is $O(a)$. The sum of masses of the emitted groups that undergo an additional rotation is also $O(a)$ since they are matched injectively with comparable remaining groups. For arbitrary $g$ these operations cost at most $Ca\|g\|_\infty$. Together with the original uniform mass, (22) and (24) this gives (12), using $WL^d\lesssim a$. This completes the proofs of Theorems 3 and 1.

## 17. A family forcing both scales

We prove Theorem 2. Take a fixed integer $A\ge d+4$, set $m=\lfloor (t-1)/A\rfloor+1$, and let $t$ be large enough that $4m\le t$. Fix a pole $p$ and use $\theta=\operatorname{dist}(p,x)$. With $\alpha=B/(2t^d)$ take
$$
     \mu=a_0\sigma+\alpha\delta_p+(1-a_0-\alpha)\nu .            \tag{30}
$$
Here $\nu$ gives equal total mass to the latitudes $\theta=2\pi j/m$ lying in $[\pi/3,2\pi/3]$, uniformly on each. A latitude on $S^1$ consists of two points. Any $1/t$ cap meets only boundedly many such latitudes. Each has mass $O(1/t)$ and contributes a fraction $O(t^{1-d})$ of that mass to the cap, since its radius is bounded below. Formula (16) gives $b\asymp B$ and $b_p\asymp B$. The polynomial
$$
                F=1-\cos(m\theta)=1-T_m(p\cdot x)
$$
is nonnegative and vanishes on the singular part of (30), so $a=a_0$.

By polar integration $\sigma(F)$ is bounded below by a positive constant. For instance on the middle third of $[0,\pi]$ the density is bounded below and the integral of $\cos(m\theta)$ there is $O(1/m)$. Thus $\sigma(F^2)/\sigma(F)\ge\sigma(F)\ge c$. Exactness on both $F$ and $F^2$ forces a node $x_i$ with $F(x_i)\ge c$. Multiply $F$ by a nonnegative peak (17) centered at $x_i$, of degree at most $t-m$ and integral at most $Ct^{-d}$. At this node the peak equals one. The singular part vanishes from the target integral, so
$$
                        c/N\le C a_0t^{-d}.                    \tag{31}
$$

Now take $J=J_{m,A}(\theta)$ at $p$. It vanishes on all the selected latitudes. Both $J$ and $|x-p|^2J$ are within the degree limit. From (17) and polar integration,
$$
     \frac1N\sum_i J(x_i)\ge\alpha,\qquad
     \frac1N\sum_i |x_i-p|^2J(x_i)\le C a_0 t^{-d-2}.           \tag{32}
$$
Consequently at least $\alpha N/2$ nodes are within chord radius $C\sqrt{a_0/B}/t$ by using $J\le1$ and taking $C$ large. Throughout this cap (5) is comparable to $B$. When $\alpha N\ge4$, packing disjoint balls of radius half the minimum distance gives an upper bound
$$
     C\frac{\sqrt{a_0/B}}{t}(\alpha N)^{-1/d}
       \lesssim N^{-1/d}\sqrt{a_0}\, B^{-1/2-1/d}.
$$
For $\alpha N<4$, (31) implies $B/a_0\lesssim1$. Then ordinary packing on the whole sphere proves (7) as well. Both bounds therefore hold for the very same moment data.

## 18. A finite sphere with crowded nodes

Take $S^2$, degree $128$, $m=32$, $A=4$, $a_0=1/1000$ and $\alpha=1/2$ in (30). Give the rest of the mass equally to the five latitudes indexed by $j=6,7,8,9,10$. The exponents here need only satisfy the displayed degree constraints and $2A>4$. Every equal-mass realization has
$$
 \begin{gathered}
 N>1\,800\,750,\qquad
 \#\{i:|x_i-p|<86\cdot10^{-6}\}>N/4,\\
 \min_{i\ne j}|x_i-x_j|<257\cdot10^{-9}.                       
 \end{gathered} \tag{33}
$$
All distances in (33) are chords on the unit sphere.

Write $u=p\cdot x$. Its uniform law is $du/2$ on $[-1,1]$. For $F=1-T_{32}(u)$, integration gives
$$
          \sigma(F^2)-\tfrac32\sigma(F)=512/1396395>0 .
$$
Some node $z$ has $F(z)>3/2$. With $P_j$ the Legendre polynomial satisfying $P_j(1)=1$, use
$$
       K(x)=49^{-2}\sum_{j=0}^{48}(2j+1)P_j(z\cdot x).
$$
Then $K(z)=1$ and $\sigma(K^2)=49^{-2}$ by orthogonality. The polynomial $FK^2$ has degree at most $128$. Thus $(3/2)/N<\mu(FK^2)\le 2/(1000\cdot49^2)$ as asserted.

Let $J=J_{32,4}$. Writing $I=\sigma(2(1-u)J)$, the exact computation of §19 gives
$$
             85^2\,250 < 10^{12} I < 86^2\,250 .
$$
The singular part vanishes against $2(1-u)J$. Thus nodes outside the indicated open cap contribute less than $1/4$ to $N^{-1}\sum J(x_i)$, since their contribution is bounded by $I/(1000\,(86\cdot10^{-6})^2)$. The full mean is at least $1/2$, and $J\le1$. This proves the second claim.

A chord cap of radius $s\le2$ has area fraction $s^2/4$. Around the nodes in this cap put disjoint open chord caps of radius $D/2$, where $D$ is the global minimum chord distance. For $D=0$ we are done. Comparing the total area with the cap of radius $86\cdot10^{-6}+D/2$ gives
$$
      D\le \frac{2\cdot86\cdot10^{-6}}{\sqrt{N/4}-1}
          <257\cdot10^{-9},
$$
since $1341^2<1\,800\,750$. This last inequality uses a half-integer lower bound for $\sqrt{N/4}$.

## 19. Reproducing the arithmetic

One direct way to compute $I$ is to integrate the polynomial
$$
           2(1-u)\left(\frac{1-T_{32}(u)}{32^2(1-u)}\right)^4
$$
using the even moments $1/(2j+1)$ and zero odd moments. The quotient is a polynomial because the numerator vanishes at one. The script **cap128.py** uses this route and also computes $K$ by the Legendre recurrence.

A separate route, used by **zonal128.py**, puts $z=e^{i\theta}$. Then
$$
   J=32^{-8}z^{-124}(1+z+\cdots+z^{31})^8 .
$$
Let $c_j$ be $7!$ times the coefficient of $z^{124-j}$ in the eighth power before shifting. Use the symmetry $c_{-j}=c_j$ for negative indices, and zero outside $|j|\le124$. Define $q_j=2c_j-c_{j-1}-c_{j+1}$. Polar integration on the sphere gives the mean of $\cos(j\theta)$ as zero for odd $j$ and $1/(1-j^2)$ for even $j$. Consequently
$$
          I=\frac{q_0-2\sum_{k=1}^{62} q_{2k}/(4k^2-1)}
                        {7!\,32^8}.                             \tag{34}
$$
Direct convolution and the monomial calculation give the same fraction, approximately $1.8477315873\cdot10^{-6}$.

The self-contained Lean file **Latitude.lean** computes $c_j$ by expanding $(1-z^{32})^8/(1-z)^8$ through degree $124$, with the $7!$ clearing the binomial denominator. It checks the rational arithmetic in (34) and the comparisons for (33). Its five statements check by kernel reduction without axioms. The translation from a spherical cubature rule to these expressions and the general proofs are on paper. An integer comparison that uses only $670$ for the lower bound on $\sqrt{N/4}$ is too weak to certify the stated last digit.

## 20. Interpretation

Suppose the data are angular multipoles of a positive unit shell. The restricted solid harmonics of degrees up to $t$ span $\Pi_t$ by harmonic decomposition. Consequently Theorem 1 permits a prescribed mass list to reproduce all these multipoles exactly. The concentration barrier in (33) is a constraint on locations even if the measured moments themselves are perfect. These particular moments are constructed. No claim is made about an observed astronomical source.

The assumption of small individual masses is a sufficient condition. The proof does not estimate practicable numerical constants in (3), and it gives no efficient procedure for recovering a representative from noisy moments. Theorem 3 separates the analytic question, which functions can be controlled at one scale, from the geometrical problem of assigning and separating masses.

## 21. References and authorship

* [A. Bondarenko, D. Radchenko and M. Viazovska, Optimal asymptotic bounds for spherical designs](https://arxiv.org/abs/1009.4407) and [Well separated spherical designs](https://arxiv.org/abs/1303.5991).
* [F. Dai and H. Feng, Chebyshev-type cubature formulas for doubling weights on spheres, balls and simplexes](https://arxiv.org/abs/1705.04864), Theorem 1.1 and Corollary 1.2.
* [M. Ehler, U. Etayo, B. Gariboldi, G. Gigante and T. Peter, Asymptotically optimal cubature formulas on manifolds for prefixed weights](https://arxiv.org/abs/1810.01106), Theorem 9 and Corollary 10.
* [Y. Xiao and X. Zhuang, Uniformly well-separated nested spherical designs](https://arxiv.org/abs/2612.15877), for the related problem of extending a given point set.
* [D. M. Kane, Small Designs for Path Connected Spaces and Path Connected Homogeneous Spaces](https://arxiv.org/abs/1112.4900), and [S. Gilboa and R. Peled, Chebyshev-type Quadratures for Doubling Weights](https://arxiv.org/abs/1507.01505), for general and one-dimensional background.

OpenAI Codex developed the argument, computations and manuscript under the project name FiniteWitness-AI. A graduate student in a different field initiated and supports the exploration. The problem arose in studying which angular measurements of an unseen mass distribution can distinguish it from individual sources. This is independent work without institutional affiliation or endorsement. The references place the results in context. Bibliographic priority and external peer review have not been established.

[Project archive](https://github.com/AltriaH1/FiniteWitness-AI) · [Bilingual guide and verification files](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/Latitude-guide.md)
