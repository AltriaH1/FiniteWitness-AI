import DepthBlock

/-! All four inequalities in arXiv:2602.09607v1, Conjecture 4.1.
The block product with parameters u,k,a,c runs over j=a,...,a+u-1
and its factors are 1+c/(k-j). In each row k may even be real. -/
noncomputable section
namespace Depth
set_option maxHeartbeats 1500000

theorem conjecture41a {s : ℕ} (hs : 1 ≤ s)
    {k : ℝ} (hk : (2*(s:ℝ)+1/2)^2/Real.log 2 ≤ k) :
    blockProd (2*s) k 1 (2*(s:ℝ)+1) < 2 := by
  have hp : (1:ℝ) ≤ s := by exact_mod_cast hs
  apply block_bound (b := 1) _ _ hk
  all_goals push_cast
  all_goals nlinarith

theorem conjecture41b {s : ℕ} (hs : 1 ≤ s)
    {k : ℝ} (hk : (2*(s:ℝ)+3/2)^2/Real.log 2 ≤ k) :
    blockProd (2*s+1) k 1 (2*(s:ℝ)+2) < 2 := by
  have hp : (1:ℝ) ≤ s := by exact_mod_cast hs
  apply block_bound (b := 1) _ _ hk
  all_goals push_cast
  all_goals nlinarith

theorem conjecture41c {s : ℕ} (hs : 1 ≤ s)
    {k : ℝ} (hk : 4*(s:ℝ)^2/Real.log 2 ≤ k) :
    blockProd (2*s) k 0 (2*(s:ℝ)) < 2 := by
  have hp : (1:ℝ) ≤ s := by exact_mod_cast hs
  apply block_bound (b := 1/2) _ _ hk
  all_goals push_cast
  all_goals nlinarith [log_bounds.1]

theorem conjecture41d {s : ℕ} (hs : 1 ≤ s)
    {k : ℝ} (hk : (2*(s:ℝ)+1)^2/Real.log 2 ≤ k) :
    blockProd (2*s) k 2 (2*(s:ℝ)+2) < 2 := by
  have hp : (1:ℝ) ≤ s := by exact_mod_cast hs
  apply block_bound (b := 3/2) _ _ hk
  all_goals push_cast
  all_goals nlinarith [log_bounds.2]

#print axioms conjecture41a
#print axioms conjecture41b
#print axioms conjecture41c
#print axioms conjecture41d
end Depth
