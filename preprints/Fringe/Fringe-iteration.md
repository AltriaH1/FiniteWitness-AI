# Iteration works for every Schmidt cutoff

The vector construction in Fringe-tree.md kills one *leaf* per coordinate. For any nonnegative weighted tree on d vertices and its top eigenvalue λ, testing on a nonnegative unit Perron vector x and summing the quadratic forms at the masked vectors (x_i z_i(ℓ))_i gives at least √((d−2)/(d−1)) λ. Their squared norms sum to one. One leaf deletion therefore retains at least this proportion of λ. The ratio is strict on a positive nonstar. The remaining graph is again a tree. Even if some weights vanish, the same proof, without strictness, applies. Iterating gives for every 2≤k<d a connected induced k-vertex subtree with spectral radius at least

 √((k−1)/(d−1)) λ.

This bound is sharp for the equally weighted star. Using a diagonal amplitude matrix on the final subtree gives the same lower bound on the quantum support ratio. The star attains the matching upper bound in Fringe-graphs.md. The unique optimizer among (positive, weighted) scanned trees is the star with equal weights, as strictness holds at the first leaf deletion for every other positive weighting or tree, and for zero weights one can restrict to a smaller component. At k=1 the product-state support of any weighted tree is at least half its largest edge weight. Its spectral radius is at most √(d−1) times that weight by the rectangular bipartite block's Frobenius norm. Again equality requires a complete bipartite tree with all weights equal, hence a star. The rank-one amplitude bound for its center is 1/2.

Consequently the optimal attenuation threshold among all *trees* is 1/(2√(d−1)) for k=1 and √((k−1)/(d−1)) for 2≤k<d. The minimum of d−1 measured transitions is mandatory only for certification of the full dimension (k=d−1). The uniform fully entangled target can be inferior to the star's Perron state on a fixed sparse design.

The spectral proof concerns principal submatrices, not changes in the operator on its surviving vertices. The entrance weights of the original tree are retained.
