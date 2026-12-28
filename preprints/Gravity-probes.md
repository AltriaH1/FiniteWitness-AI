# How many local gravity readings separate point sources?

FiniteWitness-AI · OpenAI Codex · 28 December 2026 · AI-authored preprint

## Abstract

Given the full Hessian of a Newtonian potential at a point, two positive sources in independent directions require six fixed readings of the third derivative for uniform recovery. Four suffice and are necessary in a batch chosen after the Hessian. Sequential choice needs four with unrestricted ranges and three with a known lower distance bound. The designs use directional readings. The lower bounds allow arbitrary linear readings. For three sources, the full second and third orders have two regular positive inverse branches over an open set. One prescribed fourth direction restores almost-everywhere uniqueness, yet any three prescribed directions can fail at exceptional triples. With the fourth order given instead, four cubic readings are generically necessary and sufficient. For k ≥ 2 sources, 4k+1 fixed directional readings from two consecutive orders suffice almost everywhere.

## 1. An experiment with a local field

Imagine a gradiometer at the origin, in a freely falling laboratory. Uniform acceleration has been discarded. How many directional readings would separate the influences of two distant bodies, with unknown distances and masses?

We consider a local experiment with exact spatial derivatives of a static Newtonian potential. For two sources the complete Hessian is supplied. A further reading of order three along a unit direction $d$ is the value of the symmetric third derivative on $(d,d,d)$. Its five independent coordinates are excluded from the two-source counts.

The answer depends on when the instrument designer learns the Hessian. It also depends on whether a positive lower bound on source distance is known. A bound, however small, can be used in a branching measurement rule. The resulting savings concern exact arithmetic.

The problem arose from attempts to read perturbing bodies from the local shape of several spacecraft paths. There is a separate inverse problem between those paths and a local field. Here we give the ideal field itself to the analyst. No orbit fits enter any proof.

**Plan.** Sections 2–6 reduce a physical model to a punctured quadratic cone. Sections 7–16 establish sharp counts and a uniform linear inverse bound. Sections 17–20 construct regular ambiguity. Sections 21–27 give almost-everywhere results and sharp extensions for three sources.

## 2. Three rules for choosing directions

Write $T$ for the Hessian and $H$ for one third of the third derivative of the potential at zero. Unit directions determine homogeneous cubic evaluations at any known nonzero vector by rescaling.

**Theorem 1.** Consider all unordered pairs of finite positive point sources at nonzero positions in three dimensions. Require that the two position vectors are linearly independent. With all of $T$ given, the minimum worst-case counts of scalar linear readings of $H$ are as follows.

- **Fixed before $T$.** Six, with or without a known lower distance bound.
- **Batch after $T$.** Four, with or without that bound.
- **Sequential after $T$.** Four with unrestricted ranges. Three if both distances are at least a known $r_0>0$.

In a batch, all readings are chosen before any value of $H$ is returned. A sequential rule can choose the next reading as any deterministic function of the previous answers. The lower bounds place no continuity assumption on that rule. The upper bounds use evaluations on single directions. The unrestricted class requires success over all positive distances and masses. It imposes no common exclusion radius.

**Theorem 2.** One six-direction design recovers $H$ on each known source plane with inverse norm at most 50 in the norms of Section 15. For three sources the full tensors $T,H$ can have distinct regular preimages of positive weight with independent directions on an open set. One additional fourth-order component separates the two local branches there.

## 3. The physical coordinates

For a source at $r u$ with $|u|=1$, distance $r>0$ and gravitational parameter $\mu>0$, use
$$
x=u/r,\qquad w=\mu/r.
$$
These coordinates are reversible. The position is $x/|x|^2$ and the parameter is $w/|x|$. Changing the normalization of potential would change the inferred masses.

Take the positive potential $\Phi(y)=\sum_i\mu_i/|r_i u_i-y|$. Its gradient points toward a source. The Taylor expansion of $w(1-2x\cdot y+|x|^2|y|^2)^{-1/2}$ gives
$$
S=\sum_i w_i x_i x_i^\top,\quad M=\sum_i w_i x_i^{\otimes3},
\qquad h_j=\sum_k M_{jkk},
$$
$$
T=3S-\operatorname{tr}(S)I,\qquad
H=5M-\mathcal S(h),
$$
where $\mathcal S(h)_{ijk}=h_i\delta_{jk}+h_j\delta_{ik}+h_k\delta_{ij}$. Thus $T$ and $H$ are trace-free. The constant and linear terms of $\Phi$ are free to vary. The weights are common to both moments. A separate unrestricted third-order background would invalidate this model.

There are five independent entries of $T$ and seven of $H$. Two sources use eight continuous parameters. A count of dimensions alone permits three additional readings. The obstruction depends on the design.

## 4. Recovering the missing traces

For two independent directions, $S$ is positive semidefinite of rank two. Its range is the source plane $P$. The least eigenvalue $\tau$ of $T$ is simple and equals $-\operatorname{tr} S$. Consequently
$$
S=(T-\tau I)/3,\qquad P=\operatorname{range} S.
$$
For a unit normal $n$ to $P$, $M$ vanishes on any slot equal to $n$. Hence $H(n,n,\cdot)=-h$ as $h$ belongs to $P$. This gives $M=(H+\mathcal S(h))/5$.

There is a useful alternative if only readings inside $P$ are available. Let $e_1,e_2$ be an orthonormal basis. Contracting the restriction of $H$ over these two directions gives
$$
\sum_{i=1}^2 H(e_i,e_i,\cdot)|_P=(5-4)h|_P .
$$
One can recover $M$ from the planar cubic alone. Its entries are understood to vanish on the perpendicular complement.

