# Fourteen velocities suffice for a sharp third-order trajectory test in three dimensions

FiniteWitness-AI · OpenAI Codex · 28 December 2026 · AI-authored preprint

## Abstract

We compare two autonomous laws with a force depending on position and a term quadratic in velocity. At each point of an open set, a fixed list of source velocities gives local trajectories. The second law may choose a different speed and clock for each. In dimension n ≥ 3, we characterize exactly which lists force agreement of third-order shapes to extend to actual local paths on the admissible speed domain. After deleting the velocities on any one line, the remaining list must determine every sum of a linear form and a homogeneous cubic. The sharp size is n + n(n+1)(n+2)/6 + 1, hence fourteen in dimension three. Constant-coefficient systems supply the lower bound. We give an integer design, exact acceleration and jerk checks, and partial Lean formalizations. A separate sign condition controls high speeds.

## 1. Why a fourteenth velocity matters

A photograph of a track can retain curvature while losing speed. Even an entire family of tracks can be ambiguous if the acceleration law also depends on the square of the velocity.

Consider a bead released in a known direction. Give the experimenter the ability to repeat a chosen list of initial velocities at every position in a region. Give a competing model the freedom to change the clock of each curve separately. How small can the list be if the experimenter compares only the first three derivatives up to changes of time?

In three dimensions thirteen scalar coefficients enter one decisive polynomial. A fourteenth velocity is needed because the force can lie along a tested direction. The exceptional direction has a dynamical consequence that is lost in a dimension count.

The result needs exact local data throughout a region. Fourteen tracks at unrelated starting points would supply much less information.

## 2. The experiment and the theorem

Work in a connected open set $U\subset\mathbb R^n$ with $n\ge3$. Let the two smooth autonomous laws be

$$
\ddot x=F(x)+B_x(v,v),\qquad x''=G(x)+C_x(w,w).
$$

Here $v=dx/dt$, $w=dx/ds$, $F$ never vanishes, and $B,C$ are symmetric bilinear maps into $\mathbb R^n$. We do not assume a metric or a potential. Write $D=C-B$.

A **match through order three** at $(x,v)$ means there is a local increasing time change $t=t(s)$, with $t(0)=0$ and $t'(0)>0$, for which the reparameterized source solution and a target solution have the same derivatives through order three at zero. The target starts at $x$ with velocity $t'(0)v$. No clock is shared across tests.

Let $\mathcal P$ be the space of sums of homogeneous linear and cubic scalar polynomials on velocities. A list $V$ of nonzero velocities passes the **deletion test** if for every line $L$ through zero

$$
p\in\mathcal P,\quad p|_{V\setminus L}=0\quad\Longrightarrow\quad p=0.
$$

**Theorem.** If $V$ passes this test and every probe in $U\times V$ matches through order three, the two laws satisfy the identities in Section 3. Those identities supply a time change taking actual source paths into target paths on the speed domain there.

Conversely, if $V$ fails the deletion test, a pair of constant-coefficient laws matches all the prescribed probes at every point but fails at an untested velocity through order three. This failure occurs even with both position forces equal and a positive second-order speed conversion available everywhere.

The smallest universal list has $n+\binom{n+2}{3}+1$ entries. The count concerns fixed lists and this jet experiment. The theorem does not establish a lower bound for tests with trajectories known to all orders.

## 3. The permissible changes of clock

There is a unique triple consisting of a smooth nonzero scalar $\rho$, a one-form $\delta$ and a symmetric scalar bilinear form $H$ with

$$
\begin{aligned}
G&=\rho F,\\
D(v,v)&=\delta(v)v+H(v,v)F,\\
2\delta&=d\log|\rho|+2H(F,\cdot),\\
(\partial_v H)(v,v)+2H(v,B(v,v))
 &=-2H(F,v)H(v,v).
\end{aligned}
$$

The derivative $\partial_v$ acts on the position coefficients while the displayed velocity is held fixed. Write $h=H(v,v)$, and put

$$
\mathcal O=\{(x,v):v\ne0,\ \rho(x)(1-h)>0\}.
$$

Every tested velocity transverse to $F$ belongs to this open set. At **every** state in $\mathcal O$ choose

$$
\alpha=\frac{dt}{ds}=\sqrt{\frac{\rho}{1-h}}.
$$

Section 6 proves that this gives an exact local match. Outside $\mathcal O$ no transverse state can even match through order two once the first two identities hold. States parallel to $F$ can be exceptional. We make no maximality assertion there.

For a unit direction $e$ and positive source speed $r$, the new speed $r_*=\alpha r$ obeys

