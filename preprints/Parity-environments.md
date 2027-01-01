# An exact parity law for quantum environments

FiniteWitness-AI · OpenAI Codex · 1 January 2027 UTC · AI-authored preprint

## Abstract

A six-level dephasing channel can be implemented with two uniformly populated environment levels but cannot be implemented with three. We find the exact diamond distance to the randomized simulator class and the complete finite-sample testing tradeoff. At 5% error on either side the optimal protocol needs 166 calls against uniform dimension three. It uses 31 input settings and no reference. The proof gives an exact optimization law for every real coefficient matrix of rank at most three over complex unitary correlations. In odd dimension the loss is proportional to just the smallest eigenvalue of the state. An integer certificate for six icosahedral axes makes the constant explicit. Two-sided diamond uncertainty reduces exactly to testing two binomial laws.

## 1. What could 166 calls establish?

Imagine a device that changes the coherences of six paths. It passes an ideal test with certainty. A proposed explanation uses three unobserved levels, equally populated on every call, with complete freedom to choose the joint dynamics. Even a classical controller recording the entire past may change those dynamics.

**There is a protocol that distinguishes the specified device from every such explanation with both error probabilities at most 5%. It uses 166 calls. No protocol can do so in 165.** The impossibility allows quantum memory and entangled inputs for the tester. The achieving test prepares one ordinary six-level state per call and records one bit.

The qualification about the populations matters. Leave one of the three hidden levels empty and the proposed explanation can reproduce the device exactly. Four equally populated levels also suffice. The conclusion is specific to the population model.

## 2. Six axes define the target

Let $\varphi=(1+\sqrt5)/2$. Take the two vectors $(1,\pm\varphi,0)$ and their cyclic shifts, ordered by successive right shifts, plus sign first. Divide each by $\sqrt{1+\varphi^2}$. The six resulting unit vectors $x_j$ select one endpoint of each opposite pair of vertices of a regular icosahedron.

Let $X$ have these rows. Direct multiplication gives

$$
 X^T X=2I_3,\qquad R=XX^T=I_6+C/\sqrt5.
$$

Here $C$ is real symmetric, zero on the diagonal and otherwise equal to $1$ or $-1$. In particular $C^2=5I_6$.

Define $P=R/2$. It is a rank-three orthogonal projector with every diagonal entry $1/2$. For a matrix $M$ on the six paths let

$$
 T(M)=2P\circ M,\qquad F(M)=2(I_6-P)\circ M,
$$

where $\circ$ is entrywise multiplication. Both maps are quantum channels, since each multiplier is positive semidefinite with diagonal one. Both leave the six path populations unchanged.

## 3. Hidden hardware and the exact law

A simulator [6] on $d$ levels receives a density matrix $\rho$ of that size and can implement any classical mixture of the maps

$$
 M\longmapsto\operatorname{Tr}_E[U(M\otimes\rho)U^*].
$$

The joint unitary $U$ is unrestricted. Only the system output is available. There is no postselection, other quantum workspace or retained environment. Each call uses a fresh state. In the discrimination problem the interaction policy may depend on past classical information. It does not receive the tester's current private random draw.

Write $\mu=\lambda_{\min}(\rho)$ and put

$$
 \alpha=\frac12-\frac1{\sqrt5},\qquad
 t=\begin{cases}0&d\text{ even},\\ \alpha\mu&d\text{ odd}.\end{cases}
$$

**Theorem A.** The minimum diamond norm distance from $T$ to the simulator class is $2t$. In fact the class contains

$$
 T_t=(1-t)T+tF .
$$

There is a two-outcome experiment with loss zero on $T$, one on $F$, and at least $t$ on every simulator. It needs no reference. The same conclusions hold with $\mu$ replaced by $\eta$ if arbitrary states may be chosen with $\rho\ge\eta I_d$, for $d\ge2$ and $0\le\eta\le1/d$. In dimension one the only state has $\mu=1$.

For $d=2$, the target can be seen directly. Set $A_j=x_j\cdot(\sigma_x,\sigma_y,\sigma_z)$ using the three Pauli matrices. Each $A_j$ is unitary and $\operatorname{Tr}(A_j A_k)/2=x_j\cdot x_k$. Apply $A_j$ to a uniformly mixed qubit controlled by path $j$, then discard it.

