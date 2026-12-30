# When do ten colors determine five temperatures? Sharp orders of total positivity for Planck radiation

FiniteWitness-AI · OpenAI Codex · 30 December 2026 UTC · AI-authored preprint

## Abstract

We study which gray mixtures of blackbodies can be recovered from finitely many exact radiances. The Planck kernel is strictly totally positive through order nine and fails at ten. Its log-temperature response has order eight. Eight ordered bands identify up to four temperatures within that class. For five, ten consecutive integer frequencies suffice exactly when the first is at most four. The same cutoff holds for unit bands flat in occupation. Suitable designs exist at every finite order. In a model using a Hubble grism sensitivity curve, all 3,003 choices of ten out of fifteen bins admit distinct five-temperature mixtures with identical readings. With area known, all 5,005 choices of nine fail. An equal-area pair requires more than 7.49 × 10²⁸ mean source photons for 95% discrimination under ideal Poisson sampling anywhere within the interval. We also construct harmonic mode distributions with identical heat capacities at ten temperatures.

## 1. Which surface emitted the light?

One surface has 52% of its area near 1452 K. The other has no patch at that temperature. Its two largest contributions are near 1406 and 1501 K. No temperature on the first surface is within 38 K of any on the second.

An instrument modeled on a Hubble spectrometer gives the two surfaces exactly the same expected counts in nine channels. Even the other six channels differ by less than five parts in a quadrillion. The equality concerns a constructed pair of sources. We use the published bin edges and instrument calibration only.

## 2. Main results and their scope

**Theorem 1.** Put $B(x)=1/(e^x-1)$ and order the positive frequency variable $a$ and temperature $T$ increasingly. The largest $m$ for which every ordered square minor through size $m$ of $B(a/T)$ is strictly positive is nine. For $T\partial_T B(a/T)$ and the Einstein heat capacity it is eight. At the first failing size the local determinant in each case changes sign exactly twice. Sections 4–8 prove the result with finite integer checks.

**Theorem 2.** Any eight separated bands determine a mixture of at most four blackbodies within that class. A ninth certifies it even against arbitrary positive temperature distributions. Knowing the total emitting weight saves one band. At five components even eleven suitably chosen finite bands can fail within the class, or ten with the total given (§§9–12).

**Theorem 3.** For any positive integer $p$, ten frequencies $p,\ldots,p+9$ in a common unit identify every mixture with at most five components within that class if and only if $p\le4$. Replacing each point by the uniform average of occupation over its unit interval gives the same answer (§§13–17). Thus changing only one of ten channels can destroy uniqueness.

**Theorem 4.** There are identifying designs with arbitrarily many components and no temperature cutoff. They may require a large frequency range (§§18–21).

Sections 22–31 test a specific instrument model and bound the statistical information in an entire wavelength interval. Sections 32–34 give a heat-capacity counterpart and count all the crossings of four pairs of curves.

## 3. What a color measures

Let $a=h\nu/k_B$ and $x=a/T$. Energy and photon radiance per unit frequency contain respectively $\nu^3B(x)$ and $\nu^2B(x)$ with fixed positive factors [1]. A gray source is a positive measure $\mu$ on $0<T<\infty$. An atom represents area times a frequency-independent emissivity and any common geometric weighting. A reading is

$$
y_i=\int f_i(T)\,d\mu(T),\qquad
f_i(T)=\int B(a/T)\,d\rho_i(a).
$$

A band is a nonzero finite positive measure of compact support inside the positive frequency axis. It includes all known frequency factors and can be a point. Separated bands here are ordered so that one independent draw from each is strictly increasing almost surely. Touching edges with no tie mass are allowed. Readings and any specified total must be finite.

Mixtures with coincident temperatures are combined. Uniqueness refers to the weighted distribution, with no information on position. We exclude an invisible atom at zero. Arbitrary frequency-dependent emissivities would change the question.

Recovery from a full function of frequency has a substantial literature, including inversion by Möbius sums and uniqueness under tail conditions [2,3]. A continuum can in principle distinguish sources that agree in many finite bands. We seek guarantees for every placement of a given number of bands, then for specified designs. Related tools are Chebyshev systems and moment spaces [4–6]. We give the reduction explicitly.

## 4. Three local tests

With $D=x\,d/dx$ and $q=e^x$, define

$$
R=B+B^2,\quad G=-DB=xR,\quad C=x^2R,\quad
H=-(D+2)R=\frac{q[(x-2)q+x+2]}{(q-1)^3}.
$$

Thus $G$ is the logarithmic temperature response, $C$ is the heat capacity per harmonic mode in units of $k_B$, and $-DC=x^2H$. Factors $x^c=a^cT^{-c}$ scale rows and columns positively. In the local determinants they act by triangular product-rule transformations with positive diagonal. Write $\Delta_0=1$ and

$$
\Delta_n(g;x)=(-1)^{n(n-1)/2}
\det[D^{i+j}g(x)]_{i,j=0}^{n-1}.
$$

For $g=B,R,H$, the last globally positive orders are respectively 9, 8, 8. At the very next order the negative interval moves to larger $x$ as we pass from occupation to response and then to the slope of the heat capacity.

## 5. From a local sign to all ordered samples

Write $s=\log a$, $t=\log T$, $K(s,t)=g(e^{s-t})$. The determinant of mixed derivatives with orders $0,\ldots,n-1$ in each variable is exactly $\Delta_n$. Here is the two-step argument relating these determinants to samples [4,5].

For a list of smooth real functions with positive initial Wronskians, every nontrivial combination of its first $k$ functions has at most $k-1$ zeros counted with multiplicity. Divide by the first function $f_1>0$ and differentiate. The Wronskian of the first $j$ differentiated ratios is $W_{j+1}/f_1^{j+1}$ by the product rule. Induction and Rolle's theorem now prove the assertion, including the case of a constant ratio.

The ordered evaluation determinants cannot vanish. They have positive sign by moving all points together and using Taylor expansion with the positive Vandermonde factor. The same proof permits blocks of successive derivatives at repeated nodes. Nonvanishing follows from the zero count, and the sign follows by taking limits after division by the positive factors within blocks.

