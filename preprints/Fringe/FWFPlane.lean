import FWFBound
import Mathlib.Data.Real.Sqrt

/-! A linear certificate for a lower bound over the entire unknown mean
vector, without relying on an optimizer attaining the infimum. -/
open scoped BigOperators
namespace FWF
variable {O J : Type*} [Fintype O] [Fintype J]

theorem disk_dual (a b x y : ℝ) (u : a^2+b^2 ≤ 1) :
    a*x + b*y ≤ Real.sqrt (x^2+y^2) := by
  refine le_of_sq_le_sq ?_ (Real.sqrt_nonneg _)
  rw [Real.sq_sqrt (show 0 ≤ x^2+y^2 by positivity)]
  linarith only [sq_nonneg (a*y-b*x),
    mul_le_mul_of_nonneg_right u (show 0 ≤ x^2+y^2 by positivity)]

noncomputable def comp (x w : J → ℝ) : ℝ := ∑ j, x j*w j

noncomputable def size (x : O → J → ℝ) (c s : J → ℝ) : ℝ :=
  ∑ i, Real.sqrt ((comp (x i) c)^2 + (comp (x i) s)^2)

theorem slope_term (a b t : ℝ) (x g c s : J → ℝ) (ht : 0 ≤ t)
    (ab : a^2+b^2 ≤ 1) (hx : ∀ j, |x j| ≤ 1) :
    -(∑ j, |g j + t*(a*c j+b*s j)|) -
      t*Real.sqrt ((comp x c)^2+(comp x s)^2) ≤ ∑ j, g j*x j := by
  have u : ∑ j, -|g j + t*(a*c j+b*s j)| ≤
      ∑ j, (g j * x j + t * (a*(x j*c j)+b*(x j*s j))) := by
    apply Finset.sum_le_sum
    intro j _
    have h : |(g j + t*(a*c j+b*s j))*x j| ≤ |g j + t*(a*c j+b*s j)| := by
      rw [abs_mul]
      simpa only [mul_one] using mul_le_mul_of_nonneg_left (hx j)
        (abs_nonneg (g j + t*(a*c j+b*s j)))
    linarith only [(abs_le.mp h).1]
  rw [Finset.sum_neg_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
    Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum] at u
  have h := mul_le_mul_of_nonneg_left (disk_dual a b (comp x c) (comp x s) ab) ht
  unfold comp at *
  linarith only [u,h]

theorem certificate (A t value : ℝ) (x g : O → J → ℝ)
    (c s : J → ℝ) (a b : O → ℝ) (ht : 0 ≤ t)
    (ab : ∀ i, (a i)^2+(b i)^2 ≤ 1) (hx : ∀ i j, |x i j| ≤ 1)
    (tangent : A + (∑ i, ∑ j, g i j*x i j) ≤ value) :
    A - (∑ i, ∑ j, |g i j + t*(a i*c j + b i*s j)|) -
    t * size x c s ≤ value := by
  have h := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => slope_term (a i) (b i) t (x i) (g i) c s ht (ab i) (hx i))
  rw [Finset.sum_sub_distrib,Finset.sum_neg_distrib,← Finset.mul_sum] at h
  unfold size
  linarith only [h,tangent]

theorem pass (B t v α S target : ℝ)
    (plane : B-t*S ≤ v) (test : v ≤ α)
    (tpos : 0 < t) (cut : t*target < B-α) :
    target < S := by
  apply lt_of_mul_lt_mul_left _ tpos.le
  linarith

#print axioms disk_dual
#print axioms slope_term
#print axioms certificate
#print axioms pass

end FWF
