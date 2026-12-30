import SaddleBias

/-!
# The stationary design has positive curvature at the wrong fit

Here the first and second Taylor coefficients are given by exact
polynomial identities. No assertions about a numerical optimizer.
-/
noncomputable section
namespace Tilted
set_option maxHeartbeats 1600000

def lin (a x : ℝ) := 2*(x+a)/3
def rem (a t : ℝ) := 2*a*(t^2-2)/3+4*t*(t^2-2)

theorem coeff (a x t : ℝ) :
    R a x t = 1 + lin a x * t + 11/3*t^2 + t^3*rem a t := by
  unfold R W lin rem
  ring

theorem balancedScore (a : ℝ) :
    -(lin a (-1)+lin a 1)/2 = -2*a/3 := by
  unfold lin
  ring

theorem biasScore (a : ℝ) :
    -((1+a)/2 * lin a (-1)+(1-a)/2 * lin a 1) = 0 := by
  unfold lin
  ring

theorem meanSquare (a t : ℝ) :
    biased a t = (1+11/3*t^2+t^3*rem a t)^2 + (4:ℝ)/9*(1-a^2)*t^2 := by
  rw [weights,coeff,coeff]
  unfold lin
  ring

theorem expansion (a t : ℝ) :
    biased a t = 1 + (22/3 + (4:ℝ)/9*(1-a^2))*t^2 +
      t^3*(2*rem a t+t*(11/3+t*rem a t)^2) := by
  rw [meanSquare]
  ring

theorem curvature {a : ℝ} (ha : 0 < a) (hb : a < 1) :
    0 < 22/3 + (4:ℝ)/9*(1-a^2) := by
  nlinarith

theorem strictLocal {a t : ℝ} (ha : 0 < a) (hb : a < 1)
    (ht : -(1/8) ≤ t) (hu : t ≤ 1/8) (hn : t ≠ 0) :
    biased a 0 < biased a t := by
  have c1 : 0 ≤ 2-t^2 := by nlinarith
  have c2 : 2-t^2 ≤ 2 := by nlinarith
  have c3 : -(1:ℝ) ≤ (2*a/3+4*t) := by linarith
  have c4 : (2*a/3+4*t) ≤ 3/2 := by linarith
  have e : t*rem a t ≥ -(1:ℝ) := by
    have m : -(3:ℝ) ≤ rem a t := by
      unfold rem
      linarith only [mul_le_mul_of_nonneg_right c4 c1,c2]
    have n : rem a t ≤ 2 := by
      unfold rem
      linarith only [mul_le_mul_of_nonneg_right c3 c1,c2]
    rcases le_total 0 t with h|h
    · linarith only [mul_le_mul_of_nonneg_left m h,hu]
    · linarith only [mul_le_mul_of_nonpos_left n h,ht]
  have p : 1 < 1+11/3*t^2+t^3*rem a t := by
    linarith only [mul_le_mul_of_nonneg_right e (sq_nonneg t),sq_pos_of_ne_zero hn]
  rw [meanSquare,meanSquare]
  have m := mul_nonneg (show 0 ≤ 4/9*(1-a^2) by nlinarith) (sq_nonneg t)
  have q : 1 < (1+11/3*t^2+t^3*rem a t)^2 := by nlinarith
  norm_num
  linarith only [q,m]

theorem inefficient {a : ℝ} (ha : 0 < a) (hb : a < 1) :
    (0 < (1-a)/2 ∧ 0 < (1+a)/2) ∧
    (biased a 1 / (8/9) = 1-a) ∧
    (∀ t, J₀ t → t ≠ 1 → biased a 1 < biased a t) := by
  rw [equalityAtOne]
  refine ⟨⟨by linarith,by linarith⟩,?_,fun _ ht hn => unique ha hb ht hn⟩
  unfold value
  ring

#print axioms coeff
#print axioms balancedScore
#print axioms biasScore
#print axioms meanSquare
#print axioms expansion
#print axioms curvature
#print axioms strictLocal
#print axioms inefficient
end Tilted
