import Mathlib.Data.Real.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Data.Complex.Basic
namespace FWH
open scoped BigOperators ComplexConjugate
/-! Additional checks for the two optical paths, cost of a comparison
amplifier, bounds on a random subspace and the gain enclosure.
The channel dilation, optics and Haar identities are inputs on paper. -/

theorem two_support_odd (m j t : ℕ) (h : j+t=2*m+1) :
    (j ≤ m → m < t) ∧ (m < j → t ≤ m) := by omega

theorem two_support_even (m j t : ℕ) (h : j+t=2*m) :
    (j < m → m < t) ∧ (m < j → t < m) ∧ (j=m → t=m) := by omega

theorem two_distinct (m t : ℕ) (ht : t ≤ m) (hp : 0 < t) : m-t < m := by omega

theorem two_scale (v w : ℂ) (hv : v ≠ 0) :
    (w/v)*v=w ∧ (-Complex.I*(w/v))*v = -Complex.I*w := by
  have h := div_mul_cancel₀ w hv
  exact ⟨h,by rw [mul_assoc,h]⟩

theorem two_tie_real (x y : ℂ) (h : conj x = y) :
    (x+y).im=0 := by
  rw [← h]
  simp

theorem two_tie_scale (v w : ℝ) (hv : 0 < v) :
    (w/v)*v=w ∧ 2*((w/v)*v)^2=2*w^2 := by
  rw [div_mul_cancel₀ _ hv.ne']
  exact ⟨rfl,rfl⟩

theorem two_one_transition {p q c : ℝ} (hp : 0 < p)
    (hq : 0 < q) (hc : 0 < c) :
    4*p*q*c/(p*c+q)=4*q*c/(c+q/p) := by
  field_simp
  ring

theorem two_equal_parts {p q c : ℝ} (hp : 0 < p)
    (hq : 0 < q) (hc : 0 < c) :
    2*(4*p*q*(c/2)*(1/2)/(p*(c/2)+q/2))=4*p*q*c/(p*c+q) := by
  field_simp
  ring

theorem two_factor {u c : ℝ} (hu : 0 < u) (hc : 0 < c) :
    (c/(c+u/(1+u)))/(1+u)^2 =
    1/((1+u)*(1+(1+1/c)*u)) := by
  field_simp
  ring

theorem two_chord {u U a b y : ℝ} (hU : 0 < U) (hu : 0 ≤ u)
    (hb : b < a) (hy : y ≤ a+(b-a)*u/U) :
    u*y/2 ≤ U*a^2/(8*(a-b)) := by
  have h1 : U*y ≤ U*a+(b-a)*u := by
    rw [← sub_le_iff_le_add', le_div_iff₀ hU] at hy
    nlinarith
  have h2 : 0 < a-b := sub_pos.mpr hb
  rw [le_div_iff₀ (by positivity)]
  apply le_of_mul_le_mul_left _ hU
  nlinarith [sq_nonneg (U*a-2*u*(a-b)),
    mul_le_mul_of_nonneg_left h1 (mul_nonneg hu h2.le)]

theorem modes_commutator {d h : ℝ} (hh : 0 < h) (hd : d+h=1) :
    (d/h)*d-(d/h-1)=h := by
  field_simp
  nlinarith

theorem modes_vacuum {d h : ℝ} (hh : 0 < h) (hd : d+h=1) :
    1+(d/h-1)/h=(d/h)^2 := by
  have he : d=1-h := by linarith
  rw [he]
  field_simp
  ring

theorem modes_flag {p q w : ℝ} (hp : 0 ≤ p)
    (h : w^2*p ≤ q) : (w*p)^2 ≤ p*q := by
  have h1 := mul_le_mul_of_nonneg_left h hp
  nlinarith

theorem modes_rank {D A B r : ℝ} (hd : 1 < D)
    (ha : 0 < A) (hb : B ≤ A) (hr : r ≤ B) :
    (D*r/A-1)/(D-1) ≤ B/A := by
  rw [div_le_iff₀ (by linarith)]
  rw [div_mul_eq_mul_div, le_div_iff₀ ha, sub_mul, div_mul_cancel₀ _ ha.ne']
  nlinarith [mul_le_mul_of_nonneg_left hr (by linarith : 0 ≤ D)]

theorem modes_diagonal {D A B : ℝ} (hd : 0 < D)
    (ha : 0 < A) (hb : 0 < B) :
    D/(D+1)*(1/A+1/B)-1/B ≤ 1/A := by
  rw [sub_le_iff_le_add]
  have h : D/(D+1) ≤ 1 := (div_le_one (by positivity)).2 (by linarith)
  exact mul_le_of_le_one_left (by positivity) h

theorem modes_off_diagonal {D A x : ℝ} (hd : 2 ≤ D) (ha : 0 < A)
    (hx : 0 ≤ x) : (D/A-x)/(D-1) ≤ 2/A := by
  rw [div_le_iff₀ (by linarith)]
  rw [div_mul_eq_mul_div, le_div_iff₀ ha, sub_mul, div_mul_cancel₀ _ ha.ne']
  nlinarith

theorem modes_binary {c d : ℝ} (hc : 0 ≤ c) (h : c ≤ d) :
    c^2 ≤ 2*c*d-c^2 := by nlinarith
#print axioms two_support_odd
#print axioms two_support_even
#print axioms two_distinct
#print axioms two_scale
#print axioms two_tie_real
#print axioms two_tie_scale
#print axioms two_one_transition
#print axioms two_equal_parts
#print axioms two_factor
#print axioms two_chord
#print axioms modes_commutator
#print axioms modes_vacuum
#print axioms modes_flag
#print axioms modes_rank
#print axioms modes_diagonal
#print axioms modes_off_diagonal
#print axioms modes_binary
end FWH
