import FWSpinLift
import FWSpinMeasurement

noncomputable section
namespace FWSpin

open Finset

/-- The eigenvectors determine every linear functional on the finite site space.
    The lift induction avoids any appeal to a spectral decomposition. -/
theorem complete_X (N : ℕ) (f : ℕ → ℝ)
    (h : ∀ (x : ℕ → ℝ) (t : ℝ), Eigen N x t → ip N f x = 0)
    (i : ℕ) (hi : i ≤ N) : f i = 0 := by
  induction N generalizing f i with
  | zero =>
    have ht : Eigen 0 (fun _ => 1) 0 := by
      intro j hj
      have hj0 : j = 0 := by omega
      simp [X,hj0]
    have he := h _ _ ht
    have h0 : i = 0 := by omega
    simpa [ip,h0] using he
  | succ N ih =>
    have hp : ∀ (y : ℕ → ℝ) (t : ℝ), Eigen N y t →
        ip N (headDel (N+1) f) y = 0 ∧ ip N (tailDel f) y = 0 := by
      intro y t ht
      have h1 := h _ _ (X_lift ht (by norm_num : (1:ℝ)^2=1))
      have h2 := h _ _ (X_lift ht (by norm_num : (-1:ℝ)^2=1))
      rw [lift_adj] at h1 h2
      constructor <;> linarith only [h1,h2]
    have ha : ∀ k < N+1, headDel (N+1) f k = 0 :=
      fun k hk => ih _ (fun y t ht => (hp y t ht).1) k (Nat.le_of_lt_succ hk)
    have hb : ∀ k < N+1, tailDel f k = 0 :=
      fun k hk => ih _ (fun y t ht => (hp y t ht).2) k (Nat.le_of_lt_succ hk)
    have he := glue_congr (y := fun _ => 0) (z := fun _ => 0) hi ha hb
    rw [glue_id hi, glue, mul_zero, mul_zero, zero_add] at he
    exact (mul_eq_zero.mp he).resolve_left (by positivity)

theorem sign_unique {N : ℕ} {A : Arr} (h : SignOf N A) {i j : ℕ}
    (hi : i ≤ N) (hj : j ≤ N) : A i j = spinSign N i j := by
  apply sub_eq_zero.mp
  apply complete_X N (fun k => A i k - spinSign N i k) _ j hj
  intro x t ht
  have he := (h x t ht i hi).trans ((measurement_sign N x t ht i hi).symm)
  unfold ip
  simp_rw [sub_mul, sum_sub_distrib]
  exact sub_eq_zero.mpr he

theorem readout_unique {N : ℕ} {A B : Arr}
    (ha : SignOf N A) (hb : SignOf N B) {i j : ℕ} (hi : i ≤ N) (hj : j ≤ N) :
    A i j = B i j := (sign_unique ha hi hj).trans (sign_unique hb hi hj).symm

#print axioms complete_X
#print axioms sign_unique
#print axioms readout_unique

end FWSpin