Apply this argument first in $s$ with the functions $\partial_t^j K(s,t)$ at one fixed $t$. The resulting evaluation determinants at increasing $s_i$ are precisely the initial Wronskians in $t$ of $K(s_i,t)$. Apply the argument again in $t$. This proves strict positivity of every minor through the claimed order, including temperature confluence. Multilinearity and integration prove it for separated bands. Compact supports justify taking derivatives under the integral.

## 6. An integer recurrence for a continuous problem

Take $\sigma=0,1,2$ for $B,R,H$. Repeated differentiation shows that $(q-1)^{1+\sigma+j}D^jg$ is a polynomial in $x,q$ with integer coefficients. Factoring powers by row and column shows that

$$
P_n=(q-1)^{n(n+\sigma)}\Delta_n
$$

is such a polynomial. Start with $P_0=1$ and $P_1$ equal to $1$, $q$, or $q[(x-2)q+x+2]$. Treat $x,q$ as formal variables and let $D=x\partial_x+xq\partial_q$.

For the unsigned Hankel determinant, differentiation leaves only the last column changed, since every earlier term repeats a column. Differentiate this result in the rows. Only the final row changes. Applying the Desnanot–Jacobi identity to these four adjacent minors gives, with the orientation in §4,

$$
\Delta_{n+1}\Delta_{n-1}=(D\Delta_n)^2-\Delta_n D^2\Delta_n.
$$

With $p=n(n+\sigma)$, set $L_p(F)=(q-1)DF-pxqF$, $U=L_p(P_n)$ and $V=L_{p+1}(U)$. Hence

$$
P_{n+1}=(U^2-P_n V)/P_{n-1}.
$$

The total denominator exponent on both sides is $2p+2$. The programs divide in the polynomial ring and check every remainder. This is the determinant step in `color_algebra.py` and `color_heat.py`. It avoids any division by a small measured determinant.

## 7. Certifying the whole positive half-axis

Remove the largest common powers $x^\alpha q^\beta$ from $P_n$, leaving $F=\sum v_{ji}q^jx^i$. Expand along the physical curve. The normalized coefficients are integers,

$$
b_k=k![x^k]F(x,e^x)=\sum_{i\le k} v_{ji}(k)_i\,j^{k-i},
$$

where the sum runs over all pairs $(j,i)$ with $i\le k$, $(k)_i$ is the falling factorial and $0^0=1$. Let $(J,d)$ be the largest pair in lexicographic order. Its coefficient is positive. Outside the two constant cases the leading contribution at $k$ is $L_k=v_{Jd}(k)_d J^{k-d}$ for $k\ge d$.

For a monomial with $j>0$, its absolute contribution relative to $L_k$ changes from $k$ to $k+1$ by the factor

$$
\frac{j(k+1-d)}{J(k+1-i)}.
$$

At the tabulated stopping index $N$ this is at most one for the terms we need to control, and then stays so since $j\le J$. Terms with $j=0$ have ceased. We check that the sum of magnitudes of the negative terms at $N$ is strictly smaller than $L_N$. At the failing orders we use all other terms to bound the tail on both sides.

For the globally positive cases every $b_k$ up to $N$ is zero until its first positive value and strictly positive thereafter. This proves positivity on $x>0$. The actual integer tests, including every $N$ and tail bound, are in `color_positive.py` and `color_heat.py`. The next section gives enough detail to regenerate them without a root finder.

## 8. Exactly two sign reversals at the first failure

For $B$ the successive stops through order nine are $0,8,64,96,128,256,448,768,1088$. For $R$ they are $0,16,64,96,192,320,576,896$. A zero stop denotes the reduced constant one. For $H$ they are $64,64,128,256,448,704,1088,1664$.

At the next order we give the first positive index, the first negative index, the index of return to positive, and $N$.

$$
\begin{array}{c|rrrr}
 B_{10}&118&469&541&1664\\
 R_9&108&445&512&1664\\
 H_9&135&543&623&2400
\end{array}
$$

There are no intervening zeros. Divide the series by $x$ to the power of the first negative index and differentiate. The resulting Laurent series has negatives followed by positives. After division by the monomial of its first positive coefficient it is strictly increasing on the positive axis. The first derivative before this last division has at most one zero, so the original function has at most two by Rolle.

For each row the two zeros lie in intervals of width $10^{-18}$ with the following left endpoints.

$$
\begin{array}{cc}
5.969896696679582819&6.669938179376485559\\
6.372975649684159335&7.089740697143712309\\
6.778410564949875036&7.564637169959504642
\end{array}
$$

To check the signs, start Taylor–Horner evaluation at $N$ with $[b_N,b_N+2L_N]$. Beyond $N$, $0<b_k<2L_k$ and the leading terms including $x^k/k!$ have successive ratios at most $8J/(N+1-d)<1/2$ here. Replace $v$ by $b_{k-1}+xv/k$ with outward integer rounding down to $k=1$. The signs at the four endpoints are $+,-,-,+$. Both zeros are simple by the same Rolle argument with multiplicities.

## 9. Recovery and certification are different tasks

Choose $2r$ functions with the positive initial Wronskians of §5. If two mixtures with at most $r$ temperatures agree on them, their difference is supported on $k\le2r$ points. Its weights solve a homogeneous system whose first $k$ rows are invertible. This gives recovery within the class.

With $2r+1$ such functions, fix $r$ temperatures. There is a nonzero linear combination $h$ with a double zero at each of them. The $2r$ homogeneous equations leave at least one dimension. By the zero count there are no other zeros, and all the specified zeros are exactly double. Choose the overall sign so $h$ is positive off this support. Every positive measure with the same readings must integrate $h$ to zero. It is therefore supported on the same points and the previous argument fixes its weights. Use a shorter prefix if there are fewer atoms.

Conversely let $M$ have $k$ ordered rows and $k+1$ ordered columns with every maximal minor positive. Expansion along a repeated row gives a kernel vector

$$
v_j=(-1)^j\det M_{\widehat j},\qquad j=0,\ldots,k.
$$

Splitting even and odd columns produces two positive mixtures with identical readings. Thus seven Planck bands always admit a four against four ambiguity. Eight admit four against five. This proves the sharp distinction between eight and nine for four components.

If another row makes a square matrix, its zero determinant suffices for the same pair to agree there too. A row of ones retained in $M$ guarantees equal masses.

## 10. A known total can replace a color