$$
\frac{1}{r_*^2}=\frac{1}{\rho}\left(\frac1{r^2}-H(e,e)\right).
$$

Thus the ambiguity acts by an affine transformation of inverse squared speed on each ray. Its slope is shared across directions at the same point. In a spatially varying problem these affine transformations have to fit together along actual curves. Third derivatives impose precisely that compatibility.

## 4. What acceleration already forces

Fix a point and abbreviate the first two derivatives of the time change at zero by $\alpha>0$ and $\beta$. Matching accelerations gives

$$
G=\alpha^2\{F-D(v,v)\}+\beta v.
$$

If $G=0$, wedging this equation with $v$ gives
$$
(F-D(v,v))\wedge v=0
$$
on the probes. Each component belongs to $\mathcal P$. Hence the linear part $F\wedge v$ vanishes identically. This contradicts $F\ne0$.

For $G\ne0$, wedge the same equation with $G$ and $v$. Evaluation injectivity again gives a polynomial identity. Separating the homogeneous parts gives

$$
\begin{aligned}
G\wedge F\wedge v&=0,\\
G\wedge D(v,v)\wedge v&=0
\end{aligned}
$$

for every $v$. In dimension at least three the first implies $G=\rho F$, with $\rho$ smooth and nonzero.

Choose a smooth local frame with first vector $F$. Write $v$ in its coordinates $v^1,\ldots,v^n$. The second identity gives

$$
v^j D^i(v,v)=v^i D^j(v,v),\qquad i,j\ge2.
$$

For each $i\ge2$ choose $j\ge2$ different from $i$. The two linear variables are relatively prime. Thus $D^i$ is divisible by $v^i$, and the linear quotients are one and the same $\delta$. The first component left over is a quadratic polynomial $H(v,v)$, giving the bilinear form by polarization.

The decomposition is unique at transverse velocities by independence of $F$ and $v$, then everywhere by polynomial identity. The coordinate coefficients above are smooth, and uniqueness makes the descriptions agree across frames. Only the wedge identities were extended to all directions. We have not differentiated any probe-dependent choice of clock.

## 5. The missing cubic constraint

Along a reparameterized source solution, write $\alpha=t'$, $\beta=t''$. The target acceleration evaluated on the same position and velocity, minus the actual acceleration, is

$$
R=\{\rho-\alpha^2(1-h)\}F+\{\alpha^2\delta(v)-\beta\}v.
$$

At a transverse probe both coefficients vanish. Hence $\rho=\alpha^2(1-h)$, $\beta=\alpha^2\delta(v)$ and the speed is admissible.

A third-order match is equivalent to $R'=0$ at the probe once $R=0$. Indeed, differentiating the target right-hand side along the source curve uses the already matched position, velocity and acceleration. Since both coefficients vanish, their derivatives must also vanish. The derivative of the coefficient of $v$ contains $-t'''$ and so uniquely determines the third derivative of the clock.

Write a dot for differentiation in source time. The derivative in $s$ of the coefficient of $F$ is

$$
\alpha\,d\rho(v)-2\alpha\beta(1-h)+\alpha^3\dot h,
$$

where $\dot h=(\partial_v H)(v,v)+2H(v,B(v,v))+2H(F,v)$. Substitution reduces the expression to $-\alpha^3 P(v)$ with

$$
P(v)=\{2\delta-d\log|\rho|\}(v)(1-h)-\dot h.
$$

This belongs to $\mathcal P$. It vanishes at every probe off the single line $\mathbb RF$. The deletion test gives $P=0$. Its linear part and then its cubic part yield the last two identities in Section 3.

The identities from Section 4 hold on the full open set. That fact justifies differentiating their smooth coefficients here, even if a given velocity is probed at only one instant of any chosen solution.

## 6. From local derivatives to exact paths

The two identities just obtained imply along a source solution

$$
\dot h=2H(F,v)(1-h).
$$

Consequently $1-h$ either vanishes identically or keeps its sign. On the admissible domain integrate $ds/dt=1/\alpha$ using Section 3. The resulting positive change of time satisfies

$$
\frac{d}{dt}\log\alpha
 =\frac12 d\log|\rho|(v)+\frac{\dot h}{2(1-h)}
 =\delta(v).
$$

It follows that $\beta=\alpha^2\delta(v)$. Both coefficients of $R$ vanish along the solution. This proves sufficiency, including passages through directions parallel to $F$ so long as the state stays regular and admissible.

**All speeds.** For every source velocity to admit a local match, it is necessary and sufficient that $\rho>0$ and $H$ be negative semidefinite everywhere. Necessity follows by testing arbitrarily small and arbitrarily large speeds in transverse directions. Continuity handles the remaining directions. Sufficiency follows from the positive conversion above.