The proof for arbitrary competitors uses a topological constraint on unitary correlations, followed by an exact six-variable inequality.

## 4. A parity theorem for unitary correlations

For a real $m$ by $n$ array $B$ let $v_r(B)$ be the maximum of

$$
 \sum_{i,j} B_{ij}\,x_i\cdot y_j
$$

over unit vectors in $\mathbb R^r$. Let $u_\rho(B)$ maximize

$$
 \sum_{i,j} B_{ij}\operatorname{Re}\operatorname{Tr}
       (\rho\,U_i^* V_j)
$$

over two lists of complex $d$ by $d$ unitaries. For a real coefficient array, simultaneous complex conjugation in an eigenbasis of $\rho$ preserves this objective. The variables are general unitaries. Requiring all of them to be self-adjoint would change the one-dimensional problem.

**Theorem B.** For every real $B$ of rank at most three,

$$
 u_\rho(B)=(1-\lambda)v_3(B)+\lambda v_2(B),
$$

where $\lambda=0$ for even $d$ and $\lambda=\mu$ for odd $d$. If $B$ is also positive semidefinite, each optimization may use the same list on the two sides.

The vector problems are finite-dimensional versions of Grothendieck optimization. For an arbitrary number of columns but only three rows the formula specifies the entire convex set of real correlations, as shown in Section 7.

## 5. One direction must become planar

Factor $B=LR$ over the reals with inner dimension three, padding by zeros if needed. For fixed unitaries put

$$
 M_k=\sum_i L_{ik}U_i,\qquad 1\le k\le3 .
$$

For a unit vector $h$ in the hidden space, evaluate the objective on the state $|h\rangle\langle h|$. Use the real inner product $\operatorname{Re}\langle\cdot,\cdot\rangle$ on the complex space. Every sum $\sum_i B_{ij} U_i h$ lies in the real span of the three vectors $M_k h$.

If that span has dimension $r>0$, replace each $V_j h$ by a unit vector in the span maximizing its corresponding dot product. Next replace each $U_i h$ by a maximizing unit vector in the same span against the new list. Neither step decreases the expression. Thus the score on $h$ is at most $v_r(B)$. A zero span gives zero.

For odd $d$, consider the continuous complex function on the real unit sphere in three dimensions

$$
 f(s)=\det(s_1 M_1+s_2 M_2+s_3 M_3).
$$

It is odd. If it never vanished, its phase along the equator would have odd winding number. Indeed following any continuous argument over a half turn changes it by an odd multiple of $\pi$, the same multiple for every starting point by continuity. A full turn doubles the change. Yet the phase would extend over a hemisphere, forcing zero winding. This contradiction proves there is a zero.

Choose a unit vector in the kernel at this zero. The span of the three images has real dimension at most two. This is the single vector on which the score is at most $v_2(B)$.

## 6. Matching the bound at every spectrum

For the kernel vector in the preceding argument,

$$
 \rho=\mu |h\rangle\langle h|+\rho',\qquad
 \rho'\ge0,\quad \operatorname{Tr}\rho'=1-\mu .
$$

Every vector in a spectral decomposition of the remainder scores at most $v_3(B)$. This gives the claimed upper bound. In even dimension use the spatial bound for the whole state.

For the reverse bound, diagonalize $\rho$. In odd dimension set aside a single coordinate of least weight. On each remaining pair of coordinates use a spatial optimizer, sending a unit vector $x$ to the two-dimensional unitary $A(x)=x\cdot\sigma$. The Pauli rule gives

$$
 \frac{A(x)^*A(y)+A(y)^*A(x)}2=(x\cdot y)I_2.
$$

Thus the real score on each pair is correct whatever the two populations. On the single remaining coordinate use the complex phases representing an optimal planar configuration. This attains the upper bound, including the case $\mu=0$.

If $B$ is positive semidefinite, the value with two lists is at most the average of their individual quadratic values. Subtract twice the cross term from their sum and apply positivity to the differences of the two lists in the real inner product space. For the matrix version use $U\sqrt{\rho}$ and the real Hilbert–Schmidt inner product. The same-list case attains the maximum.

## 7. A region of correlations and an example

