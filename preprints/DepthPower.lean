import DepthReflect
import DepthCoeff
import Mathlib.Tactic.LinearCombination

/-! Coefficients of (1-X)^(-s). The shift identity and the
constant series give the formal interpretation for integer s. -/
noncomputable section
namespace Depth
set_option maxHeartbeats 2000000

def jet (s : ℝ) (j : ℕ) := rising s j / (j.factorial:ℝ)

theorem jet_start (s : ℝ) : jet s 0 = 1 := by
  simp [jet, rising]

theorem jet_identity (j : ℕ) : jet 0 (j+1) = 0 := by
  have ht : rising 0 (j+1) = 0 := by
    induction j with
    | zero => simp [rising]
    | succ j ih => rw [rising, ih, mul_zero]
  simp [jet,ht]

theorem jet_step (s : ℝ) (j : ℕ) :
    jet s (j+1) * ((j:ℝ)+1) = (s+j) * jet s j := by
  have hp : 0 < (j.factorial : ℝ) := by exact_mod_cast Nat.factorial_pos j
  unfold jet
  rw [rising, Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ]
  field_simp
  ring

theorem jet_shift (s : ℝ) (j : ℕ) :
    jet (s-1) (j+1) = jet s (j+1) - jet s j := by
  have hr : rising (s-1) (j+1) = (s-1) * rising s j := by
    induction j with
    | zero => simp [rising]
    | succ j ih =>
      rw [rising, ih, rising, Nat.cast_succ]
      ring
  have hp : 0 < (j.factorial : ℝ) := by exact_mod_cast Nat.factorial_pos j
  unfold jet
  rw [hr, rising, Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ]
  field_simp
  ring

theorem jet_nonneg {s : ℝ} (h : 0 ≤ s) (j : ℕ) : 0 ≤ jet s j := by
  have he := rising_dominate (t := s) (s := s) (abs_of_nonneg h).le j
  exact div_nonneg ((abs_nonneg _).trans he) (by positivity)

theorem jet_negative (r j : ℕ) :
    jet (-(r:ℝ)) j = (-1:ℝ)^j * r.choose j := by
  induction j with
  | zero => simp [jet_start]
  | succ j ih =>
    apply mul_right_cancel₀ (show (j:ℝ)+1 ≠ 0 by positivity)
    rw [jet_step, ih, pow_succ]
    by_cases hj : j ≤ r
    · have he : (r.choose (j+1) : ℝ) * ((j:ℝ)+1) = (r.choose j : ℝ) * (r-j:ℝ) := by
        have h := congrArg (fun i : ℕ => (i:ℝ)) (Nat.choose_succ_right_eq r j)
        dsimp only at h
        rw [Nat.cast_mul, Nat.cast_succ, Nat.cast_mul, Nat.cast_sub hj] at h
        exact h
      linear_combination ((-1:ℝ)^j)*he
    · rw [Nat.choose_eq_zero_of_lt (by omega : r<j),
          Nat.choose_eq_zero_of_lt (by omega : r<j+1)]
      simp

theorem jet_positive {b : ℕ} (hb : 0 < b) (j : ℕ) :
    jet b j = (small b j : ℝ) := by
  induction j with
  | zero => simp [jet_start, small]
  | succ j ih =>
    apply mul_right_cancel₀ (show (j:ℝ)+1 ≠ 0 by positivity)
    rw [jet_step, ih]
    have eq := Nat.choose_mul_succ_eq (b+j-1) (b-1)
    rw [show b+j-1+1-(b-1)=j+1 by omega, show b+j-1+1=b+j by omega] at eq
    have h : (small b j : ℝ)*(b+(j:ℝ)) = (small b (j+1) : ℝ)*(j+1:ℝ) := by
      unfold small
      rw [show b+(j+1)-1=b+j by omega]
      exact_mod_cast eq
    rwa [mul_comm ((b:ℝ)+j)]

#print axioms jet_start
#print axioms jet_identity
#print axioms jet_step
#print axioms jet_shift
#print axioms jet_nonneg
#print axioms jet_negative
#print axioms jet_positive
end Depth