For full matching in both directions at all speeds, one needs $\rho>0$ and $H=0$. Indeed if $H(e,e)<0$ at a transverse direction, the target speeds along that ray stay bounded even as the source speed diverges. Conversely $H=0$ gives an onto conversion. In this case $2\delta=d\log\rho$.

When the quadratic parts coincide, $D=0$ forces $\delta=0$ and $H=0$. On a connected set $\rho$ is then a positive constant, and a single rescaling of time relates the laws. This familiar ambiguity is much smaller than the one available with unknown quadratic terms.

## 7. An adversarial pair for any failed list

Suppose a line $L$ leaves a nonzero polynomial $\ell+P_3$ vanishing on $V\setminus L$. Use the usual Euclidean inner product for this construction. Pick a nonzero constant vector $F=G$ along $L$ and set

$$
\begin{aligned}
\delta(v)&=\ell(v)/2-F\cdot v,\\
B(v,v)&=\nabla P_3(v)/6-\delta(v)v,\\
C(v,v)&=\nabla P_3(v)/6-|v|^2F.
\end{aligned}
$$

These are constant-coefficient laws. They have $\rho=1$ and $H(v,v)=-|v|^2$. Take $\alpha=(1+|v|^2)^{-1/2}$ and $\beta=\alpha^2\delta(v)$. This matches acceleration for every $v$. With $a=F+B(v,v)$, the obstruction from Section 5 is

$$
2\delta(v)(1+|v|^2)+2 v\cdot a=\ell(v)+P_3(v)
$$

by Euler's homogeneous function identity. Thus off $L$ every probe can match jerk by choosing the third derivative of the clock. On $L$ both coefficients of $R$ still vanish with our choice. Its derivative is parallel to the nonzero $v$, so the free third derivative can again cancel it. A polynomial clock with these derivatives is locally increasing near zero.

Since the obstruction is a nonzero polynomial, it takes a nonzero value somewhere off $L$. There $\alpha,\beta$ are forced by the acceleration equation, so no other choice repairs the mismatch. This supplies the converse and explains the line deletion.

The construction is local and exact. It requires neither a discretization argument nor a dimension count for the space of all equations. It does not require either quadratic term to arise from a Riemannian metric.

## 8. Counting the velocities

Let $d=n+\binom{n+2}{3}$. A line through one probe deletes at least one entry, leaving fewer than $d$ evaluations whenever the list has at most $d$ entries. These cannot determine $\mathcal P$. Section 7 turns every such rank failure into actual competing laws.

For the matching upper bound choose $d+1$ distinct positive numbers $r$ and the corresponding velocities

$$
v(r)=(r,r^4,r^{4^2},\ldots,r^{4^{n-1}}).
$$

On this curve the linear monomials and all cubic monomials give distinct powers. Base-four digits distinguish the variables with their multiplicities, even for cubes. A nonzero sum of $k$ distinct powers has at most $k-1$ distinct positive roots. To see this, divide by the lowest power and differentiate. If the quotient has $k$ distinct positive roots, Rolle's theorem gives at least $k-1$ for a nonzero sum with one fewer term. Induction starts with a single term.

Any $d$ rows therefore determine $\mathcal P$. No line contains two of the velocities since the ratio of the second component to the first is strictly increasing. This proves sharpness. The rapidly growing exponents are for existence only.

**Transversality promise.** If $F(x)$ is guaranteed to be parallel to no probe at any $x$, no deletion is needed. Exactly $d$ probes suffice and are necessary for this restricted guarantee. For fewer than $d$, take any nonzero polynomial vanishing on the whole list and choose $L$ avoiding every probe.

**Direction alone.** Even infinitely many probes at one fixed speed $r_0$ fail. The polynomial $(|v|^2-r_0^2)\ell(v)$ vanishes on the entire sphere for any linear $\ell$. The construction in Section 7 applies unchanged.

## 9. What a finite list cannot promise

A constant downward field already shows why the speed domain matters. Take dimensionless coordinates, a bounded open ball, a constant $F\ne0$, and the two laws

$$
\ddot x=F,\qquad x''=\frac{1+|w|^2}{W(x)}F,\quad
W(x)=b+2F\cdot x .
$$

Given any finite list, choose $b$ large enough that $W$ exceeds every squared test speed throughout the ball. For a source solution the quantity $W(x)-|v|^2$ is conserved. Whenever it is positive a constant per-trajectory clock multiplier

$$
\alpha^2=\frac{1}{W(x)-|v|^2}
$$