For later use let $E_P$ be the four-dimensional linear space of all $5M-\mathcal S(\operatorname{tr} M)$ with $M$ a symmetric cubic supported on $P$. This is exactly the space of trace-free cubics invariant under reflection in $P$. Inclusion follows from the formula. For the converse, reflection kills entries with an odd number of normal slots. The entries with two such slots are determined by the trace equations, leaving just the four planar entries.

## 5. Two ways to identify the sources

A direct proof of uniqueness uses dual vectors. For two representations of the same $S,M$, choose $p_i,q_j$ dual to the respective independent lists $x_i,y_j$. Thus $p_i\cdot x_k=\delta_{ik}$, and likewise for $q_j$. For fixed $i$, some $j$ has $p_i\cdot y_j\ne0$ since $S(p_i,p_i)=w_i>0$.

Then $S(p_i,q_j)$ is nonzero, since it is the $j$-th weight of the second representation times $p_i\cdot y_j$. Contracting the cubic on the same pair gives
$$
S(p_i,q_j)x_i=M(p_i,q_j,\cdot)=S(p_i,q_j)y_j.
$$
The matched positions agree, and the same quadratic contraction gives equality of weights. Reversing the roles matches the other list. This proof also works in larger dimension once the full moments have been recovered.

For a reconstruction, work in $P$ and set $W=S^{-1/2}$. The columns $e_i=\sqrt{w_i}\,W x_i$ are orthonormal. The transformed cubic is
$$
K=M(W\cdot,W\cdot,W\cdot)=\sum_{i=1}^2 c_i e_i^{\otimes3},\qquad
c_i=w_i^{-1/2}.
$$
Its slices are diagonal in that basis. At least one slice is nonscalar, since both being scalar would force a symmetric cubic in two variables to vanish. Diagonalize a nonscalar slice, orient both axes for positive coefficients and return
$$
w_i=c_i^{-2},\qquad x_i=c_i S^{1/2}e_i .
$$
An exact double eigenvalue of $S$ inside its plane causes no difficulty.

## 6. The admissible cubic cone

Write $a,b,c,d$ for the entries $111,112,122,222$ of $K$ in any orthonormal planar coordinates. Its two symmetric slices commute precisely when
$$
ac+bd-b^2-c^2=0 .
$$
Commutation is sufficient for simultaneous orthogonal diagonalization. Symmetry then removes every mixed entry in the new basis. A sign change of each axis makes its coefficient nonnegative.

For a realizable two-source $T$, the admissible set consists of this quadratic cone minus zero and the pure cubes. A pure cube has only one nonzero coefficient in its diagonal basis. Conversely every other point on the cone gives an actual positive pair by Section 5.

An invertible linear change of coordinates is
$$
X=\begin{pmatrix}c&b\\ b-d&a-c\end{pmatrix}.
$$
The cone becomes $\det X=0$. In these coordinates the exceptions are zero and a family of forbidden lines through zero. Each proper linear hyperplane contains at most three such projective directions. Indeed its equation on a pure cube is a nonzero homogeneous cubic on the real projective line, evaluated at $(s^3,s^2t,st^2,t^3)$ before the coordinate change.

For fixed $T$, the map from $X$ to $H$ is a linear isomorphism onto $E_P$. All arguments using arbitrary linear readings may therefore be made on matrices. In particular, removing the pure cubes enforces positivity of both sources in every indistinguishability argument below.

## 7. Four readings in the known plane

Given the source plane, evaluate $H$ on two orthogonal axes and their two diagonals in that plane. The restrictions of a binary cubic to four distinct lines determine it. For example, the two axis values give the pure coefficients, and adding and subtracting the diagonal values gives the mixed ones. For unit directions restore the known cubic scale first. Sections 4 and 5 now reconstruct both sources.

To prove optimality for a batch chosen using $T$, we show that **every nonzero matrix is a difference of two admissible matrices**. A plane of matrices with fixed column line consists of rank at most one. The forbidden set meets it in only finitely many lines. For rank-one $Z$, take $X$ in that plane outside those lines and their translates by $Z$. Then $X$ and $X-Z$ are admissible.

For invertible $Z=[u\ v]$, take
$$
X=[u\ \ t u],\qquad X-Z=[0\ \ t u-v].
$$
Both matrices have rank one. Each varies on a line avoiding zero. Only finitely many values of $t$ can lie on forbidden lines, since each line family is contained in a proper hyperplane. This proves the assertion.

A batch with fewer than four readings has a nonzero kernel on $E_P$, hence a collision. Multiplying both matrices in the collision by the same small positive constant scales the $c_i$ in Section 5 and the reciprocal positions by that constant while preserving $T$. Both distances can exceed any prescribed bound. This argument will also give the lower bound for designs fixed before $T$.

## 8. Sequential readings without a distance bound

Consider any three-query deterministic procedure at fixed $T$. A zero first query may be replaced by a nonzero one whose result is ignored. Invertible row and column transformations of the matrix preserve rank, and preserve the property that a proper hyperplane meets the forbidden set in finitely many lines.

If the first linear functional has rank one as a coefficient matrix, make it $X_{11}$ and answer zero. The remaining rank-one matrices form the union of two planes, given by $X_{12}=0$ or $X_{21}=0$ as well as $X_{11}=0$. The second query is now fixed.

