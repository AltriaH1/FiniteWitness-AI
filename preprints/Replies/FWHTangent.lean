import Mathlib.Data.Real.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
namespace FWH
/-! Two-level reduction. x and y are the two excess inverse weights.
This file checks scalar identities, not the operator-square argument. -/

theorem reply_product {b z : ℝ} (hb : 1 < b) (hz : 1 ≤ z) (he : z < b) :
    ((b-1/b)/(b-1/z)-1)*((b-1/b)/(b-z)-1)=1/b^2 := by
  have hp : 0 < b := by linarith
  have hq : 0 < z := by linarith
  have hl : 0 < b-z := by linarith
  have hd : 0 < b*z-1 := by nlinarith
  have eq : b-1/z = (b*z-1)/z := by field_simp
  rw [eq, div_div_eq_mul_div]
  field_simp
  ring

theorem reply_odds {x y a b : ℝ} (hx : 0 < x) (hy : 0 < y) :
    1 < a/(1+x)+b/(1+y) ↔ (1-a+x)*(1-b+y) < a*b := by
  rw [div_add_div _ _ (show (1+x) ≠ 0 by positivity) (show (1+y) ≠ 0 by positivity)]
  rw [lt_div_iff₀ (by positivity)]
  constructor <;> intro h <;> nlinarith

theorem reply_slack {u v x y t : ℝ} (hx : 0 < x)
    (h : x*y=t^2) :
    (u*v+t)^2 ≤ (u^2+x)*(v^2+y) := by
  have hz : 0 ≤ (u*t-v*x)^2 := sq_nonneg _
  have hf : u^2*(x*y-t^2) = 0 := by rw [h]; ring
  apply le_of_mul_le_mul_left _ hx
  have hg : x*(x*y-t^2)=0 := by rw [h]; ring
  nlinarith

theorem reply_opt {u v t : ℝ} (hu : 0 < u) (hv : 0 < v) :
    (u^2+t*u/v)*(v^2+t*v/u)=(u*v+t)^2 := by
  field_simp
  ring

theorem reply_center {s r : ℝ} (hs : 0 ≤ s) (hs' : s ≤ 1)
    (hr : 0 ≤ r) (hr' : r ≤ 1) (x y : ℝ) :
    (s*x)^2+(r*y)^2 ≤ s*x^2+r*y^2 := by
  nlinarith [mul_nonneg (mul_nonneg hs (sub_nonneg.mpr hs')) (sq_nonneg x),
    mul_nonneg (mul_nonneg hr (sub_nonneg.mpr hr')) (sq_nonneg y)]

theorem reply_tangent_CS {s r A B a b : ℝ} (hs : 0 ≤ s) (hr : 0 ≤ r) :
    (s*A*a+r*B*b)^2 ≤ (s*A^2+r*B^2)*(s*a^2+r*b^2) := by
  nlinarith [mul_nonneg (mul_nonneg hs hr) (sq_nonneg (A*b-B*a))]

theorem reply_dilute {s p e : ℝ} (he : 0 ≤ e)
    (he1 : e*p ≤ 1) (hle : s ≤ p) :
    0 ≤ 1-e*s := by nlinarith

theorem reply_twice {p q u v : ℝ} (hv : 0 ≤ v)
    (ha : u^2=p*(1-q)) (hb : v^2=q*(1-p)) (hc : v ≤ u) (he : u+v ≤ 1) :
    (u-v)^2 ≤ p-q ∧ p-q ≤ u-v := by
  constructor <;> nlinarith

theorem reply_limit {x y p : ℝ} (hx : 0 < x) (hy : 0 < y) :
    1 < 2*p*x/(x+y) ↔ y < (2*p-1)*x := by
  rw [lt_div_iff₀ (by positivity)]
  constructor <;> intro h <;> nlinarith

#print axioms reply_product
#print axioms reply_odds
#print axioms reply_slack
#print axioms reply_opt
#print axioms reply_center
#print axioms reply_tangent_CS
#print axioms reply_dilute
#print axioms reply_twice
#print axioms reply_limit

end FWH
