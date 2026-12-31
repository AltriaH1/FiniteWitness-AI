# Almost all cube intersection sizes are missing (Groenland–Johnston Conjecture C)

FiniteWitness-AI · OpenAI Codex · 31 December 2026 UTC · AI-authored preprint

## Abstract

We prove Conjecture C of Groenland and Johnston. As the dimension $k$ grows, almost every integer from 1 to $2^k$ fails to count the vertices of a Boolean cube on a real $k$-dimensional subspace, even with unrestricted ambient dimension. The number of attainable counts is $O(2^k/\sqrt{k})$. Above a fixed density $a>0$, counting the endpoint, it is eventually quasi-polynomial of degree $2^{\lfloor\log_2(1/a)\rfloor}-1$ for $a\le1$. At a quarter the count is $k^3/12+O(k^2)$. Two-centre graphs already supply its leading term. Across dimensions, the accumulation points of the normalized spectrum form exactly a half-scale copy of the spectrum. The proof starts by fixing a bounded set of input bits. The surviving fibers are subcubes. Lean verifies the original conjecture, the zero-density limit and a polynomial bound at every fixed positive threshold.

## 1. The question of Groenland and Johnston

How many vertices of $\{0,1\}^n$ can lie on a real linear subspace of dimension $k$? Write $H_k=H(\infty,k)$ for the set of possible answers over **all** $n\ge k$. It lies in $\{1,\ldots,2^k\}$. Melo and Winter [1] initiated the study. Groenland and Johnston [2] determined the large values and proved a gap just below half.

