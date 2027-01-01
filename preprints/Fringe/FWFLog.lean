import FWFBound
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp

/-! Finite-record test factors. The auxiliary point a used for a log
tangent can depend on all data, unlike the proposed bet x. -/

open scoped BigOperators
namespace FWF

noncomputable def pay (x y r m : ℝ) : ℝ := (1+x*y+x*(1-r)*m)/(1+x*m)

theorem pay_formula (x y r m : ℝ) (h : 0 < 1+x*m) :
    pay x y r m = 1 + x/(1+x*m)*(y-r*m) := by
  unfold pay
  field_simp
  ring

theorem pay_mean {I : Type*} [Fintype I] (p y r : I → ℝ) (x m : ℝ)
    (ps : ∑ i, p i = 1) (h : 0 < 1+x*m)
    (condition : ∑ i, p i * (y i - r i*m) = 0) :
    ∑ i, p i * pay x (y i) (r i) m = 1 := by
  have id : ∀ i, p i * pay x (y i) (r i) m =
      p i + x/(1+x*m)*(p i*(y i-r i*m)) := by
    intro i
    rw [pay_formula _ _ _ _ h]
    ring
  simp_rw [id, Finset.sum_add_distrib, ← Finset.mul_sum, condition, ps]
  ring

theorem numerator_pos (x y r m : ℝ) (h : 0 < 1+x*m)
    (hr : r ≤ 1) (hr0 : 0 ≤ r) (hx : |x| < 1) (hy : |y| ≤ r) :
    0 < 1+x*y+x*(1-r)*m := by
  by_cases u : r = 0
  · have : y = 0 := abs_nonpos_iff.mp (hy.trans_eq u)
    rw [this,u]
    simpa using h
  · have a : 0 < r := lt_of_le_of_ne hr0 (Ne.symm u)
    have b : |x*y| < r := by
      rw [abs_mul]
      exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left hy (abs_nonneg x))
        ((mul_lt_mul_of_pos_right hx a).trans_eq (one_mul r))
    linarith only [(abs_lt.mp b).1, mul_nonneg (show 0 ≤ 1-r by linarith) h.le]

theorem log_minorant (c b d e r g : ℝ)
    (cp : 0 < c) (bp : 0 < b) (dp : 0 < d) (ep : 0 < e)
    (r1 : r ≤ 1) (gp : 0 ≤ g)
    (fa : d = (1-r)*c+g) (fm : e = (1-r)*b+g) :
    Real.log (d/c) - (b-c)*g/(c*d) ≤ Real.log (e/b) := by
  have h := Real.log_le_sub_one_of_pos (show 0 < (d/c)/(e/b) by positivity)
  rw [Real.log_div (by positivity) (by positivity)] at h
  have k : (d/c)/(e/b)-1 ≤ (b-c)*g/(c*d) := by
    field_simp
    rw [div_le_div_iff₀ (mul_pos cp ep) (mul_pos cp dp)]
    rw [fa,fm]
    linarith only [mul_nonneg cp.le (mul_nonneg (mul_nonneg (show 0 ≤ 1-r by linarith) gp) (sq_nonneg (b-c)))]
  linarith

theorem pay_tangent (x y r a m : ℝ)
    (ha : 0 < 1+x*a) (hm : 0 < 1+x*m)
    (hr : r ≤ 1) (hr0 : 0 ≤ r) (hx : |x| < 1) (hy : |y| ≤ r) :
    Real.log (pay x y r a) - (m-a)*x*(r+x*y)/((1+x*a)*(1+x*y+x*(1-r)*a))
      ≤ Real.log (pay x y r m) := by
  have gn : 0 ≤ r+x*y := by
    have h : |x*y| ≤ r := by
      rw [abs_mul]
      simpa using mul_le_mul hx.le hy (abs_nonneg y) (by norm_num)
    linarith [(abs_le.mp h).1]
  unfold pay
  rw [show (m-a)*x = (1+x*m)-(1+x*a) by ring]
  exact log_minorant _ _ _ _ r _ ha hm
    (numerator_pos _ _ _ _ ha hr hr0 hx hy)
    (numerator_pos _ _ _ _ hm hr hr0 hx hy) hr gn (by ring) (by ring)

#print axioms pay_formula
#print axioms pay_mean
#print axioms numerator_pos
#print axioms log_minorant
#print axioms pay_tangent

end FWF