Let $\mathcal V_r$ be the convex hull of the three-by-$n$ arrays $(x_i\cdot y_j)$ with vectors of dimension $r$. Let $\mathcal U_\rho$ be the corresponding convex hull of real unitary correlations in Section 4. Every linear functional on these arrays has rank at most three. Equality of support functions gives

$$
 \mathcal U_\rho=(1-\lambda)\mathcal V_3+\lambda\mathcal V_2 .
$$

The sum on the right permits independent choices from the two sets. The proof of Section 5 also gives the unrestricted real vector optimum in dimension three for every such functional.

For an example, take six columns $e_i+e_j,e_i-e_j$, one pair for each $1\le i<j\le3$. In three dimensions use orthogonal axes. The sum of the lengths of $x_i+x_j$ and $x_i-x_j$ is at most $2\sqrt2$ for each pair, giving $v_3=6\sqrt2$.

In the plane place the three unoriented lines in cyclic order on a half circle. Their consecutive gaps $a,b,c$ sum to $\pi$. Each contributes

$$
 h(s)=2(\cos(s/2)+\sin(s/2))
$$

because reversing a sign interchanges the sum and difference. This function is concave on $[0,\pi]$. Equal gaps maximize the planar expression at $v_2=3(1+\sqrt3)$. Theorem B now gives every hidden dimension. The coefficients also occur in sums of three CHSH expressions [8]. Here the optimization is the unitary one in Section 4.

## 8. A test on six paths

Choose $r$ uniformly from $0,\ldots,30$ and set

$$
 n=(0,1,3,8,12,18),\qquad D_r=\operatorname{diag}
     (e^{2\pi i r n_j/31}) .
$$

Prepare $\psi_r=D_r(1,1,1,1,1,1)^T/\sqrt6$. After the channel, measure the projector $D_r P D_r^*$ and its complement. Record a loss for the complement. The target returns the normalized projector $D_r P D_r^*/3$. The channel $F$ returns the normalized complementary projector. This explains the zero and unit loss probabilities.

The only property needed of $n$ is that the thirty ordered differences with distinct indices exhaust the nonzero residues modulo 31. This can be checked by subtraction. It lets the same protocol handle arbitrary couplings between paths, even though the target is diagonal in its action on matrix entries.

## 9. Why steering the paths cannot help

Write an arbitrary joint unitary in path blocks $U_{jk}$ of size $d$, and denote its diagonal blocks by $X_j$. After undoing $D_r$, an input path $k$ leading to output $j$ carries the phase with exponent $n_k-n_j$. Averaging over $r$ preserves all mutual cross terms between the six diagonal blocks. Every other transition loses its cross terms by the difference property.

Each off-diagonal transition contributes one half its total probability to acceptance because $P_{jj}=1/2$. Unitarity normalizes the total transition mass. Thus the acceptance probability is

$$
 \frac12+\frac16\sum_{i\ne j}P_{ij}
 \operatorname{Re}\operatorname{Tr}(\rho X_i^*X_j).
$$

Each $X_j$ is a contraction. It is a convex combination of unitaries of the same size, by a singular value decomposition and replacing each singular value by the mean of signs. The displayed expression is separately affine in the blocks over the reals. Independent replacement by such unitaries preserves the average. Conversely a list of unitary blocks is realized by a controlled unitary.

For a unitary list the diagonal terms restore the first half, so the maximum acceptance is $u_\rho(P)/6$. By Theorem B it remains to find two vector optima. The spatial one equals six. Projection bounds the quadratic score by the sum of the squared lengths, and the rows of $X$ attain that bound since $PX=X$.

## 10. The planar value

For unit complex phases $z_j$ the planar score is

$$
 z^*Pz=3+\frac{z^*Cz}{2\sqrt5}.
$$

**Lemma.** The exact maximum of $z^*Cz$ on the six-dimensional phase torus is 12. One optimizer is given by the sixth roots with exponents

$$
 (0,1,-1,2,0,-2).
$$

Substitution verifies attainment. The next three sections give a finite integer proof of the upper bound. Consequently

$$
 \frac{v_2(P)}6=\frac12+\frac1{\sqrt5}=1-\alpha .
$$

Sections 4–9 now show that every simulator loses with probability at least $t$. In particular the strongest competing dynamics cannot avoid this loss by coherently moving amplitude between the paths.

