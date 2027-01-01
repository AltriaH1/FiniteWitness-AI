import FWSpinComplete
import FWSpinTest

noncomputable section
namespace FWSpin

open Finset

/-- One of K=2s+1 directions is sampled uniformly. The physical sign measurement
    is any real matrix with the specified action on spin eigenvectors. -/
def precession (s N : ℕ) (A : Arr) (x : ℕ → ℂ) : ℝ :=
  (∑ k ∈ range (K s), (1 + meanSign N A (rotate s k x) / size N x)/2) / K s

theorem evaluate {N : ℕ} {A : Arr} (h : SignOf N A) (s : ℕ) (x : ℕ → ℂ) :
    precession s N A x = probability s N x := by
  have he : ∀ y : ℕ → ℂ, meanSign N A y = meanSign N (spinSign N) y := by
    intro y
    unfold meanSign
    refine sum_congr rfl fun i hi => sum_congr rfl fun j hj => ?_
    rw [sign_unique h (Nat.le_of_lt_succ (mem_range.mp hi)) (Nat.le_of_lt_succ (mem_range.mp hj))]
  unfold precession probability average
  simp_rw [he, div_eq_mul_inv]
  rw [← sum_mul, sum_add_distrib, ← sum_mul, sum_const, card_range, nsmul_eq_mul, mul_one]
  have hk := mul_inv_cancel₀ (K_pos s).ne'
  linarith only [hk]

theorem proposed_value (s : ℕ) :
    optimal s = 1/2 + ((2*s).choose s : ℝ)/2^(K s) := by
  rw [optimal, B, Nat.centralBinom_eq_two_mul_choose, K, pow_succ, pow_mul]
  norm_num
  ring

/-- The dimension comparison after Eq. (9) of Zaw, Aw, Lasmar and Scarani,
    with an equality criterion in the real ladder convention. -/
theorem uniform_precession {s N : ℕ} {A : Arr} {x : ℕ → ℂ}
    (hs : 1 ≤ s) (h : SignOf N A) (hx : 0 < size N x) :
    precession s N A x ≤ optimal s ∧
    (precession s N A x = optimal s ↔ N = K s ∧
      x 0 = (-1:ℂ)^s * x (K s) ∧ ∀ i, 0 < i → i < K s → x i = 0) ∧
    (N ≠ K s → precession s N A x - 1/2 ≤ 999/1000 * (optimal s - 1/2)) := by
  rw [evaluate h]
  exact ⟨spin_ceiling hs hx, equality_iff hs hx, fun hn => other_spins hs hn hx⟩

theorem precession_attains {s : ℕ} (hs : 1 ≤ s) :
    SignOf (K s) (spinSign (K s)) ∧ size (K s) (extremal s) = 2 ∧
    precession s (K s) (spinSign (K s)) (extremal s) = optimal s :=
  ⟨measurement_sign _, extremal_size _, (evaluate (measurement_sign _) _ _).trans (attainable hs)⟩

theorem ensemble {I : Type} [Fintype I] {s N : ℕ} {A : Arr}
    (hs : 1 ≤ s) (h : SignOf N A) (x : I → ℕ → ℂ)
    (hx : ∀ i, 0 < size N (x i)) (w : I → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hn : ∑ i, w i = 1) :
    ∑ i, w i * precession s N A (x i) ≤ optimal s := by
  calc
    _ ≤ ∑ i, w i * optimal s := sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (uniform_precession hs h (hx i)).1 (hw i)
    _ = _ := by rw [← sum_mul, hn, one_mul]

#print axioms evaluate
#print axioms proposed_value
#print axioms uniform_precession
#print axioms precession_attains
#print axioms ensemble

end FWSpin
