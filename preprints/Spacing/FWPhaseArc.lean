import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Algebra.Ring.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Set
noncomputable section
namespace Prism

/-- Strict increase of successive secant slopes without differentiation. -/
theorem higher_power {x y z : ℝ} (hx : 0 ≤ x) (hy : x < y) (hz : y < z)
    (n : ℕ) :
    (y^(n+2)-x^(n+2))*(z-y) < (z^(n+2)-y^(n+2))*(y-x) := by
  induction n with
  | zero =>
    have h := mul_pos (mul_pos (sub_pos.mpr hy) (sub_pos.mpr hz)) (sub_pos.mpr (hy.trans hz))
    norm_num
    linarith only [h]
  | succ m ih =>
    have a := mul_nonneg hx (sub_nonneg.mpr ih.le)
    have b := mul_pos (mul_pos (sub_pos.mpr (hy.trans hz))
      (sub_pos.mpr (pow_lt_pow_left₀ hz (hx.trans hy.le) (by omega : m+2 ≠ 0))))
      (sub_pos.mpr hy)
    have e : m+1+2 = (m+2)+1 := by omega
    rw [e, pow_succ x (m+2), pow_succ y (m+2), pow_succ z (m+2)]
    linarith only [a,b]

def arc (a b c : ℝ) (x : ℝ) := a+b*x^25-c*x

theorem arc_continuous (a b c : ℝ) : Continuous (arc a b c) := by
  exact (continuous_const.add (continuous_const.mul (continuous_id.pow 25))).sub
    (continuous_const.mul continuous_id)

theorem arc_convex {a b c x y z : ℝ} (hb : 0 < b) (hx : 0 ≤ x) (hy : x < y) (hz : y < z) :
    (arc a b c y-arc a b c x)*(z-y) < (arc a b c z-arc a b c y)*(y-x) := by
  have t := higher_power hx hy hz 23
  norm_num at t
  unfold arc
  linarith only [mul_lt_mul_of_pos_left t hb]

theorem arc_regions {a b c l r : ℝ} (hb : 0 < b) (hl : 0 < l) (hr : l < r)
    (h₀ : arc a b c l = 0) (h₁ : arc a b c r = 0) :
    (∀ x, 0 ≤ x → x < l → 0 < arc a b c x) ∧
    (∀ x, l < x → x < r → arc a b c x < 0) ∧
    (∀ x, r < x → 0 < arc a b c x) := by
  refine ⟨?_,?_,?_⟩
  · intro x hx h
    have H := arc_convex (a:=a) (c:=c) hb hx h hr
    rw [h₀,h₁] at H
    by_contra! hp
    linarith only [H, mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hr.le)]
  · intro x hx h
    have H := arc_convex (a:=a) (c:=c) hb hl.le hx h
    rw [h₀,h₁] at H
    by_contra! hp
    linarith only [H, mul_nonneg hp (sub_nonneg.mpr hr.le)]
  intro x h
  have H := arc_convex (a:=a) (c:=c) hb hl.le hr h
  rw [h₀,h₁] at H
  by_contra! hp
  linarith only [H, mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hr.le)]

#print axioms higher_power
#print axioms arc_continuous
#print axioms arc_convex
#print axioms arc_regions

end Prism