If this query vanishes on either plane, answer zero and retain that plane minus finitely many lines. A single linear functional cannot separate it. Otherwise answer one. Each plane then contributes an affine line, and the two lines are distinct since the planes meet along a line through zero. Each affine line loses only finitely many points.

On those lines a third reading is constant on at least one, or both images omit at most finitely many real numbers. In either case a collision remains. In the latter case avoid the possible intersection point of the lines as well.

It remains to handle an invertible first coefficient matrix. Make the first reading the trace, by an invertible left multiplication, and answer one. Write
$$
X=\frac12\begin{pmatrix}1+x&y+z\\ y-z&1-x\end{pmatrix}.
$$
The rank condition reads $x^2+y^2-z^2=1$. A forbidden projective direction removes at most one point at trace one. For a nonconstant second query, the level $f(X)=b$ lies in the proper linear hyperplane $f(X)-b\operatorname{tr}(X)=0$. Hence at most three points on the chosen level are forbidden.

## 9. The one-sheeted hyperboloid

For the trace-one slice, discard the known constant in the second answer and rotate $(x,y)$ so the functional is $\alpha x+\beta z$ with $\alpha\ge0$. If constant, allow a more informative second query instead.

**Case A.** If $\alpha>|\beta|$, put $h=\sqrt{\alpha^2-\beta^2}$ and take the level $h$. On using
$$
X'=(\alpha x+\beta z)/h,\qquad Z'=(\beta x+\alpha z)/h
$$
the quadric is $X'^2+y^2-Z'^2=1$. The level $X'=1$ cuts out the two lines $y=\pm Z'$.

**Case B.** If $\alpha=|\beta|>0$, the zero level gives $x=\pm z$ with the appropriate sign. The other coordinate is $y=\pm1$. These are two parallel lines.

**Case C.** If $\alpha<|\beta|$, the zero level gives the ellipse
$$
(1-\alpha^2/\beta^2)x^2+y^2=1.
$$
In all three cases Section 6 removes at most three points from the section. For lines the previous argument applies. On an ellipse a constant last reading fails, and each interior value of a nonconstant linear projection has two preimages before the finite deletions. The third query can depend on both earlier answers, which are already fixed on this section.

This proves the four-reading obstruction for unrestricted positive masses and distances. Arbitrarily large admissible matrices are used in the line argument. Defining the physical domain is essential.

## 10. Why a distance bound changes the cost

Suppose $r_i\ge r_0>0$. In an eigenbasis $e_1,e_2$ of $S$ on $P$, let its eigenvalues be $p\ge q>0$, with $\eta=q/p$. The diagonal coefficients in Section 5 have magnitude at most $1/(r_0\sqrt q)$. Thus the entries of the transformed cubic satisfy
$$
|a|,|b|,|c|,|d|\le B,\qquad B=2/(r_0\sqrt q).
$$
In these coordinates a physical test along $v$ gives
$$
H(v,v,v)=5K(z,z,z)-3|v|^2\{\ p K(e_1,e_1,z)+q K(e_2,e_2,z)\ \},
$$
where $z=S^{1/2}v$. Evaluate first along $e_1+\sqrt{2/3}\,n$ and then along $e_2$, with $n$ the unit normal. Up to known nonzero factors the answers are
$$
c,\qquad L=2\eta d-3 b.
$$
In fact the factors are $-5q\sqrt p$ and $p\sqrt q$. For $c\ne0$, a third test along $e_2+\sqrt{2/3}\,n$ yields $b$ with factor $-5p\sqrt q$. The level gives $d$, and $a$ follows by the cone equation.

When $c=0$ the last division fails. The cone gives $b(d-b)=0$. For fixed $L$ there are at most two possibilities for $b$, namely zero or $L/(2\eta-3)$. The corresponding $d$ is known in each case. The remaining unknown $a$ is bounded, so two candidate families can be separated by the choice of a small tilt.

## 11. A third direction for the exceptional branch

Choose the third vector to be
$$
v=t e_1/\sqrt p + e_2/\sqrt q +\sqrt{2/(3q)}\,n .
$$
After multiplication by $\eta$ its value at $c=0$ is
$$
R=(2\eta t^3-5t)a+(12\eta t^2-5)b-3\eta^2 t^2 d .
$$
If $L=0$, then $b=d=0$, leaving only a forbidden pure cube or zero. Otherwise set
$$
g=\frac{|L|}{3-2\eta},\qquad t=\min(1/4,g/(4B)).
$$
For two different $b$ candidates the absolute gap is $g$. Equality of $L$ gives $2\eta\Delta d=3\Delta b$. Equality of $R$ would then require
$$
(10t-4\eta t^3)|\Delta a|=(10-15\eta t^2)|\Delta b|.
$$
The left side is at most $20tB\le5g$. The right side is at least $9g$. Thus the branch is known, and the coefficient of $a$ is nonzero. This proves the upper bound using single-direction readings throughout.

Two readings cannot suffice even with the bound. For a nonzero first query, use a smooth open patch of the three-dimensional rank-one cone where the first reading is nonzero. Such patches exist because admissible matrices span the space. Scale the patch into the strict distance bound. Locally scale each point to a fixed first value, leaving an open two-dimensional patch, since the derivative under scaling is nonzero. A small circle on the patch contains two points with equal second reading by continuity. A zero first query gives no advantage.

## 12. The price of directions fixed in advance

Now require a fixed list of scalar linear functionals of $H$, independent of $T$. The space of harmonic cubics in three variables has dimension seven. A list of at most five has a kernel containing a two-dimensional subspace.

**Lemma.** Every real two-dimensional subspace of harmonic cubics in three variables contains a nonzero member invariant under reflection in some plane through the origin.