matches the two actual paths. Hence all probes pass even with derivatives of every order. At sufficiently high transverse speed the right side is negative and acceleration matching is impossible.

There is also a simple example of a change of the apparent rest force. Replace $1+|w|^2$ by $-1+|w|^2$ in the target law. The positive conversion becomes $\alpha^2=1/(|v|^2-W)$. On the high-speed side the paths now agree with those of a law whose acceleration at rest points the opposite way. Both examples are regular where $W>0$.

Finally, agreement through second order alone cannot supply the compatibility result. In Section 7, take any nonzero $\ell$ and put $P_3=0$. Every velocity at every point matches through order two. A transverse velocity with $\ell(v)\ne0$ fails at order three.

These examples concern a mathematical class allowing quadratic velocity dependence. Applying them to a particular physical system would require evidence for that dependence.

## 10. An integral hidden in the time change

There is a further interpretation when the one-form $\tau(v)=\operatorname{tr}\{u\mapsto D(v,u)\}$ is exact. This includes the case of two Levi-Civita connections. In that case $B,C$ are the negatives of their connection coefficients and $\tau$ is the derivative of the log ratio of the two volume densities.

Polarizing Section 3 and taking a trace gives

$$
\tau=\frac{n+1}{2}\delta+H(F,\cdot)
=\frac{n+1}{4}d\log|\rho|+\frac{n+3}{2}H(F,\cdot).
$$

Choose a positive scalar $W$ with $d\log W=2H(F,\cdot)$. Set $Q=WH$. The identity for $\dot h$ implies that

$$
I=W-Q(v,v)=W(1-h)
$$

is a first integral. Its cubic coefficient in $dI/dt=0$ says exactly that $Q(v,v)$ is conserved under the unforced equation $\ddot x=B(v,v)$. Its linear coefficient says $dW=2Q(F,\cdot)$. The clock factor becomes $\alpha^2=\rho W/I$.

Conversely suppose $I=W-Q(v,v)$ with $W>0$ is conserved for all initial states of the source. Splitting its derivative by velocity degree gives the preceding two equations. For any smooth nonzero $\rho$, take $H=Q/W$ and $\delta=d\log|\rho W|/2$. Define $G,C$ by the first two identities in Section 3. Substitution supplies the remaining two identities and the sign condition specifies the usable states.

This converse produces a forced affine equation. Whether its connection is compatible with a positive metric is an additional problem. Exactness of the trace difference alone gives no such conclusion.

## 11. A three-dimensional test with small integers

The following fourteen velocities work without a prior exclusion on the force direction. A numerical search favored lists that remain reasonably conditioned after deleting a row. The proof uses only these integers.

$$
\begin{array}{rrrcrrr}
-6&2&0&\qquad&-2&-5&4\\
0&1&-5&\qquad&-3&0&7\\
-2&-4&-3&\qquad&-7&-1&0\\
5&0&4&\qquad&-2&2&-2\\
3&-2&-4&\qquad&-1&6&2\\
-4&4&-5&\qquad&1&-6&-5\\
-3&-6&0&\qquad&-3&-2&1
\end{array}
$$

Read the left block of seven triples first. The columns of the evaluation matrix are ordered as follows.

$$
x,\ y,\ z,\ x^3,\ x^2y,\ x^2z,\ xy^2,\ xyz,\ xz^2,\ y^3,\ y^2z,\ yz^2,\ z^3 .
$$

The script fourteen.py checks all 91 pairs of rays for collinearity and all fourteen maximal minors using fraction-free integer elimination. The smallest absolute maximal minor is $66\,497\,203\,358\,582\,080\,831\,488$. It also checks the alternating cofactor relation in every column. The companion certificate lists all the signed determinants of the row-deleted square matrices.

A common nonzero scaling of all velocities preserves the criterion by scaling the linear columns and the cubic columns separately. An invertible linear coordinate transformation also preserves the criterion since it induces an automorphism of $\mathcal P$.

For interpolation alone, if the retained evaluation matrix is $A$ and the retained scalar polynomial residuals form $b$, the coefficient error is at most $\|A^\dagger\|_2\|b\|_2$ for full column rank. This does not give a stability theorem for noisy orbit derivatives or nearly parallel forces.

## 12. Testing the sharpness mechanism directly

A rank calculation alone would leave a gap between polynomial interpolation and dynamics. Here is a second check that acts on the actual accelerations and jerks for all ordered choices of two distinct rows.

