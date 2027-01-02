import Mathlib.Data.Real.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
namespace FWH
/-! Scalar and two-coordinate algebra for a photon cutoff.
The dilation and the Hilbert-space projections are in the paper. -/

theorem cutoff_reflection (a b x y : ℝ) :
    (a*x+b*y)^2+(b*x-a*y)^2=(a^2+b^2)*(x^2+y^2) := by ring

theorem cutoff_box {K u : ℝ} (hl : 1 ≤ u) (hh : u ≤ K) :
    u+K/u ≤ K+1 := by
  have h : 0 < u := by linarith
  rw [← le_sub_iff_add_le', div_le_iff₀ h]
  nlinarith [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hh)]

theorem cutoff_norm {K u v s : ℝ} (hu : 1 ≤ u) (hv : 1 ≤ v) (hu' : u ≤ K)
    (hv' : v ≤ K) (hs : s^2 = u*v) :
    ((u-v)/(u+v))^2+(s*(2/(u+v)-2/(K+1)))^2 ≤ ((K-1)/(K+1))^2 := by
  have ha : 0 < u := by linarith
  have hb : 0 < v := by linarith
  have hk : 0 < K := by linarith
  have h : 0 ≤ 2*(K+1)-(u+K/u)-(v+K/v) := by
    linarith [cutoff_box hu hu', cutoff_box hv hv']
  rw [mul_pow, hs]
  have he :
      ((K-1)/(K+1))^2 - (((u-v)/(u+v))^2+u*v*(2/(u+v)-2/(K+1))^2) =
        4*u*v/((K+1)^2*(u+v))*(2*(K+1)-(u+K/u)-(v+K/v)) := by
    field_simp
    ring
  rw [← sub_nonneg, he]
  exact mul_nonneg (by positivity) h

theorem cutoff_diagonal {K u : ℝ} (hl : 1 ≤ u) (hh : u ≤ K) :
    (1-2*u/(K+1))^2 ≤ ((K-1)/(K+1))^2 := by
  have hp : 0 < K+1 := by linarith
  field_simp
  apply div_le_div_of_nonneg_right _ (by positivity)
  nlinarith [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hh)]

theorem cutoff_project {a b c d f g x y t : ℝ}
    (hf : f = a+c^2) (hg : g = b+d^2) (hz : y ≤ t*x+c*d) :
    a+b+2*y ≤ f+g+2*t*x := by
  nlinarith [sq_nonneg (c-d)]

theorem cutoff_dual {l m a b t : ℝ}
    (ha : a^2=1-l^2) (hb : b^2=1-m^2)
    (ha' : 0 < a) (hb' : 0 < b)
    (h : (l*b+m*a)^2 ≤ b^2+a^2+2*t*b*a) :
    l*m-a*b ≤ t := by
  apply le_of_mul_le_mul_right _ (mul_pos ha' hb')
  have h1 : (l*b+m*a)^2 = b^2 + a^2 + 2*(l*m-a*b)*(a*b) := by
    linear_combination b^2*ha + a^2*hb
  nlinarith

theorem cutoff_limit {D E B : ℝ} (hD : 0 < D) (hE : 0 ≤ E) (hB : 1 < B) :
    1/B < (D-E)/(D+E) ↔ (B+1)*E < (B-1)*D := by
  have hb : 0 < B := by linarith
  rw [div_lt_div_iff₀ hb (by positivity)]
  constructor <;> intro h <;> nlinarith

theorem cutoff_two_photons :
    let p : ℝ := 50/51
    let q : ℝ := 50/51^2
    let H := 4*p*q*(13/20)^2/(p*((13/20)^2+(7/20)^2)+q)
    78/100000 < ((3:ℝ)/4*H-2/50)/4 := by norm_num

theorem cutoff_four_photons :
    let p : ℝ := 42/43
    let q : ℝ := 42/43^2
    let H := 4*p*q*(13/20)^4/(p*((13/20)^4+(7/20)^4)+q)
    21/10000 < ((3:ℝ)/4*H-2/42)/4 := by norm_num

#print axioms cutoff_reflection
#print axioms cutoff_box
#print axioms cutoff_norm
#print axioms cutoff_diagonal
#print axioms cutoff_project
#print axioms cutoff_dual
#print axioms cutoff_limit
#print axioms cutoff_two_photons
#print axioms cutoff_four_photons

end FWH
