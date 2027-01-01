import FWSpinMoments

noncomputable section
namespace FWSpin

open Finset

def den (i k : ℕ) : ℝ := 2*k+1-2*i
def F (l i : ℕ) : ℝ := ∑ k ∈ range (l+1), μ l k / den i k
def G (l i : ℕ) : ℝ := ∑ k ∈ range (l+1), μ l k / den i k ^ 2

theorem den_ne (i k : ℕ) : den i k ≠ 0 := by
  unfold den
  apply sub_ne_zero.mpr
  exact_mod_cast (show 2*k+1 ≠ 2*i by omega)

theorem F_base (l : ℕ) : F l 0 = 1 := by
  unfold F
  apply Eq.trans _ (v_total l)
  apply sum_congr rfl
  intro k _
  simp only [den, μ, v, C, Nat.cast_zero, mul_zero, sub_zero]
  field_simp
  ring

theorem G_base (l : ℕ) : C l * G l 0 = 1 := by
  apply Eq.trans _ (base_eval l)
  congr 1
  unfold G baseSum
  apply sum_congr rfl
  intro k _
  simp only [den, μ, v, C, Nat.cast_zero, mul_zero, sub_zero]
  field_simp
  ring

def leftFac (l k : ℕ) : ℝ := (2*k+3)*(2*l-2*k : ℝ)
def rightFac (l k : ℕ) : ℝ := 2*k*(2*l-2*k+1 : ℝ)
def slope (l i : ℕ) : ℝ := (2*l : ℝ)-4*i-1

theorem mu_step (l k : ℕ) (hk : k < l) :
    μ l k * leftFac l k = μ l (k+1) * rightFac l (k+1) := by
  obtain ⟨a,ha⟩ := Nat.exists_eq_add_of_le hk
  rw [ha, μ, μ, leftFac, rightFac, show k+1+a-k = a+1 by omega,
    show k+1+a-(k+1) = a by omega, B_step, C_step]
  push_cast
  field_simp
  ring

theorem shift_sum (l i : ℕ) (t : ℝ → ℝ) :
    ∑ k ∈ range (l+1), μ l k * leftFac l k / t (den i k) =
    ∑ k ∈ range (l+1), μ l k * rightFac l k / t (den (i+1) k) := by
  rw [sum_range_succ, sum_range_succ' (fun k => μ l k * rightFac l k / t (den (i+1) k))]
  have hl : leftFac l l = 0 := by simp [leftFac]
  have hr : rightFac l 0 = 0 := by simp [rightFac]
  rw [hl, hr, mul_zero, mul_zero, zero_div, zero_div, add_zero, add_zero]
  apply sum_congr rfl
  intro k hk
  rw [mu_step l k (mem_range.mp hk), show den (i+1) (k+1) = den i k by
    unfold den; push_cast; ring]

def coefA (l i : ℕ) : ℝ := (2*i+2 : ℝ)*(2*l+1-2*i)
def coefD (l i : ℕ) : ℝ := (2*i+1 : ℝ)*(2*l-2*i)

theorem first_step (l i : ℕ) :
    coefA l i * F l i - coefD l i * F l (i+1) = 2*(l+1 : ℝ) := by
  have h := shift_sum l i (fun d => d)
  have r :
      coefA l i * F l i - coefD l i * F l (i+1) - 2*(l+1 : ℝ) =
      (∑ k ∈ range (l+1), μ l k * leftFac l k / den i k) -
      (∑ k ∈ range (l+1), μ l k * rightFac l k / den (i+1) k) := by
    conv_lhs => rhs; rhs; rw [← mu_total l]
    unfold F
    rw [mul_sum, mul_sum, mul_sum, ← sum_sub_distrib, ← sum_sub_distrib,
      ← sum_sub_distrib]
    apply sum_congr rfl
    intro k _
    have a := den_ne i k
    have b := den_ne (i+1) k
    field_simp
    unfold coefA coefD leftFac rightFac den
    push_cast
    ring
  exact sub_eq_zero.mp (r.trans (sub_eq_zero.mpr h))

theorem second_step (l i : ℕ) :
    coefA l i * G l i - coefD l i * G l (i+1) =
      slope l i * (F l (i+1) - F l i) := by
  have h := shift_sum l i (fun d => d^2)
  have r :
      coefA l i * G l i - coefD l i * G l (i+1) - slope l i * (F l (i+1) - F l i) =
      (∑ k ∈ range (l+1), μ l k * leftFac l k / den i k ^ 2) -
      (∑ k ∈ range (l+1), μ l k * rightFac l k / den (i+1) k ^ 2) := by
    unfold F G
    rw [mul_sub, mul_sum, mul_sum, mul_sum, mul_sum, ← sum_sub_distrib,
      ← sum_sub_distrib, ← sum_sub_distrib, ← sum_sub_distrib]
    apply sum_congr rfl
    intro k _
    have a := den_ne i k
    have b := den_ne (i+1) k
    field_simp
    unfold coefA coefD leftFac rightFac den slope
    push_cast
    ring
  exact sub_eq_zero.mp (r.trans (sub_eq_zero.mpr h))

#print axioms den_ne
#print axioms F_base
#print axioms G_base
#print axioms mu_step
#print axioms shift_sum
#print axioms first_step
#print axioms second_step

end FWSpin