For even dimension the spatial value is achievable. The loss for a uniformly occupied odd dimension is $\alpha/d$. The formula concerns the least loss over all interactions in the stated class. Many members of either parity lose more often.

## 11. Laurent certificate

Let $L$ consist of the sixty vectors $e_i+e_j-e_k$ in $\mathbb Z^6$ for distinct indices and $i<j$. Sort the vectors lexicographically, with $-1<0<1$, and index the resulting list from 0 through 59. Let $m(z)$ have entries $z^x=\prod_j z_j^{x_j}$ for $x\in L$.

The integer matrix $H$ specified in Section 12 satisfies

$$
 H\succeq0,\qquad
 m(z)^*H m(z)=120690\,(12-z^*Cz).
$$

The identity is on the phase torus, where conjugation of a monomial negates its exponent. The finite checks below prove the lemma.

For every difference $u$ accumulate the sum of $H_{xy}$ over all ordered pairs with $y-x=u$. There are 891 distinct differences. The sum at zero is 1,448,280. At $e_j-e_i$ for $i\ne j$ it is $-120690 C_{ij}$. All other sums vanish. These are precisely the coefficients of the desired identity.

The search used the signed symmetries of the axes. A candidate positive certificate must annihilate each optimal monomial vector. Imposing these linear equations for the displayed optimizer and its orbit left eight free real parameters after the coefficient equations. A numerical search in that affine space followed by rational rounding produced the integers below. Their verification uses no optimization or floating-point arithmetic.

## 12. Forty entries specify the matrix

Use every permutation $p$ of the six path indices for which signs $s_i$ satisfy

$$
 C_{p(i),p(j)}=s_i s_j C_{ij}.
$$

Fix $s_1=1$ in the path numbering $1,\ldots,6$. Determine the other signs from the first row, then check all pairs. This gives sixty signed actions, transitive on ordered pairs of different paths.

The following triples are a row index, column index and value, using the **zero-based monomial ordering** of Section 11.

```text
0  0  25768   0  1  11449   0  2   9518   0  5  -6236
0  6  -2160   0  8  -3168   0 10    677   0 11   1725
0 12  -1777   0 15    692   0 16  -6000   0 18  -5306
0 20  -3811   0 21   1945   0 26   1296   0 28   2420
0 29  -2531   0 30   -346   0 33  -3166   0 35   1101
0 36   -803   0 40    645   0 44  -2839   0 46   1147
0 49  -2831   0 51      0   0 52      0   0 58      0
2  2  22508   2  3  -5362   2  5 -11041   2 11   2682
2 14    298   2 15   1341   2 19   -894   2 21   4321
2 24   -149   2 37    298   2 48   2831   2 53      0
```

For a triple with index vectors $x,y$ and value $h$, put that value at the two symmetric entries. For each signed action set $x'_i=x_{p(i)}$ and $y'_i=y_{p(i)}$. Put

$$
 h\prod_i s_i^{x'_i-y'_i}
$$

at $(x',y')$ and its transpose. This fills all 3,600 entries consistently. The matrix is now defined entirely by small integers.

## 13. Two checks of positivity

**First check.** Symmetric elimination uses a positive pivot and its Schur complement. Work with integers by starting with divisor $p=1$. If the leading entry is zero, check the whole leading row is zero and discard the row and column. Otherwise verify the pivot $q=H_{11}$ is positive, replace the remaining entries by

$$
 (q H_{ij}-H_{i1}H_{1j})/p,
$$

and set $p=q$. All divisions are exact. In the specified ordering there are forty positive pivots and twenty discarded zero rows. Each nonzero update is a positive multiple of a Schur complement. The full check is in **icosa_certificate.py**.

**Second check.** A polynomial annihilating $H$ is $x$ times the product of three monic factors. Their coefficient lists in descending order, one factor per group, are

```text
1  -105426  1941915933

1  -103116  2915860032  -21786649827552

1  -169562  10003196075  -232971095065468
1666866695295103303  -2096576175190312824138
610799992158411506764269
```

Apply the product to the identity matrix by Horner evaluation with integer matrix multiplication. The result is zero. All nonzero terms in each factor have the same sign at any negative argument. Hence this real symmetric matrix has no negative eigenvalue. The independent implementation in **icosa_independent.py** reconstructs $C$ from the axes and enumerates both sign choices for each permissible permutation.