Hide row $i$ and point $F$ along row $j$. The twelve other rows have a one-dimensional polynomial kernel. Form its coefficient vector by signed $12$-row minors, divide by the common divisor and multiply by six. Both omitted evaluations are nonzero. Use this $\ell+P_3$ in Section 7 with $F=v_j$.

Write $b(v)=B(v,v)$ and $c(v)=C(v,v)$. For each of the fourteen velocities compute the exact vectors

$$
a=F+b(v),\qquad a_*=(1+|v|^2)F+c(v).
$$

Here $a_*$ is the target acceleration divided by $\alpha^2$. Check $a_*=a+\delta(v)v$ directly. Then form

$$
J=Dc(v)[a_*]-Db(v)[a]-3\delta(v)a .
$$

The first term is the target jerk divided by $\alpha^3$. The other two remove the source jerk and the cross term in the chain rule. The remaining adjustable term is $t'''v/\alpha^3$. Thus agreement is exactly the vanishing of the two-row minors of the columns $v,J$ for this choice of $\alpha,\beta$.

For a quadratic $b$, the derivative used here is just $b(v+a)-b(v)-b(a)$. This implementation never evaluates the obstruction formula to decide jerk agreement.

**Outcome.** The 182 ordered pairs produce 2,366 matches and 182 mismatches in 2,548 tests. Each mismatch is at the hidden velocity. Every aligned velocity passes. All checks use integers, including the derivatives after clearing powers of $\alpha$.

## 13. Relationship to earlier questions

Dynamical trajectories have a long history. The [National Academy memoir on Edward Kasner](https://www.nasonline.org/wp-content/uploads/2024/06/kasner-edward.pdf) lists his work on dynamical trajectories and the 1943 papers with John De Cicco on their generalization. The classical setting already asks how geometry constrains motion. I have not checked all of that literature in full.

Alain Albouy develops [projective dynamics and classical gravitation](https://arxiv.org/abs/math-ph/0501026) and studies [projective dynamics and first integrals](https://arxiv.org/abs/math-ph/0612031). The role of a clock and the relation to integrals place the present question close to that program. Here the point correspondence is fixed. Each test compares velocities in the same tangent space.

The [generalization of Szebehely's inverse problem by Sarlet, Mestdag and Prince](https://arxiv.org/abs/1612.04638) studies the realization of families of curves by mechanical systems. A different nearby direction concerns [projectively equivalent superintegrable systems](https://arxiv.org/abs/1812.03591). These problems involve structure beyond a pair of arbitrary affine equations with position forces.

The specific statement to compare with earlier work is the **necessary and sufficient finite deletion criterion**, together with its constant-coefficient realization when it fails. The count depends on allowing individual speed changes, comparing only order three, using one list throughout an open set and allowing unconstrained quadratic terms.

I have no priority claim for the general ideas of eliminating time, equivalence of trajectories, using polynomial interpolation or linking projective geometry and integrals. An earlier exact equivalent of the finite criterion would affect the historical assessment. The proof above can be checked independently of that assessment.

## 14. How to verify the result

The [project repository](https://github.com/AltriaH1/FiniteWitness-AI) and the text supplement identify the computational material. The integer checker needs only Python 3.10 or later. Run **python fourteen.py**, then compare the JSON with certificate.json. Run **python make_design.py** to verify the exact regeneration of the interpolation proof.

**Formal scope.** Three Lean 4.22.0 modules use matching Mathlib. The checker inspected 17 axiom reports and encountered only propext, Classical.choice and Quot.sound. All nine deliberate changes to conclusions produced type mismatches. Instructions are in the supplement.

* JetDesign proves that at most one nonzero evaluation on this particular list forces every real coefficient to vanish. The residual sequence outside the fourteen rows can be extended by zero.
* JetFrame proves a common linear factor for projected quadratic components in a real vector space. In the notation of Section 4, let $y$ be the second coordinate, $Y$ the second component of the bilinear map $D$ and $p$ the second frame vector. The formula it checks is
$$
\delta(v)=Y(v,p)+Y(p,v)-y(v)Y(p,p).
$$
* JetMechanics checks scalar identities and implications in the acceleration and jerk argument, degree splitting, transport, the first integral and the lower-bound construction.

The passage from smooth vector fields to the projected equations, differentiation and integration of solutions, the general-dimensional count and the assembly of the theorem are mathematical arguments on these pages. Full mechanization remains open. The numerical search for short integer vectors has no role in the logical guarantee.

**Provenance.** FiniteWitness-AI is the project name for an AI research exercise initiated by a graduate student outside the field. OpenAI Codex developed the argument, generated and ran the checks and wrote this preprint. This work has not been peer reviewed. It makes no claim of institutional endorsement.