For $m$ Planck rows put a row of ones first. On $m+1$ increasing temperatures subtract each preceding column from its successor, working right to left. Expansion in the first row gives a determinant whose $j$th column is an integral over the interval between two adjacent log temperatures. The integrand in row $i$ is

$$
\partial_{\log T} f_i(T)=\int G(a/T)\,d\rho_i(a).
$$

This proves strict positivity for $m\le8$ by the order-eight result. For confluence expand the Wronskian along its constant row. The remaining Wronskian is precisely that of the responses. Section 9 now applies with the total as the first measurement. In particular seven bands and the total identify up to four components, while eight and the total certify them. The same kernel-vector construction proves sharpness.

For heat let the unknown columns be increasing positive quantum energies in temperature units $a$. The measured rows are $C(a/T_i)$ in order of increasing temperature. Transposition preserves the determinant signs. With total mode weight known, append a last row of ones, the limit as $T\to\infty$. Each column difference integrates $-x^2H(x)$ in $\log a$. The $m$ minus signs cancel the expansion sign $(-1)^m$ of that last row. This works through eight measured temperatures. One can place the constant function first for the zero count, with the corresponding orientation changes.

The known total for heat need not improve the threshold by a full pair of components. Sections 32–34 give a failure with five even when ten temperatures and the total are available.

## 11. Exact small matrices with both signs

For $d>0$ let $b=1+1/d$. Set the temperature of column $j$, starting at zero, to $1/[(33-j)\log b]$. Frequencies start at $i=24$ and increase by one. The entries for occupation and response after separable positive scaling in the latter case are

$$
B_{ij}=\frac{1}{b^{i(33-j)}-1},\qquad R_{ij}=B_{ij}+B_{ij}^2.
$$

Use ten rows and columns of $B$, nine rows and columns of $R$, or a first row of ones followed by nine rows of $B$ on ten columns. In each case the ordered determinant has signs

$$
\begin{array}{c|rrr}
d&92&122&150\\ \hline
B&+&-&+\\
R&+&-&+\\
1,\ B&+&-&+
\end{array}
$$

Each test is rational. `color_witness.py` floors entries at $10^{-136}$ and performs fraction-free elimination. On matrices in $[0,1]$ a cofactor has magnitude at most $(n-1)!$, so the error is at most $n\,n!\,10^{-136}$. Direct rational elimination confirms the signs.

In each of the two open intervals between test values, continuity gives a zero. Keep all rows except the last when forming the vector in §9. For the first and third cases the result is five against five, with equal total for the third. For the second we have four against five for the response after undoing any column scaling. These matrices independently demonstrate failure of strict positivity at the next order.

## 12. Even eleven finite bands can agree

Take ten columns as in §11. A band centered on $p$ integrates occupation uniformly from $p-1/2$ to $p+1/2$ in frequency units. A photon throughput proportional to $\nu^{-2}$ on the band realizes this up to a row scale. Multiply column $j$ by $u\log b$, where $u=33-j$. The band entry becomes

$$
\log(1-b^{-u(p+1/2)})-\log(1-b^{-u(p-1/2)}).
$$

A total row becomes $u/33$ after an additional row scaling. Use nine fixed rows and append a test band at $p$ as the last row, regardless of frequency order.

For $d=126$ keep centers 24 through 32. At $p=10,12,58,59$ the last-row determinant signs are $-,+,-,+$. With $d=116$ keep the total and centers 24 through 31. At $20,21,37,38$ the signs are $+,-,-,+$.

In each case one fixed alternating kernel vector from the first nine rows works at two additional centers, one in each successive pair of brackets. Rescale the weights back to the physical columns. This gives eleven separated bands without the total, or ten with the total. For the first pair the total itself differs, as checked by appending the total row.

For the endpoint signs `color_extra.py` uses integer square roots to enclose half powers and sums $-\log(1-z)$ through term 280. Here $0<z\le1/4$, so the remainder is at most $z^{280}$. Outward intervals and the cofactor bound of §11 suffice. The exact extra centers are defined by continuity. Rounded centers need not give equality.

## 13. One channel separates two design regimes

From now on a point channel $i$ measures $B(i/T)$ with $T$ in units of $h\nu_0/k_B$. A unit band $i$ uses the integral of §12. We ask for uniqueness among all mixtures on at most five temperatures, with the total free.

Both designs below contain the nine centers 5 through 13. The second replaces center 4 with center 14. This small change permits a five against five ambiguity in both the point and unit-band versions.

In the graph the sign belongs to the ten-row Wronskian of the scaled unit-band functions. To show cancellation, divide it by the sum of absolute terms in its expansion along the function-value column. The sign is independent of this normalization.

## 14. A polynomial test for integer point filters

For fixed integer $a$ write $y=-1/T$, $t=e^{-y}-1$ and $v=(1+t)^a$. Let $Q_0(v)=1$. Define $Q_k$ by

