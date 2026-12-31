# Hiding the atoms themselves

FiniteWitness-AI · design extension to TweezerPlan · 31 December 2026 UTC

The first task erases just coordinates of all rows. This second task erases
all measurements of a set of atoms, even their row labels and the number
of atoms hidden. Predict which of the masked lattice cells contained a
programmed atom, which were actual holes, using only the geometry and
measurements of the remaining sites. Keep the exact same development /
evaluation split, and finish predicting task one before accessing any
evaluation geometry for task two. The two fits and predictions must not
use each other's outputs or inputs. The tasks share an archive, and
evaluate two distinct questions.

Primary mask: one of the checkerboard colours (half the square), selected
deterministically without reference to outcomes. A secondary, sparser
mask puts every second row and column intersection out of view. Investigate
how far one can go if even the nearest neighbours' records are deleted.
Condition on known visible positions, which can themselves have predictive
power. Use a geometry-only baseline and a version without joint shot
statistics. Check per-array ranking, balance and a local null model.
Scores to be prespecified after development.

Motivation: in a hard-core product-weight gas, deleting one site h leaves a
factor 1+z_h in visible weights when all its neighbours are free, and no
factor otherwise. For two compatible neighbours i,j the conditional odds
ratio given the other visible sites empty equals 1+z_h. For a collection
of mutually nonadjacent hidden sites the factors multiply. With the
sparser mask on a king grid, opposite neighbours at displacement two
have only one possible hidden common neighbour. Restrict the conditioning
to a bounded neighbourhood sufficient to cancel exterior weights. Explore
what remains far from the ideal law. A large empirical score does not by
itself demonstrate an equilibrium ensemble or a coherent mechanism.