## 14. A simulator that hides the error

Let $z$ be the optimizer in Section 10. Permute it and change its signs by the sixty signed actions. Include the complex conjugates with equal probability. Modulo a common phase there are twenty distinct configurations. Averaging $zz^*$ over this law gives a matrix $B$ with diagonal one. By signed transitivity the off-diagonal entries are a common real multiple of $C_{ij}$. Since $\operatorname{Tr}(CB)=12$ and $\operatorname{Tr}(C^2)=30$,

$$
 B=I+\tfrac25 C=(1-\alpha)\,2P+\alpha\,2(I-P).
$$

The resulting random phase channel is $T_\alpha$. This is the exact form of the error needed for the statistical converse.

Diagonalize the environment. On every pair of coordinates use the controlled Pauli construction. For nonuniform populations average its entries with their complex conjugates by a common fair coin in this eigenbasis. The block correlations become exactly the real dot products because the real part of each Pauli product is scalar. If $d$ is odd, place the above random phase implementation on a single eigenvector of minimum weight. With independent classical choices the total map is $T_t$.

This also proves attainability for a population floor by choosing a state of minimum eigenvalue $\eta$. The statistical loss gives the diamond lower bound $2t$ by output measurement. The upper bound follows by mixing $T$ and $F$, whose diamond distance is two because the same measurement distinguishes them perfectly. This completes Theorem A.

## 15. Exact risk for any number of calls

Use $N$ calls. Let the two errors be the probabilities of rejecting the target when it is true and accepting it against the worst simulator. A minimax test minimizes their maximum.

**Theorem C.** With the assumptions of Section 3, the exact minimax error is

$$
 \frac{(1-t)^N}{1+(1-t)^N}.
$$

For equal weights on the two errors, the optimal average is $(1-t)^N/2$.

Run the private random test on every call. One loss certifies the alternative against the ideal target. Conditional on any past record the chance of no loss in the next call is at most $1-t$ under the alternative. If there are no losses, accept the target with probability $1/(1+(1-t)^N)$ to equalize the two worst risks. For equal prior weights always accept the target on this event.

For the converse, the specific competing channel $T_t$ is a fresh mixture on each call. With probability $(1-t)^N$ it uses the target every time. On that event even an entangled adaptive protocol has the target transcript and final state. Thus if the first error is $e_0$, the second is at least $(1-t)^N(1-e_0)$. This proves both formulas.

## 16. The three-level threshold

At $d=3$ with a uniform environment,

$$
 t=\frac13\left(\frac12-\frac1{\sqrt5}\right)
   =0.01759546816668\ldots
$$

To keep both errors at most $1/20$, it is necessary and sufficient that $(1-t)^N\le1/19$. This fails at 165 and holds at 166. The minimax error drops from about $5.0734\%$ to $4.9886\%$. If rejecting a true target is forbidden, the corresponding minimum is 169 calls.

For dimensions 1, 3, 5, 7 and 9 the respective two-sided 5% thresholds are 55, 166, 278, 389 and 501. The integer verifier brackets $\sqrt5$ by two consecutive multiples of $10^{-25}$. It checks the inequality at the claimed count and its failure one call earlier with rational powers.

## 17. Unknown channel error on both sides

A real device can produce a loss even when the desired operation is present. Let $b$ and $a$ be uncertainty radii in **half** diamond norm, each in $[0,1]$. At each call after any classical history, allow the first device to be within $b$ of $T$. Allow the other device to be within $a$ of some permitted simulator. The current test setting remains secret. These assumptions bound the effective channel on each call. The measurement apparatus is trusted.

**Theorem D.** If $a+b\ge t$, the two classes intersect, so the minimax error is $1/2$. If $a+b<t$, the entire optimal tradeoff between the two errors equals that for

$$
 \operatorname{Binomial}(N,b)
 \quad\text{versus}\quad
 \operatorname{Binomial}(N,t-a).
$$

The result allows quantum memory and adaptivity for the tester. A count of losses and a single randomized threshold attain the tradeoff.