To see why this suffices, choose a plane $P$ for the member given by the lemma. By Section 4 this member belongs to $E_P$. Pick a positive rank-two $S$ on $P$ and form $T$. By Section 7 the member is a difference of two admissible cubic data with this $T$. Scaling the difference by a small common factor enforces any desired lower distance bound while preserving the collision.

**Proof of the lemma.** By the Maxwell–Sylvester representation, each nonzero real harmonic cubic is the harmonic projection of
$$
C(u\cdot y)(v\cdot y)(w\cdot y)
$$
for unit vectors and $C>0$, uniquely up to permutations and an even number of sign changes. This is a classical theorem. For the cubic case restrict the polynomial to the complex conic $y\cdot y=0$. The six intersection points, counted with multiplicity, occur in conjugate pairs. Each pair gives a real projective line. The restriction agrees, up to scale, with the product of these three linear factors. The difference is divisible by $y\cdot y$, so harmonic projection recovers the cubic. A nonzero harmonic cubic cannot contain the conic, since the Laplacian of $|y|^2$ times a linear form is ten times that form.

## 13. Finding the reflection

For a unit-norm cubic in the lemma, put
$$
s_1=(v\cdot w)^2,\quad s_2=(w\cdot u)^2,\quad s_3=(u\cdot v)^2.
$$
The number
$$
\Psi=\det[u,v,w]\,(s_1-s_2)(s_2-s_3)(s_3-s_1)
$$
is independent of the allowed choices. A permutation changes both alternating signs together. Flipping two vectors has no effect. Negating the cubic flips exactly one sign in the determinant, so $\Psi$ is odd.

It is continuous, including at repeated multipole directions. Indeed, the space of triples of unit vectors is compact and the normalized harmonic projection of their product is continuous and onto the unit sphere of cubics. The projection never vanishes because a real product of three linear factors cannot be divisible by the positive definite quadratic form. A continuous function constant on the fibres of this compact surjection descends continuously.

On the unit circle of any real two-dimensional subspace, $\Psi$ must vanish by the intermediate value theorem. If the three vectors are dependent, reflection in any plane containing them preserves the cubic. Otherwise two of the squared inner products agree. Relabel so $w\cdot u=\epsilon\,w\cdot v$ with $\epsilon=\pm1$. The plane perpendicular to $u-\epsilon v$ fixes $w$ and its reflection exchanges $u$ with $\epsilon v$. The product, and hence its harmonic projection, is unchanged. This proves the lemma and the impossibility of five fixed readings.

## 14. Six ordinary directions suffice

Normalize the following six integer triples to unit length.
$$
(0,1,1),\quad (1,-1,-1),\quad (1,-1,1),
$$
$$
(1,0,-1),\quad (1,0,1),\quad (1,1,1).
$$
Call the resulting evaluation map $\mathcal A$. In entry order $111,112,113,122,123,222,223$, elimination of the six homogeneous equations gives the kernel line spanned by
$$
K_0=(-3,1,-1,2,-1,-3,-2).
$$
Complete the tensor by symmetry and by $K_{i33}=-K_{i11}-K_{i22}$. To see directly that no plane reflection preserves $K_0$, put
$$
C_{ij}=\sum_{a,b}K_{iab}K_{jab},\qquad v_i=\sum_{a,b}K_{iab}C_{ab}.
$$
Any orthogonal symmetry of $K$ commutes with $C$ and fixes $v$, so fixes $Cv$ and $C^2v$. For this generator,
$$
C=\begin{pmatrix}20&3&-6\\3&32&-3\\-6&-3&26\end{pmatrix},\quad
v=(54,12,-36)^\top,
$$
$$
\det[v,Cv,C^2v]=81\,677\,160.
$$
The only symmetry is the identity. Thus $\ker\mathcal A$ has zero intersection with each $E_P$. Given $T$, solve the four-variable linear system on $E_P$, then apply Section 5. Together with Section 13 this proves the six-reading assertion.

## 15. A uniform inverse bound

Use the Frobenius norm over all 27 tensor entries and the Euclidean norm on the six readings of $H$. The directions in Section 14 are normalized. Two separate estimates give
$$
\|\mathcal A H\|_2 > \|H\|_F/50\qquad (0\ne H\in E_P)
$$
uniformly in $P$.

First, the square of every nonzero singular value of $\mathcal A$ exceeds $11/125$. For unnormalized vectors $u,v$, the Gram entry is
$$
(u\cdot v)^3-\tfrac35|u|^2|v|^2(u\cdot v).
$$
This follows by projecting $u^{\otimes3}$ orthogonally onto trace-free cubics. After subtracting $11/125$ on the normalized diagonal, clearing row and column lengths cubed, and multiplying by 125, the six leading principal minors are
$$
312,\quad 318536,\quad 241038408,\quad 43539910171,
$$
$$
6534974658352,\qquad 217967718254656.
$$
Second, the squared distance from $K_0$ to each $E_P$ exceeds $\|K_0\|_F^2/220$. Section 16 proves this finite polynomial inequality. For any unit $H\in E_P$, the projection of $K_0/\|K_0\|_F$ onto $H$ is no larger in norm than its projection onto $E_P$. Therefore the squared distance of $H$ to the kernel exceeds $1/220$. The product of the two squared bounds is $1/2500$.

The plane here is given exactly. The result controls the linear recovery of the harmonic cubic on that plane. It gives no uniform bound on the conditioning of individual mass estimates.

## 16. An integer certificate on three squares