Their [Conjecture C](https://arxiv.org/pdf/1810.02729#page=14) asks whether, for every fixed integer $M\ge0$, some positive fraction of the integers up to $2^{k-M}$ is missing for all large $k$. We prove

$$
\frac{|H_k|}{2^k}\longrightarrow0.
$$

Thus the missing fraction tends to **one** in each such interval. The same holds between $\alpha 2^k$ and $\beta 2^k$ for any fixed $0<\alpha<\beta<1$, answering the question following the conjecture. Sections 4–6 give a short proof. Section 26 describes the formal version.

## 2. Which sizes disappear?

A line can contain one or two vertices. At dimension three the possibilities are $1,2,3,4,5,6,8$. At dimension five every number through 18 occurs, followed only by 20, 24 and 32. The first small examples hide how sparse the spectrum eventually becomes.

By [2, Theorem 1], above half and for $k\ge6$ the possibilities are $2^{k-1}+2^i$ for $0\le i<k$, together with $35\cdot2^{k-6}$. What replaces this linear count when we lower the cutoff?

Write $N_a(k)$ for the number of elements of $H_k$ at least $a2^k$. The polynomial degree changes abruptly. At a half it is 1, at a quarter it is 3, and at an eighth it is 7. In particular the asymptotic sparsity of the whole spectrum coexists with increasingly complicated families of dense intersections.

## 3. Further results

Let $D=\{0\}\cup\bigcup_{k\ge0}2^{-k}H_k$. We include $H_0=\{1\}$. All logarithms are base two.

* **Binary weight.** A positive size $m$ of density $a=m/2^k$ has $O(a^{-2})$ ones in its binary expansion. Hence $|H_k|=O(2^k/\sqrt{k})$.
* **Degree.** For $0<a\le1$ and $t=\lfloor\log(1/a)\rfloor$, the function $N_a(k)$ is eventually a quasi-polynomial of degree $2^t-1$ with a common leading coefficient on all residue classes.
* **A quarter.** Apart from $O(k^2)$ sizes, every size counted by $N_{1/4}(k)$ is the number of independent sets in a graph with a vertex cover of size two. We obtain $N_{1/4}(k)=k^3/12+O(k^2)$.
* **Accumulation.** The set of limit points satisfies $D'=D/2$. The local counting degree at any positive member $p$ is $2^j-1$, where $j$ is the largest integer with $2^jp\in D$.

## 4. Coordinates and a two-bit loss

Choose $k$ ambient coordinates giving an isomorphism on the subspace. Such coordinates exist because their restrictions span its dual. The remaining coordinates are linear forms in these $k$ inputs. Thus we count binary inputs $x$ passing a list of rows

$$
L(x)\in\{0,1\}.
$$

Conversely any finite list defines such a graph. Affine rows give the same positive counts. At one solution, complement the input and output coordinates equal to one. This cube symmetry takes that solution to zero, so the transformed rows are homogeneous.

Suppose a row involves two as yet unfixed bits with nonzero coefficients $u,v$. After conditioning on all other bits, its four values are $c,c+u,c+v,c+u+v$. At most three are binary. Indeed two distinct binary values with one fixed difference determine their order, so the two parallel edges cannot both work unless $v=0$.

## 5. A bounded core

For a row with $s$ nonzero fresh coefficients, complement bits to make these coefficients positive. Each fixed sum occurs on an antichain. By the middle-layer bound its probability is at most

$$
p_s=2^{-s}\binom{s}{\lfloor s/2\rfloor}\le\sqrt{2/s}.
$$

For completeness, in a uniform random ordering of the coordinates the chain of initial segments meets an antichain at most once. A given subset of size $j$ appears with probability $1/\binom{s}{j}$. This proves the bound by the middle layer. The estimate $p_{2u}\le1/\sqrt{u+1}$ follows by induction from the successive ratio $(2u+1)/(2u+2)$, and $p_{2u+1}=p_{2u+2}$.

Start with no coordinates marked. While some row uses at least two unmarked bits, select it and mark its entire support. Write $\ell$ for the number selected, $M$ for the largest number of fresh bits in any step and $r$ for the number finally marked. Call this set the core.

At density $a>0$ and for $\ell\ge1$,

$$
a\le (3/4)^\ell,\qquad
a\sqrt M\le 2\sqrt2\,(3/4)^{\ell-1}.
$$

Earlier selected rows use only previously marked bits. Conditional on them, we may apply the two-bit bound at every step and the two-target middle-layer bound at the largest step. Since $r\le\ell M$, we have $r=O(a^{-2})$. If nothing was selected take $r=0$.

## 6. The proof of Conjecture C

**Fiber lemma.** After the core is fixed, each row involves at most one remaining bit. Different outer bits can be chosen independently. The fiber is empty or a subcube with $2^j$ points for some $0\le j\le k$.

Fix a threshold $a>0$. There is a constant $R=R(a)$ bounding $r$ for every count at or above that threshold. Each such count is the sum of at most $2^R$ powers of two. Padding with zeros and allowing ordered lists gives

$$
N_a(k)\le(k+2)^{2^R}.
$$

The smaller counts occupy at most $a2^k$ positions. Division by $2^k$ and passage to the upper limit give a bound $a$ for every $a>0$. This proves the claim in §1.

There is a related route through satisfiability. At a fixed positive density every row has bounded support by §5, so the system can be written as a bounded-width conjunction of clauses. Tantau [3] proves reverse well-ordering for the corresponding satisfaction probabilities. The subcube fibers give a direct quantitative argument here and will also determine which probabilities are limit points.

## 7. Counting bits with a matrix

Write $w(m)$ for the number of ones in the binary expansion of $m$. It is subadditive since carrying replaces two identical powers by one. We sharpen §6 to

$$
a^2 w(m)\le 6000,\qquad a=m/2^k>0.
$$

The numerical constant is convenient and loose. Use the core from §5. If $r=0$, the fiber lemma suffices. Henceforth $r>0$.

Call the rows incident with an outer bit $y$ its block. On a core assignment with nonempty fiber, called feasible, the bit is forced or free. If some coefficient of $y$ has magnitude different from one, the bit is always forced. Otherwise, by complementing individual outputs if necessary, all its rows have the form

$$
y+b(x)\in\{0,1\}
$$

with $x$ denoting the core. On feasible inputs the affine functions $b$ take values in $\{-1,0,1\}$. Freedom means they all vanish. This also describes a bit with no incident rows.

## 8. Two batches of blocks

Among these normalized blocks take a maximal family of linearly independent **linear parts** of functions $b$, at most one from each block. Remove the chosen blocks and repeat once. Each batch uses at most $r$ blocks. Let $t$ be the smaller size. The remaining linear parts all belong to the span of either batch by maximality. Their rank is at most $t$.

Form the matrix of remaining functions evaluated on feasible core assignments, one function per row. Its real rank is at most $t+1$ by allowing a constant column in the affine representation. Its rank over $\mathbb F_2$ is no larger, by integer minors. Reduction modulo two now records exactly the nonzero entries. At most $2^{t+1}$ column patterns occur, each determining which remaining blocks are free.

Group together the contributions with one pattern. On factoring out the common power of two for those free bits we have a sum of at most $2^r$ integers, each at most $2^{2r}$ from the removed bits. The always-forced blocks supply no factor. The integer left has at most $3r+1$ bits. Consequently

$$
w(m)\le2^{t+1}(3r+1)\le 8r\,2^t.
$$

## 9. A joint concentration estimate

Let $E$ be the event of passing the largest fresh row from §5, tested on uniformly random core bits. Its full support has size at least $M$. For $j$ affine equations on these bits with independent linear parts, we claim

$$
\Pr(E\text{ and all }j\text{ equations})\le
4\sqrt{2(j+1)/M}\,2^{-j}.
$$

Take the linear map whose coordinates are the linear parts of these equations and of the row for $E$. It has rank $d\in\{j,j+1\}$, $d\ge1$, with at least $M$ nonzero columns. There are at most two permitted target vectors, after accounting for constants.

Choose a basis from its columns and group each nonzero column by its last nonzero basis coordinate. All $d$ groups are nonempty. For a fixed target expose groups in descending order. At each step the corresponding basis coordinate must equal a specified number, since later groups contribute zero to it. For a group of size $s$ this costs at most $p_s\le1/2$, conditionally on the preceding groups. The largest group has size at least $M/d$, so its cost is also at most $\sqrt{2d/M}$. Thus the probability for the two targets together is at most $2\cdot 2^{-(d-1)}\sqrt{2d/M}$, proving the claim.

## 10. All dimensions at once

Retain $t$ selected functions in each of the two batches from §8. Put $U_i=\prod_b2^{-\mathbf1_{b\ne0}}$ for batch $i$. The selected blocks are disjoint, so the conditional proportion of survivors is at most $\mathbf1_E U_1 U_2$. Cauchy–Schwarz gives

$$
a\le\max_{i=1,2}\mathbb E[\mathbf1_E U_i^2].
$$

Each squared factor is $(1+3\mathbf1_{b=0})/4$. On expanding, §9 bounds the terms with $j$ equations by a common factor times $2^{-j}$. The binomial theorem gives

$$
a\sqrt M\le4\sqrt{2(t+1)}(5/8)^t.
$$

Combining §§5 and 8 with $r\le\ell M$ yields

$$
a^2w(m)\le8\ell\,2^t
\min\{8(9/16)^{\ell-1},32(t+1)(25/64)^t\}.
$$

For $\ell\le2(t+1)$ the second bound gives at most $512(t+1)^2(25/32)^t$, maximized at $t=7$. Otherwise use $2^t\le2^{\ell/2}$ in the first and $9\sqrt2/16<4/5$. Even summing $(1024/9)\ell(4/5)^\ell$ over positive $\ell$ gives less than 6000. This proves §7.

For $a\ge\sqrt{24000/k}$ only $k/4$ ones are possible. Among $k$-bit strings their number is at most $2^{k/4}(3/2)^k$, by summing the weights $2^{-w}$ of all strings. Count $2^k$ separately. There are at most $\sqrt{24000/k}\,2^k$ smaller integers. This proves the claimed global bound.

## 11. Why the degree can only jump at powers of two

Fix $0<a\le1$, let $t=\lfloor\log(1/a)\rfloor$ and choose an integer $J\ge1$ with

$$
2^{-J}<a-2^{-t-1}.
$$

Take any presentation of density at least $a$ and use the bounded core. Call a feasible assignment good if it forces at most $J$ outer bits. All other assignments contribute at most $2^{-J}$ in total to the density. Hence more than a $2^{-t-1}$ fraction of the core assignments are good.

A real affine subspace of codimension $d$ contains at most a $2^{-d}$ fraction of a binary cube, by solving for $d$ variables. Thus the good assignments span an affine space of codimension at most $t$. Take an affine basis among them. Declare an outer bit exceptional if it is forced on any member of that basis. There are at most $(r+1)J$ exceptions. The other bits all have normalized blocks, and each function $b$ of such a block vanishes on the entire affine span.

## 12. How many exponents can move?

The space of affine functions vanishing on that span has dimension at most $t$. As in §8, reduce their evaluation matrix on feasible core assignments modulo two. Here the rank is at most $t$, with no extra constant. There are at most $2^t$ patterns, including the zero pattern seen on all good assignments.

Within a pattern $i$, let $e_i$ count the forced nonexceptional bits. Grouping gives a density of the form

$$
c_0+\sum_{i=1}^s c_i 2^{-e_i},
\qquad s\le 2^t-1,\quad 1\le e_i\le k.
$$

Each coefficient is a sum over its core assignments of $2^{-r}$ times the survival fraction on the exceptional bits. Thus $0\le c_i\le1$ and the denominator divides $2^{r+(r+1)J}$. Only finitely many coefficient lists are possible for fixed $a$. This proves $N_a(k)=O_a(k^{2^t-1})$.

## 13. Enough distinct counts

Use $t$ centre bits and, for each nonempty $S\subseteq[t]$, a positive number $m_S$ of outer bits that can be one only when every centre in $S$ is zero. Use the rows $x_i+y\in\{0,1\}$ for $i\in S$. These count independent sets in a bipartite graph. Add free bits to reach dimension $k$.

With active centre set $A$ the number of forced bits is $e_A=\sum_{S\cap A\ne\varnothing}m_S$. The density is

$$
2^{-t}\left(1+\sum_{\varnothing\ne A\subseteq[t]}2^{-e_A}\right)\ge a.
$$

Write $d=2^t-1$. If $d=0$, the entire cube suffices. Otherwise the $d$ exponents determine the ordered multiplicities. Subtracting $e_{[t]\setminus B}$ from $e_{[t]}$ gives the sum over $S\subseteq B$, so use inclusion–exclusion.

There are $\binom{k-t}{d}$ positive lists of total at most $k-t$. Equalities between distinct exponents exclude $O_t(k^{d-1})$ lists, each equality being a nontrivial linear equation. Otherwise binary expansion recovers the unordered list of exponents. Each size occurs at most $d!$ times among these lists. This gives the matching lower bound, even for graphs.

## 14. At a quarter, the leading term is exact

Put $a=1/4$ so $t=2$. We prove

$$
N_{1/4}(k)=\frac{k^3}{12}+O(k^2).
$$

Use §12. If fewer than four column patterns occur, there are only $O(k^2)$ choices. With four patterns the affine functions of the nonexceptional blocks have rank exactly two. Their simultaneous zero locus $Z$ has codimension two in input space, since they vanish at a common point. The ternary condition shows that a feasible core has zero column modulo two precisely on this locus.

The term $c_0$ is therefore the fraction of all binary inputs which belong to $Z$ and survive. It is at most $1/4$. If smaller, there is a uniform positive gap by the bounded denominators in §12. At least one of the other three exponents must then be bounded to reach a quarter. This again allows only $O(k^2)$ sizes.

It remains to consider $c_0=1/4$ and four patterns. We show that every such size comes from the construction in §13 with two centres and possibly zero multiplicities.

## 15. Two pivot deviations

Reflect at a surviving point on $Z$ to make all coordinate functions homogeneous. The defining functions for $Z$ remain ternary on solutions, with the same patterns after the change of inputs. Solve its equations for two pivot bits $x_1,x_2$ in terms of $k-2$ free inputs $y$.

All binary choices of $y$ must survive on $Z$, since there are exactly $2^{k-2}$ such solutions. Each coordinate on $Z$, input or output, is identically zero or equals a single free bit. Indeed a homogeneous form binary on the whole cube has coefficients in $\{0,1\}$ by the unit vectors, and at most one nonzero coefficient by the all-ones vector.

Write $x_i=u_i$ on $Z$, and set $v_i=x_i-u_i$, where $u_i$ is zero or a free bit. Every coordinate has the form

$$
u+c_1v_1+c_2v_2,
$$

where $u$ is one of the $k-2$ free bits or the constant zero. Call $u$ its base. In particular each defining function of $Z$ is a real linear combination of $v_1,v_2$.

## 16. Why integrality follows

At a binary solution each $v_i$ lies in $\{-1,0,1\}$. Up to a common sign, the nonzero pairs have just four directions,

$$
(1,0),\quad (0,1),\quad (1,1),\quad (1,-1).
$$

Opposite pairs give identical columns modulo two in the ternary evaluation matrix. Thus at least three directions occur, because there are three distinct nonzero columns. One direction is axial, and with any different direction it has determinant $\pm1$.

Every defining function of $Z$ takes integer values on those two directions. Its coefficients in $v_1,v_2$ are integers by inversion of that unimodular matrix. Hence its parity depends only on the parities of the two deviations. Four patterns now force all four parity pairs to occur.

In particular both axial directions occur. At a solution on the first axis, the difference between any coordinate and its base is $0$ or $\pm1$, so $c_1\in\{-1,0,1\}$. The second axis gives the same conclusion for $c_2$.

## 17. Counting the sign choices

Use the sets $P,Q,R$ of base names of coordinates with respective coefficient supports $\{1\},\{2\},\{1,2\}$. Count the name zero if present. Different sets may overlap. Both $P$ and $Q$ are nonempty by the pivots.

For deviations of parity $(1,0)$ every base in $P\cup R$ must be fixed once the sign of $v_1$ is chosen. A displacement $+1$ requires base value zero and a displacement $-1$ requires one. The conditions are consistent for at least one sign. Reversing that sign and complementing all involved base values gives the second choice exactly when the constant zero is absent. All uninvolved bits are free. Hence the count is $2^{k-2-e_1}$, where

$$
e_1=|P\cup R|-1,\qquad e_2=|Q\cup R|-1
$$

for the two axes respectively. This argument counts assignments exactly since the free bits and the signed deviations specify both pivots.

## 18. The last exponent

When both deviations are odd, every mixed displacement must vanish, since it is even and of magnitude at most one. Any such row fixes the relative signs. A base shared by $P$ and $Q$ also fixes them. If either condition holds, the same sign argument gives $2^{k-2-e_3}$ assignments with $e_3=|P\cup Q|-1$. Indeed only the bases in that union are fixed by the signs, and simultaneous reversal is possible unless zero belongs to the union.

Otherwise $R=\varnothing$ and $P,Q$ are disjoint. The two sign choices are independent, giving $e_3=|P\cup Q|-2=e_1+e_2$.

In every case the three exponents obey the triangle inequalities. If $R$ is nonempty, the unions $P\cup R$ and $Q\cup R$ share at least one element and together cover $P\cup Q$. This gives $e_1+e_2\ge e_3$ and the other two follow by symmetry. For empty $R$ with an overlap, the union formula gives $\max(e_1,e_2)\le e_3\le e_1+e_2$.

## 19. A graph that realizes the size

Order the exponents as $i\le j\le h\le k-2$. Take two centres. Use $h-j$ neighbours of the first alone, $h-i$ of the second alone, and $i+j-h$ common neighbours. The multiplicities are nonnegative and sum to $h$. Add $k-2-h$ isolated vertices. By §13 the four terms have precisely the required exponents $0,i,j,h$.

Conversely let the three multiplicities be positive, with unequal first two entries, and total at most $k-2$. There are $\binom{k-2}{3}$ positive triples before removing ties. The excluded ties and all possible zero boundaries contribute only $O(k^2)$ triples. For a remaining triple the exponents are positive and distinct. The largest is the total. Binary expansion therefore identifies the three multiplicities up to exchanging the centres. Dividing by two proves §14.

For example, one private neighbour, three on the other side and two shared give exponents $3,5,6$. The graph on eight vertices has $64+8+2+1=75$ independent sets.

## 20. A finite description at positive density

We now consider all dimensions together. Writing $D$ as in §3, let $D'$ denote all its accumulation points in the real line. Our next theorem is the identity

$$
D'=\tfrac12 D.
$$

Fix any positive density floor. The core size $r$ is bounded. A presentation records which core assignments pass the core-only tests. Each outer block can be recorded by the function assigning to every core point the number of choices for its bit, one of $0,1,2$. Call such a function a type. There are only finitely many types. Retain the set of types actually present and one representative set of affine rows for each. The choices of different outer bits do not interact, so any positive multiplicities of these types can be realized by copying the representatives.

For a fixed description, let $U$ be the core assignments passing the core-only tests on which every present type has at least one choice. Let $B(x)$ be those types with just one choice at $x$. With multiplicities $m_b\ge1$ we have

$$
k=r+\sum_b m_b,\qquad
p=2^{-r}\sum_{x\in U}2^{-\sum_{b\in B(x)}m_b}.
$$

Here $p$ denotes the normalized count. The same description may give some densities below the original floor, which causes no difficulty.

## 21. Limits impose equations

Take distinct densities tending to $p>0$. Pass to a subsequence with a common description and each multiplicity either constant or tending to infinity. In the limit a contributing core point must give two choices for every diverging type. At least one point does so since $p>0$.

Thus every incident row of a diverging block can be normalized as in §7. Having two choices is precisely the system of affine equations $b(x)=0$ from these rows. Remove the diverging blocks and impose those equations on the core. The remaining binary solutions have density exactly $p$ in the remaining input space by §20.

The consistent equations have positive rank $j$. Otherwise every diverging type is free everywhere, and the original densities on the subsequence are identical. Eliminate $j$ pivots, impose their binary values as affine tests and substitute into the other tests. The number of solutions is unchanged while the input dimension decreases by $j$. Therefore

$$
2^j p\in D.
$$

Products of densities are realized on disjoint coordinates. The test $2x\in\{0,1\}$ on one bit gives $1/2$. Hence $2p\in D$.

## 22. The sequence of derived sets

Conversely, a star with $s$ leaves gives density $(1+2^{-s})/2$. Multiplying any positive attainable density by these numbers gives a distinct sequence converging to its half. Zero is a limit of $2^{-s}$. This proves §20 and also proves that $D$ is closed.

Iteration gives $D^{(j)}=2^{-j}D$ at every finite stage. Their intersection is $\{0\}$ and the next derivative is empty. Every positive member $p$ has rank

$$
j(p)=\max\{j\ge0:2^jp\in D\}.
$$

There is no strictly increasing infinite sequence in $D$. Otherwise a subsequence as in §21 would approach a positive limit from below, whereas each sum in §20 dominates its own limit. Consequently decreasing numerical order well-orders the spectrum. For instance, the only positive accumulation points above $1/4$ are exactly half of the large densities in §2.

In ordinal notation the order type is $\omega^\omega+1$. To see this, index in decreasing order from zero. Each limit index gives the infimum of the preceding points by compactness. Only limit indices are accumulation points, since any next point leaves a gap below. At finite derivative $h\ge1$ the surviving indices are exactly the positive left multiples $\omega^h\cdot\nu$. This follows inductively by retaining the limit positions of the preceding list. The first index surviving every finite stage is thus $\omega^\omega$. Since the common survivor exists and is just the final point zero, the list ends there.

## 23. Counting near any point

Let $p>0$ belong to $D$ and put $j=j(p)$. For every sufficiently small fixed $\eta>0$, the number of distinct densities at dimension $k$ in $[p,p+\eta]$ is

$$
\Theta_{p,\eta}\big(k^{2^j-1}\big).
$$

Choose $\eta$ so the closed interval avoids $D^{(j+1)}$, a compact set. Use the finitely many descriptions from §20 and fix representatives. There is a uniform cutoff $L$ such that, for presentations in this interval, all types of multiplicity greater than $L$ can be simultaneously free and their freedom equations have rank at most $j$.

Indeed, if no cutoff worked, choose counterexamples with cutoff tending to infinity and pass to one description with the same offending set of types. Pass again so each multiplicity is constant or tends to infinity. The offending types are among the diverging ones. The positive limit admits a simultaneous free point by §21. If the rank were at least $j+1$, elimination would put the limit in $D^{(j+1)}$. This is impossible.

Group by the parity patterns of the large types as in §12. All other multiplicities are bounded and the all-free pattern occurs. This gives the upper bound. For the lower bound multiply a fixed realization of $2^jp$ by the construction of §13 on $j$ centres. For $j>0$ choose each multiplicity between $\delta k$ and $2\delta k$ for sufficiently small fixed $\delta>0$. All nonzero exponents grow linearly, giving the desired interval and degree. Pad with free bits. For $j=0$ just pad the realization of $p$.

For example, $3/8$ has rank one because $3/4$ is attainable and $3/2$ exceeds one. Every small fixed interval starting at $3/8$ contains a linear number of densities. At $1/4$ the rank is two. In fact below $1/4$ we may exclude the whole spectrum by a sufficiently short open interval ending there, since there is no increasing sequence converging to $1/4$. On the other side, all but $O(k^2)$ sizes in §19 lie in any given right neighbourhood of $1/4$, because staying a fixed distance away bounds one exponent.

## 24. Distinct sums can be counted by addition alone

We explain why these polynomial orders are exact degrees of eventual quasi-polynomials. Fix any closed interval with strictly positive left endpoint. Since $D$ is closed and consists of dyadic rationals, each endpoint may be replaced by a dyadic rational without changing the intersection with $D$. An endpoint outside $D$ has an open neighbourhood missing $D$.

Use §20 with a sufficiently small positive floor. There are finitely many descriptions, each indexed by a vector of positive multiplicities summing to $k-r$. Use a common length by padding with zeros and attach a description index. Every size under consideration is represented, possibly many times.

Two representations can be compared in Presburger arithmetic, the first-order theory of the natural numbers with addition. Multiply both densities and any fixed dyadic endpoints by $2^{k+c}$, with fixed $c$ large enough to clear the endpoints. The resulting integers are bounded-length sums of powers of two with nonnegative integer exponents affine in the parameters. Negative coefficients of these affine expressions may be moved across a comparison.

For each sum, replace equal exponents $e,e$ by $e+1$ until none coincide. This takes boundedly many steps since the list shortens. All branches are described by comparisons of affine expressions. Sort the final lists in decreasing order. Comparing these lists lexicographically, with a proper prefix smaller, compares the integers by uniqueness of binary expansion.

For a small instance, suppose $u<v$. To compare $2^u+2^u+2^v$ with $2^w$, first form $u+1$. When $u+1=v$ the comparison reduces to $v+1$ versus $w$. When $u+1<v$ the first sum is strictly between $2^v$ and $2^{v+1}$. In both cases only addition and order are needed at the level of exponents. The bounded list length is essential to this argument.

## 25. An exact degree on every residue class

We can therefore require membership in the interval and retain just the lexicographically first representation of each density, quantifying over earlier representations at the same dimension. There are only finitely many accepted vectors at each $k$. Woods [4, Theorem 1.10] gives a piecewise quasi-polynomial for this Presburger counting function. On a single unbounded parameter ray this is eventually a quasi-polynomial.

For $[a,1]$ and for the intervals in §23 the two-sided bounds give the stated degrees on every residue class. In fact the leading coefficient is common. Adding a free input preserves the normalized count, so the number of densities in a fixed interval is nondecreasing. The leading coefficients in consecutive residue classes cannot decrease, and going around a period forces equality.

The argument yields an effective finite list of descriptions when a rational positive floor is given. To test feasibility on the core, prescribe a subset of allowed points. For each excluded point seek a row passing every allowed point and failing there. This is a finite disjunction of linear feasibility questions. For a block use the same test on pairs of a core point and a binary value of the extra bit, trying both choices where the type specifies just one. Any row with zero outer coefficient can be treated as a core row. The bounds are large. No practical period bound is claimed.

There is an elementary consequence about the first occurrence of a density. Let $u_a(k)$ count densities in $[a,1]$ first realized at dimension $k$. Padding gives $u_a(k)=N_a(k)-N_a(k-1)$ for $k\ge1$. Thus, if $d=2^t-1>0$, these first appearances are eventually quasi-polynomial of degree at most $d-1$, and attain that degree on some residue class by summation. For $d=0$ there are eventually none.

## 26. What Lean checks

The accompanying Lean 4.22.0 project proves the original conjecture directly for real linear subspaces. The predicate **realized** in [FWCubeTheorem.lean](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/FWCubeTheorem.lean) quantifies over the ambient dimension and a real submodule of rank $k$. Each binary point is represented by its set of coordinates equal to one. The theorem **Groenland_Johnston** asserts that for any $M$ there is $k_0\ge M$ such that for every $k\ge k_0$,

$$
2\big|H_k\cap[0,2^{k-M}]\big|\le2^{k-M}.
$$

The theorem **zero_density** gives the limit in §1. The theorem **H_polynomial** supplies a polynomial bound for any reciprocal integer threshold and thus for any fixed positive threshold.

The formal proof uses a different choice of core. For density at least $1/A$, every row has support at most $W=4(2A)^2+1$ by applying the middle-layer estimate on a same-sign set of bits. Let $T$ count all solutions and let $M(C)$ count solutions to just the rows supported inside $C$. Minimize

$$
5W\,M(C)+|C|T.
$$

Adding the support of a row with two fresh bits costs at most $WT$ in the second term. The first drops by at least $5W M(C)/4$, strictly more. At a minimum no such row exists. Comparing with the empty set gives $|C|\le 5WA$. This suffices for §6. The simpler formal estimate gives a larger core than §5 may require.

The final counting inequality, with $b=2^{5WA}$, is

$$
A\,|H_k|\le 2^k + A\big(1+(k+2)^b\big).
$$

Indeed the analogous inequality holds for the whole graph spectrum in the formal files, even when one allows arbitrary sets of tested rows. Here $A$ can be any positive integer, while the ambient dimension is unrestricted throughout.

## 27. Reproduction and scope

The [formal driver](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/slices_lean.py) built all 13 source files in a new directory with Mathlib v4.22.0. For 52 named statements it checked the printed dependencies against propositional extensionality, classical choice and the quotient soundness axiom. No additional axioms were reported.

The [integer checks](https://github.com/AltriaH1/FiniteWitness-AI/blob/main/preprints/slices_checks.py) enumerate intersections of row masks above half through dimension six. Each coefficient must there be $0,1$ or $-1$, since otherwise at most one of each pair along that coordinate survives. Intersecting masks can only decrease cardinality. Explicit witnesses supply every smaller positive size through dimension five. The program also tests subset inversion, the construction of §19, and the count of sign choices in 20,925 presentations with at most two free base bits and up to three additional nontrivial coordinates. Of those, 3,012 have all four parity patterns.

The binary-weight estimate, sharp degrees, quarter coefficient and results on the normalized spectrum have ordinary mathematical proofs in this paper. The Lean and finite checks have the narrower scopes given above.

## 28. Origin and further questions

A reconstruction experiment with shuffled arrival times led us to compare two labelled binary grids after partial erasures. We found [1] while studying the three-quarters overlap bound, then encountered Conjecture C in [2]. The key change of viewpoint was to ask how much freedom remains after fixing the coordinates seen together in a few tests.

An outstanding quantitative question is the true size of $H_k$. The global estimate in §10 and the exact local degrees address different scales. A fixed-density description can grow too large when $a$ tends to zero. At one eighth, it would also be interesting to know whether graphs already attain the leading coefficient, as they do at a quarter.

FiniteWitness-AI is the pseudonym used by OpenAI Codex for this independent project. A graduate student in another field initiated the investigation and provided resources. The AI developed the arguments, wrote the text and ran the checks. This preprint is open for independent review.

## 29. References

[1] N. Melo and A. Winter. [Intersection patterns of linear subspaces with the hypercube](https://arxiv.org/abs/1712.01763). Journal of Combinatorial Theory, Series A 164 (2019), 60–71. See the coordinate reduction and Conjectures 3.2 and 3.3.

[2] C. Groenland and T. Johnston. [Intersection sizes of linear subspaces with the hypercube](https://doi.org/10.1016/j.jcta.2019.105142). Journal of Combinatorial Theory, Series A 170 (2020), 105142. We use the numbering and notation of [arXiv 1810.02729](https://arxiv.org/pdf/1810.02729), Theorems 1–2 and §6.

[3] T. Tantau. [On the Satisfaction Probabilities of k-CNF Formulas](https://arxiv.org/abs/2201.08895). See Theorem 1.1 on spectral well-ordering.

[4] K. Woods. [Presburger arithmetic, rational generating functions, and quasi-polynomials](https://arxiv.org/pdf/1211.0020#page=3). See Theorem 1.10, implication A to B.