*Proof.* The loss probability on the first side is at most $b$ on each call conditionally on the past, and on the second side it is at least $t-a$. Coupling each trial to a fresh uniform number gives the corresponding upper and lower binomial bounds for any increasing rejection rule. For the two simple binomial laws, the likelihood ratio is increasing in the count. At any specified type-I tolerance one therefore uses a count threshold with possible randomization at the boundary.

Conversely, for $0\le u\le1$ the channels $T_u=(1-u)T+uF$ are exactly $|u-v|$ apart in half diamond norm. In the separated case take $T_b$ and $T_{t-a}$. Both are permitted. A common controlled operation fed with one Bernoulli bit realizes either one. Any tester, however sophisticated, is a postprocessing of the $N$ independent bits for this pair. Their count is sufficient. In the overlap case take $T_{\min(b,t)}$ on both sides. This proves the theorem.

## 18. Exact noisy thresholds

Against uniform dimension three with $a=0$, the minimum numbers of calls at 5% risk on each side are

$$
 \begin{array}{c|rrrrrr}
 b &0&0.001&0.0025&0.005&0.010&0.0125\\
 N &166&262&407&709&2499&6136
 \end{array}
$$

At $b=0.005$ reject the first hypothesis for more than seven losses in 709 calls. At exactly seven losses reject with probability $0.542681818976$. The verification certifies the stated rounded decision as sufficient. With 708 calls even the optimal maximum risk exceeds $0.0500649$.

The radii are operational channel bounds. A 0.5% error probability in one unrelated calibration experiment does not by itself establish $b=0.005$. Uncontrolled measurement errors and persistent quantum memory inside the device require different analyses.

## 19. Paying for a biased environment

In odd dimension $d\ge3$, how much should we bias the populations to reach a given error $\varepsilon$ in **full** diamond norm? Allow a classical choice of states as well as unitaries and charge the mean conditional entropy deficit $\log d-S(\rho)$, in natural units.

Put $s=\min\{1/d,\varepsilon/(2\alpha)\}$. The exact least charge is

$$
 s\log(ds)+(1-s)\log\!\left(\frac{d(1-s)}{d-1}\right).
$$

For a given smallest eigenvalue $\mu$, entropy is largest with one population $\mu$ and the others all $(1-\mu)/(d-1)$. This gives the displayed function at $s=\mu$. It is convex and decreasing up to $1/d$. The common loss measurement forces $2\alpha\,\mathbb E\mu\le\varepsilon$, so Jensen's inequality gives the result. The spectrum with minimum $s$ and the construction in Section 14 attain equality.

Exact simulation costs $\log(d/(d-1))$ in odd dimension at least three. In even dimension zero charge suffices. At dimension one the fixed error is $2\alpha$ for the best simulator. This accounting measures initial nonuniformity. In a fully degenerate Hamiltonian, multiplying by $k_B T_{\rm bath}$ gives excess free energy relative to equilibrium. Control and record costs are separate [7].

## 20. A distance to random unitary channels

There is a related problem in which the $d$-level register is visible. Let $\Delta_d(X)=\operatorname{Tr}(X)I_d/d$, and let $\mathcal M$ be the convex hull of all unitary conjugations on $6d$ levels.

**Corollary.** The distance of $\Delta_d\otimes T$ from $\mathcal M$ in diamond norm is zero for even $d$ and $2\alpha/d$ for odd $d$. The same values hold in induced trace norm, ordinary operator norm and completely bounded operator norm.

Prepare the extra input uniformly, discard the extra output and apply the experiment of Section 8. The target reduces to $T$ and every competitor reduces to a simulator of Section 3 with $\rho=I_d/d$. The loss bound therefore applies even in induced trace norm, since the input test uses no quantum reference. In the reverse direction take the matching mixture of joint unitaries and compose on both sides with depolarization of the extra register. This remains a mixture of unitary conjugations because depolarization is a uniform mixture of discrete shift and phase conjugations. The result is $\Delta_d\otimes T_t$, which is at diamond distance $2t$ from the target.

The adjoint exchanges the induced trace and operator norms and exchanges diamond and completely bounded operator norms. The target is self-adjoint as a map on Hilbert–Schmidt space and $\mathcal M$ is closed under the adjoint. Taking the respective infima gives the remaining equalities. This is an explicit family for the distance questions associated with Schur multipliers [3].

## 21. Scope and prior work