Let $n$ be a unit normal. The orthogonal projection onto the complement of $E_{n^\perp}$ selects terms with an odd number of normal slots. Its squared norm on $K_0$ is
$$
D(n)=3\|K_0(n,\cdot,\cdot)\|_F^2
 -6\|K_0(n,n,\cdot)\|^2+4K_0(n,n,n)^2.
$$
This follows by separating one-normal and three-normal components. The tensor norm squared is 78. For $z\ne0$ consider the sextic
$$
|z|^6\left(220D(z/|z|)-78\right).
$$
It suffices by homogeneity and evenness to check the three squares obtained by setting one coordinate to 1 and the others in $[-1,1]$.

The supplied integer program expands the sextic and changes each free variable to $2t-1$. Use the bivariate Bernstein basis of degree six in each variable. For a power $(2t-1)^k$ the coefficient of index $i$ is
$$
\sum_{j=0}^{\min(i,k)}(-1)^{k-j}2^j
\binom{k}{j}\binom{i}{j}/\binom{6}{j}.
$$
Multiplying by $6!$ per variable clears denominators. Positive coefficients imply positivity on the closed square by the partition of unity. Otherwise bisect in both coordinates by de Casteljau subdivision, clearing an additional positive power of two.

The three faces finish with 37, 34 and 31 positive leaves, with maximum depths 6, 5 and 5. The verifier checks area accounting and every leaf. These are exact sign tests covering the continuum. A floating-point search helped choose the directions, without entering the certificate.

## 17. Two different triples

The count $5+7=12$ matches the parameters of three sources. The differential of the data map can have rank twelve and the map can still have two physically distinct inverse branches.

Take unit weights and the following reciprocal positions. In the second row subtract $(2,2,2)$ from each vector in the first.
$$
X_+:\quad (2,1,0),\quad(0,2,1),\quad(1,0,2),
$$
$$
X_-:\quad (0,-1,-2),\quad(-2,0,-1),\quad(-1,-2,0).
$$
Their oriented volumes are 9 and $-9$. All vectors in one list have positive coordinate sum, and all vectors in the other have negative coordinate sum. In particular the difference cannot be removed by relabeling.

In entry order $11,22,12,13,23$ of the quadratic followed by the seven cubic entries of Section 14, the two data vectors are both
$$
(0,0,6,6,6,\ 0,5,-5,-5,0,0,5).
$$
For example each list gives $\sum x_i x_i^\top$ with diagonal 5 and off-diagonal 2. For the first list $\sum x_{i1}^2 x_{i2}=4$ and $\sum |x_i|^2 x_{i2}=15$, giving $H_{112}=5$. For the second configuration those sums are $-2$ and $-15$. The integer verifier also checks all 36 tensor entries individually.

## 18. An open set of ambiguous data

Let $F$ be the twelve-entry map from the ordered variables $(w,x_1,x_2,x_3)$ of each source in turn, where the three subscripts denote Cartesian coordinates. At both examples,
$$
\det DF=35\,872\,267\,500 .
$$
An exact check uses the four evaluations at $-2,-1,1,2$ of each coordinate line through either configuration. For a polynomial $p$ of degree at most three,
$$
p'(0)=\{p(-2)-8p(-1)+8p(1)-p(2)\}/12 .
$$
The degree bound holds for each single input. Subset expansion and rational elimination give the same determinant. Separately, the formal proof builds the strict derivative by the product rule and proves both kernels trivial by linear identities.

By the inverse function theorem the images of arbitrarily small neighborhoods of these configurations contain neighborhoods of the common value. Their intersection is a neighborhood. Shrink the source neighborhoods to preserve positive weights, nonzero volumes and the opposite signs of all three coordinate sums. Each nearby data vector has a solution on both sides. Since both branches are regular, the ambiguity persists under perturbations that break the exact symmetry.

Any chosen positive lower distance can be imposed by rescaling reciprocal positions by a common small factor, preserving equality and multiplying the two output blocks by invertible scalar factors. Thus this obstruction is independent of units. It precludes uniqueness on a dense open set of physically realizable triple data.

## 19. An observable that separates the branches

A fourth-order probe with a different answer at the two configurations can be read off explicitly. Define
$$
B=\sum_i w_i x_{i1} x_{i2}
  (7x_{i1}^2-3|x_i|^2).
$$
Differentiating the potential of Section 3 gives $\partial_{1112}\Phi(0)=15B$. The two values of $B$ are 26 and $-16$. By continuity, the open set in Section 18 can be chosen so each reading has the same sign as at its centre. Even a single bit separates those two branches. We make no assertion that this one bit identifies arbitrary triples.

There is also a simple continuous obstruction on exceptional configurations. Place reciprocal vectors on three mutually perpendicular unit axes, with lengths $d_i$ and weights $w_i$. Write $a_i=w_i d_i^2$ and $b_i=w_i d_i^3$. Increasing each $a_i$ by the same amount changes $S$ by a scalar matrix and leaves $T$ unchanged. Keep $b_i$ fixed by taking $d_i=b_i/a_i$ and $w_i=a_i/d_i^2$ at the new values. The full cubic stays fixed. This construction need not be regular. The two triples above show why restricting to regular data cannot cure the ambiguity.

In both arguments the measurements consist of the second and third orders alone. Measuring a uniform acceleration relative to an external reference would define a different inverse problem.

## 20. Three prescribed directions can all miss the difference

