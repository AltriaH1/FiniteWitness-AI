import FWSpinBinomial
import Mathlib.Algebra.BigOperators.Intervals

noncomputable section
namespace FWSpin

open Finset

def v (l k : ℕ) : ℝ := B (l-k) * B k
def μ (l k : ℕ) : ℝ := B (l-k) * C k

theorem mirror (l : ℕ) (f : ℕ → ℝ) :
    (∑ k ∈ range (l+1), f (l-k)) = ∑ k ∈ range (l+1), f k := by
  simpa only [Nat.add_sub_cancel] using sum_range_reflect f (l+1)

theorem mu_pair (l k : ℕ) (hk : k ≤ l) :
    μ l k + μ l (l-k) = (2*l+2 : ℝ) * v l k := by
  unfold μ v C
  rw [Nat.sub_sub_self hk, Nat.cast_sub hk]
  ring

theorem mu_average (l : ℕ) :
    (∑ k ∈ range (l+1), μ l k) = (l+1 : ℝ) * ∑ k ∈ range (l+1), v l k := by
  have t : (∑ k ∈ range (l+1), (μ l k + μ l (l-k))) =
      ∑ k ∈ range (l+1), (2*l+2 : ℝ) * v l k :=
    sum_congr rfl fun k hk => mu_pair l k (Nat.le_of_lt_succ (mem_range.mp hk))
  rw [sum_add_distrib, mirror l (μ l), ← mul_sum] at t
  linarith only [t]

theorem bc_succ (n : ℕ) : (2*n+2 : ℝ) * B (n+1) = C n := by
  rw [B_step, mul_div_cancel₀ _ (by positivity), C, mul_comm]

theorem v_half (l k : ℕ) (hk : k ≤ l) :
    (2*((l+1:ℕ) : ℝ)-2*k)*v (l+1) k = μ l (l-k) := by
  unfold μ v
  rw [Nat.sub_sub_self hk, Nat.sub_add_comm hk, ← bc_succ (l-k), Nat.cast_sub hk]
  push_cast
  ring

theorem v_other (l k : ℕ) :
    (2*((k+1:ℕ) : ℝ))*v (l+1) (k+1) = μ l k := by
  unfold μ v
  rw [Nat.succ_sub_succ_eq_sub, ← bc_succ k]
  push_cast
  ring

theorem v_total (l : ℕ) : ∑ k ∈ range (l+1), v l k = 1 := by
  induction l with
  | zero => simp [v]
  | succ l ih =>
    have hp : 0 < 2 * ((l+1 : ℕ) : ℝ) := by positivity
    apply mul_left_cancel₀ hp.ne'
    calc
      _ = (∑ k ∈ range (l+1+1), (2*((l+1:ℕ) : ℝ)-2*k)*v (l+1) k) +
          ∑ k ∈ range (l+1+1), (2*(k:ℝ))*v (l+1) k := by
        rw [mul_sum, ← sum_add_distrib]
        apply sum_congr rfl
        intro k _
        ring
      _ = (∑ k ∈ range (l+1), μ l (l-k)) + ∑ k ∈ range (l+1), μ l k := by
        rw [sum_range_succ, sum_range_succ' (fun k => (2*(k:ℝ))*v (l+1) k)]
        simp only [sub_self, Nat.cast_zero, mul_zero, zero_mul, add_zero]
        congr 1
        · exact sum_congr rfl fun k hk => v_half l k (Nat.le_of_lt_succ (mem_range.mp hk))
        · exact sum_congr rfl fun k _ => v_other l k
      _ = _ := by
        rw [mirror l (μ l), mu_average, ih]
        push_cast
        ring

theorem mu_total (l : ℕ) : ∑ k ∈ range (l+1), μ l k = (l+1 : ℝ) := by
  rw [mu_average, v_total, mul_one]

def baseSum (l : ℕ) : ℝ := ∑ k ∈ range (l+1), v l k / (2*k+1)

theorem base_step (l : ℕ) : (2*l+3 : ℝ) * baseSum (l+1) = (2*l+2 : ℝ) * baseSum l := by
  unfold baseSum
  have h : (∑ k ∈ range (l+1+1), (2*((l+1:ℕ):ℝ)-2*k)*v (l+1) k / (2*k+1)) =
      (2*l+2 : ℝ) * (∑ k ∈ range (l+1), v l k / (2*k+1)) - 1 := by
    rw [sum_range_succ, sub_self, zero_mul, zero_div, add_zero]
    conv_rhs => rhs; rw [← v_total l]
    rw [mul_sum, ← sum_sub_distrib]
    apply sum_congr rfl
    intro k hk
    have hkl := Nat.le_of_lt_succ (mem_range.mp hk)
    rw [v_half l k hkl, μ, Nat.sub_sub_self hkl, C, v, Nat.cast_sub hkl]
    field_simp
    ring
  calc
    _ = (∑ k ∈ range (l+1+1), (2*((l+1:ℕ):ℝ)-2*k)*v (l+1) k / (2*k+1)) +
        ∑ k ∈ range (l+1+1), v (l+1) k := by
      rw [mul_sum, ← sum_add_distrib]
      apply sum_congr rfl
      intro k _
      push_cast
      field_simp
      ring
    _ = _ := by rw [h, v_total, sub_add_cancel]

theorem base_eval (l : ℕ) : C l * baseSum l = 1 := by
  induction l with
  | zero => simp [baseSum, v]
  | succ l ih =>
    rw [C_step, div_mul_eq_mul_div, div_eq_iff (by positivity)]
    rw [mul_assoc, base_step, mul_left_comm, ih]
    ring

#print axioms mirror
#print axioms mu_pair
#print axioms mu_average
#print axioms bc_succ
#print axioms v_half
#print axioms v_other
#print axioms v_total
#print axioms mu_total
#print axioms base_step
#print axioms base_eval

end FWSpin
