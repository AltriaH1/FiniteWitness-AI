import DepthLog

/-!
One estimate for all lengths, written so that the inputs in rows
(a) to (d) can be given in exactly the indexing of their statement.
-/
noncomputable section
namespace Depth
open Finset
set_option maxHeartbeats 1500000

def centerProd (u : ℕ) (H b : ℝ) : ℝ :=
  ∏ i ∈ range u, (H+(b+i))/(H-(b+i))

def blockProd (u : ℕ) (k a c : ℝ) : ℝ :=
  ∏ i ∈ range u, (1+c/(k-(a+i)))

theorem reverse_prod {u : ℕ} {k a b c : ℝ} (hc : c = u-1+2*b)
    (hd : ∀ i ∈ range u, 0 < k-(a+i)) :
    blockProd u k a c = centerProd u (k-a+b) b := by
  let f := fun i : ℕ => (k-a+b)+(b+i)
  let g := fun i : ℕ => (k-a+b)-(b+i)
  unfold blockProd centerProd
  calc
    _ = ∏ i ∈ range u, f (u-1-i) / g i := by
      apply prod_congr rfl
      intro i hi
      have hiu := mem_range.mp hi
      have hu : 1 ≤ u := by omega
      have hiu' : i ≤ u - 1 := by omega
      have hef : f (u-1-i) = (k-(a+i))+c := by
        dsimp [f]
        rw [Nat.cast_sub hiu', Nat.cast_sub hu, Nat.cast_one, hc]
        ring
      have heg : g i = k-(a+i) := by dsimp [g]; ring
      rw [hef, heg, add_div, div_self (hd i hi).ne']
    _ = _ := by
      rw [prod_div_distrib, prod_range_reflect, prod_div_distrib]

theorem twice_sum (u : ℕ) (b : ℝ) :
    ∑ i ∈ range u, 2*(b+(i:ℝ)) = u*(u-1+2*b) := by
  induction u with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, Nat.cast_succ]
    ring

theorem center_bound {u : ℕ} {H b W : ℝ} (hw : 4 ≤ W)
    (hh : W/Real.log 2-1/2 ≤ H) (hb : 0 ≤ b)
    (hj : ∀ i ∈ range u, (b+(i:ℝ))^2 ≤ W)
    (hs : (u:ℝ)*(u-1+2*b) ≤ W)
    (hs' : (u:ℝ)*(u-1+2*b)+1/4 ≤ H*Real.log 2) :
    centerProd u H b < 2 := by
  obtain ⟨ht, _⟩ := wide hw hh
  have hp : ∀ i ∈ range u, 0 < (H+(b+(i:ℝ)))/(H-(b+i)) := by
    intro i hi
    exact div_pos (by positivity) (sub_pos.mpr (gap hw hh (hj i hi)))
  unfold centerProd
  apply (Real.log_lt_log_iff (prod_pos hp) (by norm_num)).mp
  rw [Real.log_prod _ _ (fun i hi => (hp i hi).ne')]
  apply lt_of_mul_lt_mul_left _ ht.le
  rw [mul_sum]
  have hw0 : 0 < W := by linarith
  calc
    _ ≤ ∑ i ∈ range u, (1+1/(17/4*W))*(2*(b+(i:ℝ))) :=
      sum_le_sum (fun i hi => term_estimate hw hh (hj i hi) (by positivity))
    _ = (1+1/(17/4*W))*(u*(u-1+2*b)) := by rw [← mul_sum, twice_sum]
    _ < u*(u-1+2*b) + 1/4 := by
      rw [add_mul, one_mul, one_div, inv_mul_eq_div]
      apply add_lt_add_left
      rw [div_lt_iff₀ (by positivity)]
      linarith
    _ ≤ _ := hs'

theorem block_bound {u : ℕ} {k a b c W : ℝ}
    (hc : c = u-1+2*b)
    (hw : 4 ≤ W) (hk : W/Real.log 2 ≤ k)
    (hh : -1/2 ≤ -a+b) (hb : 0 ≤ b)
    (hj : (b+(u:ℝ)-1)^2 ≤ W)
    (hs : (u:ℝ)*c ≤ W)
    (hs' : (u:ℝ)*c+1/4 ≤ W+(-a+b)*Real.log 2) :
    blockProd u k a c < 2 := by
  have eh : W/Real.log 2-1/2 ≤ k-a+b := by linarith
  have ej : ∀ i ∈ range u, (b+(i:ℝ))^2 ≤ W := by
    intro i hi
    have hi' : (i:ℝ)+1 ≤ u := by exact_mod_cast mem_range.mp hi
    apply le_trans _ hj
    gcongr
    linarith
  have ed : ∀ i ∈ range u, 0 < k-(a+i) := by
    intro i hi
    linarith [gap hw eh (ej i hi)]
  rw [reverse_prod hc ed]
  apply center_bound hw eh hb ej
  · rwa [← hc]
  · rw [← hc]
    have h := (div_le_iff₀ (show 0 < Real.log 2 by linarith [log_bounds.1])).mp hk
    linarith

#print axioms reverse_prod
#print axioms twice_sum
#print axioms center_bound
#print axioms block_bound
end Depth