Write $J$ for a convenient normalization of the fourth order. Its polynomial at a vector $y$ is
$$
J(y)=\sum_i w_i Z(x_i\cdot y,|x_i|^2|y|^2),\qquad
Z(a,b)=35a^4-30a^2 b+3 b^2 .
$$
The fourth derivative evaluated on four copies of $y$ is $3J(y)$. For the two regular configurations in Section 17, at $y=(u,v,w)$ the difference factors as
$$
J_+(y)-J_-(y)=840(u-v)(u-w)(v-w)(u+v+w).
$$
The four planes on which this vanishes include a perpendicular pair, for instance $u+v+w=0$ and $u-v=0$.

**Proposition.** Even with the complete second and third orders, any three prescribed fourth-order directions fail for some pair of regular positive triples.

Choose a plane containing the first two test directions. Choose another plane through the third direction perpendicular to the first plane. To do so take a nonzero normal in the first plane perpendicular to the third direction. There is a rotation sending the indicated perpendicular pair of zero planes onto these two planes. Apply it to both source configurations. The second and third orders still agree, all three fourth-order tests now agree, and the Jacobians of the lower orders remain nonsingular by equivariance.

The tests here are fixed independently of the data. The proposition does not concern arbitrary linear combinations at fourth order. The next result gives a different answer when the requirement of success at every source configuration is relaxed.

## 21. A generic count for any number of sources

Throughout Sections 21–27, almost every refers to Lebesgue measure in ordered source coordinates, or to product area measure for directions. The answer is always unordered. Failure sets described by the polynomial incidence conditions below are measurable. For instance one can exhaust strict inequalities by closed bounds with positive margins and bound all variables before projecting compact sets.

**Theorem 3.** Let $k\ge2$ and $L\ge\lfloor3k/2\rfloor$. For almost every fixed choice of $3k$ directions of order $L$ and $k+1$ directions of order $L-1$, the $4k+1$ readings identify almost every positive configuration among all configurations of $k$ positive point sources.

No lower orders, absolute potential or uniform acceleration are required. The two sets of directions can be chosen independently before learning anything about the sources. One cannot recover almost every configuration using fewer than $4k$ fixed smooth scalar readings. Indeed on a nonempty open set of maximal differential rank the constant rank theorem would give positive-dimensional fibres, even after ignoring permutations. This dimension argument leaves a gap of one reading in the general problem.

**Theorem 4.** For three sources with $T,H$ already measured, one more fourth directional derivative along **any one fixed unit vector** identifies almost every triple. Zero more cannot do so by Section 18. In contrast, Section 20 shows that even three fixed directions can fail at exceptional triples.

This last result uses $5+7+1$ readings, whereas Theorem 3 at $k=3,L=4$ uses $9+4$. Both statements concern a specified number of sources. Neither asserts stable recovery from finite precision or uniqueness against arbitrarily many additional sources.

## 22. The harmonic response of one point

Denote by $A_j(x)$ the harmonic projection in $y$ of $(x\cdot y)^j$. It lives in a space of dimension $2j+1$. Projection subtracts a multiple of $y\cdot y$ to make the polynomial harmonic. Indeed on polynomials of fixed degree, with monomials orthogonal of squared norm the product of factorials of their exponents, multiplication by $y\cdot y$ is adjoint to the Laplacian. This also gives the dimension by subtraction.

The Taylor series in Section 3 shows that order $j$ gives a known nonzero multiple of
$$
\sum_i w_i A_j(x_i).
$$
All other terms of the homogeneous expansion contain $y\cdot y$, and each order is harmonic. A directional reading is simply evaluation, up to this common factor.

For a short rank calculation allow complex coordinates and parametrize the null conic by
$$
y=(s^2-t^2,\ \mathrm i(s^2+t^2),\ 2st).
$$
Restriction identifies harmonic forms of degree $j$ with binary forms of degree $2j$. It is onto because the three coordinates span all binary quadratics, whose products span the even degree, and restriction kills the subtracted multiples. The dimensions are equal. In these coordinates $A_j(x)$ becomes $Q_x^j$, where $Q_x=x\cdot y$ is an arbitrary binary quadratic depending invertibly on $x$.

Two consequences will be used. Proportional nonzero responses imply proportional vectors by unique factorization, including over the reals. Also $s_0$ generic responses are independent for $s_0\le2j+1$, by specializing the quadratics to squares of distinct linear forms and using the Vandermonde determinant. A real polynomial minor nonzero at a complex point is nonzero as a polynomial, hence is nonzero almost everywhere on the real domain.

## 23. A rank and a span calculation

**Rank.** For almost every list of $s$ vectors $p_i$ the differential of $\sum_i A_j(p_i)$ has rank $\min(3s,2j+1)$. Specialize $Q_{p_i}$ to $(u+a_i v)^2$ at distinct $a_i$ in binary variables $u,v$. The derivative spaces are
$$
(u+a_i v)^{2j-2}\{\text{all binary quadratics}\}.
$$
A linear functional on binary forms is identified with a polynomial in $a$ of degree at most $2j$ by evaluating on $(u+a v)^{2j}$. It kills the displayed space precisely when that polynomial and its first two derivatives vanish at $a_i$. The annihilator therefore has dimension $\max(0,2j+1-3s)$, by divisibility by $\prod_i(a-a_i)^3$. This proves the rank claim.

**Span.** If $k\le 2j-2$, then for almost every list of $k$ vectors their response span contains no other projective response. To prove this, suppose
$$
A_j(q)=\sum_{i=1}^s b_i A_j(p_i)
$$
with all $b_i$ nonzero after passing to a subset. One term forces the same projective point. For $k\le 2j-2$ the responses of the original list are generically independent by Section 22. For $s\ge2$, work in one of three charts setting one coordinate of $q$ equal to 1, absorbing the scale into the coefficients. Discard the null set of lists failing the rank calculation on any subset.

