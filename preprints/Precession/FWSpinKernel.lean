import FWSpinShift
import FWSpinConstants

noncomputable section
namespace FWSpin

open Finset

def q (l i : ℕ) : ℝ := B i * C (l-i)
def kernel (l i j : ℕ) : ℝ :=
  Real.sqrt (q l i) * Real.sqrt (q l j) / den i (l-j)

theorem q_pos (l i : ℕ) : 0 < q l i := mul_pos (B_pos _) (C_pos _)

theorem q_step {l i : ℕ} (hi : i < l) :
    coefA l i * q l (i+1) = coefD l i * q l i := by
  obtain ⟨a,ha⟩ := Nat.exists_eq_add_of_le hi
  rw [ha, q, q, coefA, coefD, show i+1+a-i = a+1 by omega,
    show i+1+a-(i+1) = a by omega, B_step, C_step]
  push_cast
  field_simp
  ring

theorem F_one {l i : ℕ} (hi : i ≤ l) : F l i = 1 := by
  induction i with
  | zero => exact F_base _
  | succ i ih =>
    have hlt : (i : ℝ) < l := by exact_mod_cast (show i < l from hi)
    have hd : 0 < coefD l i := mul_pos (by positivity) (by linarith only [hlt])
    have h := first_step l i
    have hsub : coefA l i - coefD l i = 2*(l+1 : ℝ) := by unfold coefA coefD; ring
    rw [ih (by omega)] at h
    apply mul_left_cancel₀ hd.ne'
    linarith only [h, hsub]

theorem G_one {l i : ℕ} (hi : i ≤ l) : q l i * G l i = 1 := by
  induction i with
  | zero => simpa only [q, B_zero, Nat.sub_zero, one_mul] using G_base l
  | succ i ih =>
    have hlt : (i : ℝ) < l := by exact_mod_cast (show i < l from hi)
    have ha : 0 < coefA l i := mul_pos (by positivity) (by linarith only [hlt])
    have h := second_step l i
    rw [F_one hi, F_one (by omega), sub_self, mul_zero] at h
    apply mul_left_cancel₀ ha.ne'
    rw [← mul_assoc, q_step (show i < l from hi), mul_right_comm,
        ← sub_eq_zero.mp h, mul_right_comm, mul_assoc, ih (by omega)]

theorem mu_orth {l i j : ℕ} (hi : i ≤ l) (hj : j ≤ l) (hne : i ≠ j) :
    ∑ k ∈ range (l+1), μ l k / den i k / den j k = 0 := by
  have hd : (2*i-2*j : ℝ) ≠ 0 := by
    have hij : (i : ℝ) ≠ j := by exact_mod_cast hne
    intro h
    apply hij
    linarith only [h]
  apply mul_left_cancel₀ hd
  rw [mul_zero]
  apply Eq.trans _ (sub_eq_zero.mpr ((F_one hi).trans (F_one hj).symm))
  unfold F
  rw [mul_sum, ← sum_sub_distrib]
  apply sum_congr rfl
  intro k _
  have a := den_ne i k
  have b := den_ne j k
  field_simp
  unfold den
  ring

theorem kernel_sym {l i j : ℕ} (hi : i ≤ l) (hj : j ≤ l) :
    kernel l i j = kernel l j i := by
  unfold kernel den
  rw [Nat.cast_sub hj, Nat.cast_sub hi, mul_comm]
  congr 1
  ring

theorem kernel_pair {l k : ℕ} (hk : k ≤ l) (i j : ℕ) :
    kernel l i (l-k) * kernel l j (l-k) =
    Real.sqrt (q l i) * Real.sqrt (q l j) * (μ l k / den i k / den j k) := by
  unfold kernel
  rw [Nat.sub_sub_self hk]
  have he : Real.sqrt (q l (l-k))^2 = μ l k := by
    rw [Real.sq_sqrt (q_pos _ _).le, q, Nat.sub_sub_self hk, μ]
  rw [← he]
  ring

theorem kernel_orth {l i j : ℕ} (hi : i ≤ l) (hj : j ≤ l) :
    ∑ k ∈ range (l+1), kernel l i k * kernel l j k = if i = j then 1 else 0 := by
  calc
    _ = Real.sqrt (q l i) * Real.sqrt (q l j) *
        ∑ k ∈ range (l+1), μ l k / den i k / den j k := by
      rw [← mirror l (fun k => kernel l i k * kernel l j k), mul_sum]
      exact sum_congr rfl fun k hk => kernel_pair (Nat.le_of_lt_succ (mem_range.mp hk)) i j
    _ = _ := by
      by_cases h : i = j
      · subst j
        rw [if_pos rfl, Real.mul_self_sqrt (q_pos _ _).le, ← G_one hi]
        congr 1
        unfold G
        apply sum_congr rfl
        intro k _
        ring
      · rw [if_neg h, mu_orth hi hj h, mul_zero]

theorem kernel_zero (l : ℕ) : kernel l 0 0 = B l := by
  rw [kernel, Real.mul_self_sqrt (q_pos _ _).le, q, B_zero, one_mul, Nat.sub_zero, den,
    Nat.cast_zero, mul_zero, sub_zero, C, mul_div_cancel_left₀ _ (by positivity)]

theorem kernel_one (l : ℕ) :
    kernel (l+1) 1 0 ^ 2 = (2*l+3 : ℝ) / (4*l+4 : ℝ) * B l ^ 2 := by
  rw [kernel, div_pow, mul_pow, Real.sq_sqrt (q_pos _ _).le, Real.sq_sqrt (q_pos _ _).le,
    q, q, Nat.add_sub_cancel, Nat.sub_zero, B_zero, B_1, C_step, C, den]
  push_cast
  rw [show (2*((l:ℝ)+1)+1-2*1) = 2*l+1 by ring]
  field_simp
  ring

theorem kernel_one_bound (l : ℕ) : kernel (l+1) 1 0 ^ 2 ≤ 3/4 := by
  rw [kernel_one]
  have hb := pow_le_pow_left₀ (B_pos l).le (B_unit l) 2
  have hc : (2*l+3 : ℝ) / (4*l+4 : ℝ) ≤ 3/4 := by
    rw [div_le_iff₀ (by positivity)]
    linarith only [Nat.cast_nonneg (α := ℝ) l]
  exact (mul_le_of_le_one_right (by positivity) (by simpa using hb)).trans hc

#print axioms q_pos
#print axioms q_step
#print axioms F_one
#print axioms G_one
#print axioms mu_orth
#print axioms kernel_sym
#print axioms kernel_pair
#print axioms kernel_orth
#print axioms kernel_zero
#print axioms kernel_one
#print axioms kernel_one_bound

end FWSpin
