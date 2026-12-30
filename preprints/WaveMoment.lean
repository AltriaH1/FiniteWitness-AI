import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp



/-!
Conditional identities for the distance response of an opposite pair
of planar timing aliases. The contact weights may have either sign.
We also record the sharp contact condition for a bounded phase error.
-/
open Finset
namespace WaveMoment
noncomputable section
set_option maxHeartbeats 1500000

variable {ι : Type*} [Fintype ι]

def moment (w v : ι → ℝ) := ∑ i, w i * v i

/-- Geometric derivative in phase units per unit inverse light time.
W is squared baseline, z its scalar projection onto the source. -/
def curvature (f W z : ℝ) := (f/2)*(z^2 - W)

theorem mirror (f a W z d : ℝ) (hp : f + a ≠ 0) (hm : f - a ≠ 0) :
    2 * curvature f W z - curvature (f+a) W (z + d/(f+a))
       - curvature (f-a) W (z - d/(f-a)) =
    -(f/((f+a)*(f-a)))*d^2 := by
  unfold curvature
  field_simp
  ring

/-- The matched correction contains only the signed second moment
of the frequency-adjusted change of direction, projected on the baseline. -/
theorem matched (w W z d : ι → ℝ) (f a : ℝ)
    (hp : f + a ≠ 0) (hm : f - a ≠ 0) :
    moment w (fun i =>
        2 * curvature f (W i) (z i)
        - curvature (f+a) (W i) (z i + d i/(f+a))
        - curvature (f-a) (W i) (z i - d i/(f-a))) =
    -(f/((f+a)*(f-a))) * moment w (fun i => (d i)^2) := by
  unfold moment
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  dsimp only
  rw [mirror f a (W i) (z i) (d i) hp hm]
  ring

theorem reference_only (w W z : ι → ℝ) (f : ℝ) :
    moment w (fun i => 2 * curvature f (W i) (z i)) =
      f * (moment w (fun i => (z i)^2) - moment w W) := by
  unfold moment
  rw [← sum_sub_distrib, mul_sum]
  apply sum_congr rfl
  intro i _
  unfold curvature
  ring

def form (X Y : ι → ℝ) (p q r : ℝ) : ι → ℝ :=
  fun i => p*(X i)^2 + 2*q*X i*Y i + r*(Y i)^2

theorem trace_formula (w X Y : ι → ℝ) (p q r : ℝ) :
    moment w (form X Y p q r) =
    p * moment w (fun i => (X i)^2) +
    2*q * moment w (fun i => X i*Y i) +
    r * moment w (fun i => (Y i)^2) := by
  simp only [moment,mul_sum,← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  unfold form
  ring

/-- All positions lie on a conic. Its linear and constant terms
are annihilated by the weights. -/
theorem conic (w X Y : ι → ℝ) (p q r a b c : ℝ)
    (h : ∀ i, form X Y p q r i = a*X i+b*Y i+c)
    (hx : moment w X = 0) (hy : moment w Y = 0) (hw : ∑ i, w i = 0) :
    p * moment w (fun i => (X i)^2) +
    2*q * moment w (fun i => X i*Y i) +
    r * moment w (fun i => (Y i)^2) = 0 := by
  rw [← trace_formula]
  calc
    _ = a * moment w X + b * moment w Y + c * ∑ i, w i := by
      simp only [moment, mul_sum, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      rw [h i]
      ring
    _ = 0 := by rw [hx, hy, hw]; ring

/-- With a positive definite conic, a nonzero moment has negative determinant. -/
theorem indefinite (p q r x y z : ℝ)
    (hr : 0 < r) (hpos : 0 < p*r-q^2)
    (h : p*x+2*q*y+r*z = 0) (nz : ¬ (x = 0 ∧ y = 0 ∧ z = 0)) :
    x*z-y^2 < 0 := by
  have e : r^2*(y^2-x*z) = (r*y+q*x)^2 + (p*r-q^2)*x^2 := by
    have t := congrArg (fun u : ℝ => r*x*u) h
    dsimp only at t
    linarith only [t]
  have k : 0 < (r*y+q*x)^2 + (p*r-q^2)*x^2 := by
    by_cases hx : x = 0
    · have hy : y ≠ 0 := by
        intro hy
        rw [hx,hy] at h
        have h0 : r*z = 0 := by linarith
        exact nz ⟨hx,hy,(mul_eq_zero.mp h0).resolve_left hr.ne'⟩
      rw [hx]
      simp only [mul_zero, add_zero, zero_pow (by decide : 2 ≠ 0)]
      exact sq_pos_of_ne_zero (mul_ne_zero hr.ne' hy)
    · exact add_pos_of_nonneg_of_pos (sq_nonneg _)
        (mul_pos hpos (sq_pos_of_ne_zero hx))
  rw [← e] at k
  have h1 := pos_of_mul_pos_right k (sq_nonneg r)
  linarith

theorem endpoints (h j ε e : ℝ) (hj : j = 1 ∨ j = -1)
    (he : |e| ≤ ε) (hk : |j*h + e| ≤ h - ε) : e = -j*ε := by
  rw [abs_le] at he hk
  rcases hj with hj|hj <;> rw [hj] at hk ⊢ <;> linarith

theorem signed_shift (a h σ e j t : ℝ) (ht : t-a=j*h) :
    (t + σ*e*(j-1)) - (a-σ*e) = j*(h+σ*e) := by
  linarith only [ht]

#print axioms matched
#print axioms reference_only
#print axioms conic
#print axioms indefinite
#print axioms endpoints
#print axioms signed_shift
end
end WaveMoment
