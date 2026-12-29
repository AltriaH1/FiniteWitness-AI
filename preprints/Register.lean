import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Algebra for angular reconstruction. The rank and physical factorization
hypotheses enter explicitly. No statement about the generic rank of a
Newtonian solution is formalized here.
-/
namespace Register
noncomputable section
set_option maxHeartbeats 1500000

def odds (x : ℝ) := x/(1-x)
def link (x y : ℝ) := -y/(1-x)

theorem linkValue (x y : ℝ) (hx : x < 1) :
    (x*(1-x))*link x y = -x*y := by
  have h := (sub_pos.mpr hx).ne'
  unfold link
  field_simp
  ring

theorem pairValue (x y : ℝ) :
    link x y * link y x = odds x * odds y := by
  unfold link odds
  rw [div_mul_div_comm, div_mul_div_comm, neg_mul_neg,mul_comm y x]

theorem triangle (a b c : ℝ) (hb : b ≠ 0) (hc : c ≠ 0) :
    (a*b)*(a*c)/(b*c) = a^2 := by
  field_simp
  ring

theorem positiveOdds (x : ℝ) (hx : 0 < x) (h : x < 1) :
    0 < odds x := by
  exact div_pos hx (sub_pos.mpr h)

theorem recoverMass (x : ℝ) (hx : x < 1) :
    odds x/(1+odds x) = x := by
  have h : 1-x ≠ 0 := (sub_pos.mpr hx).ne'
  have t : 1+odds x = 1/(1-x) := by
    unfold odds
    field_simp
  rw [t]
  unfold odds
  field_simp

theorem recoverPositive (a b c r s t : ℝ) (ha : 0 < a) (hr : 0 < r)
    (hb : b ≠ 0) (hc : c ≠ 0) (hs : s ≠ 0) (ht : t ≠ 0)
    (h1 : a*b = r*s) (h2 : a*c = r*t) (h3 : b*c = s*t) :
    a = r := by
  have eq : a^2=r^2 := by
    rw [← triangle a b c hb hc, ← triangle r s t hs ht,h1,h2,h3]
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp eq with v|v
  · exact v
  · linarith

theorem triangleMetric (u v w : ℝ) (hv : v ≠ 0) (hw : w ≠ 0) :
    -((-u*v)*(-u*w))/(-v*w) = u^2 := by
  field_simp
  ring

theorem fraction (u L M x : ℝ) (hm : M ≠ 0) (hL : L ≠ 0)
    (hx : x ≠ 0) (hu : M*u^2 = x^2*L^2) :
    u^2/(x*L^2) = x/M := by
  apply (div_eq_div_iff (mul_ne_zero hx (pow_ne_zero 2 hL)) hm).mpr
  linear_combination hu

theorem rankLoss (x y h : ℝ) (hh : h ≠ 0) :
    (x*h)*(y/h) = x*y := by
  field_simp
  ring

section Stacked
variable {V W : Type} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

theorem blockSolution (a b : ℝ) (ha : a < 1)
    (C : V →ₗ[ℝ] W) (G H T : V →ₗ[ℝ] V) (h : ∀ v, G (T v) = H v) (x : V) :
    (a*(1-a)) • C (G ((link a b) • T x)) = (-a*b) • C (H x) := by
  rw [map_smul,h,map_smul,smul_smul,linkValue a b ha]

theorem uniqueTransfer (a b : ℝ) (ha : a < 1)
    (C : V →ₗ[ℝ] W) (G H T : V →ₗ[ℝ] V) (h : ∀ v, G (T v) = H v)
    (hi : Function.Injective (fun v => (a*(1-a)) • C (G v)))
    (x y : V) (hy : (a*(1-a)) • C (G y) = (-a*b) • C (H x)) :
    y = link a b • T x := by
  apply hi
  exact hy.trans (blockSolution a b ha C G H T h x).symm

theorem composition (a b : ℝ) (T S : V →ₗ[ℝ] V)
    (h : ∀ v, T (S v) = v) (x : V) :
    link a b • T (link b a • S x) = (odds a*odds b) • x := by
  rw [map_smul,h,smul_smul,pairValue]

theorem unscale (a b : ℝ) (ha : a < 1) (hb : b ≠ 0) (T : V →ₗ[ℝ] V) (x : V) :
    (-(1-a)/b) • (link a b • T x) = T x := by
  have h := (sub_pos.mpr ha).ne'
  have hc : (-(1-a)/b) * link a b = 1 := by
    unfold link
    field_simp
    ring
  rw [smul_smul,hc,one_smul]

theorem twoOrigins (K : V →ₗ[ℝ] W) (h : Function.Injective K)
    (x y : V) (c : W) (hx : K x = -c) (hy : K y = -c) :
    x = y := by
  exact h (hx.trans hy.symm)

end Stacked

theorem edgeRelation (a b c : ℝ) (hb : b ≠ 0) :
    (a/b)*(b/c) = a/c := by
  rw [div_mul_div_comm,mul_comm b c, mul_div_mul_right a c hb]

theorem squareGap (x y b c : ℝ) (hx : x ≠ 0) (hy : y ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    x/(b*y^3) - y/(c*x^3) = (c*x^4 - b*y^4)/(b*c*x^3*y^3) := by
  field_simp
  ring

theorem timeRate (u v s t : ℝ) (k : t ≠ 0) (hu : u=s*t) :
    u/(v*t) = s/v := by
  rw [hu]
  exact mul_div_mul_right s v k

theorem wedgeClock (a b u v t : ℝ) :
    a*(t*v)-b*(t*u)=t*(a*v-b*u) := by
  ring

end
end Register
