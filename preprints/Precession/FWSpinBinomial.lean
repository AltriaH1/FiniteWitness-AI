import Mathlib.Data.Nat.Choose.Central
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr

/- Central binomial ratios for uniform precession. -/
noncomputable section
namespace FWSpin

def B (n : ℕ) : ℝ := (n.centralBinom : ℝ) / 4 ^ n
def C (n : ℕ) : ℝ := (2 * n + 1 : ℝ) * B n
def K (s : ℕ) : ℕ := 2*s+1

@[simp] theorem K_cast (s : ℕ) : (K s : ℝ) = 2*s+1 := by
  unfold K
  push_cast
  rfl

theorem K_pos (s : ℕ) : 0 < (K s : ℝ) := by rw [K_cast]; positivity

theorem B_pos (n : ℕ) : 0 < B n := by
  have := Nat.centralBinom_pos n
  unfold B
  positivity

theorem C_pos (n : ℕ) : 0 < C n := by
  have := B_pos n
  unfold C
  positivity

@[simp] theorem B_zero : B 0 = 1 := by simp [B]

@[simp] theorem C_zero : C 0 = 1 := by simp [C]

theorem B_step (n : ℕ) : B (n + 1) = B n * (2*n+1) / (2*n+2) := by
  have h : ((n : ℝ) + 1) * (n + 1).centralBinom = 2*(2*n+1)*(n.centralBinom : ℝ) := by
    exact_mod_cast Nat.succ_mul_centralBinom_succ n
  unfold B
  rw [pow_succ]
  field_simp
  linarith only [congrArg (fun x : ℝ => 4^n * x) h]

theorem C_step (n : ℕ) : C (n + 1) = C n * (2*n+3) / (2*n+2) := by
  unfold C
  rw [B_step, Nat.cast_add, Nat.cast_one]
  ring

theorem B_anti : StrictAnti B := by
  apply strictAnti_nat_of_succ_lt
  intro n
  rw [B_step, div_lt_iff₀ (by positivity)]
  linarith [B_pos n]

theorem C_mono : StrictMono C := by
  apply strictMono_nat_of_lt_succ
  intro n
  rw [C_step, lt_div_iff₀ (by positivity)]
  linarith [C_pos n]

theorem B_lo : Monotone (fun n : ℕ => (4*n+1 : ℝ) * B n ^ 2) := by
  apply monotone_nat_of_le_succ
  intro n
  rw [B_step, Nat.cast_add, Nat.cast_one]
  rw [div_pow, ← mul_div_assoc, le_div_iff₀ (by positivity)]
  linarith only [sq_nonneg (B n)]

theorem B_hi : Antitone (fun n : ℕ => (3*n+1 : ℝ) * B n ^ 2) := by
  apply antitone_nat_of_succ_le
  intro n
  rw [B_step, Nat.cast_add, Nat.cast_one]
  rw [div_pow, ← mul_div_assoc, div_le_iff₀ (by positivity)]
  linarith only [mul_nonneg (Nat.cast_nonneg (α := ℝ) n) (sq_nonneg (B n))]

theorem C_lo {a b : ℕ} (h : a ≤ b) :
    (5*a+4 : ℝ) * C b ^ 2 ≥ (5*b+4 : ℝ) * C a ^ 2 := by
  have h' : Monotone (fun n : ℕ => C n ^ 2 / (5*n+4)) := by
    apply monotone_nat_of_le_succ
    intro n
    rw [C_step, Nat.cast_add, Nat.cast_one]
    rw [div_pow, div_le_div_iff₀ (by positivity) (by positivity), div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
    linarith only [mul_nonneg (Nat.cast_nonneg (α := ℝ) n) (sq_nonneg (C n))]
  have hh := (div_le_div_iff₀ (by positivity) (by positivity)).mp (h' h)
  linarith only [hh]

theorem C_hi {a b : ℕ} (h : a ≤ b) :
    (4*a+3 : ℝ) * C b ^ 2 ≤ (4*b+3 : ℝ) * C a ^ 2 := by
  have h' : Antitone (fun n : ℕ => C n ^ 2 / (4*n+3)) := by
    apply antitone_nat_of_succ_le
    intro n
    rw [C_step, Nat.cast_add, Nat.cast_one]
    rw [div_pow, div_le_div_iff₀ (by positivity) (by positivity), div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    linarith only [sq_nonneg (C n)]
  have hh := (div_le_div_iff₀ (by positivity) (by positivity)).mp (h' h)
  linarith only [hh]

#print axioms K_cast
#print axioms K_pos
#print axioms B_pos
#print axioms C_pos
#print axioms B_zero
#print axioms C_zero
#print axioms B_step
#print axioms C_step
#print axioms B_anti
#print axioms C_mono
#print axioms B_lo
#print axioms B_hi
#print axioms C_lo
#print axioms C_hi

end FWSpin
