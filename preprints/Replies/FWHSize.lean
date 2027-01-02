import Mathlib.Data.Real.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
namespace FWH
/-! Stability of a strict gain in a canonical pair. The regression and
oscillator bounds are analytic inputs. All quantities in this file are real. -/

theorem size_slack {B z s r : ℝ} (hb : 1 < B) (hz : 1 ≤ z)
    (hs : s*(B-1/B)=B-1/z) (hr : r*(B-1/B)=B-z) :
    1-r=s*z/B ∧ 1-s=r/(B*z) := by
  have hp : 0 < B := by linarith
  have hq : 0 < z := by linarith
  have ht : 1/B < 1 := by rw [div_lt_iff₀ hp]; linarith
  have hn : 0 < B-1/B := by linarith
  constructor
  · apply mul_right_cancel₀ hn.ne'
    rw [sub_mul,one_mul,hr]
    rw [show s*z/B*(B-1/B)=s*(B-1/B)*z/B by ring,hs]
    field_simp
    ring
  · apply mul_right_cancel₀ hn.ne'
    rw [sub_mul,one_mul,hs]
    rw [show r/(B*z)*(B-1/B)=r*(B-1/B)/(B*z) by ring,hr]
    field_simp
    ring

theorem size_large {B z L s r k d : ℝ} (hb : 1 < B) (hz : 1 ≤ z) (hz' : z ≤ B)
    (hd : 0 ≤ d) (hs : 0 < s) (hr : 0 < r) (hL : 0 ≤ L)
    (h : 1-s=r/(B*z)) (hg : 0 < s*(L-d)+r*k-L) : L/B^2 < k := by
  have hp : 0 < B := by linarith
  have hq : 0 < z := by linarith
  have h1 : (1-s)*L < r*k := by nlinarith
  rw [h,div_mul_eq_mul_div] at h1
  have h2 : L/(B*z) < k := by
    apply lt_of_mul_lt_mul_left _ hr.le
    rw [← mul_div_assoc]
    exact h1
  exact lt_of_le_of_lt (div_le_div_of_nonneg_left hL (by positivity) (by nlinarith)) h2

theorem size_separation {B z L s r k d : ℝ} (hb : 1 < B) (hz : 1 ≤ z)
    (hs : 0 < s) (h0 : s ≤ 1) (hk : k ≤ L) (hp : 0 ≤ k)
    (h : 1-r=s*z/B) (hg : 0 < s*(L-d)+r*k-L) : k/B < k-d := by
  have ht : 0 < B := by linarith
  have hi : s/B ≤ 1-r := by
    rw [h]
    exact div_le_div_of_nonneg_right (by nlinarith) ht.le
  apply lt_of_mul_lt_mul_left _ hs.le
  rw [← mul_div_assoc, ← div_mul_eq_mul_div]
  nlinarith [mul_le_mul_of_nonneg_right hi hp,
    mul_nonneg (sub_nonneg.mpr h0) (sub_nonneg.mpr hk)]

theorem size_quadratic {s t x y : ℝ} (ht : t < s) :
    t*x^2-s*y^2 ≤ s*t/(s-t)*(x-y)^2 := by
  rw [div_mul_eq_mul_div, le_div_iff₀ (sub_pos.mpr ht)]
  nlinarith [sq_nonneg (t*x-s*y)]

theorem size_Hellinger {p u v : ℝ} (hu : u^2 ≤ p) (hv : v^2 ≤ p) :
    (u+v)^2 ≤ 4*p := by nlinarith [sq_nonneg (u-v)]

theorem size_difference {p u v t : ℝ} (hp : 0 < p) (ht : 0 < t)
    (h : t*p ≤ u^2-v^2) (hs : (u+v)^2 ≤ 4*p) :
    t^2*p ≤ 4*(u-v)^2 := by
  have hx := mul_le_mul_of_nonneg_left hs (sq_nonneg (u-v))
  have hy : (t*p)^2 ≤ (u^2-v^2)^2 := by nlinarith [mul_pos ht hp]
  apply le_of_mul_le_mul_right _ hp
  nlinarith

theorem size_tails {a b L u : ℝ} (hu : 0 ≤ u) (h : a*b ≤ L)
    (ha : 0 ≤ a) :
    a*b ≤ L + a*u := by nlinarith

theorem size_lower {q E p T : ℝ} (hE : 0 ≤ E)
    (h0 : 0 ≤ p) (hT : q ≤ T) :
    p*q+(1-p)*E ≤ p*T+E := by nlinarith
#print axioms size_slack
#print axioms size_large
#print axioms size_separation
#print axioms size_quadratic
#print axioms size_Hellinger
#print axioms size_difference
#print axioms size_tails
#print axioms size_lower

end FWH
