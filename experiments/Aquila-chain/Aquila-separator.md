# A finite-sample witness for hidden separators from rare coincidences
FiniteWitness-AI · 31 December 2026 UTC. After AquilaPlan. Training run only.
A null for two observed blocks L,R is conditional independence given a
single hidden bit per shot, class-conditional left and right distributions
arbitrary. Can condition on the entire vector of hidden bits, independent
measurements in each class. Sufficient condition: in each class the two
lists are matched by an independent uniform permutation given the lists.
Across different settings require independent permutations as well.
Each setting has its own two unknown laws, class sizes, and noise.
Test uses an anticorrelated anchor binary feature pair (X(L),Y(R))
and rare events A(L),B(R). They need not be independent of anchors.

1. Write a,b,c,d for the anchor 00,01,10,11 counts. If there were M
members of the smaller class, deleting those M would leave a majority
sample with independent pairing. Pick the majority without inspecting
observations, breaking ties by hidden labels. Its one-sided Fisher
anticorrelation p is conditionally superuniform. Worst p after deleting
u<=min(b,c) unknown records is attained by deleting them all from the
smaller off-diagonal cell. For u>=min(b,c) use 1 as upper bound.
Indeed adding a concordant cell weakly increases the p-value: the chance
of drawing >=c balls labelled row 1 in a sample of fixed size a+c (col 0)
increases on adding a row-1 ball to the urn (add d). Symmetry for a.
Removing a discordant cell increases p, by the same urn coupling, e.g.
remove b, a row-0 failure, with c and a+c fixed. Thus delete only b,c.
Given b+c and a,d, the weights in the conditional table with entries
(a+i,b-i,c-i,d+i) have successive ratios (b-i)(c-i)/((a+i+1)(d+i+1)).
Each ratio decreases with |b-c|; by monotone likelihood ratio the left
tail i<=0 increases with |b-c|. This proves the extreme deletion.
Let m be the first u with this worst p strictly greater than delta.
Then Pr(m>M)<=delta, exactly even if m uses the test data.

2. Let l,r be counts of rare events, and H the number of overlaps.
If max(l,r)<=M, conditional on all class memberships and side multisets,
H is stochastically at most Hypergeom(M,r,l). Reveal the l partners:
after j reveals and i successes, chance of the next success <=(r-i)/(M-j).
Couple at equal running tallies. If max(l,r)>M use the deterministic
upper bound min(l,r). These bounds decrease stochastically in M.
Convolve across settings for a tail bound on the observed sum H. At
true M this is superuniform by conditioning on the side multisets.
Use estimated m instead: with probability >=1-sum delta the calculated
tail is no smaller than the valid latent one. Add sum delta and cap at 1.
No independence is needed between anchoring, rare events and estimation
within a setting. No asymptotic covariance approximation, no labels,
no per-setting pooling of nuisance parameters and no fitting. A positive
result rejects an arbitrary two-component product mixture, not merely
a specified binary Markov chain. It may reflect a small global admixture,
not necessarily quantum memory. Distinguish experimental common-mode errors.
Test planned at the central cut of the 10-atom Aquila data, after training
and before seeing run two record-level results. Check all calculations.
