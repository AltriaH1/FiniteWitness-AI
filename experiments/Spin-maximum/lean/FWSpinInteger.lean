import FWSpinCompression

noncomputable section
namespace FWSpin

open Finset

theorem apply_channel {l : ℕ} {x : ℕ → ℝ} {t c d : ℝ}
    (h : Eigen (2*l+2) x t) (hc : c^2=1) (hd : d^2=1) (ht : 0 ≤ d*(t-c))
    (i : ℕ) (hi : i < 2*l+2) :
    op (2*l+1) (oddS l) (headDel (2*l+2) x) i +
    c * op (2*l+1) (oddS l) (tailDel x) i =
      d*(headDel (2*l+2) x i + c*tailDel x i) := by
  apply Eq.trans _ (odd_spectral (channel_X (N := 2*l+1) h hc) hd ht (Nat.le_of_lt_succ hi))
  unfold op channel
  rw [mul_sum, ← sum_add_distrib]
  exact sum_congr rfl fun _ _ => by ring

theorem even_large {l : ℕ} {x : ℕ → ℝ} {t d : ℝ}
    (h : Eigen (2*l+2) x t) (hd : d^2=1) (ht : 2 ≤ d*t)
    {i : ℕ} (hi : i ≤ 2*l+2) :
    op (2*l+2) (reduce (2*l+2) (oddS l)) x i = d*x i := by
  have hb : -1 ≤ d ∧ d ≤ 1 := by
    rcases sq_eq_one_iff.mp hd with h1 | h1 <;> rw [h1] <;> norm_num
  have hp := apply_channel h (by norm_num : (1:ℝ)^2=1) hd
    (by linarith only [ht,hb.2] : 0 ≤ d*(t-1))
  have hn := apply_channel h (by norm_num : (-1:ℝ)^2=1) hd
    (by linarith only [ht,hb.1] : 0 ≤ d*(t-(-1)))
  have hu : ∀ k < 2*l+2, op (2*l+1) (oddS l) (headDel (2*l+2) x) k =
      d*headDel (2*l+2) x k := fun _ hk => by linarith only [hp _ hk,hn _ hk]
  have hv : ∀ k < 2*l+2, op (2*l+1) (oddS l) (tailDel x) k =
      d*tailDel x k := fun _ hk => by linarith only [hp _ hk,hn _ hk]
  apply mul_left_cancel₀ (by positivity : ((2*l+2:ℕ):ℝ) ≠ 0)
  rw [op_reduce (2*l+1), glue_congr hi hu hv, glue_scale, glue_id hi]
  ring

theorem even_zero {l : ℕ} {x : ℕ → ℝ}
    (h : Eigen (2*l+2) x 0) {i : ℕ} (hi : i ≤ 2*l+2) :
    op (2*l+2) (reduce (2*l+2) (oddS l)) x i = 0 := by
  have hp := apply_channel h (by norm_num : (1:ℝ)^2=1)
    (by norm_num : (-1:ℝ)^2=1) (by norm_num)
  have hn := apply_channel h (by norm_num : (-1:ℝ)^2=1)
    (by norm_num : (1:ℝ)^2=1) (by norm_num)
  have hu : ∀ k < 2*l+2, op (2*l+1) (oddS l) (headDel (2*l+2) x) k =
      (-1)*tailDel x k := fun _ hk => by linarith only [hp _ hk,hn _ hk]
  have hv : ∀ k < 2*l+2, op (2*l+1) (oddS l) (tailDel x) k =
      (-1)*headDel (2*l+2) x k := fun _ hk => by linarith only [hp _ hk,hn _ hk]
  apply mul_left_cancel₀ (by positivity : ((2*l+2:ℕ):ℝ) ≠ 0)
  rw [op_reduce (2*l+1), glue_congr hi hu hv, glue_scale, glue_cross, h i hi]
  ring

theorem op_zero {N : ℕ} (A : Arr) {x : ℕ → ℝ} (h : ∀ k ≤ N, x k = 0) (i : ℕ) :
    op N A x i = 0 := by
  apply sum_eq_zero
  intro k hk
  rw [h k (Nat.le_of_lt_succ (mem_range.mp hk)), mul_zero]

theorem even_nonzero {l : ℕ} {x : ℕ → ℝ} {t d : ℝ}
    (h : Eigen (2*l+2) x t) (hd : d^2=1) (ht : 0 < d*t)
    {i : ℕ} (hi : i ≤ 2*l+2) :
    op (2*l+2) (reduce (2*l+2) (oddS l)) x i = d*x i := by
  rcases lt_or_ge (d*t) 2 with hu | hu
  · have he : ∀ k ≤ 2*l+2, x k = 0 := fun _ hk => even_vanish h hd ht hu hk
    rw [op_zero _ he, he i hi, mul_zero]
  · exact even_large h hd hu hi

#print axioms apply_channel
#print axioms even_large
#print axioms even_zero
#print axioms op_zero
#print axioms even_nonzero

end FWSpin