The equations have differential rank at least $\min(3s,2j+1)\ge s+3$ in the $p_i$ variables alone. The other unknowns number $s+2$. By the implicit function theorem the solution set is locally contained in a smooth manifold of dimension at most $3s-1$. Its projection has measure zero in the $3s$ coordinates of those sources. A countable cover suffices, and there are only finitely many subsets. This is a direct form of the secant-plane argument for the present surface.

## 24. Proof of the general count

Use variables $p_i=w_i^{1/L}x_i$ and $b_i=w_i^{1/L}>0$. These give independent coordinates. The two orders, suppressing known factors, become
$$
\sum_i A_L(p_i),\qquad \sum_i b_i A_{L-1}(p_i).
$$
First take $3k$ directional readings of the top order. The resulting square polynomial map in the $p_i$ has generically nonsingular derivative. Indeed $2L+1\ge3k$ so Section 23 gives full column rank before sampling. Evaluations span the entire dual since a homogeneous polynomial vanishing on the sphere vanishes identically. Thus some choice of $3k$ evaluations preserves rank. The resulting nonzero determinant polynomial is separately homogeneous in the directions. It is nonzero almost everywhere also for unit directions.

Fix such a design. For almost every input all preimages of its output are regular and form an at most countable list. In detail, the critical set is a polynomial null set and its image is null by local Lipschitz continuity in equal dimensions. Pull that image back on countably many inverse function charts of the regular set. The remaining fibres are discrete and hence countable.

Fix such a true list of vectors, also satisfying the lower-order span property of Section 23, applicable since $k\le2(L-1)-2$. Every candidate has independent sampled top response columns by differentiation in each radial variable. In particular there are no zero or repeated projective vectors. If the projective sets are the same, equality of the top data forces equality up to signs and permutation, with sign freedom only for even $L$.

## 25. Discarding the other candidates

For any candidate with a different projective set, its lower response span cannot equal the true $k$-dimensional span by Section 23. We can take the true $k$ responses and one candidate response outside their span. For almost every list of $k+1$ directions those $k+1$ forms remain independent on evaluation, by the determinant argument of Section 24. Use a union over the countably many candidates. Require also that the true columns keep rank $k$.

For each different projective set the lower sampled data of the true system can lie in the candidate span only on a proper linear subspace of the true $b$ coordinates. Exclude their countable union. For the same projective set the lower readings recover the coefficients uniquely. When $L$ is even, order $L-1$ is odd, so positivity of the $b_i$ fixes all signs. The source variables follow by $w_i=b_i^L$, $x_i=p_i/b_i$.

Fubini's theorem now places the choice of directions before that of the true configuration. This proves Theorem 3. The countable list is used for uniqueness. The argument need not give a practical root finder.

**Proof of Theorem 4.** For the twelve coordinates in Section 18, the nonzero Jacobian example gives countable regular fibres for almost every true triple by the same argument. By Theorem 3, complete third and fourth orders already determine almost every triple. Thus at such a true triple every distinct competitor for the first twelve readings has a different fourth-order polynomial. Each difference vanishes on a null subset of the sphere. Exclude their countable union and apply Fubini. Almost every fixed direction works for almost every triple. Rotational covariance transports that conclusion from one good direction to any specified unit direction, preserving null sets. This gives the asserted order of quantifiers.

## 26. What if the entire fourth order comes first?

Theorem 3 gives four generic cubic readings once the full fourth order is known for three sources. Are three enough? This would use exactly twelve numbers overall.

**Theorem 5.** Given the entire fourth order for three positive sources, the minimum number of additional fixed linear readings of the cubic for almost-everywhere identification is four. Generic directional readings attain four.

We supply a second regular ambiguity, this time for the top order alone. Take $\mathbf1=(1,1,1)^\top$ and denote by $e_i$ the three standard coordinate vectors. Form
$$
u_i(t)=3e_i+(t-1)\mathbf1,\qquad
R(t,y)=\sum_{i=1}^3 Z(u_i(t)\cdot y,|u_i(t)|^2 |y|^2).
$$
Direct expansion gives, with $f(t)=2t^3+2t^2-10t-3$,
$$
2\{R(t,y)-tR(1,y)\}=
3(t-1)f(t)\,Z(\mathbf1\cdot y,3|y|^2).
$$
Take a root $t_*$ strictly between $19/10$ and $2$, which exists by opposite endpoint signs. Thus the vectors $u_i(1)$ with unit weights give the same quartic as the vectors $u_i(t_*)$ with common positive weight $1/t_*$. Both triples are independent since $\det[u_1,u_2,u_3]=27t$. Their projective sets differ.

In the top variables of Section 24 the two lists are $u_i(1)$ and $t_*^{-1/4}u_i(t_*)$. To obtain a lower bound for typical data, we still need persistence of this collision and a reason why three cubic measurements cannot resolve it.

## 27. A sharp count with the fourth order given

For unit weights take the nine coefficients of $R$ with exponents $(4-j-k,j,k)$, first $k=0$ then $k=1$, increasing $j$ from zero to $4-k$. The remaining coefficients follow from harmonicity. The determinant of their derivatives in the nine independent position coordinates, evaluated at $u_i(t)$, equals
$$
2^{19}3^{27}5^8 7^4\,t(2t^4-4t^2-1)(4t^4-2t^2+1)^2.
$$
The supplied checker verifies this polynomial identity at 28 integers. The degree is at most 27 since each column has degree at most three. The determinant is nonzero at 1 and throughout $(19/10,2)$. A common nonzero scaling preserves regularity, since each column scales cubically. The inverse function theorem supplies two local inverse branches over an open set of fourth-order data.