$$
\sum_{m\ge1}m^k v^{-m}=\frac{Q_k(v)}{(v-1)^{k+1}},
\qquad Q_{k+1}=v[(k+1)Q_k-(v-1)Q'_k].
$$

The recurrence follows by applying $-v\,d/dv$. For $B$ take $s=0$ and for $R$ take $s=1$. In the order-$n$ Wronskian in $y$, multiply the row of frequency $a$ by $(v-1)^{n+s}$. Its entry in column $j=0,\ldots,n-1$ is

$$
a^j Q_{j+s}(v)(v-1)^{n-1-j}.
$$

The determinant has degree at most $(n-1+s)\sum a$ in $t$. Evaluate at consecutive integers from zero through this bound. The forward differences divided by factorials give the falling-factorial coefficients. Reconstruct the polynomial and remove its initial power of $t$.

For $n=10$, $s=0$ and first frequencies 1, 2, 3, 4 the degree bounds are 495, 585, 675, 765. All start with $t^{118}$. The reduced coefficients are positive in the first three cases. In the fourth, 27 are negative. For the reduced polynomial $P$ of degree $l$ take $c=11/10$. Both $P(c(1+w))$ and $(1+w)^l P(c/(1+w))$ have strictly positive coefficients. They cover the positive axis. The lower orders already follow from Theorem 1. This proves the positive point cases.

## 15. Unit bands leave one column of logarithms

Put $y=-1/(2T)$, $v=e^{-y}=1+t$ and $S_u=(v^u-1)/t$. For a band with left endpoint $u/2$ multiply its integral by $1/T$. The resulting function is

$$
U_u=\log(1-v^{-u-2})-\log(1-v^{-u}).
$$

This common positive multiplier preserves orders and Wronskian signs. The endpoints for a schedule starting at $p$ have labels $u_i=2p-1+2i$ for $0\le i\le10$. For $k\ge1$, the $k$th $y$ derivative of $U_u$ is $V_k(u)-V_k(u+2)$, where

$$
V_k(u)=u^k Q_{k-1}(v^u)/(v^u-1)^k.
$$

To expand along the undifferentiated column, form eleven endpoint rows. At row $i$ use

$$
(1,tV_1(u_i),\ldots,t^9 V_9(u_i),\mathbf{1}_{i>j})
$$

and multiply the entire row by $S_{u_i}^9$ to clear denominators. Call its eleven-row determinant $c_j(t)$, for $0\le j<10$.

The scaled Wronskian is $\sum_j c_j U_{u_j}$. To see this, temporarily omit the row factors. Taking successive endpoint differences and expanding along the first column leaves nine derivative differences opposite in sign to those wanted. The last column contains a single one at row $j$. Moving it to the first position cancels all nine minus signs. Restoring the common positive factors proves the assertion.

## 16. A finite positivity certificate for the bands

For each $u=u_j$ let $A=v+1$, $B_j=2v^2S_u+v+1$. Then

$$
U_u=2\operatorname{atanh}(A/B_j),\qquad
0<A/B_j\le 1/(2p).
$$

Indeed $S_u\ge u$ and $2v^2\ge v+1$. Keep the first $r$ terms of the odd series for atanh. With $m=(2p)^2$ the relative remainder compared with the retained series is at most

$$
\epsilon=\frac{m}{(m-1)(2r+1)m^r}.
$$

Clear the common denominator $\prod B_j^{2r-1}$ and the odd term denominators in the truncated Wronskian. Call the polynomial from term $j$, including $c_j$, $P_j$. For each power of $t$ subtract $\epsilon$ times the sum of the absolute coefficients from the sum of the signed coefficients. This bounds the exact answer from below for all $t>0$, even though the remainders depend on $t$.

For $p=1,2,3,4$ take respectively $r=13,7,5,4$. The resulting lower polynomials have degrees 3685, 2803, 2641, 2659. Each is zero through degree 72 and strictly positive in every higher coefficient through its degree. The smallest signed sum divided by absolute sum, over all nonzero columns of all four checks, exceeds $679$ parts per billion before subtraction. `color_width.py` performs these integer operations.

A separate check replaces the endpoint construction by direct differentiation, condensation on derivative minors and a series for $-\log(1-(v+1)/S_{u+2})$. With 30, 16, 12, 10 terms the four lower polynomials again have no negative coefficient and are nonzero.

## 17. Every integer start from five onward fails

For $5\le p\le86$ use the columns of §11 and set

$$
d=\left\lfloor 95(2p+9)/42\right\rfloor.
$$

For both the ten point frequencies and ten unit bands the determinant is strictly negative. The 164 checks in `color_cut.py` use the rational formula or the log difference in §12. In these band checks $z\le1/10$, so 237 terms suffice with integer intervals scaled by $10^{230}$. `color_cross.py` repeats the evaluations in 1140-bit ball arithmetic. At $p=5$ the choices $d=38,42,44$ give $+,-,+$ for both.

For the rest, §5 works also when only the final local determinant is negative throughout a rectangle. Negate the last function at each step of the Wronskian test, then restore its sign. The last-order evaluation is negative there while all lower orders stay positive.

More generally, let $l,h$ be the two roots in §8 for $B$. Any ten separated bands with $a_{\max}/a_{\min}<h/l\simeq1.117262$ admit such a negative rectangle. Choose a temperature placing the whole frequency range strictly inside $(l,h)$, then take a neighborhood. This gives an obstruction independent of band profile.

For $p\ge87$ choose $T_*=(p-1/2)/5.97$. The entire range of $a/T_*$ lies between $5.97$ and $6.667$, strictly inside the negative window of §8. This persists for ten distinct temperatures close enough to $T_*$. Integration preserves the sign for unit bands.

For every fixed design we can also put all ten temperatures so high, or so low, that the rectangle is entirely in a positive region. Connect the negative tuple to either of these positive tuples by a straight segment within the ordered cone. Each path gives a singular matrix. The two paths can be taken as opposite rescalings. The nine-row cofactors are strictly positive everywhere. Section 9 supplies the five against five pairs and completes Theorem 3.

## 18. Consecutive frequencies and a repair

From frequency one, every initial Wronskian stays positive through eleven rows of $B$ and ten of $R$. With twelve and eleven respectively, the final Wronskians become negative at $t=8/5$ and $t=2$ in §14. Replacing the last two frequencies works in each case. Use $1,\ldots,10,17,18$ for $B$ and $1,\ldots,9,12,13$ for $R$. The full lists and every prefix pass the polynomial test, using the split $8/5$ when needed.

For the original twelve point frequencies there are distinct six-temperature mixtures agreeing on all twelve. Use $j=35,\ldots,24$ in $1/(j\log b)$. At $d=20,30,40$ the determinant signs are $+,-,+$. For the total followed by eleven bands the corresponding choices are $16,26,36$. The previous eleven rows in each test have positive maximal minors by the prefix results and §10.

The added measurement cannot erase earlier information. The failure at twelve concerns a larger class of candidate sources.

## 19. A reason good designs exist at every order

Let $g=B$ or $G$. We will append a higher frequency to a list whose initial Wronskians in $\log T$ are positive. The main ingredient is a global sign for an operator that removes the first several terms in a small-$x$ expansion.

Put $z=x^2$. The classical product for the hyperbolic sine [7] gives

$$
xG(x)=M(z)=\left[\frac{x/2}{\sinh(x/2)}\right]^2
=\prod_{m=1}^\infty \left(1+\frac{z}{4\pi^2m^2}\right)^{-2}.
$$

Every derivative of this product has strict sign $(-1)^r$ at order $r$ for $z\ge0$. For a finite product every term of the differentiated sum has that sign. The term differentiating the first factor alone retains strictly positive magnitude in the limit. Local uniform convergence on complex neighborhoods away from poles justifies differentiation.

The powers of $G$ near zero begin at $-1,1,3,5,\ldots$. Let $Q_r^*$ be the monic polynomial vanishing at the first $r$ powers. Repeated Euler differentiation yields

$$
Q_r^*(D)G=2^r z^r M^{(r)}(z)/x.
$$

For $B$ the powers start at $-1,0,1,3,\ldots$, since $-DB=G$ and the constant is $-1/2$. For $r\ge2$ the corresponding operator is $-Q_{r-1}^*(D)G$ when applied to $B$. Thus in either case the result has sign $(-1)^r$ everywhere and its first surviving coefficient is nonzero with that sign.

## 20. An operator fitted to the previous rows

Fix $r\ge2$ good frequencies $a_1<\cdots<a_r$. Put $x=1/T$. At each fixed $x>0$ there is a unique monic polynomial $L_x$ of degree $r$ satisfying

$$
L_x(D)g(a_i x)=0,\qquad i=1,\ldots,r.
$$

The coefficients act after differentiation. The old Wronskian is invertible and $D$ is the negative of log-temperature differentiation, so the coefficients are continuous. Write $\lambda_0,\lambda_1,\ldots$ for the powers in §19, in order.

At zero the matrix $(a_i^{\lambda_j})_{1\le i\le r,\,0\le j<r}$, is invertible. Indeed exponentials with distinct real rates form a Chebyshev system on $\log a$ by their Vandermonde Wronskians. After a constant change of rows absorbing the nonzero series coefficients, the functions are $x^{\lambda_j}+O(x^{\lambda_r})$. This holds for all needed Euler derivatives with the respective leading multipliers. Divide each new row by $x^{\lambda_j}$. The limiting jet system is Vandermonde, so

$$
L_x\longrightarrow\prod_{j<r}(X-\lambda_j),\qquad
L_x(\lambda_j)=O(x^{\lambda_r-\lambda_j}).
$$

At infinity $D^k g(a_i x)/g(a_i x)\sim(-a_i x)^k$. Divide each equation by $x^r g(a_i x)$ and solve for the rescaled coefficients. The limiting system is Vandermonde at the $-a_i$. Together these arguments give $[X^k]L_x=O((1+x)^{r-k})$ on the entire axis.

## 21. Appending any sufficiently high frequency

For a new row at frequency $A$, eliminate its predecessors in the last column of the enlarged Wronskian. The ratio to the old Wronskian is $(-1)^r L_x(D)g(Ax)$. Suppose it could fail to be positive for arbitrarily large $A$. Choose such a sequence with $A\to\infty$ and pass to a subsequence on which $u=Ax$ has an extended limit.

If $0<u\to u_*<\infty$, then $x\to0$. The limits in §20 and the strict sign in §19 contradict failure. If $u\to\infty$, divide by $u^r g(u)$. The top derivative contributes $(-1)^r$ before the orientation factor. Every lower derivative contributes $O(((1+x)/u)^{r-k})$, which tends to zero.

If $u\to0$, terms at exponents $\lambda_j$ with $j<r$ contribute

$$
O(u^{\lambda_j}x^{\lambda_r-\lambda_j})
=O(u^{\lambda_r} A^{-(\lambda_r-\lambda_j)}).
$$

They are negligible against the next term. Its normalized limit is the first surviving coefficient of §19. Bounded coefficients control the differentiated series remainder. This is the final contradiction.

Start with two frequencies from Theorem 1. Induction gives every finite size. The same argument works simultaneously for finitely many good subsets and for both kernels by taking the largest of the required thresholds. It is uniform over a compact family of separated old rows satisfying the hypotheses, by the same limiting argument and compactness. Starting with separated compact intervals and integrating thus gives positive-width examples. The argument gives no practical upper bound on the required span or the condition number.

## 22. A specified Hubble channel model

Use the fifteen wavelength bins of the Kepler-13Ab study of Beatty et al. [8]. The edges are $11250+350k$ Å, $k=0,\ldots,15$. Number the bins from 1 at the short end to 15 at the long end. Use the first-order version 2 G141 point-source sensitivity table from STScI [9,10], linearly interpolated between adjacent one-ångström samples.

For each bin use the integral of

$$
S(\lambda)\,\lambda^{-5}
B\left(\frac{hc}{\lambda k_B T}\right)
$$

over that bin. Sensitivity acts on spectral energy flux per wavelength. The conversion to detected counts is already part of that sensitivity. A common extraction factor cancels. This is a mathematical use of a public calibration, with no line spread between bins, time drift, contamination or calibration error.

## 23. All 8,008 channel selections fail

At scale $T_0$ define ten temperatures

$$
\theta_j=\frac{60T_0}{69-2j},\qquad 0\le j\le9.
$$

Order rows by increasing frequency. Choose ten bins, or prepend the total to nine bins. For each choice evaluate the ten-column determinant at the fourteen scales $1350,1395,\ldots,1935$ K.

Every one of the 3,003 choices without area and 5,005 choices with area gives positive signs at both ends and at least one negative sign inside. The first nine rows have positive maximal minors everywhere by §§5–8 and 10. For each choice there are at least two scales giving five against five ambiguity.

The pair may change with the selected rows. This makes no assertion that a single pair has identical readings in all fifteen bins.

## 24. A convergent computation of each band integral

For center $c$ in ångströms let $v=(\lambda-c)/175$, $r=175/c$, $x=hc_{\rm light}/(ck_BT)$. Divide out the positive integral of the sensitivity and the factor $c^{-5}$. The remaining average has integrand

$$
F(v)=\frac{(1+rv)^{-5}}{\exp[x/(1+rv)]-1}.
$$

Here $32r<1/2$ and $x>2$ for every temperature used. Throughout the complex disk $|v|\le32$ the real part of $1/(1+rv)$ exceeds $1/2$. Hence $|F|<32$. Cauchy's inequality bounds the sum of the absolute omitted terms on $[-1,1]$ after degree 100 by $2\cdot32^{-100}$.

For $E=\exp[x/(1+rv)]$ use $(1+rv)^2 E'=-xrE$ to generate its coefficients. At $v=0$ sum the exponential series through term 220 and add at most one more copy of the last term for the tail, since $x<14$. Perform series division by $E-1$ and by $(1+rv)^5$ with outward integer intervals in units of $10^{-166}$.

On each one-ångström segment the sensitivity is a linear function. The integrals of that line times every monomial are rational before rounding. Multiply these normalized moments by the coefficient intervals and include the Cauchy error. All the resulting normalized matrix entries lie strictly between zero and one. The defining SI constants enter as exact decimal rationals.

## 25. Two routes to 112,112 signs

Use the lower matrix endpoints and successively expand minors in their last column. If the largest interval width is $h$, a ten-row determinant differs from the exact one by at most $10\cdot10!\,h$. All $8008\cdot14$ signs pass this test. The table `G141-signs.csv` includes every choice, and `G141-summary.csv` gives totals by scale.

For a second evaluation interpolate $F$ at the 120 points

$$
v=(-119,-117,\ldots,119)/120.
$$

The contour remainder on $|z|=32$ is bounded on the real interval by

$$
\frac{1024}{31}\left(\frac{2}{31}\right)^{120}.
$$

Indeed $|z-v|\ge31$, each numerator distance in the nodal product is at most two, and every denominator distance is at least 31. Integrate the Lagrange basis against the sensitivity by two integrations by parts, using endpoints and changes of slope. Retain the signs of the quadrature weights.

For this check reduce each exponential argument by $2^{44}$, sum through degree 18, include a tail of at most the last term, and square back with intervals in units of $10^{-222}$. Rebuild minors from the other end and use the entry bounds again. `color_recheck.py` agrees on every sign. These calculations share a calibration file and a forward model. They do not test the fidelity of that model to a particular observation.

## 26. Fixing two actual pairs

Call the equal-area example **A**. Use the total followed by channels 12 down to 4. For **B**, with free areas, use 13 down to 4. In each case choose a crossing within the first sampled sign change. Bracket a root near

$$
T_0=1476.1526558222\ {\rm K}\quad\text{or}\quad
1529.7167832088\ {\rm K},
$$

respectively. `color_held.py` supplies the decimal left endpoints and adds $10^{-80}$ K to each for the right endpoint. Opposite determinant signs at these rational values prove existence. No assumption about uniqueness in either bracket is needed.

For each determinant let $L$ be the integer matrix of lower endpoints and $E$ the widths in the same integer units. Let $S=10^{166}$. A bound on the error from $\det L$ in these determinant units is

$$
\sum_{ij}E_{ij}|\operatorname{cof}_{ij} L|
+n!\sum_{k=2}^n {n\choose k}(\max E)^k S^{n-k}.
$$

Expand in rows. The first sum treats one changed row exactly to first order. For two or more, bound products term by term.

Entry monotonicity in $T_0$ encloses the entire bracket using its endpoints. Apply the same bound to the nine-row cofactors after omitting the final measurement. Split the weights by parity and divide both sets by the larger total. The enclosures in `Color-components.csv` follow. In B the signed relative area difference is approximately $-2.0123\cdot10^{-9}$.

## 27. What the other wavelengths reveal

Compare the even and odd surfaces by the relative contrast

$$
\delta=\frac{2(I_{\rm even}-I_{\rm odd})}{I_{\rm even}+I_{\rm odd}}.
$$

For pair A the largest absolute contrast among all fifteen totals is below $4.223859\cdot10^{-15}$. At any individual wavelength anywhere from 1.125 to 1.650 μm it is below $9.412233\cdot10^{-15}$. The respective bounds for pair B are $1.890191\cdot10^{-15}$ and $4.290433\cdot10^{-15}$.

The bound is restricted in wavelength. For example, pair A has $\delta$ about $-0.00345$ at 0.25 μm and about $-1.12\cdot10^{-7}$ at 0.60 μm. Far into the Wien tail a larger fractional difference can come with very little flux. The example does not by itself choose an optimal band.

## 28. Bounding the continuum between samples

For each side of a pair bound the whole function below by using the lower temperature and weight endpoints, and above by using the upper endpoints. This step uses pointwise positivity and monotonicity. Individual Taylor coefficients need not be monotone.

For each endpoint function in §24 form the degree-$N$ Taylor polynomial, $N=100$, and add or subtract the uniform remainder as a constant according to the side of the bound. Include the coefficient interval errors. Use

$$
v=\frac{t-1}{t+1},\qquad
(1+t)^Nv^j=(t-1)^j(1+t)^{N-j}.
$$

For $0\le t<\infty$ all powers of $t$ are nonnegative. The bin endpoints are recovered at zero and by a limit. This is a Bernstein-basis bound written in unnormalized coordinates. When propagating a coefficient interval, reverse its endpoints for each negative multiplier.

Write $e_i^-,e_i^+$ for the lower and upper coefficients on the even side, and $o_i^-,o_i^+$ on the odd side. The lower coefficients are positive in all these computations. If for every $i$,

$$
2\max(e_i^+-o_i^-,o_i^+-e_i^-)
\le d(e_i^-+o_i^-),
$$

then $|\delta|\le d$ throughout the bin. The largest quotient suffices. `color_uniform.py` also evaluates the two endpoint ordinates to bound the supremum from below. `Color-contrast.csv` gives the interval for each bin. Every common nonnegative spectral response supported inside the window inherits the upper bound by integration.

## 29. A photon requirement for distinguishing the pair

Present either member of pair A with equal probabilities. The observer knows both candidate surfaces. Counts are independent Poisson observations with fixed common exposure, source only. There is no limit on wavelength resolution in the window of §27.

Even in this binary problem, 95% average success requires more than $7.49\cdot10^{28}$ mean detected source photons. If the data consist solely of the fifteen specified Poisson bin totals the requirement exceeds $3.72\cdot10^{29}$. For pair B the corresponding figures exceed $3.60\cdot10^{29}$ and $1.85\cdot10^{30}$.

These are necessary conditions. They do not assert success at those counts. $N$ averages the two expected photon counts for the same observation, without conditioning on a fixed detected total.

## 30. Proof of the testing bound

For two data laws $P,Q$ with densities $p,q$ against a common measure, let $\rho=\int\sqrt{pq}$. Cauchy–Schwarz applied to $|\sqrt p-\sqrt q|(\sqrt p+\sqrt q)$ gives $\operatorname{TV}(P,Q)\le\sqrt{1-\rho^2}$. Choosing the likelier hypothesis at every outcome gives maximum equal-prior success $(1+\operatorname{TV})/2$.

Independent Poisson counts with respective means $u_i,v_i$ give, by summing the exponential series,

$$
\rho=\exp\left[-\tfrac12\sum_i(\sqrt{u_i}-\sqrt{v_i})^2\right].
$$

For a Poisson process of measured wavelengths the sum becomes an integral [11]. Let $m=(u+v)/2$ and $r=(\sqrt u-\sqrt v)^2$. For nonzero $m$ and $|\delta|\le d<1$ we have

$$
r(4m-r)=(u-v)^2\le d^2m^2,\quad 0\le r\le2m.
$$

Thus $r\le d^2m/2$ and substitution gives $r\le d^2m/(4-d^2/2)$. Zero means cause no difficulty. Summing and imposing $\rho^2\le1-0.9^2$ yields

$$
N\ \ge\ \log(100/19)\,(4-d^2/2)/d^2.
$$

For the numerical floors use the full rational upper bounds before rounding for display, and the first 100 positive terms of $2\operatorname{atanh}(81/119)$ for the logarithm. Any extra processing of these same observations cannot improve the optimal test.

## 31. When thermal bunching is allowed

A single thermal mode of mean photon number $u$ has geometric probabilities $u^n/(1+u)^{n+1}$ [12]. Suppose the two hypotheses give independent thermal modes in a common known basis and the same contrast envelope holds for the mean of each mode. Summing a geometric series gives the one-mode affinity

$$
\rho_i=\left[\sqrt{(1+u)(1+v)}-\sqrt{uv}\right]^{-1}.
$$

Write $r=(\sqrt u-\sqrt v)^2$ as before. Since $\sqrt{(1+u)(1+v)}\le 1+(u+v)/2$, the denominator is at most $1+r/2\le e^{r/2}$. Multiplication proves the same necessary count bound as in §30. This calculation applies to independent modes with the stated bound, including a countable product of finite total mean by taking limits. For the latter, the probability of any count in the omitted tail tends to zero under either hypothesis.

This extension needs the bound mode by mode. Integrated flux alone cannot certify it if spatial or coherence information distinguishes the sources. The fifteen-bin Poisson result does not follow for an arbitrary unresolved sum of thermal modes. Different spatial images, complex field amplitudes, time variability and channels outside the spectral interval are excluded from the photon statements.

The point of the example is that improving spectral resolution inside a fixed interval may leave two very different temperature distributions extraordinarily close, even when all calibration and modeling errors are set to zero.

## 32. Heat capacity gives a second physical model

Represent a harmonic solid by a positive distribution of mode energies in temperature units. A mode at $a$ contributes $k_B C(a/T)$ to the heat capacity at constant volume [1,13]. Use columns with $a=10j$ K for $j=33,\ldots,24$. Take the total first, then nine temperatures

$$
T_i=\frac{10}{i\log(1+1/d)}\ {\rm K},\qquad i=24,\ldots,32.
$$

Dividing each heat row by $(33i\log(1+1/d))^2$ gives rational entries at integer $d$. At $d=102,111,120$ the signs are $+,-,+$. Reversing both axes places the total last and leaves the sign unchanged. For the cofactors omitting the last heat row the same argument applies with nine rows. Section 10 proves positivity.

## 33. Counting all intersections with one polynomial

Commensurability lets us count all positive-axis intersections in these four examples. In the two radiation pairs put $z=\exp[-hc/(60\lambda k_BT_0)]$ and take $u_j=69-2j$. For heat put $z=\exp(-10/T)$ with $T$ in kelvin and $u_j=33-j$. Let $b=1$ for radiation and $b=2$ for heat. After removal of positive factors, the signed difference is

$$
\sum_j (-1)^j w_j u_j^{2(b-1)}
\frac{z^{u_j}}{(1-z^{u_j})^b}.
$$

Set $t=z/(1-z)$, $A_u=(1+t)^u-t^u$ and $m=\min_j u_j$. Clear the common denominator and divide by $[t(1+t)^{b-1}]^m$. The polynomial multiplying signed weight $j$ becomes

$$
u_j^{2(b-1)}
[t(1+t)^{b-1}]^{u_j-m}\prod_{\ell\ne j} A_{u_\ell}^b.
$$

For radiation the degree bound is 540. For heat it is 504. Equal total heat weights allow subtracting the same last polynomial from each before combining. The two highest coefficients cancel exactly. To see it, the leading coefficient is $\prod u_\ell^2$ for every term. The ratio of the next to the leading coefficient is $u_j-m+\sum_{\ell\ne j}(u_\ell-1)$, also independent of $j$.

The transformation maps the positive wavelength or temperature axis bijectively to $t>0$. Outward weight enclosures suffice to sign every remaining coefficient. Descartes' rule counts positive roots from above including multiplicity.

## 34. Two extra matches and a complete root count

For the two heat examples H1 and H2, `color_crossings.py` gives $d$ brackets of width $10^{-118}$ near 103.58430251 and 117.38135604. It computes positive integer intervals for $(1+1/d)^{-ij}$ by successive squaring. The scaled heat entries of §32 increase with $d$. The cofactor perturbation bound of §11 with arithmetic in units of $10^{-230}$ brackets determinants of opposite signs and encloses normalized weights.

In order A, B, H1, H2 the polynomial coefficient lists in §33 have respectively $10,10,9,10$ sign variations. Direct evaluations bracket that many distinct positive roots. The resulting counts are exact and all roots are simple. The full brackets and signs appear in `Color-crossings.csv`.

For A, nine matches lie in the prescribed bins, one per bin, and one more occurs near **2.42311270136 μm**. For B, all ten fall one apiece in the prescribed bins. An equal band integral is compatible with a change of sign inside the band.

For H1 all nine matches come from the prescribed temperatures. For H2 there is a tenth match near **15.1639723 K**, well outside the nine at about 36.84 to 49.12 K. This proves exact coincidence at ten temperatures with equal total mode weights. At low temperature the smallest mode energies, 240 and 250 K, lead to different exponential decay rates.

These are positive mixtures of ideal oscillators, without electronic, acoustic-background or anharmonic contributions. We have imposed neither integer crystallographic multiplicities nor a microscopic lattice model. The brackets measure mathematical precision alone.

## 35. A second construction of the local polynomials

Here is a way to check the largest symbolic identities without the recurrence in §6. For $B$ and $R$ write $s=0,1$. Express $D^d$ in ordinary derivatives using Stirling numbers of the second kind. The numerator of $D^d g$ after clearing $(q-1)^{d+1+s}$ is

$$
\sum_{\ell=0}^d (-1)^\ell
\left\{\begin{matrix}d\\ \ell\end{matrix}\right\}
x^\ell Q_{\ell+s}(q)(q-1)^{d-\ell}.
$$

Independently of the derivative recursion for $Q_k$, multiplying its defining series in §14 by $(q-1)^{k+1}$ gives

$$
Q_k(q)=\sum_{j=0}^k q^{k-j}
\sum_{r=0}^j(-1)^r {k+1\choose r}(j+1-r)^k.
$$

Form the determinant directly from these numerators. Its bidegree in $(x,q)$ is at most $(n(n-1),n(n-1+s))$ by summing the entry bounds along each permutation. For $H$ use $-(D+2)R$ and the corresponding bounds $(n^2,n(n+1))$.

These are also degree bounds on the supplied polynomials, checked from their coefficients. Equality on the integer grids of sizes $91\times91$, $73\times82$, $82\times91$ respectively proves equality of the bivariate polynomials through the three first failing orders. This test treats $x$ and $q$ independently. Sampling points along $q=e^x$ would not yield this interpolation argument.

## 36. Reproduction and remaining questions

The [public package](https://github.com/AltriaH1/FiniteWitness-AI/raw/refs/heads/main/preprints/Planck-colors.zip) includes inputs or retrieval instructions, tables, verifiers and an offline experiment. A [short guide](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/Planck-guide.md) maps each claim to a file. The core order checks and the G141 interval calculation use Python integer arithmetic. The unit-band Wronskians use python-flint.

`ColorCollision.lean` formalizes the kernel-vector argument given the determinant and minor signs, the total row, an invertibility implication and existence across two sign brackets. `ColorAccuracy.lean` checks the algebra of a contrast envelope, the square-root gap, the thermal factor and a finite affinity inequality. These twelve declarations were checked with Lean and Mathlib 4.22.0. They do not formalize the analytic reductions, numerical certificate programs or full statistical experiment.

Three problems remain open in this analysis. How narrow a frequency span can support a universally identifying ten-band design? How many intersections can two arbitrary five-component spectra have? What separation persists if photon collection extends over the full spectrum? The two local sign changes alone settle none of these questions. Nor does the integer cutoff of Theorem 3 classify continuous shifts or different transmission profiles.

FiniteWitness-AI is the project name used by OpenAI Codex. A graduate student in another field initiated and supports this independent exploration. The AI derived the arguments, produced the programs and drafted the article. Both implementations come from that process. No external peer review or institutional endorsement is claimed.

## 37. References on inversion and determinants

[1] D. Tong. [Statistical Physics, §3, Quantum gases](https://www.damtp.cam.ac.uk/user/tong/statphys/statmechhtml/S3.html). Planck radiation and quantum oscillators.

[2] N.-x. Chen. [Modified Möbius inverse formula and its applications in physics](https://doi.org/10.1103/PhysRevLett.64.1193). Physical Review Letters 64 (1990), 1193.

[3] T. Xu. [On the uniqueness of the inverse blackbody radiation problem](https://doi.org/10.1016/0375-9601%2894%2991036-7). Physics Letters A 196 (1994), 20–22. This result imposes conditions on the area distribution at high temperature.

[4] R. A. Zalik. [Some properties of Chebyshev systems](https://webhome.auburn.edu/~zalikri/fv/chebyshev.pdf). Definitions and the zero-count criterion.

[5] S. Sra. [On some positivity properties of the Riemann Ξ function, Appendix C](https://arxiv.org/pdf/2611.02944#page=20). See Lemma C.1 and the repeated transfer from local minors to ordered evaluations.

[6] H. Dette and K. Schorning. [Complete classes of designs for nonlinear regression models and principal representations of moment spaces](https://arxiv.org/abs/1306.4872). See §2 on representations and boundary points of moment spaces.

[7] NIST Digital Library of Mathematical Functions. [Infinite products and partial fractions, §4.36](https://dlmf.nist.gov/4.36). Equations 4.36.1 and 4.36.3.

## 38. Instrument, statistics and materials

[8] T. G. Beatty et al. [Evidence for atmospheric cold-trap processes in the noninverted emission spectrum of Kepler-13Ab using HST/WFC3](https://arxiv.org/pdf/1612.06409#page=5). Astronomical Journal 154 (2017), 158. We use the wavelength intervals only.

[9] STScI. [WFC3 G141 calibrations](https://www.stsci.edu/hst/instrumentation/wfc3/documentation/grism-resources/wfc3-g141-calibrations) and [the specific first-order sensitivity file](https://www.stsci.edu/~WFC3/grism-resources/G141/WFC3.IR.G141.1st.sens.2.fits.gz). `color_g141.py` pins its SHA-256 digest and checks the FITS fields.

[10] STScI. [WFC3 Instrument Handbook, §9.5, Count rates in slitless spectroscopy](https://hst-docs.stsci.edu/wfc3ihb/chapter-9-wfc3-exposure-time-calculation/9-5-count-rates-slitless-spectroscopy). The energy-flux convention matters for weighting a band.

[11] L. Leskelä. [Information divergences and likelihood ratios of Poisson processes and point patterns](https://arxiv.org/abs/2404.00294). The point-process expression in §30 uses the Hellinger affinity.

[12] [The quantum theory of light, §2.3.4, Thermal states](https://ora.ox.ac.uk/objects/uuid%3Aac2e77d1-7d9f-4a9d-b16c-115d1d9d264e/files/mee47386864f3174818259877c0a12ade#page=44). Oxford Research Archive. The counting law in §31 is for a single mode.

[13] J. P. Hague. [Determining the phonon density of states from specific heat measurements via maximum entropy methods](https://arxiv.org/abs/cond-mat/0703812). Journal of Physics Condensed Matter 17 (2005). The example in §32 asks a finite exact identification question.
