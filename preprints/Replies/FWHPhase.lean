import Mathlib.Data.Real.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
namespace FWH
/-! The angular argument and directed two-coordinate optimization.
The Gaussian integrals and the passage to a normal limit are external. -/

theorem phase_binomial (n k j : ℝ) :
    (n-k-j)*(n-k+j+1)-(k-j)*(k+j+1)=(n-2*k)*(n+1) := by ring

theorem phase_monotone {a c h k : ℝ} (hk : 0 ≤ k)
    (he : h ≤ k) (ha : a ≤ c) (hz : 0 ≤ a) : a*h ≤ c*k := by
  exact le_trans (mul_le_mul_of_nonneg_left he hz) (mul_le_mul_of_nonneg_right ha hk)

theorem phase_angular {a b u v : ℝ} (hu : u^2=(1+a)*(1+b))
    (hv : v^2=a*b) : (u-v)*(u+v)=1+a+b := by nlinarith

theorem phase_pair {s r p q : ℝ} (hs : 0 ≤ s) (hr : r ≤ s)
    (hq : 0 ≤ q) (hp : q ≤ p) :
    max (s*p) (r*q)+max (s*q) (r*p)=max (s*(p+q)) ((s+r)*p) := by
  have h : r*q ≤ s*p := le_trans (mul_le_mul_of_nonneg_right hr hq)
    (mul_le_mul_of_nonneg_left hp hs)
  rw [max_eq_left h]
  rcases le_total (s*q) (r*p) with h1|h1
  · rw [max_eq_right h1, max_eq_right (show s*(p+q) ≤ (s+r)*p by nlinarith)]
    ring
  · rw [max_eq_left h1, max_eq_left (show (s+r)*p ≤ s*(p+q) by nlinarith)]
    ring

theorem phase_trade {s r p q x : ℝ} (hx : 0 ≤ x) (hx1 : x ≤ 1) :
    s*p*x+r*q*(1-x) ≤ max (s*p) (r*q) := by
  nlinarith [mul_le_mul_of_nonneg_right (le_max_left (s*p) (r*q)) hx,
    mul_le_mul_of_nonneg_right (le_max_right (s*p) (r*q)) (sub_nonneg.mpr hx1)]

theorem phase_square (a b z : ℝ) :
    a^2+b^2-2*z*a*b = a^2*(1-z^2)+(b-z*a)^2 := by ring

theorem phase_regularizer {t m : ℝ} (ht : 0 < t) (he : t < 1)
    (hm : m ≤ 1-t) (h : 0 ≤ m) : t^2/(1-m^2) ≤ t := by
  have hp : 0 < 1-m^2 := by nlinarith
  rw [div_le_iff₀ hp]
  have h1 : t ≤ 1-m^2 := by nlinarith
  nlinarith

theorem phase_ratio (u v i j m k : ℝ) (hu : u=m+j) (hv : v=k+i) :
    i-j+u-v=m-k ∧ i+j-(u+v)/2 = (i+j-m-k)/2 ∧
      (m-k)+(v-u)/2=(i-j)+(u-v)/2 := by
  constructor
  · linarith
  constructor <;> linarith

theorem phase_shift {w : ℝ} (hw : 0 < w) (t z f : ℝ) :
    -(t^2)/(2*w^2) + f*(z+t-f*w^2) =
      -(t-f*w^2)^2/(2*w^2) + f*z-f^2*w^2/2 := by
  field_simp
  ring

theorem phase_integration (x y u v : ℝ) :
    (x-u)^2+(y-v)^2=2*((x+y)/2-(u+v)/2)^2+((x-y)-(u-v))^2/2 := by ring

theorem phase_complete {w h : ℝ} (hw : 0 < w) (hh : 0 < h) (x z : ℝ) :
    (x-z)^2/(8*w^2)+x^2/(2*h^2) =
      z^2/(2*(h^2+4*w^2))+(x*(h^2+4*w^2)-z*h^2)^2/(8*w^2*h^2*(h^2+4*w^2)) := by
  field_simp
  ring

#print axioms phase_binomial
#print axioms phase_monotone
#print axioms phase_angular
#print axioms phase_pair
#print axioms phase_trade
#print axioms phase_square
#print axioms phase_regularizer
#print axioms phase_ratio
#print axioms phase_shift
#print axioms phase_integration
#print axioms phase_complete

end FWH
