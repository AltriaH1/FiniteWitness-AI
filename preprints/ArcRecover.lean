import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

noncomputable section
namespace ArcRecover
set_option maxHeartbeats 500000

/-- Smooth factorization of a speed about its longitudinal component.
    z is the squared length of the rescaled transverse component. -/
theorem speed_factor (p v z h : ℝ) (hp : 0 < p) (hv : 0 ≤ v)
    (he : v^2 = p^2 + h^2*z) :
    v = p + h^2 * (z/(v+p)) := by
  have hn : v+p ≠ 0 := by positivity
  have hh : (v-p)*(v+p)=h^2*z := by linarith only [he]
  rw [← mul_div_assoc,← hh, mul_div_cancel_right₀ _ hn]
  ring

/-- Both projected sums have the very same leading term. -/
theorem ratio_factor (p a b h d : ℝ) (hn : p+h^2*b ≠ 0) :
    d*((p+h^2*a)/(p+h^2*b)) = d + h^2*(d*(a-b)/(p+h^2*b)) := by
  field_simp
  ring

/-- Propagation of a contraction estimate with a consistency defect. -/
theorem contraction (a b : ℝ) (E : ℕ → ℝ) (ha : 0 ≤ a) (hu : a ≤ 1/2)
    (hb : 0 ≤ b) (hr : ∀ i, E (i+1) ≤ a*E i+b) (k : ℕ) :
    E k ≤ a^k*E 0+2*b := by
  induction k with
  | zero => simp only [pow_zero,one_mul]; linarith only [hb]
  | succ n ih =>
    rw [pow_succ]
    linarith only [hr n, mul_le_mul_of_nonneg_left ih ha, mul_le_mul_of_nonneg_right hu hb]

/-- Three collinear data at nominal knots 0,1,2. The middle datum has the
    opposite residual. The uncorrected fitted arc lengths both equal one. -/
def loss (e a b : ℝ) : ℝ :=
  (a-e)^2 + (a+b-(1-2*e))^2 + (a+2*b-(2+e))^2

theorem wrong_grid (e a b : ℝ) :
    loss e a b = loss e 0 1 + 3*(a+b-1)^2 + 2*(b-1)^2 := by
  unfold loss
  ring

theorem strict_grid (e a b : ℝ) (he : loss e a b ≤ loss e 0 1) :
    a = 0 ∧ b = 1 := by
  rw [wrong_grid e a b] at he
  have h : (a+b-1)^2 = 0 := by
    linarith only [he,sq_nonneg (a+b-1),sq_nonneg (b-1)]
  have k : (b-1)^2 = 0 := by
    linarith only [he,sq_nonneg (a+b-1),sq_nonneg (b-1)]
  have h1 := sq_eq_zero_iff.mp h
  have h2 := sq_eq_zero_iff.mp k
  constructor <;> linarith only [h1,h2]

theorem raw_lengths (e : ℝ) (hp : 0 < e) (hu : e < 1/3) :
    0 < (1-2*e)-e ∧ (1-2*e)-e < 1 ∧ 1 < (2+e)-(1-2*e) := by
  constructor
  · linarith
  constructor <;> linarith

end ArcRecover
end
#print axioms ArcRecover.speed_factor
#print axioms ArcRecover.ratio_factor
#print axioms ArcRecover.contraction
#print axioms ArcRecover.wrong_grid
#print axioms ArcRecover.strict_grid
#print axioms ArcRecover.raw_lengths