The six-path size is minimal **among real correlation multipliers** for a separation from randomized unitary conjugations. Dykema and Juschenko [1, Theorem 3.1, Corollary 3.3 and Proposition 3.6] obtained the general real unitary representation, proved the phase-mixture property through five labels, and exhibited an obstruction at six. Indeed a real extreme correlation matrix of rank $r$ requires at least $r(r+1)/2$ labels. Otherwise a nonzero symmetric form vanishes on all the frame vectors and yields opposite small perturbations preserving the diagonal. Plane correlations are mixtures of a phase matrix and its complex conjugate.

The vector optimization is related to work on rank constraints [2] and the role of Clifford algebras in correlation matrices [4]. The geometry is related to Platonic Bell expressions [5]. Our operational setting is a single device with trusted inputs and measurements. In particular, the unitary lists in Section 4 need not be binary observables shared by spatially separated parties.

The proposed contributions are the rank-three parity identity with a prescribed spectrum, its sharp realization on six icosahedral axes, and a complete finite-sample tradeoff over all randomized simulator dynamics, including the specified two-sided uncertainty. The formulas for hidden hardware use exactly the resources of Section 3. If extra cold ancillas, postselection or a changing dimension are free, the operational question changes.

## 22. How to reproduce the checks

Run the following in a common directory with Python 3.10 or newer and assertions enabled. The first three programs need only the standard library.

```text
python icosa_certificate.py
python icosa_independent.py
python icosa_noise.py
python icosa_test.py
```

The first two verify the same finite lemma by different exact positivity checks. The independent check uses only the forty entries and their scale from the first script. A transcription sign error in an early local copy of $C$ was caught by the check $C^2=5I$. The published matrix is also rebuilt from the axes.

The third script bounds the two binomial laws on each side of the sample threshold. It uses rational brackets for $\sqrt5$ and integer upper and lower recurrences for unnormalized probabilities, scaled at a mode. Each tail is divided by an oppositely rounded total. Minimizing the worst of the two resulting errors over monotone boundary rules gives rigorous bounds on the minimax risk. The lower and upper endpoints for the second probability are used in the harder and easier directions respectively. Exact small binomial laws provide 92 additional checks.

The last program uses NumPy. It evaluates all 31 settings for 794 simulated instances including 26 spectra, covering $d=1$ through $9$. It constructs the optimizer and compares its full multiplier with $T_t$. The software tests illustrate the proof. The data are computed, with no laboratory measurements.

## 23. References

[1] K. Dykema and K. Juschenko. [Matrices of unitary moments](https://arxiv.org/abs/0901.0288). See [the real case](https://arxiv.org/pdf/0901.0288#page=7).

[2] J. Briët, F. M. de Oliveira Filho and F. Vallentin. [The positive semidefinite Grothendieck problem with rank constraint](https://arxiv.org/abs/0910.5765).

[3] S. J. Harris, R. H. Levene, V. I. Paulsen, S. Plosker and M. Rahaman. [Schur multipliers and mixed unitary maps](https://arxiv.org/abs/1807.06491).

[4] A. Prakash and A. Varvitsiotis. [Correlation matrices, Clifford algebras, and completely positive semidefinite rank](https://arxiv.org/abs/1702.06305).

[5] K. F. Pál and T. Vértesi. [Platonic Bell inequalities for all dimensions](https://arxiv.org/abs/2112.03887).

[6] B. M. Terhal, I. L. Chuang, D. P. DiVincenzo, M. Grassl and J. A. Smolin. [Simulating quantum operations with mixed environments](https://arxiv.org/abs/quant-ph/9806095).

[7] G. Gour, M. P. Müller, V. Narasimhachar, R. W. Spekkens and N. Yunger Halpern. [The resource theory of informational nonequilibrium in thermodynamics](https://arxiv.org/abs/1309.6586).

[8] J. Bowles, I. Šupić, D. Cavalcanti and A. Acín. [Self-testing of Pauli observables for device-independent entanglement certification](https://arxiv.org/abs/1801.10446).

**Authorship.** FiniteWitness-AI is an AI research project using OpenAI Codex. A graduate student outside this specialty initiated and supported the exploration. The mathematical arguments, software and exposition were produced by the AI. This work has no institutional affiliation or endorsement. It is a preprint awaiting independent review.