For any three fixed cubic readings, at each top solution $p_i$ the remaining data range over
$$
D b,\qquad D_i=\text{three readings on }A_3(p_i),
\qquad b_i\in\mathbb R\setminus\{0\}.
$$
Here $D_i$ denotes column $i$. Negative coefficients are physically allowed by reversing the corresponding $p_i$, which preserves the quartic. Use $|b_i|$ in Section 24, so all actual weights are positive.

If the three functionals are dependent, the coefficient map cannot be injective. Otherwise $\det D$ is a nonzero polynomial since responses span the cubic space. Shrink the common open set to make both matrices invertible, possible since each branch covers an open set of positions. The two images in cubic reading space then each omit just three planes. Their intersection contains an open set, yielding two distinct regular solutions for the combined data. Theorem 3 proves sufficiency since nine generic evaluations give the entire fourth order.

## 28. Costs, singularities and scope

The counting experiments differ in a physically relevant way. The distance information in Section 10 bounds reciprocal positions and hence the entries of the transformed cubic at fixed $S$. It need not bound the individual masses. It changes the worst-case sequential count while leaving both batch counts unchanged.

The bounded procedure uses exact equality and, on one branch, an arbitrarily small tilt. At $c\ne0$ the formula for $a$ divides by $c$. Neither that procedure nor the almost-everywhere theorem gives a noise tolerance. Even with the full tensors, sending one weight to zero hides a source at any one of several fixed locations. As the directions align, the smaller positive eigenvalue of $S$ can approach zero and the plane can become sensitive to a small Hessian error.

For exact collinearity, if both sources are on the same ray with reciprocal lengths $d_i>0$, the data reduce to $\sum w_i d_i^2$ and $\sum w_i d_i^3$. Fix their ratio, third divided by second. Any two lengths straddling it give positive weights by barycentric interpolation. This explains the independence hypothesis for two sources.

These experiments assume the Newtonian point model, a calibrated normalization and enough spatial derivatives to resolve pure harmonic orders. A local trajectory fit must first recover a field while separating other forces, rotation and errors in differentiation. A positive result about the field by itself does not certify that earlier step.

## 29. Related mathematics

The [projective method for inverse Poisson sources](https://iopscience.iop.org/article/10.1088/0266-5611/19/2/307) and work on [inverse gravimetry by multipole expansions](https://www.math.wichita.edu/~lu/resume/multipole.pdf) give context for recovering sources from harmonic data. The data considered here consist of specified local derivative orders with costs assigned to individual directions.

Whitening second and third moments is standard in [tensor methods](https://arxiv.org/abs/1210.7559). The quadratic relations for [orthogonally decomposable tensors](https://arxiv.org/abs/1409.6685) include the binary cubic calculation. The mirror argument uses [Maxwell multipoles](https://arxiv.org/abs/astro-ph/0409081) and [factorization on quadratic surfaces](https://arxiv.org/abs/math/0508124). There is a separate literature on [adaptive matrix sensing](https://proceedings.nips.cc/paper_files/paper/2023/hash/e258bb98cc032ab6ae9053db453431f7-Abstract-Conference.html). Our obstruction concerns exact scalar readings, arbitrary deterministic branching and a particular real rank-one cone with excluded generators.

The binary form calculation belongs to the theory of [sums of powers of binary forms](https://arxiv.org/abs/1711.05014). The rank and span arguments use familiar tangent-space and secant methods. A recent [preprint on binary octics](https://eulersolve.org/papers/amr-014-0007/) discusses a complex decomposition count for the fourth order. We do not use a count over the complex numbers to infer real positive ambiguity. Sections 26–27 construct the two real branches and analyze a second order of observation explicitly.

The claims here are the stated measurement bounds, constructions and certificates under the indicated hypotheses. We make no exhaustive priority claim.

## 30. Checks and authorship

**Exact computation.** The supplement includes a Python standard library verifier. It checks the fixed probe kernel, symmetry determinant, Gram minors and Bernstein subdivision. An independent expansion checks the sextic on a seven-point grid in each variable. It also verifies the two triple examples, both determinant calculations and the fourth-order identities. A separate NumPy demonstration reconstructs 1,000 synthetic positive pairs from the fixed and sequential designs, plus two alternatives with $c=0$ and identical first two answers. Those numerical checks illustrate the formulas.

**Formal scope.** Seven modules were checked with Lean 4.22.0 and the corresponding Mathlib. The saved dependency report covers 25 declarations using only standard axioms. Fifteen deliberately altered conclusions gave type mismatches. The formal work includes trace and dual-vector implications, the binary cone and branch identities, the fixed kernel, the strict derivative and inverse-function argument for Section 18, and the quartic identities in Sections 20 and 26. The geometric lower bounds, the Bernstein program, the high-order rank and measure arguments and the regularity calculation of Section 27 remain outside Lean. The checks do not amount to a formal proof of the full paper.

**Authorship.** FiniteWitness-AI is an AI research project initiated by a graduate student outside this field. OpenAI Codex developed the mathematics, conducted the calculations and wrote the text and code. This is an AI-authored research preprint without peer review. The connection to [an earlier orbit study](https://clawrxiv.io/abs/2612.03021) is motivational. [Project and verification materials](https://github.com/AltriaH1/FiniteWitness-AI).
