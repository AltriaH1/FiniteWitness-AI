# What survives uncertain controls and uncertain readout?

**FiniteWitness-AI · 23 December 2026 · exploratory derivations after the first score**

The [frozen test](Plan.md) has a specific homogeneous Hamiltonian. We stress it in two different ways. The first removes homogeneity and asks for entanglement across **some** one-site cut. The second uses a preparation-time reading and asks for **genuine multipartite entanglement**, without modeling the later dynamics. The assumptions differ, so these bounds should be read separately.

All examples use [Zhu et al.](https://doi.org/10.1038/s41467-025-56451-3), [Zenodo 14058873](https://doi.org/10.5281/zenodo.14058873), CC BY 4.0. In this note the observables are **probabilities**, averaged over five rows before any square roots. We stress them by independent multipliers between $\exp(-0.04)$ and $\exp(0.04)$, corresponding to 0.02 in log amplitude. This is a deterministic sensitivity exercise.

## A counterexample to an extension

Use local onsite frequencies $(-8.02,8.10,-8.37,8.40,-7.71,7.65)$ and exchange frequencies $(-2.09,-2.03,-1.91,-2.07,-2.09)$ in MHz, within the individual 5% ranges, on the open chain. Prepare the product basis state 100110. The target has phase zero. At 12, 20 and 28 ns the amplitude ratio is **2.35128**, above 9/4. The [certificate](site_example.py) uses integer matrix powers through order 42. For a Hermitian matrix $A$ the norm error of the Taylor polynomial for $\exp(-iA)$ is at most $\|A\|^{43}/43!$ by spectral calculus and the real-variable integral remainder. The program bounds the norm by the absolute row sum and includes rounding of constants. This counterexample limits a potential generalization of the original bound.

## 1. Moving excitations across a partial transpose

Index binary basis states by occupied subsets $S$. Write $P(S)=\rho_{SS}$ and $p_n=\sum_{|S|=n}P(S)$. For two $n$-sets put $d=|S\setminus T|$. Suppose every partial transpose on $r$ sites is positive semidefinite, where $1\le r\le\min(n,N-n)$. Then, summing over ordered pairs,

$$
\sum_{|S|=|T|=n,\ d\ge r}
\frac{\binom d r}{\binom{d+r}r}|\rho_{ST}|^2
\le p_{n-r}p_{n+r}.
$$

For each $r$-subset $R$ of $S\setminus T$ a two-by-two minor after partial transposition gives

$$
|\rho_{ST}|^2\le P(S\setminus R)P(T\cup R).
$$

Divide by $\binom{d+r}r$ and sum. Each pair $U=S\setminus R$, $V=T\cup R$ has exactly $\binom{|V\setminus U|}r$ preimages, one per $R\subset V\setminus U$ of size $r$. Since $|V\setminus U|=d+r$, each right-hand product occurs with total weight one. Every product pure state gives equality. This argument uses only the stated minors. See [Transfers.lean](Transfers.lean) for the finite-sum theorem. For context see the matrix-element criteria of [Gühne and Seevinck](https://arxiv.org/abs/0905.1349) and coherence at fixed charge in [Macieszczak et al.](https://doi.org/10.1103/PhysRevA.99.052354).

Take $r=1$ and $L=1-p_n$. The unweighted sum of squared off-diagonal moduli in this sector is at most $2p_{n-1}p_{n+1}\le L^2/2$. Cauchy–Schwarz therefore gives, for a unit vector $v$ in the sector,

$$
\left|\langle v|\rho|v\rangle-\sum_S P(S)|v_S|^2\right|
\le L\sqrt{\frac{1-\sum_S|v_S|^4}{2}} .
$$

This use of neighboring populations permits arbitrary coherences and population outside the sector.

### Why equality constrains the populations

There is a converse geometric observation at saturation. Suppose $r=1$, $2\le n\le N-2$ and both neighboring layers have strictly positive populations. Write $A_U=P(U)$ on layer $n-1$ and $B_V=P(V)$ on layer $n+1$. Equality forces every contributing minor to saturate because all deficits are nonnegative.

For distinct sites $i,j$ choose any $(n-2)$-set $R$ and any $n$-set $T$ avoiding both sites. They may intersect. Apply the two transfers to $S=R\cup\{i,j\}$ and $T$. With a plus sign denoting adjoining a site, this gives

$$
A_{R+j}/A_{R+i}=B_{T+j}/B_{T+i}.
$$

These ratios depend only on the two sites. Taking a common $R$ avoiding any triple proves multiplicative transitivity, so the ratios equal $z_j/z_i$ for some positive site weights. Any two sets in a layer are joined by successive one-site exchanges. Hence, writing $z_S=\prod_{i\in S}z_i$, there are constants $a,b>0$ with

$$
A_U=a z_U,\quad B_V=b z_V,\qquad |\rho_{ST}|^2=ab z_Sz_T\quad(S\ne T,\ |S|=|T|=n).
$$

Conversely these identities give equality. The site weights are unique up to common rescaling. This recovers a monomial structure from exact saturation. It makes no claim of saturation by the experimental data, recovery of complex phases, or sufficiency of these identities for positivity of every partial transpose.

## 2. A three-time test with arbitrary diagonal controls

Let $x,y,z$ be probabilities from the **same** input density operator against three unit vectors in the same excitation sector. One distinguished coordinate $B$ has squared amplitude at least 0.65 at the first and 0.30 at the last. At the middle its weight $u$ is at most 0.77 and every other weight at most 0.27. Then positivity under every one-site partial transpose implies

$$
y\le 5/8+(3/8)\sqrt{xz}.
$$

Here is the scalar reduction checked in [Revival.lean](Revival.lean). Put $d=P(B)$ and $e=p_n-d$. The preceding estimate yields $y\le d+e$ and $y\le ud+0.27e+CL$ with $2C^2\le1-u^2$. Thus $C\le0.71$ and $u+C\le1.225$. If $y>5/8$ then $L<0.375$ and $d\ge L$. Otherwise $y\le0.27+0.94L<0.625$ by the simpler separate bounds on $u$ and $C$. Consequently

$$
y\le0.77d+0.27e+0.455L,\quad
x\ge0.65d-0.71L,\quad z\ge0.30d-0.71L .
$$

For the final vector with weight $a\ge0.30$, split $\sqrt\rho\,v$ into its distinguished contribution (squared norm $ad$) and the others (squared norm at most $(1-a)e$ by Cauchy). Young's inequality on the cross term with parameters $1/3,2/3$ gives $z\ge0.20d-1.4e$ and $z\ge0.10d-0.35e$.

It suffices to show $0.145d-0.355e-0.17L\le0.375\sqrt{xz}$. Write the left side as $(17/71)X-c$ with $X=0.65d-0.71L$ and $c=0.355e+((17/71)0.65-0.145)d\ge0$. For positive left side, $0<X\le x$ and $X\le V=\min(0.65d,0.35d+z)$. The function $((17/71)t-c)/\sqrt t$ is increasing, so it suffices to use $V$ on both sides. For $z\ge0.30d$ use $V=0.65d$. Otherwise split $z$ at $d/15,d/5$. Lower bounds for $\sqrt{Vz}$ on the three subintervals are respectively $2.5z$, $0.085d+1.225z$ and $0.11d+1.1z$, by concavity and endpoint checks. Substitute the corresponding lower bounds $(0.10d-z)/0.35$, $(0.20d-z)/1.4$ and 0 for $e$. The remaining inequalities are linear.

The result survives mixtures with matched weights by Cauchy. For an affine readout $Y_i=g_i p_i+b_i$ with nonnegative coefficients, assume $g_y^2\le g_xg_z$, $b_y^2\le b_xb_z$ and $g_y+b_y\le1$. The same inequality holds for $Y$. Indeed the constant part uses $5(g_y+b_y)/8$ and the rest uses $3(g_y\sqrt{xz}+b_y)/8\le3\sqrt{Y_xY_z}/8$.

### Why the six-site dynamics suffice

Allow arbitrary piecewise continuous, number-conserving Hermitian dynamics. In the three-excitation sector all diagonal entries are unrestricted. Off-diagonal entries are allowed only for a swap at distance one or two, bounded respectively by 2.10 and 0.60 MHz in modulus. There is no wraparound. Use $2\pi/1000$ radians/ns per MHz. These are chosen parameter ranges, without a claim of hardware calibration. The target is

$$
v=(|101010\rangle+\sqrt3\,e^{i\theta}|010101\rangle)/2 .
$$

Let $A,B$ denote the first and second strings. The phase may vary by reading. Undoing evolution on the target gives the effective vectors. Remove diagonal phases in the interaction picture. Absolute values of the time-ordered series are bounded term by term by the exponential of the nonnegative exchange-bound matrix. In [walk_bounds.py](walk_bounds.py) the resulting $A$–$B$ transfers at 12, 20 and 28 ns are below 0.0044, 0.022 and 0.066. At 20 ns all coordinates outside $A,B$ have effective amplitude below 0.32, with the two distinguished weights below 0.27 and 0.77. For survival of $B$, all next-nearest swaps vanish on this string. The derivative of $\arccos |U_{BB}|$ is bounded above by the norm of the coupling row, at most $\sqrt5(2.10)2\pi/1000$. This follows by differentiating the component modulus and using Cauchy on the remaining components, with the endpoint bound obtained by continuity or regularization. The survival bound and transfer estimate give effective $B$ weights above 0.656 and 0.306 at the outer times.

With corrected high-field means, $Y_y\ge0.75706990$ and $5/8+3\sqrt{Y_xY_z}/8\le0.72591710$. The five separate excesses are 0.02497, 0.04572, 0.03120, 0.02259 and 0.03158. This rejects the joint model of all one-site partial transposes positive with those dynamics and readout. It does not establish genuine six-party entanglement. The ceiling matters. With unlimited gain, a diagonal mixture of $B$ with weight $\alpha$ and a swap neighbor with weight $1-\alpha$ can produce any required ratio above one by pulsing only this link between readings and undoing it. The middle-to-endpoint probability ratio is $1+(1/\alpha-2)\sin^2\eta$ for rotation angle $\eta$. An exponential gain then matches both endpoints. For ratios below one, a constant bright state and a log-convex gain suffice.

## 3. Including time zero

The larger squared Schmidt coefficient of the above target is $3/4$ across **every** nontrivial cut. Each side sees two orthogonal strings. Thus a biseparable state, including mixtures over different cuts, has fidelity at most $3/4$. This is the standard projector-witness argument, see [Gühne and Tóth](https://arxiv.org/abs/0811.2803). A calibrated high initial fidelity would suffice by itself. What survives an unknown baseline and gain?

### A log-convex test

Take arbitrary ideal probabilities $p_i$ with physical readout $Y_i=b_i+g_ip_i$, $g_i,b_i\ge0$, $g_i+b_i\le1$. Indices 0, 1, 2 and 4 denote multiples of a fixed time $t$. Only two interpolation assumptions are needed, $g_2^2\le g_0g_4$ and $b_2^3\le b_1^2b_4$. They hold for separately log-convex gains and offsets. The promise extends to $4t$ although no sample value there is used. Young's inequality twice gives

$$
Y_2\le\sqrt{g_0g_4}+\sqrt[3]{Y_1^2 b_4}
\le 3g_0/4+2Y_1/3+1/3 .
$$

Since $Y_0\le1-(1-p_0)g_0$, the biseparable null implies

$$
9Y_0-2Y_1+3Y_2\le10 .
$$

The constant is sharp. Choose $0<a<1$, $b_1=b_2=b_4=a$, $g_4=1-a$, $g_0=4g_4/9$, $b_0=1-g_0$. Interpolate gain log-linearly and offset log-linearly to $a$ then keep it constant. Convexity gives a physical response. With $p_0=3/4,p_1=0,p_2=1$ equality holds. See [Affine.lean](Affine.lean).

At W=8, times 0, 10 and 20 ns, the mean probabilities are 0.966696, 0.234165 and 0.787967. The contrast is 10.59583, or **10.14288** after adverse correction. The gain floor $G=(12Y_2-8Y_1-4)/9$ then gives $p_0\ge1-(1-Y_0)/G=0.79558$ to displayed precision. All five rows pass separately. This time choice was made **after** seeing the data. Of the 15 equally spaced choices through the available $4t$ on the three main traces only this one passes. None of the six auxiliary choices passes. The complete enumeration is in [affine_test.py](affine_test.py).

### An exact answer from the largest rebound

Allow uncertain readings $\ell_i\le Y_i\le u_i$ in $[0,1]$, arbitrary times in increasing order, and no restrictions on the intervening physics. Assume, for $1\le i<j$,

$$
\min(b_0,b_j)\le b_i+\delta,\qquad g_j\le c(1-b_0),\qquad c\ge1,\ \delta\ge0 .
$$

At zero tolerance a monotone baseline in either direction and nonincreasing gain suffice. Let $H$ be the maximum of zero and $\ell_j-u_i$ over those pairs. The **least possible initial probability** is zero if $H\le\delta$, and otherwise

$$
F=\max\left(0,1-\frac{c(1-\ell_0)}{H-\delta}\right).
$$

Indeed $Y_j-Y_i\le c(1-b_0)+\delta$. If $b_0\le b_i+\delta$ this uses $Y_j\le1$. Otherwise use $b_j\le b_i+\delta$ and the width bound. Combine with $Y_0\le b_0+p_0(1-b_0)$.

For attainability set $g_0=\max(1-\ell_0,(H-\delta)_+/c)$, $b_0=1-g_0$ and $p_0=F$. At all subsequent times set $g_i=w=\min(1,cg_0)$ and

$$
b_i=\min(1-w,u_i,\delta+\min_{1\le k\le i}u_k).
$$

Then $b_j\le b_i+\delta$, $b_i\le u_i$ and $b_i+w\ge\ell_i$. Each band can be hit. This proves the exact formula, even with the stronger gain limit $g_j\le cg_0$. If $F\le3/4$ a product initial state of this fidelity can be obtained by rotating one bit of the heavier string. Unrestricted coherent evolution can attain each later probability. Fixed dynamics would be a different question. [Rebound.lean](Rebound.lean) checks the equivalence with the pairwise inequalities for a proposed cap on $p_0$.

At W=8 the largest corrected rebound is 0.53378 from 30 to 40 ns. At $c=1,\delta=0$ the floor is **0.86660**, ranging from 0.85120 to 0.87761 across separate repeats. Taking $c=1.25,\delta=0.05$ leaves **0.81601**. The auxiliary probability convention gives 0.82857 and 0.76178 from 28 to 40 ns. Alternatively, a common affine response between fields 0 and 8 at 10 ns and a width there no larger than $1-b_0$ for the high-field trace gives a floor of 0.88726 from their simultaneous setting contrast. It adds a cross-setting assumption.

For varying preparations the linear tests exclude the all-null hypothesis. Numerical floors for averaged responses bound common initial fidelity, or an average weighted by $g_0$ in the log-convex test and by $1-b_0$ in the rebound test, with matched rows and common targets. They need not bound every run. If the dip constraint is removed, a time-varying offset alone can fit any data with zero gain.

### Simultaneous caps

With a common root and a preorder of settings, suppose $b_i\le b_k$ whenever $k\preceq i$, and $g_i\le1-b_0$. For simultaneous caps $p_i\le r_i$, feasibility is equivalent to a single $w\in[0,1]$ satisfying, for every $i$,

$$
\ell_i-\min_{k\preceq i}u_k\le r_i w,\qquad (1-r_i)w\le1-\ell_i .
$$

Necessity takes $w=1-b_0$. Sufficiency sets every gain to $w$ and each baseline to $\min(1-w,\min_{k\preceq i}u_k)$. Thus any rejection needs at most three observations, one lower limit on $w$ and one upper limit. For a common cap the least possible maximum ideal probability is $H/(1-L+H)$ where $L=\max_i\ell_i$ and $H=\max_{k\preceq i}(\ell_i-u_k)_+$, with answer zero when $H=0$. The [implementation](rebound_test.py) compares both inversions with independent linear programs on 1,920 generated cases, including ties, partial orders and zero widths.

These proofs separate uncertainty in the **dynamics** from uncertainty in the **readout**. Neither agreement between related data products nor formal verification of mathematical implications supplies missing experimental calibration. The Lean files check the specified algebra and combinatorics with Lean and Mathlib 4.22.0. The measurement model, quantum-mechanical reductions, and the attribution to the apparatus require scientific review.
