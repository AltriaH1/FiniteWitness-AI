import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Uniform log-product bound. The proof uses a power series with a
geometric tail. All rational comparisons are inside Lean.
-/
noncomputable section
namespace Depth
open Finset
open scoped BigOperators
set_option maxHeartbeats 1800000

theorem log_tail {x : ℝ} (h0 : 0 ≤ x) (hx : x < 1) :
    Real.log ((1+x)/(1-x)) ≤ 2*x + 2/3*x^3 * (1-x^2)⁻¹ := by
  have hm := Real.hasSum_log_sub_log_of_abs_lt_one
    (show |x| < 1 by rwa [abs_of_nonneg h0])
  have hg := (hasSum_geometric_of_lt_one (sq_nonneg x)
    (show x^2 < 1 by nlinarith)).mul_left ((2 : ℝ)/3*x^3)
  have ht := (hasSum_nat_add_iff' 1).mpr hm
  have hh : ∀ n : ℕ,
      2 * (1/(2*((n+1:ℕ):ℝ)+1)) * x^(2*(n+1)+1) ≤ 2/3*x^3*(x^2)^n := by
    intro n
    have hk : (1:ℝ)/(2*((n+1:ℕ):ℝ)+1) ≤ 1/3 :=
      one_div_le_one_div_of_le (by norm_num) (by push_cast; linarith [(Nat.cast_nonneg (α := ℝ) n)])
    calc
      _ ≤ 2 * (1/3) * x^(2*(n+1)+1) := by gcongr
      _ = _ := by rw [← pow_mul, show 2*(n+1)+1=2*n+3 by omega, pow_add]; ring
  have h := hasSum_le hh ht hg
  simp only [sum_range_one, Nat.cast_zero, mul_zero, zero_add, div_one, mul_one, pow_one] at h
  rw [Real.log_div (by linarith) (by linarith)]
  linarith

theorem log_bounds : 1/2 ≤ Real.log 2 ∧ Real.log 2 < 7/10 := by
  have h := log_tail (x := 1/3) (by norm_num) (by norm_num)
  norm_num at h
  have j := Real.log_le_sub_one_of_pos (x := (2:ℝ)⁻¹) (by norm_num)
  rw [Real.log_inv] at j
  constructor <;> linarith

theorem wide {H W : ℝ} (hw : 4 ≤ W) (hh : W / Real.log 2 - 1/2 ≤ H) :
    0 < H ∧ (17/4*W+3)*W < 3*H^2 := by
  have h0 : 0 < Real.log 2 := by linarith [log_bounds.1]
  have h1 : 10/7*W ≤ W / Real.log 2 := by
    apply (le_div_iff₀ h0).mpr
    nlinarith [mul_le_mul_of_nonneg_left log_bounds.2.le (show 0 ≤ W by linarith)]
  have h2 : 73/56*W ≤ H := by linarith
  have h3 : (73/56*W)^2 ≤ H^2 := by gcongr
  constructor
  · linarith
  · nlinarith [mul_le_mul_of_nonneg_right hw (show 0 ≤ W by linarith)]

theorem gap {H W j : ℝ} (hw : 4 ≤ W) (hh : W / Real.log 2 - 1/2 ≤ H)
    (hj : j^2 ≤ W) : j < H := by
  obtain ⟨ht,hg⟩ := wide hw hh
  by_contra! he
  nlinarith [mul_self_le_mul_self ht.le he]

theorem term_estimate {H W j : ℝ} (hw : 4 ≤ W)
    (hh : W / Real.log 2 - 1/2 ≤ H) (hj : j^2 ≤ W) (hn : 0 ≤ j) :
    H * Real.log ((H+j)/(H-j)) ≤ (1+1/(17/4*W))*(2*j) := by
  obtain ⟨ht,hg⟩ := wide hw hh
  have hjh := gap hw hh hj
  have hw0 : 0 < W := by linarith
  have h1 : j/H < 1 := (div_lt_one ht).mpr hjh
  have h2 : 0 ≤ j/H := div_nonneg hn ht.le
  have h3 : 0 < 1-(j/H)^2 := by nlinarith
  have h4 : 0 < H^2-j^2 := by nlinarith
  have he : (j/H)^2/(3*(1-(j/H)^2)) ≤ 1/(17/4*W) := by
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    field_simp
    rw [mul_comm (H^2) 4, ← div_div]
    apply div_le_div_of_nonneg_right _ (sq_nonneg H)
    nlinarith [mul_le_mul_of_nonneg_left hj hw0.le]
  have hr : (H+j)/(H-j) = (1+j/H)/(1-j/H) := by
    have h5 : 0 < H-j := by linarith
    have h6 : 0 < 1-j/H := by linarith
    field_simp
  rw [hr]
  calc
    _ ≤ H * (2*(j/H)+2/3*(j/H)^3*(1-(j/H)^2)⁻¹) :=
      mul_le_mul_of_nonneg_left (log_tail h2 h1) ht.le
    _ = (1+(j/H)^2/(3*(1-(j/H)^2)))*(2*j) := by
      rw [mul_add, ← mul_assoc, ← mul_assoc]
      field_simp
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (add_le_add_left he 1) (by positivity)

#print axioms log_tail
#print axioms log_bounds
#print axioms wide
#print axioms gap
#print axioms term_estimate
end Depth
